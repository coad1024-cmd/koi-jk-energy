"""Deterministic numerical & provenance verifiers for koi-jk-energy (Workstream 1 v2).

Reconciles MOD-ATC-01-CAPPED and MOD-ATC-01-UNCAPPED explicitly (preserving both
versioned calculations until official BEE/MoP methodology is independently established).
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
from typing import Optional

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from evidence_schema import ManifestEntry, ResearchGap, SearchLogEntry  # noqa: E402

DISCOVERY_ONLY_HOSTS = ("vertexaisearch.cloud.google.com",)


def verify_manifest(manifest_path: pathlib.Path = ROOT / "data" / "manifest.jsonl") -> dict:
    """Verify every manifest row parses, no primary URL is a redirect proxy, and blobs match SHA-256."""
    errors: list[str] = []
    rows: list[ManifestEntry] = []
    if not manifest_path.exists():
        return {"ok": False, "count": 0, "errors": [f"Missing manifest: {manifest_path}"]}

    for lineno, line in enumerate(manifest_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        entry = ManifestEntry.model_validate_json(line)
        rows.append(entry)
        for u in (entry.requested_url, entry.canonical_url or ""):
            if any(h in u for h in DISCOVERY_ONLY_HOSTS):
                errors.append(f"line {lineno} ({entry.slug}): redirect-proxy URL used: {u}")
        if entry.status == "ok" and entry.raw_path:
            rp = ROOT / entry.raw_path
            if not rp.exists():
                errors.append(f"line {lineno} ({entry.slug}): missing raw blob {entry.raw_path}")
            else:
                digest = hashlib.sha256(rp.read_bytes()).hexdigest()
                if digest != entry.sha256:
                    errors.append(f"line {lineno} ({entry.slug}): SHA-256 mismatch ({digest} != {entry.sha256})")
    return {"ok": not errors, "count": len(rows), "errors": errors, "by_status": _count_attr(rows, "status")}


def validate_gaps_and_search_log(
    gaps_path: pathlib.Path = ROOT / "data" / "evidence" / "gaps.jsonl",
    search_log_path: pathlib.Path = ROOT / "data" / "evidence" / "search_log.jsonl",
) -> dict:
    """Enforce ResearchGap schema rules and confirm every search_log_ref resolves."""
    errors: list[str] = []
    srch_ids: set[str] = set()
    if search_log_path.exists():
        for i, line in enumerate(search_log_path.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip():
                srch_ids.add(SearchLogEntry.model_validate_json(line).id)
    gap_count = 0
    for i, line in enumerate(gaps_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        g = ResearchGap.model_validate_json(line)
        gap_count += 1
        for ref in g.search_log_refs:
            if ref not in srch_ids:
                errors.append(f"gap {g.id} references missing search_log entry {ref}")
    return {"ok": not errors, "gaps": gap_count, "search_logs": len(srch_ids), "errors": errors}


def _count_attr(items, attr: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for x in items:
        v = getattr(x, attr)
        out[v] = out.get(v, 0) + 1
    return out


# ── Accounting Identities (Reconciled Dual-Spec AT&C) ─────────────────────────

def check_atc_identity(
    energy_input_mu: float,
    energy_billed_mu: float,
    revenue_billed_cr: Optional[float] = None,
    revenue_collected_cr: Optional[float] = None,
    *,
    collection_efficiency_pct: Optional[float] = None,
    reported_atc_pct: Optional[float] = None,
    cap_collection_efficiency: bool = True,
    tolerance_pp: float = 0.5,
) -> dict:
    """Compute AND preserve both capped (MOD-ATC-01-CAPPED) and uncapped (MOD-ATC-01-UNCAPPED) AT&C loss.

    Accepts either (revenue_billed_cr, revenue_collected_cr) OR collection_efficiency_pct.
    Defaults to cap_collection_efficiency=True to match MOD-ATC-01-CAPPED / BEE Table 1 formula text,
    while always returning uncapped_atc_loss_pct and cap_applied for full transparency.
    """
    if energy_input_mu <= 0:
        raise ValueError("energy_input_mu must be positive")
    if collection_efficiency_pct is not None:
        coll_eff = collection_efficiency_pct / 100.0
    elif revenue_billed_cr is not None and revenue_collected_cr is not None:
        if revenue_billed_cr <= 0:
            raise ValueError("revenue_billed_cr must be positive")
        coll_eff = revenue_collected_cr / revenue_billed_cr
    else:
        raise ValueError("Provide either collection_efficiency_pct or both revenue_billed_cr & revenue_collected_cr")

    billing_eff = energy_billed_mu / energy_input_mu
    capped_coll = min(coll_eff, 1.0)
    capped_atc = (1.0 - billing_eff * capped_coll) * 100.0
    uncapped_atc = (1.0 - billing_eff * coll_eff) * 100.0
    primary_atc = capped_atc if cap_collection_efficiency else uncapped_atc
    spec_id = "MOD-ATC-01-CAPPED" if cap_collection_efficiency else "MOD-ATC-01-UNCAPPED"

    result = {
        "spec_id": spec_id,
        "billing_efficiency_pct": round(billing_eff * 100.0, 2),
        "td_loss_pct": round((1.0 - billing_eff) * 100.0, 2),
        "collection_efficiency_pct": round(coll_eff * 100.0, 2),
        "capped_atc_loss_pct": round(capped_atc, 2),
        "uncapped_atc_loss_pct": round(uncapped_atc, 2),
        "computed_atc_loss_pct": round(primary_atc, 2),
        "cap_applied": cap_collection_efficiency and coll_eff > 1.0,
        "capped_minus_uncapped_pp": round(capped_atc - uncapped_atc, 2),
        "reported_atc_loss_pct": reported_atc_pct,
        "delta_pp": None,
        "reconciled": None,
        "matches_capped": None,
        "matches_uncapped": None,
    }
    if reported_atc_pct is not None:
        delta = round(primary_atc - reported_atc_pct, 2)
        result["delta_pp"] = delta
        result["reconciled"] = abs(delta) <= tolerance_pp
        result["matches_capped"] = abs(capped_atc - reported_atc_pct) <= tolerance_pp
        result["matches_uncapped"] = abs(uncapped_atc - reported_atc_pct) <= tolerance_pp
    return result


def check_dt_failure_rate(
    failed_count: int,
    installed_count: int,
    reported_rate_pct: Optional[float] = None,
    tolerance_pp: float = 0.25,
) -> dict:
    if installed_count <= 0 or failed_count < 0:
        raise ValueError("installed_count must be > 0 and failed_count >= 0")
    computed = (failed_count / installed_count) * 100.0
    res = {
        "computed_rate_pct": round(computed, 2),
        "reported_rate_pct": reported_rate_pct,
        "delta_pp": None,
        "reconciled": None,
    }
    if reported_rate_pct is not None:
        delta = round(computed - reported_rate_pct, 2)
        res["delta_pp"] = delta
        res["reconciled"] = abs(delta) <= tolerance_pp
    return res


def check_dt_stock_flow(
    opening_backlog: int,
    failed: int,
    repaired: int,
    scrapped: int,
    closing_backlog: int,
) -> dict:
    expected = opening_backlog + failed - repaired - scrapped
    return {
        "expected_closing": expected,
        "reported_closing": closing_backlog,
        "delta": closing_backlog - expected,
        "reconciled": closing_backlog == expected,
    }


def check_revenue_gap(
    arr_approved_cr: float,
    tariff_revenue_cr: float,
    ut_subsidy_cr: float,
    reported_gap_cr: Optional[float] = None,
    tolerance_cr: float = 5.0,
) -> dict:
    computed = arr_approved_cr - tariff_revenue_cr - ut_subsidy_cr
    res = {
        "computed_gap_cr": round(computed, 2),
        "reported_gap_cr": reported_gap_cr,
        "delta_cr": None,
        "reconciled": None,
    }
    if reported_gap_cr is not None:
        delta = round(computed - reported_gap_cr, 2)
        res["delta_cr"] = delta
        res["reconciled"] = abs(delta) <= tolerance_cr
    return res


# ── Evidence Span Presence Check ──────────────────────────────────────────────

def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9.]", "", (s or "").lower())


def verify_text_span(text_md_path: pathlib.Path, page: Optional[int], needle: str) -> bool:
    raw = text_md_path.read_text(encoding="utf-8")
    if page is not None:
        marker = f"<!-- PAGE {page}"
        parts = raw.split(marker)
        if len(parts) < 2:
            return False
        scope = parts[1].split("<!-- PAGE ")[0]
    else:
        scope = raw
    return _norm(needle) in _norm(scope)


if __name__ == "__main__":
    mrep = verify_manifest()
    grep = validate_gaps_and_search_log()
    out = {"manifest": mrep, "gaps_and_search_log": grep, "ok": mrep["ok"] and grep["ok"]}
    print(json.dumps(out, indent=2))
    sys.exit(0 if out["ok"] else 1)
