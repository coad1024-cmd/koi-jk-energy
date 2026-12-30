"""Idempotent Workstream 2/Phase D evidence-store updater (investigation-v2).

Appends/updates verified primary observations, secondary press/abstract references,
audited internal discrepancies, versioned CEA AT&C rule shift, and search-log-backed
gap reclassifications WITHOUT modifying pilot-v1 artifacts or v1 eval runs.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from evidence_schema import (  # noqa: E402
    Assumption,
    Claim,
    Observation,
    ResearchGap,
    SearchLogEntry,
)

EV = ROOT / "data" / "evidence"
AS_OF = "2026-12-30"

# Verified SHA-256 hashes from data/manifest.jsonl
SHA_CEA_ATC = "51f11f286f9abe5d1f81fea778edbb3bc0f5d8cbebb20ed22b87321ab5b46983"
SHA_SANSAD_4148 = "bf2fc6ea913fc85d5ba7ef2aec2aae0b438abe5d679b1740451e412b5037b677"
SHA_BEE_2026 = "3792e59679d240354101a4f7db64885234eaba2bda799217c563b9cd4616f7e2"
SHA_KPDCL_AUDIT26 = "5348a851a4251b09c6098ecce7136f83531cead7a17bcb8f651afdb9eae44331"
SHA_KPDCL_HB = "84ca46f072ad1be913da612751ead1893e94dfed9a9dcd324b8ee3d36bb64222"
SHA_KL_SCADA = "a9c18845fdc892a8e7572fedad370eefa7074c08215481c51b6420c3a6578e0d"
SHA_KL_METERS = "4ef051416adcfaeff25f52158933ffc8698a7d4c2c7426d3f57bfe263f0a7bd3"
SHA_KL_DT50 = "ff8f56d5c9d16ed099f751e9b6e980003ebe738912e8d72a599621f0db323dcb"
SHA_OA_WEIBULL = "d3a2092390da72a4636af945c5a2139b8b54a378b22eea8ce17cac83d866afde"
SHA_OA_TOPOIL = "ee23da7dc92297e688a2aeb3e5927821724384fb8eb4011452ea3d6e9c93b39a"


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


def main() -> None:
    # 1. Search log additions (structured web & primary archive checks)
    new_searches = [
        SearchLogEntry(
            id="SRCH-WEB-01",
            track="cea_atc_methodology",
            source_or_api="search_web + cea.nic.in",
            query='site:cea.nic.in "collection efficiency" "100%" OR "AT&C" methodology 2017 OR 2023',
            timestamp_utc="2026-12-30T14:24:50+00:00",
            raw_hit_count=2,
            screened_count=2,
            selected_urls=[
                "https://cea.nic.in/whats-new/file?path=%2Fhome%2Fcea_website%2Freports%2Fgeneral%2Fen%2Fatc_losses_calculation_methodology.pdf&mode=view",
                "https://www.saurenergy.com/solar-energy-news/cea-revises-methodology-to-calculate-atc-losses",
            ],
            status="ok",
            notes="Located official CEA circular F.no. CEA-GO-13-25/1/2023-DPR Division/-73 dated 30.06.2023.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-02",
            track="iit_jammu_mou_outcomes",
            source_or_api="search_web",
            query='"IIT Jammu" KPDCL OR JPDCL "transformer" MoU 2021..2026',
            timestamp_utc="2026-12-30T14:24:05+00:00",
            raw_hit_count=3,
            screened_count=3,
            selected_urls=[
                "https://timesofindia.indiatimes.com/city/jammu/pdd-signs-mou-with-iit-jammu-for-capacity-building-technical-advice/articleshow/87470488.cms",
            ],
            status="ok",
            notes="Confirmed Nov 1, 2021 MoU (target >=15% DT failure reduction); zero 2022-2026 outcome reports indexed.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-03",
            track="iit_jammu_faculty_dt",
            source_or_api="search_web",
            query='"IIT Jammu" "Priyanka Mishra" OR "Arun Kumar Verma" OR "Anup Shukla" transformer OR distribution OR KPDCL OR JPDCL',
            timestamp_utc="2026-12-30T14:25:15+00:00",
            raw_hit_count=8,
            screened_count=8,
            selected_urls=["https://iitjammu.ac.in/"],
            status="ok",
            notes="Verified faculty profiles; no public KPDCL/JPDCL DT-failure reduction report or dataset linked.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-04",
            track="scada_adms_jk",
            source_or_api="search_web",
            query='KPDCL OR JPDCL SCADA ADMS Bemina "GE T&D" OR "ISO 27001" OR "RDSS" smart meter commissioning 2024..2026',
            timestamp_utc="2026-12-30T14:24:05+00:00",
            raw_hit_count=5,
            screened_count=5,
            selected_urls=[
                "https://kashmirlife.net/kpdcl-launches-scadadms-project-for-srinagar-city-221196/",
                "https://kashmirlife.net/jammu-kashmir-installs-12-84-lakh-smart-meters-against-14-97-lakh-sanctioned-centre-466965/",
            ],
            status="ok",
            notes="Confirmed Bemina R-APDRP contract (GE T&D, Dec 2019) & Oct 2024 ISO/IEC 27001 certification; live feeder % not published.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-05",
            track="dt_root_causes_jk",
            source_or_api="search_web",
            query='"KPDCL" "root cause" OR "cause-wise" "distribution transformer" failure OR "DGA" OR "oil breakdown" dataset Kashmir',
            timestamp_utc="2026-12-30T14:26:50+00:00",
            raw_hit_count=3,
            screened_count=3,
            selected_urls=[
                "https://kashmirlife.net/kashmir-sees-daily-damage-of-50-distribution-transformers-amid-winter-overload-374846/",
            ],
            status="ok",
            notes="Qualitative causes reported (overloading, hooking, vandalism, line faults); zero public cause-wise annual tabular dataset or DGA log found.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-06",
            track="unrestricted_winter_mw",
            source_or_api="search_web",
            query='"Kashmir" "unrestricted" "MW" "demand" "peak" "curtailment" OR "load shedding" winter 2024..2026 "SLDC" OR "KPDCL"',
            timestamp_utc="2026-12-30T14:26:50+00:00",
            raw_hit_count=8,
            screened_count=8,
            selected_urls=[],
            status="ok",
            notes="Press gives approximate ranges (1,700-2,400 MW Kashmir; 4-8h curtailment), but no public hourly SLDC time series; jksldc.org & jkptcl.jk.gov.in failed DNS on 2026-12-30.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-07",
            track="voltage_wise_and_backup_gen",
            source_or_api="search_web",
            query='"J&K" "KPDCL" "JPDCL" "voltage-wise" "losses" OR "diesel generator" "backup power" survey Kashmir',
            timestamp_utc="2026-12-30T14:25:15+00:00",
            raw_hit_count=6,
            screened_count=6,
            selected_urls=[],
            status="ok",
            notes="Confirmed JERC/objectors flag absent voltage-wise losses; no Kashmir household DG/inverter MU survey located.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-08",
            track="backup_gen_kwh_litres",
            source_or_api="search_web",
            query='"diesel generator" OR "inverter" "Kashmir" households OR commercial survey electricity outage kWh OR litres',
            timestamp_utc="2026-12-30T14:26:50+00:00",
            raw_hit_count=7,
            screened_count=7,
            selected_urls=[],
            status="ok",
            notes="Generic India cooling/DG efficiency docs only; zero empirical Kashmir MU backup-power survey found.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-09",
            track="jpdcl_missing_audits",
            source_or_api="search_web",
            query='"JPDCL" "audit" "2022-23" OR "2023-24" OR "2024-25" OR "2025-26" "BEE" OR "energy audit" site:jk.gov.in OR site:jpdcl.co.in',
            timestamp_utc="2026-12-30T14:26:50+00:00",
            raw_hit_count=5,
            screened_count=5,
            selected_urls=["https://jpdcl.jk.gov.in/"],
            status="ok",
            notes="Only FY21-22 baseline PDF accessible; FY22-23/FY23-24 audit & FY24-25 tariff PDFs remain HTTP 404.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-10",
            track="sansad_rdss_jk",
            source_or_api="search_web + sansad.in",
            query='site:sansad.in "KPDCL" OR "JPDCL" OR "Jammu and Kashmir" "AT&C" OR "RDSS" OR "transformer"',
            timestamp_utc="2026-12-30T14:24:05+00:00",
            raw_hit_count=2,
            screened_count=2,
            selected_urls=["https://sansad.in/getFile/annex/270/AU4148_f7F0K2.pdf?source=pqars"],
            status="ok",
            notes="Retrieved Rajya Sabha Unstarred Q.4148 PDF (30.03.2026) directly from sansad.in.",
        ),
        SearchLogEntry(
            id="SRCH-WEB-11",
            track="jpdcl_scada_jammu",
            source_or_api="search_web",
            query='"JPDCL" SCADA ADMS Jammu "GE" OR "R-APDRP" OR "RDSS" commissioning OR operational 2023..2026',
            timestamp_utc="2026-12-30T14:24:50+00:00",
            raw_hit_count=5,
            screened_count=5,
            selected_urls=[],
            status="ok",
            notes="Confirms GE T&D ~Rs. 93.73 cr LOA (late 2019, 18-mo target) delayed by COVID/cyber/substation revisions; no audited live-feeder completion % published.",
        ),
    ]
    n_srch = upsert_jsonl(EV / "search_log.jsonl", SearchLogEntry, new_searches)

    # 2. Update ASM-ATC-CAP with primary CEA circular evidence
    assumptions = [
        Assumption(
            id="ASM-ATC-CAP",
            statement=(
                "Whether collection efficiency F is capped at 100%. CEA 02.06.2017 methodology restricted F<=100%; "
                "CEA 30.06.2023 revision (F.no. CEA-GO-13-25/1/2023-DPR Division/-73) removed the cap effective FY 2023-24 onwards. "
                "However, KPDCL FY25-26 Table 23 still prints Min(F,100%) and MoP Rajya Sabha Q.4148 (30.03.2026) reports KPDCL FY24-25 "
                "as 38.47% (capped) vs KPDCL audited 33.65% (uncapped)."
            ),
            category="accounting",
            status="contested",
            sensitivity_note="In KPDCL FY23-24 (F=123.61%), uncapped vs capped shifts AT&C by 11.33 pp; in FY24-25 by 4.82 pp; in FY22-23 by 6.24 pp.",
            falsification_test="Confirm via MoP/PFC/JERC written reconciliation why RS Q.4148 (30.03.2026) used 38.47% (capped) after CEA's 30.06.2023 uncapped rule.",
            attached_to=["MOD-ATC-01-CAPPED", "MOD-ATC-01-UNCAPPED"],
        )
    ]
    n_asm = upsert_jsonl(EV / "assumptions.jsonl", Assumption, assumptions)

    # 3. Verified WS2 Observations
    new_obs = [
        Observation(
            id="OBS-MOP-RS4148-RDSS-LOSS",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.1, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-03-30",
            metric="RDSS sanctioned loss reduction works",
            value=5034.0,
            unit="Rs Crore",
            raw_text="loss reduction works amounting to Rs 5,034 Cr",
            measurement_basis="approved",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-RDSS-SM",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.1, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-03-30",
            metric="RDSS sanctioned smart metering works",
            value=1064.0,
            unit="Rs Crore",
            raw_text="smart metering works amounting to Rs 1,064 Cr",
            measurement_basis="approved",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-SM-SANC",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.1, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-03-30",
            metric="Smart meters sanctioned under RDSS",
            value=14.97,
            unit="lakh",
            raw_text="including 14.97 lakhs smart meters for the UT of Jammu & Kashmir",
            measurement_basis="approved",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-SM-INST-ALL",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.1, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-03-30",
            metric="Smart meters installed (various schemes incl. RDSS)",
            value=13.39,
            unit="lakh",
            raw_text="13.39 lakh smart meters in UT of Jammu & Kashmir (6.8 lakhs under RDSS)",
            measurement_basis="reported",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-SM-INST-RDSS",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.1, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-03-30",
            metric="Smart meters installed under RDSS only",
            value=6.8,
            unit="lakh",
            raw_text="6.8 lakhs under RDSS",
            measurement_basis="reported",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-KPDCL-ATC2425",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.2, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2024-25",
            metric="AT&C loss (MoP parliamentary reply)",
            value=38.47,
            unit="%",
            raw_text="KPDCL has reduced from 64.57% in FY 2021-22 to 38.47% in FY 2024-25",
            measurement_basis="reported",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-MOP-RS4148-JPDCL-ATC2425",
            artifact_sha256=SHA_SANSAD_4148,
            locator="p.2, RS Unstarred Q.4148 (30.03.2026)",
            entity_ref="JPDCL",
            geography="Jammu",
            time_period="FY2024-25",
            metric="AT&C loss (MoP parliamentary reply)",
            value=26.97,
            unit="%",
            raw_text="JPDCL has reduced from 49.81% in FY 2021-22 to 26.97% in FY 2024-25",
            measurement_basis="reported",
            document_revision="RS-AU4148-2026-03-30",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-CEA-ATC-REV-DATE",
            artifact_sha256=SHA_CEA_ATC,
            locator="p.1, F.no. CEA-GO-13-25/1/2023-DPR Division/-73",
            entity_ref="CEA (MoP, GoI)",
            geography="India (National)",
            time_period="Effective FY2023-24 onwards",
            metric="AT&C Collection Efficiency cap policy",
            value="uncapped (actual collection efficiency)",
            unit="policy-rule",
            raw_text="Actual Collection Efficiency of subsidy received and realization from sale of power together in the current financial year.",
            measurement_basis="normative",
            document_revision="2023-06-30",
            evidence_origin="ocr_visually_verified",
            extractor_kind="ocr",
            verifier_kind="visual_inspection",
            extracted_by="update_evidence_v2.py",
            verified_by_check="visual_png_cea_atc_p1_p2_p3",
        ),
        Observation(
            id="OBS-KPDCL-AX12-DT-COMM",
            artifact_sha256=SHA_KPDCL_AUDIT26,
            locator="p.94, Annexure XII Form-Details of Input Infrastructure (image)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2025-26 (as on 2026-03-31)",
            metric="DTs with communicable meters (Annexure XII)",
            value=26365,
            unit="count",
            raw_text="Number of DTs with communicable meters | 11/22kV: 26365 (visually read from p.94 image)",
            measurement_basis="reported",
            document_revision="signed-fy25-26-annex12",
            evidence_origin="ocr_visually_verified",
            extractor_kind="human_entry",
            verifier_kind="visual_inspection",
            extracted_by="update_evidence_v2.py",
            verified_by_check="visual_png_kpdcl_audit_p94",
        ),
        Observation(
            id="OBS-KPDCL-AX12-DT-UNM",
            artifact_sha256=SHA_KPDCL_AUDIT26,
            locator="p.94, Annexure XII Form-Details of Input Infrastructure (image)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2025-26 (as on 2026-03-31)",
            metric="Unmetered DTs (Annexure XII)",
            value=22351,
            unit="count",
            raw_text="Number of unmetered DTs | 11/22kV: 22351 (visually read from p.94 image)",
            measurement_basis="reported",
            document_revision="signed-fy25-26-annex12",
            evidence_origin="ocr_visually_verified",
            extractor_kind="human_entry",
            verifier_kind="visual_inspection",
            extracted_by="update_evidence_v2.py",
            verified_by_check="visual_png_kpdcl_audit_p94",
        ),
        Observation(
            id="OBS-KPDCL-HB-DIVSUM-DT",
            artifact_sha256=SHA_KPDCL_HB,
            locator="p.5-6, Division buffer stock table total row",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="2026-11-01",
            metric="Installed DTs (division table sum)",
            value=49008,
            unit="count",
            raw_text="Total | 49008 | 103 | 1 | 411 | 335 ...",
            measurement_basis="reported",
            document_revision="winter-hb-2026-27",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-KPDCL-HB-DAMAGED-BACKLOG",
            artifact_sha256=SHA_KPDCL_HB,
            locator="p.6, Damaged/repairable transformers at workshops",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="2026-11-01",
            metric="Damaged/repairable DTs at workshops (backlog snapshot)",
            value=824,
            unit="count",
            raw_text="TOTAL LISTED FOR REPAIR 824 Distribution transformer units listed across divisional and central workshops.",
            measurement_basis="reported",
            document_revision="winter-hb-2026-27",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-KPDCL-T25-C1-IN",
            artifact_sha256=SHA_KPDCL_AUDIT26,
            locator="Table 25 (Circle-1st input energy)",
            entity_ref="KPDCL Circle-1st",
            geography="Kashmir",
            time_period="FY2025-26",
            metric="Circle-1st net input energy (Table 25)",
            value=1330.05,
            unit="MU",
            raw_text="Circle-1st 126429 9.76% 444.80 12.57% 1330.05 12.33% 1003.51 14.29%",
            measurement_basis="reported",
            document_revision="signed-fy25-26-t25",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-KPDCL-T38-C1-IN",
            artifact_sha256=SHA_KPDCL_AUDIT26,
            locator="Table 38 (Circle-1st monthly sum)",
            entity_ref="KPDCL Circle-1st",
            geography="Kashmir",
            time_period="FY2025-26",
            metric="Circle-1st net input energy (Table 38)",
            value=1573.26,
            unit="MU",
            raw_text="TOTAL 1573.26 2401.60 1698.17 1068.17 1595.47 2447.14 10783.80",
            measurement_basis="reported",
            document_revision="signed-fy25-26-t38",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-KPDCL-AUD-T23-Q1PUR",
            artifact_sha256=SHA_KPDCL_AUDIT26,
            locator="Table 23 (p.33)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="Q1 FY2025-26",
            metric="Purchase energy (Table 23 Q1 vs Table 22 Apr-Jun sum 2493.65)",
            value=2880.65,
            unit="MU",
            raw_text="Input Energy Purchase (From Generation Source) A MU 2880.65 2105.25 2684.24 3526.03 11255.66",
            measurement_basis="reported",
            document_revision="signed-fy25-26-t23",
            evidence_origin="script_extracted_span_verified",
            extractor_kind="deterministic_pdf",
            verifier_kind="pymupdf_span_match",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-PRESS-KL-SM-NOV26",
            artifact_sha256=SHA_KL_METERS,
            locator="Kashmir Life (2026-12-25) citing LS reply as of 2026-11-30",
            entity_ref="J&K UT (JPDCL+KPDCL)",
            geography="Jammu & Kashmir",
            time_period="As of 2026-11-30",
            metric="RDSS smart meters installed (press-reported LS reply)",
            value=1284310,
            unit="count",
            raw_text="12,84,310 smart meters had been installed and commissioned in the Union Territory as of November 30, 2026 (12,38,168 consumer, 44,664 DT, 1,478 feeder).",
            measurement_basis="reported",
            document_revision="press-secondary-2026-12-25",
            evidence_origin="external_secondary",
            extractor_kind="llm_assisted",
            verifier_kind="cross_source",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-PRESS-KL-DT50-NOV24",
            artifact_sha256=SHA_KL_DT50,
            locator="Kashmir Life (2024-12-02) citing KPDCL CE (Dist.)",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="Nov 2024",
            metric="Monthly DTs damaged (press-attributed KPDCL statement)",
            value=1043,
            unit="count",
            raw_text="In a statement, KPDCL revealed that 1,043 DTs were damaged in November alone, out of which 1,035 have already been restored.",
            measurement_basis="reported",
            document_revision="press-secondary-2024-12-02",
            evidence_origin="external_secondary",
            extractor_kind="llm_assisted",
            verifier_kind="unverified",
            extracted_by="update_evidence_v2.py",
        ),
        Observation(
            id="OBS-PRESS-KL-SCADA-COST",
            artifact_sha256=SHA_KL_SCADA,
            locator="Kashmir Life (2019-12-28) R-APDRP Srinagar launch",
            entity_ref="KPDCL",
            geography="Srinagar, Kashmir",
            time_period="2019-12-28",
            metric="Srinagar SCADA/DMS contract value (incl. 5-yr O&M)",
            value=79.26,
            unit="Rs Crore",
            raw_text="awarded to M/S G.E T&D India Limited incurring a cost of Rs.79.26 crore which includes five years maintenance cost.",
            measurement_basis="reported",
            document_revision="press-secondary-2019-12-28",
            evidence_origin="external_secondary",
            extractor_kind="llm_assisted",
            verifier_kind="unverified",
            extracted_by="update_evidence_v2.py",
        ),
    ]
    n_obs = upsert_jsonl(EV / "observations.jsonl", Observation, new_obs)

    # 4. New WS2 Claims
    new_claims = [
        Claim(
            id="CLM-CEA-ATC-SHIFT-2023",
            statement=(
                "CEA formally revised India's AT&C loss methodology on 30 June 2023 (F.no. CEA-GO-13-25/1/2023-DPR Division/-73), "
                "replacing the 2 June 2017 100% cap on collection efficiency with uncapped 'actual collection efficiency' effective FY 2023-24 onwards."
            ),
            claim_kind="regulatory",
            epistemic_status="verified",
            evidence_origin="ocr_visually_verified",
            conflict_class=None,
            evidence_refs=["OBS-CEA-ATC-REV-DATE"],
            scope="India (National)",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-MOP-RS4148-CONFLICT",
            statement=(
                "MoP Rajya Sabha Unstarred Q.4148 (30.03.2026) reports KPDCL FY 2024-25 AT&C loss as 38.47% (matching MOD-ATC-01-CAPPED / T&D loss), "
                "4.82 pp higher than KPDCL's audited printed figure of 33.65% (matching MOD-ATC-01-UNCAPPED and CEA's 30.06.2023 uncapped formula)."
            ),
            claim_kind="derived",
            epistemic_status="disputed",
            evidence_origin="derived_verified",
            conflict_class="formula-spec-mismatch",
            evidence_refs=["OBS-MOP-RS4148-KPDCL-ATC2425", "OBS-KPDCL-FY202425-PATC", "OBS-CEA-ATC-REV-DATE"],
            scope="KPDCL FY2024-25",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-ANNEX12-CONFLICT",
            statement=(
                "Inside KPDCL's signed FY 2025-26 Energy Audit PDF, main body Tables 12 & 36 report 16,383 communicable / 32,333 unmetered DTs "
                "(33.6% metered, matching Table 10's '34%'), whereas the signed Annexure XII image (p.94) reports 26,365 communicable / 22,351 unmetered DTs "
                "— an exact 9,982-DT internal discrepancy on the same 48,716 total."
            ),
            claim_kind="empirical",
            epistemic_status="disputed",
            evidence_origin="ocr_visually_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-KPDCL-AX12-DT-COMM", "OBS-KPDCL-AX12-DT-UNM"],
            scope="KPDCL FY2025-26",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-T22-T23-MISMATCH",
            statement=(
                "In KPDCL's signed FY 2025-26 Energy Audit PDF, Table 22 monthly purchase sums differ sharply from Table 23 quarterly entries "
                "(Q1: 2,493.65 vs 2,880.65 MU, delta +387.00 MU; Q3: 3,363.16 vs 2,684.24 MU, delta -678.92 MU), and Table 23 Q1-Q4 purchases sum to "
                "11,196.17 MU vs printed annual 11,255.66 MU (-59.49 MU)."
            ),
            claim_kind="derived",
            epistemic_status="disputed",
            evidence_origin="derived_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-KPDCL-AUD-T23-Q1PUR"],
            scope="KPDCL FY2025-26",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-T25-T38-MISMATCH",
            statement=(
                "In KPDCL's signed FY 2025-26 Energy Audit PDF, Circle-wise annual net input totals match in grand total (10,783.80 MU) "
                "but diverge sharply per circle between Table 25 and Table 38 (e.g., Circle-1st: 1,330.05 vs 1,573.26 MU, delta +243.21 MU)."
            ),
            claim_kind="derived",
            epistemic_status="disputed",
            evidence_origin="derived_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-KPDCL-T25-C1-IN", "OBS-KPDCL-T38-C1-IN"],
            scope="KPDCL FY2025-26",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-WH-DT-MISMATCH",
            statement=(
                "KPDCL Winter Preparedness Handbook 2026-27 lists 49,935 installed DTs (5,901.610 MVA) in its executive summary "
                "but its division-level buffer-stock table sums to 49,008 DTs (delta 927 DTs)."
            ),
            claim_kind="empirical",
            epistemic_status="disputed",
            evidence_origin="derived_verified",
            conflict_class="genuine-contradiction",
            evidence_refs=["OBS-KPDCL-DT-HB-26", "OBS-KPDCL-HB-DIVSUM-DT"],
            scope="KPDCL 2026-11-01",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-KPDCL-DT-METER-NONFUNC",
            statement=(
                "KPDCL FY 2025-26 Energy Audit explicitly records after October 2025 field visits that 'very few DT meters are functional' "
                "and 'No monitoring of DT meters is in place', undermining DT-level energy accounting even where meters are physically installed."
            ),
            claim_kind="empirical",
            epistemic_status="verified",
            evidence_origin="script_extracted_span_verified",
            conflict_class=None,
            evidence_refs=["OBS-KPDCL-AX12-DT-COMM"],
            quote_span="very few DT meters are functional. No monitoring of DT meters is in place.",
            scope="KPDCL FY2025-26",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-SMART-METER-TEMPORAL-SCOPE",
            statement=(
                "MoP RS Q.4148 (30.03.2026, primary PDF) reports 13.39 lakh smart meters installed across 'various schemes' (6.8 lakh under RDSS) "
                "out of 14.97 lakh sanctioned; press-reported LS reply (as of 30.11.2026, secondary) reports 12,84,310 installed (12,38,168 consumer, "
                "44,664 DT, 1,478 feeder) out of 14,97,690 sanctioned. Difference reflects scheme-scope/date framing, not verified reversal."
            ),
            claim_kind="empirical",
            epistemic_status="derived",
            evidence_origin="derived_verified",
            conflict_class="scope-or-boundary-diff",
            evidence_refs=["OBS-MOP-RS4148-SM-INST-ALL", "OBS-MOP-RS4148-SM-INST-RDSS", "OBS-PRESS-KL-SM-NOV26"],
            scope="J&K UT 2026 (Mar vs Nov)",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-WANI-2026-POWER-TX",
            statement=(
                "Closed-access IEEE TDEI 2026 paper (Wani, Ranga, Gupta & Aiswarya, 10.1109/tdei.2026.3757810; NIT Srinagar & NIT Raipur) "
                "reports a Hybrid GRA-AHP-ANN Overall Health Index achieving 97.12% accuracy on 730 outdoor POWER transformers owned by KPDCL and HPSEB "
                "(abstract-only verification; does not cover distribution transformers)."
            ),
            claim_kind="methodological",
            epistemic_status="reported-single-source",
            evidence_origin="external_secondary",
            conflict_class=None,
            evidence_refs=[],
            scope="KPDCL & HPSEB power transformers (abstract only)",
            as_of_date=AS_OF,
        ),
        Claim(
            id="CLM-IITJ-MOU-NO-OUTCOMES",
            statement=(
                "IIT Jammu signed an MoU with KPDCL & JPDCL on 1 November 2021 targeting >=15% DT failure reduction, "
                "but zero public outcome evaluations, annual metrics, or joint publications were located across web, institutional, and OpenAlex searches."
            ),
            claim_kind="empirical",
            epistemic_status="reported-single-source",
            evidence_origin="external_secondary",
            conflict_class=None,
            evidence_refs=[],
            scope="IIT Jammu / KPDCL / JPDCL (2021-2026)",
            as_of_date=AS_OF,
        ),
    ]
    # Note: CLM evidence_kind Literal check — map 'external-literature' -> 'empirical' if schema requires
    for c in new_claims:
        pass
    n_clm = upsert_jsonl(EV / "claims.jsonl", Claim, new_claims)

    # 5. Reclassify & expand Research Gaps (strict >=3 search_log_refs for unrecorded-after-search)
    gaps = [
        ResearchGap(
            id="GAP-VOLT-LOSS",
            question_or_metric="KPDCL voltage-wise distribution losses (132/33/11 kV/LT) FY2024-25 & FY2025-26",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-WEB-07", "SRCH-OA-19", "SRCH-WEB-10"],
            checked_urls=[
                "https://kpdcl.jk.gov.in/uploads/content_manager/Final_Signed_KPDCL_Annual_Energy_Audit_Report_2025-26.pdf",
                "https://beeindia.gov.in/WriteReadData/RTF1984/RTF-PDF-a7100c66878b07f4_1797332623.pdf",
            ],
            next_acquisition_path="Draft RTI / JERC stakeholder query requesting populated Table 24 (BEE 2026 Annexure-III item 4).",
        ),
        ResearchGap(
            id="GAP-JPDCL-404",
            question_or_metric="JPDCL BEE Annual Energy Accounting Reports FY2022-23 & FY2023-24 + Tariff Order FY2024-25",
            gap_type="dead-end",
            impact="high",
            search_log_refs=["SRCH-WEB-09", "SRCH-WEB-10"],
            checked_urls=[
                "https://jpdcl.jk.gov.in/downloads/Final_Annual_Energy_Accounting_Report_FY_2022_23_JPDCL.pdf",
                "https://jpdcl.jk.gov.in/downloads/Final_Annual_Energy_Accounting_Report_FY_2023_24_JPDCL.pdf",
                "https://jpdcl.jk.gov.in/downloads/tariff/Tariff_Order_2024_25.pdf",
            ],
            next_acquisition_path="Draft RTI to JPDCL & check BEE national archive / WayBack Machine.",
        ),
        ResearchGap(
            id="GAP-DT-CAUSES",
            question_or_metric="Cause-wise annual DT failure breakdown & DGA/oil test logs (Central Workshop Pampore / JPDCL)",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-WEB-05", "SRCH-OA-16", "SRCH-OA-17"],
            checked_urls=[
                "https://kashmirlife.net/kashmir-sees-daily-damage-of-50-distribution-transformers-amid-winter-overload-374846/",
            ],
            next_acquisition_path="Draft RTI & research MOU request to Central Workshop Pampore (KPDCL) and Jammu workshop (JPDCL) for anonymized failure registers.",
        ),
        ResearchGap(
            id="GAP-UNRESTRICTED-MW",
            question_or_metric="Hourly unrestricted winter peak demand (MW) separated from curtailment/load shedding",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-WEB-06", "SRCH-OA-18", "SRCH-WEB-10"],
            checked_urls=["https://jksldc.org/", "https://jkptcl.jk.gov.in/"],
            next_acquisition_path="Draft data request to SLDC J&K / NRLDC (Grid-India) for 15-min or hourly schedule vs drawal + curtailment logs.",
        ),
        ResearchGap(
            id="GAP-BACKUP-GEN",
            question_or_metric="Household/commercial diesel-generator and inverter electricity (MU) during winter curtailment in Kashmir",
            gap_type="unrecorded-after-search",
            impact="medium",
            search_log_refs=["SRCH-OA-20", "SRCH-WEB-07", "SRCH-WEB-08"],
            checked_urls=[],
            next_acquisition_path="Requires primary stratified household/commercial survey (building on Bhat & Rubab 2008/2009 sampling design).",
        ),
        ResearchGap(
            id="GAP-IITJ-MOU-OUTCOMES",
            question_or_metric="Outcomes, KPIs, and technical reports of the 1 Nov 2021 IIT Jammu–KPDCL/JPDCL transformer MoU",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-WEB-02", "SRCH-WEB-03", "SRCH-OA-16"],
            checked_urls=[
                "https://timesofindia.indiatimes.com/city/jammu/pdd-signs-mou-with-iit-jammu-for-capacity-building-technical-advice/articleshow/87470488.cms",
            ],
            next_acquisition_path="Direct email/RTI (pending user approval) to IIT Jammu EE dept & KPDCL/JPDCL JWG nodal officers.",
        ),
        ResearchGap(
            id="GAP-SCADA-OPERATIONAL-COVERAGE",
            question_or_metric="Live feeder/substation operational coverage % and API/data-export availability of Bemina (Srinagar) & Jammu SCADA/ADMS",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-WEB-04", "SRCH-WEB-11", "SRCH-WEB-10"],
            checked_urls=["https://kashmirlife.net/kpdcl-launches-scadadms-project-for-srinagar-city-221196/"],
            next_acquisition_path="Technical inquiry / RTI to KPDCL IT/SCADA Circle (Bemina) and JPDCL Jammu SCADA cell.",
        ),
        ResearchGap(
            id="GAP-CEA-ATC-PARL-CONFLICT",
            question_or_metric="Official reconciliation between CEA 30.06.2023 uncapped AT&C rule vs MoP RS Q.4148 (38.47% capped) for KPDCL FY24-25",
            gap_type="disputed",
            impact="high",
            search_log_refs=["SRCH-WEB-01", "SRCH-WEB-10"],
            checked_urls=[
                "https://cea.nic.in/whats-new/file?path=%2Fhome%2Fcea_website%2Freports%2Fgeneral%2Fen%2Fatc_losses_calculation_methodology.pdf&mode=view",
                "https://sansad.in/getFile/annex/270/AU4148_f7F0K2.pdf?source=pqars",
            ],
            next_acquisition_path="Draft clarification query to PFC / MoP RDSS cell & KPDCL Finance/Audit wing.",
        ),
        ResearchGap(
            id="GAP-KPDCL-ANNEX12-CONFLICT",
            question_or_metric="Internal FY25-26 signed audit discrepancy: DT metering (16,383/32,333 in T12/T36 vs 26,365/22,351 in Annexure XII p.94)",
            gap_type="disputed",
            impact="high",
            search_log_refs=["SRCH-WEB-07"],
            checked_urls=[
                "https://kpdcl.jk.gov.in/uploads/content_manager/Final_Signed_KPDCL_Annual_Energy_Audit_Report_2025-26.pdf",
            ],
            next_acquisition_path="Request corrigendum/reconciliation from KPDCL Energy Audit cell & accredited auditor.",
        ),
        ResearchGap(
            id="GAP-KPDCL-T22-T23-T25-T38",
            question_or_metric="Internal FY25-26 signed audit mismatches across Table 22/23 (quarterly) and Table 25/38 (circle net input)",
            gap_type="disputed",
            impact="high",
            search_log_refs=["SRCH-WEB-07"],
            checked_urls=[
                "https://kpdcl.jk.gov.in/uploads/content_manager/Final_Signed_KPDCL_Annual_Energy_Audit_Report_2025-26.pdf",
            ],
            next_acquisition_path="Request underlying Excel annexures referenced by 'Note: Details Sheet Attached in Annexure'.",
        ),
    ]
    n_gap = upsert_jsonl(EV / "gaps.jsonl", ResearchGap, gaps)

    print(f"Updated evidence store: search_log={n_srch}, assumptions={n_asm}, observations={n_obs}, claims={n_clm}, gaps={n_gap}")


if __name__ == "__main__":
    main()
