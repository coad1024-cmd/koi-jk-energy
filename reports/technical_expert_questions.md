# Technical Expert Questions & Draft Data/RTI Requests

> [!IMPORTANT]
> **STATUS: DRAFT — NOT SENT.**  
> **No individual, department, university, or portal has been contacted, and no RTI or data request has been filed.** All items below require explicit separate user approval before any outreach or submission.

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Purpose:** Every question below specifies what **public primary sources were already checked** so expert time and statutory requests target *only* genuinely unresolved questions.

---

## 1. Targeted Technical Questions by Role / Institution

### 1.1 KPDCL — Energy Audit Cell & Designated Energy Manager (and Accredited Auditor)
*Already checked:* Signed FY 2025–26 Audit (`5348a851a425`), FY 2021–22..2024–25 audits, MoP Q4 FY 2025–26 P&L, BEE `30.11.2026` Gazette, CEA `30.06.2023` circular, RS Q.4148 (`30.03.2026`).
1. **Annexure XII vs Tables 12/36 (`9,982`-DT discrepancy):** Which figure is authoritative as on `31.03.2026` — `16,383` communicable / `32,333` unmetered (Tables 12/36, matching Table 10's `34%`) or `26,365` communicable / `22,351` unmetered (signed Annexure XII image, p.94)?
2. **Table 22 vs Table 23 quarterly energy sums:** Why do Table 22 monthly purchases sum to `2,493.65 MU` (Q1) and `3,363.16 MU` (Q3) vs Table 23's `2,880.65 MU` (Q1) and `2,684.24 MU` (Q3), and why do Q1–Q4 sum to `11,196.17 MU` vs annual `11,255.66 MU`? Is the Excel workbook referenced by *"Note: Details Sheet Attached in Annexure"* available?
3. **Table 25 vs Table 38 circle-wise net input:** Why does Circle-1st differ by `+243.21 MU` (`1,330.05` vs `1,573.26 MU`) while grand totals match at `10,783.80 MU`? Also confirm whether Table 26 (*"FY 2024-25"*) is a caption error.
4. **March 2026 sign anomaly:** Why does Table 22 report March 2026 net input (`1,149.56 MU`) exceeding purchase energy (`1,064.50 MU`) by `+85.06 MU`?
5. **AT&C formula reconciliation:** Given CEA's `30.06.2023` circular (`uncapped` from FY 2023–24 onwards), why does Table 23 still print `Min(F, 100%)` while KPDCL's FY 2022–23..2024–25 series printed uncapped figures (`53.35% / 40.65% / 33.65%`), and why did MoP tell the Rajya Sabha (`RS Q.4148`, `30.03.2026`) that KPDCL FY 2024–25 AT&C loss was **`38.47%` (capped)**?
6. **Non-functional DT meters:** Following the October 2025 field audit finding (*"very few DT meters are functional. No monitoring of DT meters is in place"*), what fraction of installed DT meters actively report daily 15-min profiles into the MDAS/HES today, and what is the primary failure mode (cable damage, CT failure, SIM/comms, bypassing)?
7. **Voltage-wise losses (Table 24):** When will 132/33/11 kV/LT losses be populated under BEE's `30.11.2026` Annexure-III item 4 mandate?

### 1.2 KPDCL — Central Workshop Pampore & Chief Engineer (Distribution)
*Already checked:* Winter Preparedness Handbook `2026–27` (`49,935` vs `49,008` DTs, `1,096` buffer, `824` backlog), JERC SoP 2015 (`24/48/60h`, `₹150/day`, `≥95%`), press report citing `1,043` damaged in Nov 2024 & `₹2.0–2.5 lakh` repair cost.
1. Why is `ED Kupwara` listed with only `3` buffer DTs against `2,713` installed (`0.11%`) while `ED Shopian` holds `115` against `2,398` (`4.80%`)? What formula sets division buffer allocations?
2. What explains the `927`-DT gap between the Handbook summary (`49,935`) and division table sum (`49,008`)?
3. What proportion of annual damaged DTs represent: (a) thermal winding burn from overload/rebound, (b) phase unbalance, (c) oil degradation/moisture/theft, (d) external line faults/snow, (e) repeat failures of previously rewound DTs?
4. How is a "DT failure" defined for CEA annual reporting (e.g., does it exclude minor bushing/oil top-ups)?
5. What is the actual median and p90 turnaround time (failure report → energization of replacement) in urban vs rural vs remote divisions vs JERC SoP 2015 SLAs?

### 1.3 KPDCL IT/SCADA Circle (Bemina) & JPDCL SCADA Cell (Jammu)
*Already checked:* Dec 2019 GE T&D Srinagar (`₹79.26 cr`) & Jammu (`~₹93.73 cr`) R-APDRP awards, Oct 2024 ISO/IEC 27001 certification at Bemina.
1. How many 33/11 kV receiving stations and 11 kV feeders currently telemeter live load/voltage/breaker status into Bemina and Jammu SCADA/ADMS?
2. Is SCADA/ADMS integrated with the AMISP/MDM platform for real-time DT outage correlation and last-gasp alerts?
3. Does KPDCL/JPDCL use (or plan to test) staggered feeder/DT re-energization post-curtailment to dampen heating-appliance rebound spikes?
4. Can anonymized, aggregated hourly feeder load series be shared under an academic NDA?

### 1.4 JPDCL — Energy Audit & Reliability Engineering
*Already checked:* FY 2021–22 audit, Oct 2026 SAIFI/SAIDI PDF (showing `2,872×` multiplier on `LAKHRI`), 3 HTTP `404` URLs on `jpdcl.jk.gov.in`.
1. Are the BEE Annual Energy Accounting Reports for FY 2022–23, FY 2023–24, FY 2024–25, and FY 2025–26 finalized, and where are their live URLs?
2. Why do the Oct 2026 feeder SAIFI/SAIDI reports appear unnormalized by consumer base (violating IEEE 1366 definitions)?

### 1.5 SLDC J&K (JKPTCL) & NRLDC (Grid-India)
*Already checked:* `jksldc.org` & `jkptcl.jk.gov.in` failed DNS on `2026-12-30`; FY 2025–26 monthly MU only.
1. What are the live public URLs for J&K SLDC daily/monthly load reports?
2. Can 15-min or hourly actual drawal (MW) alongside **estimated unrestricted demand (MW)** and **scheduled/unscheduled curtailment logs** be provided for at least FY 2023–24 to FY 2025–26?

### 1.6 Academic Researchers — IIT Jammu, NIT Srinagar & IUST Awantipora
- **IIT Jammu EE Dept (*Dr. Priyanka Mishra*, *Dr. Arun Kumar Verma*, *Dr. Anup Shukla*, *Dr. Badri Narayan Subudhi*):** What were the deliverables, Joint Working Group findings, and measured DT-failure reduction outcomes of the **1 November 2021 MoU** with KPDCL & JPDCL (target `≥15%`)? Were any anonymized DT datasets curated?
- **NIT Srinagar (*Nasir Ul Islam Wani*, *Dr. Neeraj Gupta*) & NIT Raipur (*Dr. Chilaka Ranga*):** In *IEEE TDEI* (2026, `10.1109/tdei.2026.3757810`), (a) how were the `730` KPDCL/HPSEB **power transformers** split by utility and ambient band, (b) was cross-utility holdout validation used, and (c) could a reduced-feature health index work on **distribution transformers** lacking routine DGA/furan testing?
- **IUST Awantipora (*Dr. Ahmed Sharique Anees*, *Dr. Zahoor Ahmad Ganie*, *Dr. Rayes Ahmad Lone*):** Have field-scale household adoption estimates or metered winter kWh savings been measured beyond the `12×8×10 ft` test room reported in *e-Prime* (2024)?

---

## 2. Draft Data / RTI Request Templates (**DRAFT — NOT SENT**)

### Draft A — KPDCL RTI (Under J&K / Central RTI Act, 2005 — **NOT FILED**)

> **To:** Public Information Officer (PIO), Kashmir Power Distribution Corporation Limited (KPDCL), Srinagar, UT of Jammu & Kashmir  
> **Subject:** Request for records relating to FY 2025–26 Annual Energy Audit reconciliations, DT failure registers, and DT metering status  
>  
> Please provide certified copies (preferably in machine-readable CSV/XLSX/PDF format) of the following existing records:
> 1. The underlying Excel calculation workbook / annexure sheets referenced as *"Details Sheet Attached in Annexure"* in Table 22, Table 23, Table 25, and Table 38 of the signed KPDCL Annual Energy Audit Report for FY 2025–26.
> 2. Any corrigendum or reconciliation note addressing the difference between DT metering counts in Tables 12/36 (`16,383` communicable / `32,333` unmetered) and Annexure XII p.94 (`26,365` / `22,351`).
> 3. Division-wise and kVA-wise monthly counts of (a) failed/damaged DTs received, (b) repaired DTs dispatched, (c) condemned DTs, and (d) recorded failure cause categories at Central Workshop Pampore and divisional workshops for FY 2022–23, FY 2023–24, FY 2024–25, and FY 2025–26.
> 4. Division-wise total active smart/communicable DT meters currently transmitting daily interval data as on the latest available month.
> 5. Copy of any annual evaluation or progress report prepared by the Joint Working Group under the 1 November 2021 MoU between IIT Jammu, KPDCL, and JPDCL.

### Draft B — JPDCL RTI (**NOT FILED**)

> **To:** Public Information Officer (PIO), Jammu Power Distribution Corporation Limited (JPDCL), Jammu, UT of Jammu & Kashmir  
> **Subject:** Request for BEE Annual Energy Audit/Accounting Reports (FY 2022–23 to FY 2025–26), FY 2024–25 Tariff Order link, and DT failure summary  
>  
> Please provide certified copies (electronic PDF/XLSX preferred) of:
> 1. Final Annual Energy Audit / Accounting Reports submitted under BEE Regulations for FY 2022–23, FY 2023–24, FY 2024–25, and FY 2025–26.
> 2. Division-wise and kVA-wise monthly DT failure, repair, and stock registers for FY 2022–23 through FY 2025–26.
> 3. The calculation formula and consumer-base denominator table used to generate the October 2026 feeder-wise SAIFI/SAIDI report.

### Draft C — JKPTCL / SLDC J&K Data Request (**NOT SENT**)

> **To:** Chief Engineer / PIO, State Load Despatch Centre (SLDC), Jammu & Kashmir (JKPTCL)  
> **Subject:** Request for hourly/daily historical load, drawal, and curtailment logs (FY 2023–24 to FY 2025–26)  
>  
> For non-commercial academic/engineering research on winter electricity demand reliability in J&K, please provide:
> 1. Daily/hourly (or 15-minute) actual UT and Kashmir/Jammu region power drawal (MW), local hydro generation (MW), and scheduled ISTS drawal (MW) for FY 2023–24 through FY 2025–26.
> 2. Historical scheduled/unscheduled curtailment logs (date, start/end time, affected region/circle, estimated curtailed MW) for the same period.
> 3. Current operational public URL for SLDC daily/monthly reports.

### Draft D — MoP / PFC Clarification Query on AT&C Rule (**NOT SENT**)

> **To:** Distribution Policy & RDSS Monitoring Division, Ministry of Power / PFC  
> **Subject:** Clarification on AT&C collection efficiency cap applied to KPDCL FY 2024–25 (`RS Unstarred Q.4148` vs `CEA 30.06.2023`)  
>  
> CEA circular `F.no. CEA-GO-13-25/1/2023-DPR Division/-73` (`30.06.2023`) replaced the 100% cap on collection efficiency with uncapped *"actual collection efficiency"* effective FY 2023–24 onwards. However, Rajya Sabha Unstarred Q.4148 (`30.03.2026`) reports KPDCL FY 2024–25 AT&C loss as `38.47%` (matching the capped `Min(F,100%)` formula), whereas KPDCL's audited statement reports `33.65%` (uncapped, `F=107.83%`). Please confirm which specification governs official RDSS benchmark tracking from FY 2023–24 onwards.
