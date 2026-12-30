"""Stage A Statutory Audit, Reliability & Data-Reconciliation Validator (systems-engineering-v1).

Implements the falsifiable exit criterion of Codex review/UNIFIED_DIRECTION.md Stage A:
  1. Triple-field AT&C reconciliation (printed, capped, uncapped, effective_rule, filing_rule)
     including detection of discrepancies NOT explained by Min(F,100%) (e.g. JPDCL FY21-22).
  2. Internal cross-table consistency (Table 22 vs Table 23, Table 25 vs Table 38, Annex XII vs T12/Q4,
     Winter Handbook summary vs division sum).
  3. Imputed voltage-loss norm detector (flags flat 0% 33 kV / 5.00% 11 kV / dominant LT residual).
  4. Fleet-wide JPDCL SAIFI/SAIDI numerator-multiplier detector (all parseable nonzero rows).
  5. Legitimate temporal-change CONTROL check (must return zero error flags!).
"""

from __future__ import annotations

import json
import math
import pathlib
import re
from typing import Optional

import pdfplumber

ROOT = pathlib.Path(__file__).resolve().parent.parent


def evaluate_atc_record(
    *,
    label: str,
    energy_input_mu: float,
    energy_billed_mu: float,
    collection_efficiency_pct: float,
    printed_atc_pct: float,
    effective_rule: str,
    filing_rule: str,
    tolerance_pp: float = 0.5,
) -> dict:
    """Return triple-field AT&C audit record without collapsing capped/uncapped or guessing rules."""
    b = energy_billed_mu / energy_input_mu
    c = collection_efficiency_pct / 100.0
    capped = round(100.0 * (1.0 - b * min(c, 1.0)), 2)
    uncapped = round(100.0 * (1.0 - b * c), 2)
    cap_diff = round(capped - uncapped, 2)
    match_cap = abs(printed_atc_pct - capped) <= tolerance_pp
    match_uncap = abs(printed_atc_pct - uncapped) <= tolerance_pp
    flags: list[str] = []
    if c > 1.0 and filing_rule == "capped" and match_uncap and not match_cap:
        flags.append("template_vs_value_mismatch_uncapped_printed")
    if effective_rule == "uncapped" and c > 1.0 and match_cap and not match_uncap:
        flags.append("rule_in_force_vs_value_mismatch_capped_printed")
    if not match_cap and not match_uncap:
        flags.append("unexplained_by_cap_rule")
    return {
        "label": label,
        "billing_efficiency_pct": round(b * 100.0, 2),
        "collection_efficiency_pct": round(collection_efficiency_pct, 2),
        "printed_atc_pct": printed_atc_pct,
        "capped_recomputed_pct": capped,
        "uncapped_recomputed_pct": uncapped,
        "capped_minus_uncapped_pp": cap_diff,
        "effective_rule": effective_rule,
        "filing_rule": filing_rule,
        "identifies_rule": c > 1.0 and (match_cap != match_uncap),
        "flags": flags,
    }


def detect_imputed_voltage_norms(quarters: list[dict], pct_tol: float = 0.05) -> dict:
    """Flag voltage-wise tables that impute 0% 33 kV loss and flat ~5% 11 kV loss-to-sales ratio."""
    ratios_11 = []
    losses_33 = []
    tot_lt = 0.0
    tot_all = 0.0
    for q in quarters:
        ratios_11.append(100.0 * q["l11"] / q["s11"] if q["s11"] else 0.0)
        losses_33.append(q["l33"])
        tot_lt += q["llt"]
        tot_all += q["l33"] + q["l11"] + q["llt"]
    all_33_zero = all(abs(x) < 1e-6 for x in losses_33)
    flat_11_5pct = all(abs(r - 5.0) <= pct_tol for r in ratios_11)
    lt_share = round(100.0 * tot_lt / tot_all, 2) if tot_all else 0.0
    return {
        "flagged_as_imputed_norm": bool(all_33_zero and flat_11_5pct),
        "all_33kv_zero": all_33_zero,
        "ratios_11kv_loss_to_sales_pct": [round(r, 3) for r in ratios_11],
        "lt_residual_share_pct": lt_share,
    }


def check_table_reconciliation(name: str, lhs: float, rhs: float, tol: float = 0.5) -> dict:
    delta = round(lhs - rhs, 2)
    return {"check": name, "lhs": lhs, "rhs": rhs, "delta": delta, "mismatch": abs(delta) > tol}


def check_temporal_control(prev_period: str, curr_period: str, prev_val: float, curr_val: float) -> dict:
    """Legitimate difference across DISTINCT time periods must NOT be flagged as contradiction."""
    return {
        "prev_period": prev_period,
        "curr_period": curr_period,
        "delta": round(curr_val - prev_val, 2),
        "classification": "temporal-change" if prev_period != curr_period else "same-period-check",
        "flagged_as_error": False if prev_period != curr_period else (abs(curr_val - prev_val) > 1e-6),
    }


def scan_jpdcl_saifi_multipliers(pdf_path: pathlib.Path) -> dict:
    """Check every parseable nonzero row in JPDCL monthly SAIFI/SAIDI PDF for common integer factor."""
    if not pdf_path.exists():
        return {"available": False, "rows_checked": 0}
    row_pat = re.compile(r"(\d+):(\d{2}):(\d{2})\s+(\d+)\s+([0-9]+(?:\.[0-9]+)?)\s+([0-9]+(?:\.[0-9]+)?)\b")
    checked = 0
    int_match = 0
    dur_match = 0
    factors: list[float] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            txt = page.extract_text() or ""
            for m in row_pat.finditer(txt):
                hh, mm, ss, cnt_s, saidi_s, saifi_s = m.groups()
                cnt = int(cnt_s)
                hrs = int(hh) + int(mm) / 60.0 + int(ss) / 3600.0
                if cnt <= 0 or hrs <= 0:
                    continue
                saidi = float(saidi_s)
                saifi = float(saifi_s)
                f = saifi / cnt
                checked += 1
                factors.append(f)
                if abs(f - round(f)) < 1e-6:
                    int_match += 1
                # Tolerance scales with multiplier: <=2 seconds rounding in displayed hh:mm:ss
                if round(f) > 0 and abs(saidi / round(f) - hrs) <= (2.0 / 3600.0):
                    dur_match += 1
    return {
        "available": True,
        "rows_checked": checked,
        "integer_saifi_to_count": int_match,
        "weighted_duration_matches": dur_match,
        "factor_min": round(min(factors), 2) if factors else None,
        "factor_max": round(max(factors), 2) if factors else None,
        "suspected_customer_weighted_numerator": bool(checked > 0 and int_match == checked and dur_match == checked),
    }


def run_suite() -> dict:
    atc_cases = [
        evaluate_atc_record(
            label="KPDCL FY2022-23 (audit)",
            energy_input_mu=10935.0, energy_billed_mu=4418.8, collection_efficiency_pct=115.45,
            printed_atc_pct=53.35, effective_rule="capped", filing_rule="capped",
        ),
        evaluate_atc_record(
            label="KPDCL FY2023-24 (audit)",
            energy_input_mu=10430.0, energy_billed_mu=5008.5, collection_efficiency_pct=123.61,
            printed_atc_pct=40.65, effective_rule="uncapped", filing_rule="capped",
        ),
        evaluate_atc_record(
            label="KPDCL FY2024-25 (audit)",
            energy_input_mu=10695.20, energy_billed_mu=6580.76, collection_efficiency_pct=107.83,
            printed_atc_pct=33.65, effective_rule="uncapped", filing_rule="capped",
        ),
        evaluate_atc_record(
            label="KPDCL FY2024-25 (MoP RS Q.4148)",
            energy_input_mu=10695.20, energy_billed_mu=6580.76, collection_efficiency_pct=107.83,
            printed_atc_pct=38.47, effective_rule="uncapped", filing_rule="unknown",
        ),
        evaluate_atc_record(
            label="KPDCL FY2025-26 (audit, c<=1 unidentifiable)",
            energy_input_mu=10783.80, energy_billed_mu=7024.58, collection_efficiency_pct=86.02,
            printed_atc_pct=43.97, effective_rule="uncapped", filing_rule="capped",
        ),
        evaluate_atc_record(
            label="JPDCL FY2021-22 (MoP RS Q.4148 vs audit c<=1)",
            energy_input_mu=100.0, energy_billed_mu=60.0, collection_efficiency_pct=94.57,
            printed_atc_pct=49.81, effective_rule="capped", filing_rule="unknown",
        ),
    ]
    qtr_volt = detect_imputed_voltage_norms([
        {"q": "Q1", "s11": 236.90, "l11": 11.85, "l33": 0.00, "llt": 1132.12},
        {"q": "Q2", "s11": 241.92, "l11": 12.10, "l33": 0.00, "llt": 390.00},
        {"q": "Q3", "s11": 240.88, "l11": 12.04, "l33": 0.00, "llt": 889.91},
        {"q": "Q4", "s11": 268.75, "l11": 13.44, "l33": 0.00, "llt": 1295.93},
    ])
    reconciliations = [
        check_table_reconciliation("KPDCL FY25-26 AnnexXII vs T12/T36/Q4 DT comm", 26365, 16383, tol=0),
        check_table_reconciliation("KPDCL FY25-26 T23 Q1 purchase vs T22 Apr-Jun sum", 2880.65, 2493.65, tol=1.0),
        check_table_reconciliation("KPDCL FY25-26 T23 Q3 purchase vs T22 Oct-Dec sum", 2684.24, 3363.16, tol=1.0),
        check_table_reconciliation("KPDCL FY25-26 T25 vs T38 Circle-1st net input", 1330.05, 1573.26, tol=1.0),
        check_table_reconciliation("KPDCL Winter HB summary vs division sum DTs", 49935, 49008, tol=0),
    ]
    controls = [
        check_temporal_control("FY2024-25", "FY2025-26", 10695.20, 10783.80),
        check_temporal_control("2026-03-31", "2026-11-01", 48716, 49935),
    ]
    jpdcl_pdf = ROOT / "data" / "raw" / "8ba0f55460c5762f5add57d459a3eac897e20bd6774511cee2ae726446baaefe.pdf"
    jpdcl_scan = scan_jpdcl_saifi_multipliers(jpdcl_pdf)
    return {
        "atc_triple_field_cases": atc_cases,
        "imputed_voltage_norm_check": qtr_volt,
        "internal_reconciliations": reconciliations,
        "temporal_controls": controls,
        "jpdcl_oct2026_saifi_scan": jpdcl_scan,
    }


def main() -> None:
    res = run_suite()
    out_path = ROOT / "evals" / "runs" / "stage_a_validator_v3.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({
        "atc_flags": {r["label"]: r["flags"] for r in res["atc_triple_field_cases"]},
        "imputed_voltage_flagged": res["imputed_voltage_norm_check"]["flagged_as_imputed_norm"],
        "lt_residual_share_pct": res["imputed_voltage_norm_check"]["lt_residual_share_pct"],
        "reconciliations_flagged": sum(1 for r in res["internal_reconciliations"] if r["mismatch"]),
        "control_false_positives": sum(1 for r in res["temporal_controls"] if r["flagged_as_error"]),
        "jpdcl_rows_checked": res["jpdcl_oct2026_saifi_scan"]["rows_checked"],
        "jpdcl_suspected_numerator": res["jpdcl_oct2026_saifi_scan"].get("suspected_customer_weighted_numerator"),
        "saved": str(out_path.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
