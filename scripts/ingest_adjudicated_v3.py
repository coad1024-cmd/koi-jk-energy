"""Idempotent adjudicated v3 evidence-store updater (systems-engineering-v1).

Adopts Codex review/DISAGREEMENTS.md (D01-D12 @ f4268a6) interim dispositions verbatim,
adds JERC 2023 SoP (376.pdf) local thresholds (superseding 2015 template for planning),
adds CAG 2011 primary verified ratios, adds JPDCL FY21-22 non-cap parliamentary gap,
adds KPDCL p.61 stale copy-paste claim, and writes disagreements_d01_d12.jsonl.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from evidence_schema import Claim, Observation  # noqa: E402

EV = ROOT / "data" / "evidence"
AS_OF = "2026-12-30"

SHA_JERC_2023 = "f21c674b63ea745a1872e294d5bbd5d1f79f61fdd5942633a7e5a3a71e9b3314"
SHA_CAG_2011 = "f02eea0539f5a566953218e3b6cb4c24624ff5d5ea8aec0b1406c44d89f80445"
SHA_KPDCL_FY24 = "fe368cc566b3f026669c9561be0c6f010c9ae09ca3c5578fa2e029412add3fa2"
SHA_KPDCL_FY25 = "5348a851a4251b09c6098ecce7136f83531cead7a17bcb8f651afdb9eae44331"
SHA_SANSAD_4148 = "bf2fc6ea913fc85d5ba7ef2aec2aae0b438abe5d679b1740451e412b5037b677"


def load_jsonl(path: pathlib.Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def upsert_jsonl(path: pathlib.Path, model_cls, records: list) -> int:
    existing = load_jsonl(path)
    by_id = {r["id"]: r for r in existing}
    order = [r["id"] for r in existing]
    for rec in records:
        validated = rec.model_dump() if hasattr(rec, "model_dump") else model_cls.model_validate(rec).model_dump()
        rid = validated["id"]
        if rid not in by_id:
            order.append(rid)
        by_id[rid] = validated
    path.write_text("\n".join(json.dumps(by_id[i], ensure_ascii=False) for i in order) + "\n", encoding="utf-8")
    return len(order)


DISAGREEMENTS_D01_D12 = [
    {
        "id": "D01",
        "topic": "Rule applied versus rule in force (AT&C)",
        "interim_disposition": "Keep printed and both recomputed series, with explicit effective_rule and separate filing_rule field.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D01",
        "deciding_evidence": "Row A-I workbooks, revision date, and effective treatment per fiscal year from CEA, BEE, utility auditor, and reporting owner.",
    },
    {
        "id": "D02",
        "topic": "Parliament and audited AT&C (KPDCL FY24-25 38.47% vs 33.65%; JPDCL FY21-22 49.81% vs 43.26%)",
        "interim_disposition": "Accept simultaneous evidence of both differences. Defer assigning parliamentary algorithm or cross-vintage trends; JPDCL FY21-22 gap is NOT explained by capping.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D02",
        "deciding_evidence": "Same-period utility returns actually supplied to MoP with source definition and cash/ledger schedules.",
    },
    {
        "id": "D03",
        "topic": "Energy accounts and loss allocation (T22/T23, T25/T38, Mar-26 sign, imputed 0%/5%/98.68% voltage splits)",
        "interim_disposition": "Flag genuine internal inconsistencies under published labels. Retain sign and voltage splits as conditional. Avoid training with the LT residual.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D03",
        "deciding_evidence": "Original monthly/quarterly workbooks, dated circle boundaries, embedded/net trading entries, and adjustment schedules.",
    },
    {
        "id": "D04",
        "topic": "Peak demand and observation likelihood (served vs. latent unrestricted demand)",
        "interim_disposition": "Accept direction of seasonal contrast. Hold latent peak and elasticity conclusions. Use corrected Tobit likelihood only with verified observation mechanism.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D04",
        "deciding_evidence": "Coincident served, requested, and unavailable load with feeder caps, switching state, outage reasons, and uncurtailed cold observations.",
    },
    {
        "id": "D05",
        "topic": "Hunt & Bloomfield calendar (55 dup / 236 missing / 7 conflicting) and r^2 summary vs released predictions",
        "interim_disposition": "Keep both metrics (0.6521 vs 0.6325; DJF 0.3971) and independently checked raw calendar. Treat DJF replay as descriptive only.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D05",
        "deciding_evidence": "Source-day Grid-India PDF crosswalk and upstream evaluation config covering prediction file, test flags, and preprocessing order.",
    },
    {
        "id": "D06",
        "topic": "DT denominator, cause, and recurrence (CEA, REC, CAG 2011 44.50% printed vs 44.5093% exact)",
        "interim_disposition": "Use benchmarks as reported and age/season hypotheses. Retain printed 44.50% alongside rounded 44.51% arithmetic distinction.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D06",
        "deciding_evidence": "Risk-set entries/exits, audit cause codebook, serial-level incident IDs across rewinds, and confirmed denominator rule.",
    },
    {
        "id": "D07",
        "topic": "DT inventory counts and communication (Annex XII vs T12/T36/Q4; Handbook; p.61 stale >250k prose)",
        "interim_disposition": "Treat within-audit meter categories as genuine contradiction, external comparisons as scope-sensitive, and installed vs functioning populations as strictly distinct.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D07",
        "deciding_evidence": "Effective-dated utility extracts, verified commissioned/reporting counters, and auditor/regulator corrigendum.",
    },
    {
        "id": "D08",
        "topic": "Service rules (JERC 2023 376.pdf supersedes 2015 template) and JPDCL Oct 2026 index fields",
        "interim_disposition": "Use local JERC 2023 text (96h remote DT, 6/12/24h temp, Sch-III Rs 30/15 manual) with version ID; flag monthly JPDCL feeder tables as scope-ambiguous.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D08",
        "deciding_evidence": "Direct operative Oct 2026 amendment text, customer denominators, outage eligibility, and worked example reproducing feeder + aggregate.",
    },
    {
        "id": "D09",
        "topic": "Thermal, condition, and failure outcomes (Gao/Roslan/Alliander vs Wani 2026 abstract vs Korean hazard)",
        "interim_disposition": "Keep as methods and benchmark entries. Defer claims about Kashmir-specific cold-oil effects or predictor skill.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D09",
        "deciding_evidence": "Factory loss/heat-run data, local ambient/current/top-oil traces by design cohort, and linked confirmed failure causes.",
    },
    {
        "id": "D10",
        "topic": "Evidence and software evaluations (retrieval/parser checks vs cell semantics and forecast skill)",
        "interim_disposition": "Preserve method-specific results; add sign-preserving checks, scope keys, aggregation checks, and false-confidence categories.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D10",
        "deciding_evidence": "Held-out source pairs with signed revisions, unit diffs, incompatible table cells, and ambiguous queries.",
    },
    {
        "id": "D11",
        "topic": "Access and programme outcomes (JPDCL 404s, IIT Jammu MoU outcomes, SCADA/AMI joinability)",
        "interim_disposition": "Record as acquisition blockers at specific endpoints or custodians.",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D11",
        "deciding_evidence": "Final signed archives, authorized linked extract retention terms, and MoU/JWG outcome records if any exist.",
    },
    {
        "id": "D12",
        "topic": "Intervention causality and commercial value (AMI/prepaid, repair savings, audit SaaS demand)",
        "interim_disposition": "Retain study-design candidates with operational gates; restrict ROI claims to measured costs and effects (downgrade press-based savings math).",
        "status": "unresolved-preserved",
        "source_review": "comparative-review-codex@f4268a6:review/DISAGREEMENTS.md#D12",
        "deciding_evidence": "Verified go-live/policy dates, pre-treatment trends, paid-pilot demand, and baseline audited operating cost data.",
    },
]


def main() -> None:
    # 1. Write machine-readable D01-D12 interim dispositions
    dis_path = EV / "disagreements_d01_d12.jsonl"
    dis_path.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in DISAGREEMENTS_D01_D12) + "\n",
        encoding="utf-8",
    )

    # 2. Add adjudicated primary observations (JERC 2023 SoP, CAG 2011, KPDCL p.61 stale prose)
    new_obs = [
        Observation(
            id="OBS-JERC-2023-DT-URBAN-24H",
            artifact_sha256=SHA_JERC_2023,
            locator="Schedule-I item 6, Distribution transformer failed/burnt (376.pdf)",
            entity_ref="KPDCL/JPDCL",
            geography="J&K UT",
            time_period="JERC 2023 SoP Regulations",
            metric="Guaranteed DT replacement SLA (urban)",
            value=24,
            unit="hours",
            raw_text="Within 24 hours for Urban areas",
            measurement_basis="normative",
            document_revision="jerc-2023-376",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-JERC-2023-DT-RURAL-48H",
            artifact_sha256=SHA_JERC_2023,
            locator="Schedule-I item 6, Distribution transformer failed/burnt (376.pdf)",
            entity_ref="KPDCL/JPDCL",
            geography="J&K UT",
            time_period="JERC 2023 SoP Regulations",
            metric="Guaranteed DT replacement SLA (rural)",
            value=48,
            unit="hours",
            raw_text="Within 48 hours for Rural areas",
            measurement_basis="normative",
            document_revision="jerc-2023-376",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-JERC-2023-DT-REMOTE-96H",
            artifact_sha256=SHA_JERC_2023,
            locator="Schedule-I item 6, Distribution transformer failed/burnt (376.pdf)",
            entity_ref="KPDCL/JPDCL",
            geography="J&K UT",
            time_period="JERC 2023 SoP Regulations",
            metric="Guaranteed DT replacement SLA (remote)",
            value=96,
            unit="hours",
            raw_text="Within 96 hours for Remote areas",
            measurement_basis="normative",
            document_revision="jerc-2023-376",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-JERC-2023-DT-TEMP-6-12-24",
            artifact_sha256=SHA_JERC_2023,
            locator="Schedule-I item 6, Temporary restoration (376.pdf)",
            entity_ref="KPDCL/JPDCL",
            geography="J&K UT",
            time_period="JERC 2023 SoP Regulations",
            metric="Temporary DT restoration SLA (urban/rural/remote)",
            value="6/12/24",
            unit="hours",
            raw_text="Within 6 hours for Urban areas",
            measurement_basis="normative",
            document_revision="jerc-2023-376",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-JERC-2023-DT-COMP-SCH3",
            artifact_sha256=SHA_JERC_2023,
            locator="Schedule-III item 6, Distribution Transformer Failure (376.pdf)",
            entity_ref="KPDCL/JPDCL",
            geography="J&K UT",
            time_period="JERC 2023 SoP Regulations",
            metric="DT failure delay compensation (Schedule-III, manual)",
            value="30/15",
            unit="Rs per day",
            raw_text="Rs.30 for each day of default beyond the maximum specified time limit",
            measurement_basis="normative",
            document_revision="jerc-2023-376",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-CAG2011-DTR-FAIL-FY1011",
            artifact_sha256=SHA_CAG_2011,
            locator="page=122 (printed p.106), Table 1.4.13 (FY 2010-11)",
            entity_ref="JKPDD (former state)",
            geography="Former J&K state (27 of 31 divisions)",
            time_period="FY2010-11",
            metric="DTR failures count (CAG 2011)",
            value=15394,
            unit="count",
            raw_text="15,394",
            measurement_basis="reported",
            document_revision="cag-2011",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-CAG2011-DTR-STOCK-FY1011",
            artifact_sha256=SHA_CAG_2011,
            locator="page=122 (printed p.106), Table 1.4.13 (FY 2010-11)",
            entity_ref="JKPDD (former state)",
            geography="Former J&K state (27 of 31 divisions)",
            time_period="FY2010-11",
            metric="Existing DTR stock at year-end (CAG 2011)",
            value=34586,
            unit="count",
            raw_text="34,586",
            measurement_basis="reported",
            document_revision="cag-2011",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-CAG2011-DTR-PCT-FY1011",
            artifact_sha256=SHA_CAG_2011,
            locator="page=122 (printed p.106), Table 1.4.13 (FY 2010-11)",
            entity_ref="JKPDD (former state)",
            geography="Former J&K state (27 of 31 divisions)",
            time_period="FY2010-11",
            metric="Printed DTR failure % (CAG 2011; exact ratio 44.5093%)",
            value=44.50,
            unit="%",
            raw_text="44.50",
            measurement_basis="reported",
            document_revision="cag-2011",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-KPDCL-FY25-P61-AMR",
            artifact_sha256=SHA_KPDCL_FY25,
            locator="page=63, Data Acquisition System prose (copied from FY24-25 p.61)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2025-26 (stale prose from FY2024-25)",
            metric="AMR 11 kV outgoing feeder meters (audit prose)",
            value=315,
            unit="count",
            raw_text="AMR facility for 315 11kV outgoing feeder meters is available",
            measurement_basis="reported",
            document_revision="signed-fy25-26-prose",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-KPDCL-FY25-P61-SCADA",
            artifact_sha256=SHA_KPDCL_FY25,
            locator="page=63, Data Acquisition System prose (copied from FY24-25 p.61)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2025-26 (stale prose from FY2024-25)",
            metric="Feeders with SCADA/RT-DAS status (audit prose)",
            value=400,
            unit="count",
            raw_text="through SCADA and RT-DAS status of 400 Feeders is available",
            measurement_basis="reported",
            document_revision="signed-fy25-26-prose",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
        Observation(
            id="OBS-KPDCL-FY24-P61-SM250K",
            artifact_sha256=SHA_KPDCL_FY24,
            locator="p.61, §6.6 (FY 2024-25 unverified audit)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2024-25",
            metric="Consumer smart meters via HES to MDM (audit prose)",
            value=">250000",
            unit="count",
            raw_text="more than 250000 smart meters are sending data through HES",
            measurement_basis="reported",
            document_revision="unverified-fy24-25-p61",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="ingest_adjudicated_v3.py",
        ),
    ]
    n_obs = upsert_jsonl(EV / "observations.jsonl", Observation, new_obs)

    # 3. Add adjudicated Claims linking D02, D06, D07, D08
    new_claims = [
        Claim(
            id="CLM-SOP-2023-SUPERSEDES-2015",
            statement=(
                "JERC 2023 local SoP Regulations (376.pdf) supersede the 2015 template for local planning: "
                "Schedule-I item 6 sets DT replacement at 24h urban / 48h rural / 96h remote (not 60h) and "
                "temporary restoration at 6/12/24h (not 8/12/18h); Schedule-II sets >=95% overall compliance; "
                "Schedule-III item 6 sets manual compensation Rs 30/15 per day (not Rs 150/day). See D08."
            ),
            claim_kind="regulatory",
            epistemic_status="verified",
            evidence_origin="script_extracted_span_verified",
            conflict_class="revision-update",
            evidence_refs=[
                "OBS-JERC-2023-DT-URBAN-24H",
                "OBS-JERC-2023-DT-RURAL-48H",
                "OBS-JERC-2023-DT-REMOTE-96H",
                "OBS-JERC-2023-DT-TEMP-6-12-24",
                "OBS-JERC-2023-DT-COMP-SCH3",
            ],
            scope="JERC J&K & Ladakh (local 2023 regulations; Oct 2026 amendment pending text check)",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-JPDCL-FY2122-NONCAP-GAP",
            statement=(
                "MoP RS Unstarred Q.4148 (30.03.2026) reports JPDCL FY 2021-22 AT&C loss as 49.81%, differing from "
                "the JPDCL FY 2021-22 audit (43.26%) even though collection efficiency <=100% means the cap has NO effect. "
                "Proves parliamentary discrepancies are not explained solely by Min(F,100%). See D02."
            ),
            claim_kind="derived",
            epistemic_status="disputed",
            evidence_origin="derived_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-MOP-RS4148-JPDCL-ATC2425"],
            scope="JPDCL FY2021-22",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-P61-STALE-PROSE",
            statement=(
                "Both KPDCL FY 2024-25 unverified audit (p.61) and signed FY 2025-26 audit repeat identical text "
                "reporting '315' AMR 11 kV feeder meters, '400' SCADA/RT-DAS feeders, and '>250,000' smart meters "
                "sending data via HES to MDM — contradicting Table 12 counts (377,119 in FY24-25; 683,046 in FY25-26). See D07."
            ),
            claim_kind="empirical",
            epistemic_status="disputed",
            evidence_origin="script_extracted_span_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-KPDCL-FY25-P61-AMR", "OBS-KPDCL-FY25-P61-SCADA", "OBS-KPDCL-FY24-P61-SM250K"],
            scope="KPDCL FY2024-25 & FY2025-26",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-CAG2011-ROUNDING-EXACT",
            statement=(
                "CAG 2011 Table 1.4.13 (27 of 31 divisions, former J&K state FY 2010-11) prints '44.50' for "
                "15,394 / 34,586 DTR failures/stock; exact arithmetic is 44.509339% (rounds to 44.51%). "
                "Both printed and exact values are preserved per D06."
            ),
            claim_kind="derived",
            epistemic_status="verified",
            evidence_origin="derived_verified",
            conflict_class="unit-or-definition-diff",
            evidence_refs=["OBS-CAG2011-DTR-FAIL-FY1011", "OBS-CAG2011-DTR-STOCK-FY1011", "OBS-CAG2011-DTR-PCT-FY1011"],
            scope="JKPDD former state FY2010-11",
            as_of_date=AS_OF,
        ),
    ]
    n_clm = upsert_jsonl(EV / "claims.jsonl", Claim, new_claims)
    print(f"Adjudicated v3 update done: disagreements={len(DISAGREEMENTS_D01_D12)}, observations={n_obs}, claims={n_clm}")


if __name__ == "__main__":
    main()
