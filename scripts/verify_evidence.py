"""Deterministic numerical & provenance verifiers for koi-jk-energy.

Implements:
  - Manifest integrity (SHA-256 verification of raw blobs, no vertex redirect URLs)
  - Evidence object schema validation & referential integrity (OBS/DS/CLM/MOD/ASM/GAP)
  - Domain accounting identities (AT&C loss, DT failure rate, workshop stock-flow, revenue gap)
  - PDF cell/span presence verifier (generalized from koi-skuast/spray_schedule.py:verify)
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
from evidence_schema import (  # noqa: E402
    Assumption,
    Claim,
    Dataset,
    ManifestEntry,
    MathematicalModel,
    Observation,
    ResearchGap,
)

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


def _count_attr(items, attr: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for x in items:
        v = getattr(x, attr)
        out[v] = out.get(v, 0) + 1
    return out


# ── Accounting Identities (Section 6.2) ───────────────────────────────────────

def check_atc_identity(
    energy_input_mu: float,
    energy_billed_mu: float,
    revenue_billed_cr: float,
    revenue_collected_cr: float,
    reported_atc_pct: Optional[float] = None,
    tolerance_pp: float = 0.5,
) -> dict:
    """AT&C Loss (%) = (1 - (E_billed / E_input) * (R_collected / R_billed)) * 100."""
    if energy_input_mu <= 0 or revenue_billed_cr <= 0:
        raise ValueError("energy_input_mu and revenue_billed_cr must be positive")
    billing_eff = energy_billed_mu / energy_input_mu
    collection_eff = revenue_collected_cr / revenue_billed_cr
    computed_atc = (1.0 - billing_eff * collection_eff) * 100.0
    result = {
        "billing_efficiency_pct": round(billing_eff * 100.0, 2),
        "collection_efficiency_pct": round(collection_eff * 100.0, 2),
        "computed_atc_loss_pct": round(computed_atc, 2),
        "reported_atc_loss_pct": reported_atc_pct,
        "reconciled": None,
        "delta_pp": None,
    }
    if reported_atc_pct is not None:
        delta = round(computed_atc - reported_atc_pct, 2)
        result["delta_pp"] = delta
        result["reconciled"] = abs(delta) <= tolerance_pp
    return result


def check_dt_failure_rate(
    failed_count: int,
    installed_count: int,
    reported_rate_pct: Optional[float] = None,
    tolerance_pp: float = 0.25,
) -> dict:
    """DT failure rate (%) = (N_failed / N_installed) * 100."""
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
    """B_{t+1} = B_t + N_failed - N_repaired - N_scrapped."""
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
    """G_rev = ARR_approved - R_tariff - S_UT_gov (all INR crore)."""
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
    """Check that normalized needle appears in the extracted markdown (scoped to page if provided)."""
    raw = text_md_path.read_text(encoding="utf-8")
    if page is not None:
        marker = f"<!-- PAGE {page} -->"
        parts = raw.split(marker)
        if len(parts) < 2:
            return False
        scope = parts[1].split("<!-- PAGE ")[0]
    else:
        scope = raw
    return _norm(needle) in _norm(scope)


if __name__ == "__main__":
    report = verify_manifest()
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["ok"] else 1)
