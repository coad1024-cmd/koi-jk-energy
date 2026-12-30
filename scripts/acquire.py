"""Immutable raw-artifact acquirer for koi-jk-energy.

Fetches URLs (httpx first, optional Playwright fallback for JS portals), stores
raw bytes content-addressed under data/raw/<sha256>.<ext>, extracts text under
data/text/<sha256>.md, and appends an auditable record to data/manifest.jsonl.

Usage:
    uv run python scripts/acquire.py --batch data/pilot_sources.json
    uv run python scripts/acquire.py --slug example --url https://... --tier primary-regulatory
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import sys
from typing import Optional
from urllib.parse import urlsplit

import pymupdf
import httpx
import trafilatura

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
TEXT_DIR = ROOT / "data" / "text"
TEXT_RESTRICTED_DIR = ROOT / "data" / "text_restricted"
MANIFEST = ROOT / "data" / "manifest.jsonl"
DEFAULT_CHROMIUM = os.environ.get("CHROMIUM_PATH", "/usr/bin/chromium-browser")
UA = "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from evidence_schema import ManifestEntry, RedistributionPolicy, SourceTier  # noqa: E402


def _now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def _detect_ext(url: str, content_type: str, data: bytes) -> str:
    ct = (content_type or "").lower()
    if data[:4] == b"%PDF" or "application/pdf" in ct:
        return ".pdf"
    if "spreadsheetml" in ct or url.lower().endswith(".xlsx"):
        return ".xlsx"
    if "ms-excel" in ct or url.lower().endswith(".xls"):
        return ".xls"
    if "text/csv" in ct or url.lower().endswith(".csv"):
        return ".csv"
    if "json" in ct:
        return ".json"
    return ".html"


def _extract_text(data: bytes, ext: str, url: str) -> tuple[str, Optional[int], Optional[str], int]:
    """Return (markdown_text, page_count, title, content_char_count_excluding_markers)."""
    if ext == ".pdf":
        doc = pymupdf.open(stream=data, filetype="pdf")
        pages = []
        raw_chars = 0
        for i, page in enumerate(doc, 1):
            txt = page.get_text("text")
            raw_chars += len(txt.strip())
            pages.append(f"\n\n<!-- PAGE {i} -->\n\n{txt}")
        meta_title = (doc.metadata or {}).get("title") or None
        return "".join(pages).strip(), len(doc), meta_title, raw_chars
    if ext == ".html":
        html = data.decode("utf-8", errors="replace")
        md = trafilatura.extract(
            html,
            output_format="markdown",
            with_metadata=True,
            include_tables=True,
            include_links=False,
        ) or ""
        meta = trafilatura.extract_metadata(html)
        title = meta.title if meta and meta.title else None
        return md.strip(), None, title, len(md.strip())
    if ext in (".csv", ".json"):
        txt = data.decode("utf-8", errors="replace").strip()
        return txt, None, None, len(txt)
    return "", None, None, 0


def _fetch_httpx(
    url: str, timeout: float = 45.0, allow_insecure_tls: bool = False
) -> tuple[bytes, str, int, str, list[str], bool]:
    """Return (data, final_url, status, content_type, redirect_chain, tls_verified)."""
    def _run(verify: bool):
        with httpx.Client(
            follow_redirects=True,
            timeout=timeout,
            verify=verify,
            headers={"User-Agent": UA},
        ) as client:
            r = client.get(url)
            chain = [str(h.url) for h in r.history] + [str(r.url)]
            return r.content, str(r.url), r.status_code, r.headers.get("content-type", ""), chain

    try:
        data, final_url, status, ct, chain = _run(True)
        return data, final_url, status, ct, chain, True
    except httpx.ConnectError as e:
        if allow_insecure_tls and ("CERTIFICATE" in str(e).upper() or "SSL" in str(e).upper() or "TLS" in str(e).upper()):
            data, final_url, status, ct, chain = _run(False)
            return data, final_url, status, ct, chain, False
        raise


def _fetch_playwright(url: str, timeout_ms: int = 60000, allow_insecure_tls: bool = False) -> tuple[bytes, str, int, str, list[str], bool]:
    from playwright.sync_api import sync_playwright

    launch: dict = {"headless": True, "args": ["--no-sandbox"]}
    if os.path.exists(DEFAULT_CHROMIUM):
        launch["executable_path"] = DEFAULT_CHROMIUM
    with sync_playwright() as p:
        browser = p.chromium.launch(**launch)
        try:
            ctx = browser.new_context(
                viewport={"width": 1400, "height": 900},
                ignore_https_errors=allow_insecure_tls,
                user_agent=UA,
            )
            page = ctx.new_page()
            resp = page.goto(url, wait_until="networkidle", timeout=timeout_ms)
            page.wait_for_timeout(1500)
            html = page.content().encode("utf-8")
            status = resp.status if resp else 0
            final_url = page.url
            ct = (resp.headers.get("content-type", "text/html") if resp else "text/html")
            return html, final_url, status, ct, [url, final_url] if final_url != url else [url], not allow_insecure_tls
        finally:
            browser.close()


def acquire_one(
    slug: str,
    url: str,
    source_tier: SourceTier,
    *,
    redistribution_policy: RedistributionPolicy = "unknown-review-required",
    use_playwright: bool = False,
    allow_insecure_tls: bool = False,
    timeout: float = 45.0,
    notes: Optional[str] = None,
) -> ManifestEntry:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_RESTRICTED_DIR.mkdir(parents=True, exist_ok=True)
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Unsupported URL scheme: {url}")

    fetcher = "playwright" if use_playwright else "httpx"
    try:
        if use_playwright:
            data, final_url, status, ct, chain, tls_ok = _fetch_playwright(
                url, timeout_ms=int(timeout * 1000), allow_insecure_tls=allow_insecure_tls
            )
        else:
            data, final_url, status, ct, chain, tls_ok = _fetch_httpx(
                url, timeout=timeout, allow_insecure_tls=allow_insecure_tls
            )
    except Exception as e:
        entry = ManifestEntry(
            slug=slug,
            requested_url=url,
            fetched_at_utc=_now_utc(),
            fetcher=fetcher,  # type: ignore[arg-type]
            tls_verified=not allow_insecure_tls,
            source_tier=source_tier,
            status="fetch_error",
            error_detail=f"{type(e).__name__}: {str(e)[:400]}",
            notes=notes,
        )
        _append_manifest(entry)
        return entry

    if status >= 400 or status == 0:
        entry = ManifestEntry(
            slug=slug,
            requested_url=url,
            canonical_url=final_url,
            redirect_chain=chain,
            http_status=status,
            content_type=ct,
            byte_length=len(data),
            fetched_at_utc=_now_utc(),
            fetcher=fetcher,  # type: ignore[arg-type]
            tls_verified=tls_ok,
            source_tier=source_tier,
            status="http_error",
            error_detail=f"HTTP {status}",
            notes=notes,
        )
        _append_manifest(entry)
        return entry

    sha = hashlib.sha256(data).hexdigest()
    ext = _detect_ext(final_url, ct, data)
    raw_path = RAW_DIR / f"{sha}{ext}"
    if not raw_path.exists():
        raw_path.write_bytes(data)

    try:
        text, page_count, title, content_chars = _extract_text(data, ext, final_url)
    except Exception as e:
        text, page_count, title, content_chars = "", None, None, 0
        extract_err = f"{type(e).__name__}: {str(e)[:200]}"
    else:
        extract_err = None

    if ext in (".xlsx", ".xls"):
        status_val = "ok"
    elif ext == ".pdf" and page_count and (content_chars / page_count) < 50:
        status_val = "needs_ocr"
    elif content_chars > 100:
        status_val = "ok"
    else:
        status_val = "empty_extract"

    text_path = None
    if text and status_val != "needs_ocr":
        out_dir = TEXT_DIR if redistribution_policy in ("public-open-gov", "cc-by-or-open") else TEXT_RESTRICTED_DIR
        tp = out_dir / f"{sha}.md"
        header = (
            f"---\n"
            f"slug: {slug}\n"
            f"sha256: {sha}\n"
            f"canonical_url: {final_url}\n"
            f"source_tier: {source_tier}\n"
            f"redistribution_policy: {redistribution_policy}\n"
            f"fetched_at_utc: {_now_utc()}\n"
            f"tls_verified: {str(tls_ok).lower()}\n"
            f"page_count: {page_count}\n"
            f"---\n\n"
        )
        tp.write_text(header + text + "\n", encoding="utf-8")
        text_path = str(tp.relative_to(ROOT))

    entry = ManifestEntry(
        slug=slug,
        sha256=sha,
        requested_url=url,
        canonical_url=final_url,
        redirect_chain=chain,
        http_status=status,
        content_type=ct,
        byte_length=len(data),
        ext=ext,
        raw_path=str(raw_path.relative_to(ROOT)),
        text_path=text_path,
        page_count=page_count,
        text_chars=content_chars,
        fetched_at_utc=_now_utc(),
        fetcher=fetcher,  # type: ignore[arg-type]
        tls_verified=tls_ok,
        source_tier=source_tier,
        redistribution_policy=redistribution_policy,
        title=title,
        status=status_val,
        error_detail=extract_err,
        notes=notes,
    )
    _append_manifest(entry)
    return entry


def _append_manifest(entry: ManifestEntry) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("a", encoding="utf-8") as f:
        f.write(entry.model_dump_json() + "\n")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", type=pathlib.Path)
    ap.add_argument("--slug")
    ap.add_argument("--url")
    ap.add_argument("--tier", default="primary-regulatory")
    ap.add_argument("--redistribution", default="unknown-review-required")
    ap.add_argument("--playwright", action="store_true")
    ap.add_argument("--allow-insecure-tls", action="store_true")
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--notes")
    args = ap.parse_args()

    if args.batch:
        items = json.loads(args.batch.read_text(encoding="utf-8"))
        for it in items:
            e = acquire_one(
                it["slug"],
                it["url"],
                it["tier"],
                redistribution_policy=it.get("redistribution_policy", "unknown-review-required"),
                use_playwright=it.get("playwright", False),
                allow_insecure_tls=it.get("allow_insecure_tls", args.allow_insecure_tls),
                timeout=it.get("timeout", args.timeout),
                notes=it.get("notes"),
            )
            print(f"{e.status:14s} {e.slug:32s} {e.ext or '-':5s} {e.byte_length or 0:>9}B  pages={e.page_count}  chars={e.text_chars}  tls={e.tls_verified}  {e.error_detail or ''}")
        return

    if not (args.slug and args.url):
        ap.error("Provide --batch or both --slug and --url")
    e = acquire_one(
        args.slug,
        args.url,
        args.tier,
        redistribution_policy=args.redistribution,
        use_playwright=args.playwright,
        allow_insecure_tls=args.allow_insecure_tls,
        timeout=args.timeout,
        notes=args.notes,
    )
    print(e.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
