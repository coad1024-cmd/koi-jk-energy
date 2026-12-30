"""Recompute selected review checks from pinned records and inspected source cells."""

import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
AGY = "b1b3ccf90f4d982c6eb870d38ec99cb5167adf2d"
CODEX = "7410059d3ff96d7b58cb79513648f6f5a01279e1"
LABELS = {
    "Independently corroborated", "Newly discovered evidence", "Apparent contradiction",
    "Genuine contradiction", "Methodological disagreement", "Unresolved or insufficiently supported",
}
AGY_FILES = ("assumptions", "claims", "datasets", "gaps", "models", "observations")
CODEX_FILES = ("sources", "evidence", "models", "datasets", "deployments", "opportunities", "expert_questions")


def git_file(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=HERE, text=True)


def json_rows(text):
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def ledgers():
    agy = {
        row["id"]: row
        for part in AGY_FILES
        for row in json_rows(git_file(AGY, f"data/evidence/{part}.jsonl"))
    }
    codex = {
        row["id"]: row
        for part in CODEX_FILES
        for row in json_rows(git_file(CODEX, f"independent/{part}.jsonl"))
    }
    return agy, codex


def dec(value):
    return Decimal(str(value))


def result(value, decimals=6):
    return float(round(value, decimals))


def retained_acquisitions():
    agy = json_rows(git_file(AGY, "data/manifest.jsonl"))
    codex = json_rows(git_file(CODEX, "independent/acquisition_manifest.jsonl"))
    return {"A": {x["slug"]: x for x in agy}, "C": {x["slug"]: x for x in codex}}


def verify_traceability(agy, codex, verification):
    rows = json_rows((HERE / "evidence_matrix.jsonl").read_text())
    acquired = retained_acquisitions()
    reviewer = {row["id"] for row in json.loads((HERE / "review_sources.json").read_text())}
    assert len(rows) == len({row["id"] for row in rows})
    assert {r["classification"] for r in rows} == LABELS
    for row in rows:
        assert set(row["agy_refs"]) <= agy.keys(), (row["id"], set(row["agy_refs"]) - agy.keys())
        assert set(row["codex_refs"]) <= codex.keys(), (row["id"], set(row["codex_refs"]) - codex.keys())
        assert row["verification"] in verification, row["id"]
        for location in row["source_locations"]:
            for prefix, reference in re.findall(r"\b([ACR]):([\w-]+)", location):
                if prefix == "A":
                    assert reference in acquired["A"], (row["id"], location)
                elif prefix == "C":
                    assert reference in codex, (row["id"], location)
                else:
                    assert reference in reviewer, (row["id"], location)
    matched = []
    for row in json.loads((HERE / "source_verification.json").read_text()):
        if row["basis"] not in acquired:
            continue
        expected = acquired[row["basis"]][row["manifest_slug"]]["sha256"]
        assert expected == row["sha256"], row["manifest_slug"]
        matched.append([row["basis"], row["manifest_slug"]])
    return {
        "rows": len(rows),
        "classification_counts": dict(sorted(Counter(row["classification"] for row in rows).items())),
        "extra_source_matches_to_frozen_manifest": matched,
    }


def score_frozen_heldout(rows):
    answerable = [row for row in rows if row["required_slugs"]]
    multi_doc = [row for row in answerable if row["kind"] == "multi_doc"]
    unresolved = [row for row in rows if not row["required_slugs"]]
    groups = {
        "any_doc_hit_at_5": (answerable, "any_doc_hit_at_5"),
        "all_required_evidence_at_5": (answerable, "all_required_evidence_at_5"),
        "multi_doc_all_required_at_5": (multi_doc, "all_required_evidence_at_5"),
        "answer_anchor_recall_at_5": (answerable, "anchor_recall_at_5"),
        "correct_abstention_rate": (unresolved, "correct_abstention"),
        "incorrect_abstention_rate": (answerable, "incorrect_abstention"),
    }
    return {
        key: round(sum(row[field] for row in group) / len(group), 4)
        for key, (group, field) in groups.items()
    }


def compute_checks(agy, codex):
    def observation(obs_id):
        return dec(agy[obs_id]["value"])

    atc = {}
    for utility, periods in (("KPDCL", ("202122", "202223", "202324", "202425", "202526")),
                             ("JPDCL", ("202122",))):
        for period in periods:
            key = f"OBS-{utility}-FY{period}"
            net = observation(key + "-NETIN")
            billed = observation(key + "-BILLED")
            coll = observation(key + "-COLL")
            billing_efficiency = billed / net
            capped = 100 - billing_efficiency * min(100, coll)
            uncapped = 100 - billing_efficiency * coll
            atc[f"{utility}-FY{period}"] = {
                "observed_net_input_MU": result(net),
                "observed_billed_MU": result(billed),
                "reported_collection_efficiency_percent": result(coll),
                "printed_ATC_percent": result(observation(key + "-PATC")),
                "capped_percent": result(capped), "uncapped_percent": result(uncapped),
                "specification_delta_pp": result(capped - uncapped),
            }

    codex_verification = json.loads(git_file(CODEX, "independent/verification_results.json"))
    heldout = json.loads(git_file(AGY, "evals/runs/eval_v2_heldout.json"))
    recomputed = score_frozen_heldout(heldout["results"])
    assert all(heldout["metrics"][key] == value for key, value in recomputed.items())
    parser = json.loads(git_file(AGY, "evals/runs/independent_verify_v2.json"))
    manifests = retained_acquisitions()
    same_feeder_pdf = (
        manifests["A"]["jpdcl_saifi_saidi_oct_2026"]["sha256"]
        == manifests["C"]["jpdcl-saifi-oct"]["sha256"]
    )
    # These values were transcribed from the identified original tables during the review.
    kpdcl_monthly = [dec(x) for x in ("948.94", "796.46", "748.25", "923.81", "1148.73", "1290.62")]
    purchases_2526 = [dec(x) for x in ("2880.65", "2105.25", "2684.24", "3526.03")]
    net_2425 = [dec(x) for x in ("2785.72", "2042.20", "2475.39", "3422.04")]
    ratios = [(dec(sale), dec(loss)) for sale, loss in (
        ("236.90", "11.85"), ("241.92", "12.10"), ("240.88", "12.04"), ("268.75", "13.44")
    )]
    rates = [dec(x) for x in ("7.76", "8.96", "8.19", "10", "3.88", "2.43", "9.17", "10.07",
                              "10.64", "1.90", "3.01", "7.27", "18.97", "13.21", "17.04", "14.90",
                              "7.32", "6.42", "26", "27.14", "3.03", "10", "6.48", "2.66")]
    share = observation("OBS-KPDCL-MOP-SUBS") / observation("OBS-KPDCL-MOP-TOTREV")
    jul, dec_peak = map(dec, ("663.65", "1180.66"))
    jul_billed, dec_billed = map(dec, ("553.33", "668.71"))
    obs_cag = lambda suffix: dec(codex[f"OBS-CODEX-cag-{suffix}"]["value"])

    return {
        "pins": {"AGY": AGY, "Codex": CODEX},
        "atc": {
            "annual_cases": atc,
            "KPDCL_Rajya_Sabha_minus_audit_FY2024_25_pp": result(
                observation("OBS-MOP-RS4148-KPDCL-ATC2425") - observation("OBS-KPDCL-FY202425-PATC")
            ),
            "JPDCL_Rajya_Sabha_minus_audit_FY2021_22_pp": result(dec("49.81") - observation("OBS-JPDCL-FY202122-PATC")),
        },
        "reconciliations": {
            "KPDCL_FY2024_25_quarterly_net_input_minus_annual_MU": result(sum(net_2425) - dec("10695.20")),
            "KPDCL_FY2025_26_T23_quarterly_purchases_minus_printed_annual_MU": result(sum(purchases_2526) - dec("11255.66")),
            "FY2025_26_T23_minus_T22_Q1_and_Q3_MU": [
                result(purchases_2526[0] - sum(kpdcl_monthly[:3])),
                result(purchases_2526[2] - sum(kpdcl_monthly[3:])),
            ],
            "FY2025_26_circle1_T38_minus_T25_MU": result(
                observation("OBS-KPDCL-T38-C1-IN") - observation("OBS-KPDCL-T25-C1-IN")
            ),
            "March_2026_net_input_minus_purchase_MU": result(
                observation("OBS-KPDCL-M-Mar26-IN") - observation("OBS-KPDCL-M-Mar26-PUR")
            ),
            "annual_annexure_minus_Q4_communicable_DTs": int(
                observation("OBS-KPDCL-AX12-DT-COMM") - observation("OBS-KPDCL-Q4-DT-COMM")
            ),
            "handbook_summary_minus_division_table_DTs": 49935 - 49008,
            "subsidy_and_grants_share_of_Q4_column_percent": result(100 * share),
        },
        "voltage": {
            "quarterly_11_kV_loss_as_percent_of_sales": [result(100 * loss / sale) for sale, loss in ratios],
            "LT_share_of_assigned_TD_loss_percent": result(100 * dec("3707.96") / dec("3757.39")),
            "Sumbal_Q4_uncapped_ATC_from_rounded_inputs_percent": result(100 - dec(43) * dec("110.02") / 100),
        },
        "winter": {
            "KPDCL_Jul_to_Dec_net_input_growth_percent": result(100 * (dec_peak / jul - 1)),
            "KPDCL_Jul_to_Dec_billed_growth_percent": result(100 * (dec_billed / jul_billed - 1)),
            "KPDCL_TD_loss_percent_Jul_Dec": [result(100 * (1 - jul_billed / jul)), result(100 * (1 - dec_billed / dec_peak))],
            "JPDCL_FY2021_22_Aug_Nov_purchases_MU": [766.699, 541.671],
            "JPDCL_FY2021_22_Aug_Nov_energy_input_MU": [769.5, 536.5],
            "CEA_combined_area_FY2024_25_differences": codex_verification["audited_table_arithmetic"]["cea_generation_table_5_FY2024_25_combined_JK_Ladakh"],
        },
        "hunt": {
            "released_dates": codex_verification["daily_release_files"],
            "prediction_file": codex_verification["released_model_artifacts"],
            "pinned_state_result_csv_pearson_r": 0.8075239958019651,
            "pinned_state_result_csv_pearson_r_squared": 0.8075239958019651 ** 2,
            "reproduction": "Ran the pinned Codex checker with --reproduce and independently inspected the upstream summary CSV and its notebook reading path.",
        },
        "failure": {
            "CEA_FY2020_21_DISCOM_sample_n": len(rates),
            "CEA_FY2020_21_unweighted_percent": result(sum(rates) / len(rates)),
            "CEA_FY2020_21_highest_percentages_in_sample": list(map(float, sorted(rates)[-2:])),
            "CAG_FY2010_11_events_per_year_end_stock_percent": result(100 * obs_cag("failure") / obs_cag("stock")),
            "CAG_FY2010_11_reported_overload_attribution_percent": result(100 * obs_cag("overload") / obs_cag("failure")),
        },
        "feeder": {
            "same_AGY_and_Codex_PDF": same_feeder_pdf,
            "AGY_LAKHRI_reported_SAIFI_multiplier": result(observation("OBS-JPDCL-LAKHRI-SAIFI") / 202),
            "table_reproduction": codex_verification["jpdcl_feeder_report"],
        },
        "protocol": {
            "AGY_pdf_value_presence_check": parser["independent_parser_check"],
            "AGY_pair_detector": parser["scope_aware_conflict_summary"],
            "AGY_heldout_questions": heldout["questions"],
            "AGY_heldout_metrics": heldout["metrics"],
            "AGY_heldout_recomputed_from_frozen_question_scores": recomputed,
            "Codex": "The pinned data-digest and calculation reproduction passed. Search screening and metric computation were verified to the reported corpus scope.",
        },
        "regulatory": {
            "JERC_2023_Schedule_I_item_6_replacement_hours_urban_rural_remote": [24, 48, 96],
            "JERC_2023_Schedule_I_item_6_temporary_restoration_hours_urban_rural_remote": [6, 12, 24],
            "JERC_2023_Schedule_II_item_4_aggregate_hours_urban_rural_remote": [10, 18, 42],
            "JERC_2023_Schedule_III_item_6_daily_compensation_single_multiple_event_INR": [30, 15],
            "source": "R:JERC-SOP-2023 regulator PDF, exact schedule rows. The 2026 amendment was inspected through a Gazette text mirror and modifies Schedule II reliability reporting.",
            "BEE": "R:BEE-2026 Regs. 1, 3 and 4 verified in the BEE-hosted regulator PDF.",
        },
        "sources": "Locators and evidence provenance stated in the evidence matrix. The selected hash comparisons are in source_verification.json.",
        "identification": "Algebraic review and observational requirements in METHODOLOGICAL_CRITIQUE.md, with no new parameter fitting.",
    }


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--write", action="store_true")
    options = args.parse_args()
    agy, codex = ledgers()
    calculated = compute_checks(agy, codex)
    calculated["traceability"] = verify_traceability(agy, codex, calculated)
    output = HERE / "verification_results.json"
    if options.write:
        output.write_text(json.dumps(calculated, indent=2, ensure_ascii=False) + "\n")
    else:
        assert json.loads(output.read_text()) == calculated
    print(json.dumps(calculated["traceability"], indent=2))


if __name__ == "__main__":
    main()
