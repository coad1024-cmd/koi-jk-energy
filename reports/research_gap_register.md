# Research Gap Register (Search-Log Backed)

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Schema Gate:** Enforced programmatically by `scripts/evidence_schema.py::ResearchGap` and `scripts/verify_evidence.py::validate_gaps_and_search_log()`. Every gap classified `unrecorded-after-search` **must** cite at least 3 distinct, logged search IDs in [`data/evidence/search_log.jsonl`](../data/evidence/search_log.jsonl). Zero errors on validation (`11` gaps, `32` unique search logs).

---

## 1. Active Research Gaps (`data/evidence/gaps.jsonl`)

| Gap ID | Type | Impact | Question / Missing Metric | `search_log_refs` | Checked URLs / HTTP Status | Next Acquisition Path |
|---|---|---|---|---|---|---|
| `GAP-VOLT-LOSS` | `unrecorded-after-search` | High | KPDCL voltage-wise losses (132/33/11 kV/LT) FY 2024–25 & FY 2025–26 (Table 24 blank) | `SRCH-WEB-07`, `SRCH-OA-19`, `SRCH-WEB-10` | `kpdcl_audit_fy25_26_signed` (`200`, blank table), `bee_discom_audit_regulations` (`200`, format only) | Draft RTI / JERC stakeholder query requesting populated Annexure-III item 4 |
| `GAP-DT-CAUSES` | `unrecorded-after-search` | High | Cause-wise annual DT failure breakdown & DGA/oil test logs (Pampore / Jammu workshops) | `SRCH-WEB-05`, `SRCH-OA-16`, `SRCH-OA-17` | `press_kashmirlife_dt50_winter` (qualitative only) | Draft RTI / research MoU request to Central Workshop Pampore (KPDCL) & Jammu workshop |
| `GAP-UNRESTRICTED-MW` | `unrecorded-after-search` | High | Hourly unrestricted winter peak demand (MW) separated from curtailment/load shedding | `SRCH-WEB-06`, `SRCH-OA-18`, `SRCH-WEB-10` | `jksldc.org` (DNS err), `jkptcl.jk.gov.in` (DNS err) | Draft data request to SLDC J&K / NRLDC (Grid-India) for schedule vs drawal + curtailment |
| `GAP-IITJ-MOU-OUTCOMES` | `unrecorded-after-search` | High | Outcomes, KPIs, and technical reports of the 1 Nov 2021 IIT Jammu–KPDCL/JPDCL transformer MoU | `SRCH-WEB-02`, `SRCH-WEB-03`, `SRCH-OA-16` | `timesofindia...87470488.cms` (`403`), `transformer-magazine` (`404`), `iitjammu.ac.in` (`0` reports) | Direct email/RTI (pending approval) to IIT Jammu EE dept & KPDCL/JPDCL JWG nodal officers |
| `GAP-SCADA-OPERATIONAL-COVERAGE` | `unrecorded-after-search` | High | Live feeder/substation operational coverage % and API/export access for Bemina & Jammu SCADA/ADMS | `SRCH-WEB-04`, `SRCH-WEB-11`, `SRCH-WEB-10` | `kashmirlife...221196` (`200`, 2019 launch only) | Technical inquiry / RTI to KPDCL IT/SCADA Circle (Bemina) & JPDCL SCADA cell |
| `GAP-BACKUP-GEN` | `unrecorded-after-search` | Medium | Household/commercial diesel-generator & inverter electricity (MU) during winter curtailment | `SRCH-OA-20`, `SRCH-WEB-07`, `SRCH-WEB-08` | — (no Kashmir empirical survey indexed) | Primary stratified survey building on Bhat & Rubab (2008/2009) sampling design |
| `GAP-JPDCL-404` | `dead-end` | High | JPDCL BEE audits FY 2022–23 & FY 2023–24 + Tariff Order FY 2024–25 | `SRCH-WEB-09`, `SRCH-WEB-10` | 3 URLs on `jpdcl.jk.gov.in` (`HTTP 404`) | Draft RTI to JPDCL & check BEE national archive / Wayback Machine |
| `GAP-CEA-ATC-PARL-CONFLICT` | `disputed` | High | CEA `30.06.2023` uncapped rule vs MoP RS Q.4148 (`38.47%` capped) for KPDCL FY 2024–25 | `SRCH-WEB-01`, `SRCH-WEB-10` | `cea_atc_methodology_pdf` (`200`), `sansad_rs_au4148_rdss_jk` (`200`) | Written reconciliation query to MoP/PFC RDSS cell & KPDCL Audit wing |
| `GAP-KPDCL-ANNEX12-CONFLICT` | `disputed` | High | Internal FY 2025–26 audit conflict: `16,383/32,333` (T12/T36) vs `26,365/22,351` (Annexure XII p.94) | `SRCH-WEB-07` | `kpdcl_audit_fy25_26_signed` (`200`, visually verified) | Request corrigendum from KPDCL Energy Audit cell & accredited auditor |
| `GAP-KPDCL-T22-T23-T25-T38` | `disputed` | High | Internal FY 2025–26 audit mismatches across Table 22/23 (quarterly) & Table 25/38 (circle input) | `SRCH-WEB-07` | `kpdcl_audit_fy25_26_signed` (`200`) | Request underlying Excel annexure workbook referenced in audit footnote |
| `GAP-KPDCL-QTR-SCANS` | `unextracted-needs-ocr` | Medium | KPDCL Q1–Q4 FY 2025–26 quarterly PDFs (image-only scans, 0 native chars) | `[]` (present locally) | Local `data/raw/` PDFs (`27–32p` each) | Run OCR + visual verification if quarterly reconciliation beyond signed annual is needed |

---

## 2. Classification Discipline Note

Earlier `pilot-v1` labels used a single `unrecorded` tag. Under Workstream 1 (`investigation-v2`), gaps were split into `not-in-pilot-corpus`, `unextracted-needs-ocr`, `dead-end`, `disputed`, and `unrecorded-after-search` (requiring `>= 3` logged searches). Note that **`GAP-KPDCL-QTR-SCANS`** is explicitly *not* a missing-data claim — the PDFs are already on disk awaiting OCR. Conversely, **`GAP-CEA-ATC-PARL-CONFLICT`**, **`GAP-KPDCL-ANNEX12-CONFLICT`**, and **`GAP-KPDCL-T22-T23-T25-T38`** represent *contradictory primary records*, not absent documents.

---

## 3. Data Quality Defects Tracked Alongside Gaps

- **JPDCL Oct 2026 SAIFI/SAIDI:** Values violate IEEE 1366 consumer-base normalization (exact `2,872×` multiplier on `LAKHRI` feeder; `CLM-JPDCL-SAIFI-BUG`).
- **KPDCL FY 2024–25 unverified audit:** Table 23 Q1–Q4 net input sums to `10,725.35 MU` vs printed `10,695.20 MU` (`+30.15 MU`; `CLM-FY2425-QSUM-DIFF`).
- **KPDCL Winter Handbook `2026–27`:** Executive summary `49,935` DTs vs division table sum `49,008` DTs (`-927` DTs; `CLM-KPDCL-WH-DT-MISMATCH`).
- **KPDCL Table 26 caption:** Captioned *"FY 2024-25"* despite immediately following FY 2025–26 Table 25 and repeating FY 2025–26 circle figures.
- **KPDCL Mar 2026 energy balance:** Net input (`1,149.56 MU`) exceeds purchase (`1,064.50 MU`) by `+85.06 MU` (`CLM-MAR26-ANOMALY`).
