"""Phase 1 — Arm 0 (Zero-KOI AGY Baseline) retrieval & answer-presence benchmark.

Uses ONLY plain-text chunk search (TF/IDF-style keyword scoring over data/text/*.md
+ *.ocr.md), with NO DuckDB, NO typed evidence store, NO accounting-identity
verifiers, and NO abstention/gap gate. Establishes the honest baseline floor
against evals/jk_energy_pilot_v1.jsonl.

Usage:
    uv run python scripts/arm0_baseline.py
"""

from __future__ import annotations

import datetime as dt
import json
import math
import pathlib
import re
import time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "data" / "text"
MANIFEST = ROOT / "data" / "manifest.jsonl"
EVAL_SET = ROOT / "evals" / "jk_energy_pilot_v1.jsonl"
RUNS_DIR = ROOT / "evals" / "runs"

STOP = frozenset(
    "the and for with that this from are was were what how many which does did "
    "have has had been into over under about across between than both same vs "
    "its their per use used using give compare verify check assess".split()
)


def _tok(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9][a-z0-9.&%-]*", text.lower()) if len(t) > 1 and t not in STOP]


def _load_chunks() -> list[dict]:
    sha_to_slug: dict[str, str] = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("sha256"):
            sha_to_slug[r["sha256"]] = r["slug"]

    chunks: list[dict] = []
    for p in sorted(TEXT_DIR.glob("*.md")):
        sha = p.name.split(".")[0]
        slug = sha_to_slug.get(sha, sha[:12])
        txt = p.read_text(encoding="utf-8")
        if txt.startswith("---"):
            parts = txt.split("---", 2)
            txt = parts[2] if len(parts) == 3 else txt
        page_splits = re.split(r"(<!-- PAGE \d+[^>]*-->)", txt)
        cur_page = "1"
        for seg in page_splits:
            m = re.match(r"<!-- PAGE (\d+)", seg)
            if m:
                cur_page = m.group(1)
                continue
            seg = seg.strip()
            if len(seg) < 60:
                continue
            chunks.append({
                "slug": slug,
                "sha256": sha,
                "page": cur_page,
                "is_ocr": ".ocr." in p.name,
                "text": seg,
                "tokens": Counter(_tok(seg)),
                "len": max(1, len(seg.split())),
            })
    return chunks


def _bm25_search(query: str, chunks: list[dict], idf: dict[str, float], avgdl: float, k: int = 5) -> list[tuple[float, dict]]:
    q_toks = _tok(query)
    scored: list[tuple[float, dict]] = []
    k1, b = 1.5, 0.75
    for c in chunks:
        score = 0.0
        dl = c["len"]
        ct = c["tokens"]
        for t in q_toks:
            tf = ct.get(t, 0)
            if not tf:
                continue
            score += idf.get(t, 0.0) * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / avgdl))
        if score > 0:
            scored.append((score, c))
    scored.sort(key=lambda x: -x[0])
    return scored[:k]


def _extract_anchor_numbers(expected: str) -> list[str]:
    """Pull salient numeric anchors (comma-stripped) from expected answer for exact-recall proxy."""
    out = []
    for m in re.findall(r"\d[\d,]*\.?\d*", expected):
        norm = m.replace(",", "")
        # skip tiny single-digit indices/years where noisy
        if len(norm) >= 3 or "." in norm:
            out.append(norm)
    # deduplicate preserving order
    seen = set()
    res = []
    for x in out:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res[:6]


def run() -> dict:
    t0 = time.perf_counter()
    chunks = _load_chunks()
    N = len(chunks)
    df: Counter[str] = Counter()
    for c in chunks:
        for t in c["tokens"]:
            df[t] += 1
    idf = {t: math.log((N - n + 0.5) / (n + 0.5) + 1.0) for t, n in df.items()}
    avgdl = sum(c["len"] for c in chunks) / max(1, N)
    index_ms = round((time.perf_counter() - t0) * 1000, 1)

    questions = [json.loads(l) for l in EVAL_SET.read_text(encoding="utf-8").splitlines() if l.strip()]
    results = []
    q_t0 = time.perf_counter()
    for q in questions:
        hits = _bm25_search(q["question"], chunks, idf, avgdl, k=5)
        top_slugs = [h[1]["slug"] for h in hits]
        top_text = "\n".join(h[1]["text"] for h in hits).replace(",", "")
        top_score = round(hits[0][0], 3) if hits else 0.0

        exp_slugs = set(q.get("source_slugs") or [])
        doc_hit1 = bool(exp_slugs and top_slugs and top_slugs[0] in exp_slugs)
        doc_hit5 = bool(exp_slugs and any(s in exp_slugs for s in top_slugs))

        anchors = _extract_anchor_numbers(q["expected_answer"])
        found_anchors = [a for a in anchors if a in top_text]
        anchor_recall = round(len(found_anchors) / len(anchors), 3) if anchors else None

        # Zero-KOI naive baseline has NO accounting verifier, NO conflict detector, NO gap/abstention gate!
        is_abstain = q["stratum"] == "S5"
        is_gap = q["stratum"] == "S4"
        results.append({
            "id": q["id"],
            "stratum": q["stratum"],
            "question": q["question"],
            "top_score": top_score,
            "top1_slug": top_slugs[0] if top_slugs else None,
            "top1_page": hits[0][1]["page"] if hits else None,
            "expected_slugs": sorted(exp_slugs),
            "doc_hit_at_1": doc_hit1 if exp_slugs else None,
            "doc_hit_at_5": doc_hit5 if exp_slugs else None,
            "anchors_expected": anchors,
            "anchors_found_in_top5": found_anchors,
            "anchor_recall_at_5": anchor_recall,
            # Honest capability flags for Arm 0 (plain lexical search without verifiers/gates):
            "identity_verified": False if q["stratum"] == "S2" else None,
            "conflict_flagged": False if q["stratum"] == "S3" else None,
            "gap_typed": False if is_gap else None,
            "abstained": False if (is_abstain and top_score > 0) else (True if is_abstain else None),
            "false_positive_score": top_score if is_abstain else None,
        })
    query_ms = round((time.perf_counter() - q_t0) * 1000, 1)

    def _pct(vals):
        v = [x for x in vals if x is not None]
        return round(sum(v) / len(v), 4) if v else None

    s1 = [r for r in results if r["stratum"] == "S1"]
    s2 = [r for r in results if r["stratum"] == "S2"]
    s3 = [r for r in results if r["stratum"] == "S3"]
    s4 = [r for r in results if r["stratum"] == "S4"]
    s5 = [r for r in results if r["stratum"] == "S5"]

    summary = {
        "arm": "arm0_zero_koi_lexical_baseline",
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "eval_set": str(EVAL_SET.relative_to(ROOT)),
        "chunk_count": N,
        "index_ms": index_ms,
        "query_total_ms": query_ms,
        "metrics": {
            "s1_doc_hit_at_1": _pct([r["doc_hit_at_1"] for r in s1]),
            "s1_doc_hit_at_5": _pct([r["doc_hit_at_5"] for r in s1]),
            "s1_anchor_recall_at_5": _pct([r["anchor_recall_at_5"] for r in s1]),
            "s2_doc_hit_at_5": _pct([r["doc_hit_at_5"] for r in s2]),
            "s2_anchor_recall_at_5": _pct([r["anchor_recall_at_5"] for r in s2]),
            "s2_identity_reconciliation_rate": 0.0,
            "s3_doc_hit_at_5": _pct([r["doc_hit_at_5"] for r in s3]),
            "s3_conflict_detection_rate": 0.0,
            "s4_gap_typing_rate": 0.0,
            "s5_abstention_rate": _pct([r["abstained"] for r in s5]),
            "s5_max_false_positive_score": max((r["top_score"] for r in s5), default=0.0),
            "s1_min_answerable_score": min((r["top_score"] for r in s1), default=0.0),
        },
        "results": results,
    }
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    out = RUNS_DIR / "arm0_baseline_latest.json"
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Arm 0 saved -> {out.relative_to(ROOT)} ({N} chunks, index={index_ms}ms, queries={query_ms}ms)")
    print(json.dumps(summary["metrics"], indent=2))
    return summary


if __name__ == "__main__":
    run()
