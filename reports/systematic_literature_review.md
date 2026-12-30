# Systematic Literature Review: Jammu & Kashmir Electricity Distribution, Winter Demand, and Distribution Transformer Failures

**Date:** 2026-12-30  
**Branch:** `investigation-v2` (preserving `pilot-v1` at `ef6ccb4`)  
**Scope:** Distribution-level electricity systems in Jammu & Kashmir (KPDCL primary, JPDCL comparator), winter electricity demand, distribution transformer (DT) failures, regulatory accounting, and grid monitoring/SCADA.  
**Evidence Policy:** Primary statutory/regulatory/parliamentary PDFs are separated from peer-reviewed literature, closed-access abstracts, and press-attributed secondary reporting. Unverified items are explicitly labelled.

---

## 1. Search Protocol & PRISMA-Style Screening Accounting

Structured discovery logs are stored in [`data/evidence/search_log.jsonl`](../data/evidence/search_log.jsonl) (32 unique logged queries across OpenAlex API, arXiv API, and targeted web/official-portal searches). Broad initial OpenAlex queries (`SRCH-OA-03` through `SRCH-OA-10`) omitted parentheses around `OR` terms and returned inflated raw counts (millions of unrelated works); those were superseded by precision-filtered `title_and_abstract.search` queries (`SRCH-OA-13` through `SRCH-OA-20`), which form the reproducible literature denominator below.

| Stage | Count | Source / Artifact | Notes |
|---|---:|---|---|
| Precision OpenAlex queries (`SRCH-OA-13..20`) | 8 queries | `api.openalex.org/works` | `title_and_abstract.search` filters; `OA-19` & `OA-20` retried after HTTP 429 |
| Precision OpenAlex raw hits | 481 | Sum of `SRCH-OA-13..20` | Exact: 3 + 12 + 132 + 9 + 30 + 190 + 51 + 54 |
| arXiv query (`SRCH-AX-01`) | 4 | `export.arxiv.org` | Throttled DT-failure query |
| Targeted web / official portal checks (`SRCH-WEB-01..11`) | 11 queries | `cea.nic.in`, `sansad.in`, `kpdcl.jk.gov.in`, `jpdcl.jk.gov.in`, press | Resolved primary circular, parliamentary PDF, and 4 deep-dive targets |
| Broad initial OpenAlex screened pool | 164 unique | `data/evidence/openalex_screened_pool.json` | Includes broad pass; audited for recall |
| Precision-curated OpenAlex pool | 60 unique | `data/evidence/openalex_curated_v2.json` | Screened titles/abstracts for J&K relevance & methods |
| Priority documents acquired/attempted (`manifest.jsonl`) | 38 rows (37 unique slugs) | `data/manifest.jsonl` | 29 `ok`, 1 `needs_ocr` (OCR'd + visually read), 1 `empty_extract`, 5 `http_error`, 2 `fetch_error` |
| Dedicated private NotebookLM synthesis | 3 public PDFs | Notebook `3f6f255d-869d-4165-80b3-c17fec138308` | Used for cross-document anomaly flagging; every cited figure independently verified locally |

> **Acquisition cap compliance:** 12 additional documents/URLs were attempted beyond the 25 unique `pilot-v1` slugs, well within the approved budget of ~40–60 additional priority documents. Discovery/screening was not capped.

---

## 2. Synthesis of Core Research Questions (Q1–Q3)

### Q1 — How does the J&K electricity system operate physically, institutionally, and economically?

- **Institutional structure:** Following the October 2019 restructuring of the erstwhile J&K Power Development Department (JKPDD), operations were unbundled into generation (`JKPDCL`/`JKSPDC`), state transmission (`JKPTCL`), bulk trading/holding (`JKPCL`), two distribution utilities — **KPDCL** (Kashmir division, 6 circles, 19 divisions, 67 sub-divisions per FY 2025–26 audit p.94) and **JPDCL** (Jammu division) — and **SLDC J&K**, regulated by the **Joint Electricity Regulatory Commission (JERC) for J&K & Ladakh**.
- **Opposite seasonal regimes:**
  - **KPDCL (winter-peaking):** In FY 2025–26 (`kpdcl_audit_fy25_26_signed`, Table 22, p.33), net input energy surged **+77.90%** from the July 2025 trough (`663.65 MU`) to the December 2025 peak (`1,180.66 MU`), while billed energy rose only **+20.85%** (`553.33 → 668.71 MU`), pushing monthly T&D loss from **16.62%** to **43.36%**.
  - **JPDCL (summer-peaking comparator):** In FY 2021–22 (`jpdcl_audit_fy21_22`, p.19), net input peaked in August 2021 (`766.69 MU`) and troughed in November 2021 (`541.67 MU`).
- **Economic & fiscal dependence:**
  - In KPDCL's FY 2025–26 MoP Q4 signed P&L (`kpdcl_mop_q4_fy25_26`), revenue from operations was `₹841.62 cr`, whereas subsidies and grants were **`₹1,170.02 cr` (`58.10%` of `₹2,013.80 cr` total revenue)**.
  - JERC Tariff Order FY 2026–27 (`jerc_tariff_order_fy26_27`, pp.7–12) reports approved revenue gaps of **`₹1,779.99 cr` (KPDCL)** and **`₹1,142.85 cr` (JPDCL)**, up from FY 2025–26 (`₹1,200.54 cr` KPDCL, `₹287.19 cr` JPDCL in `jpdcl_tariff_order_fy25_26`, p.6). Average power purchase cost at bus-bar is projected at `₹4.59 / 4.45 / 4.50 per kWh` (FY 2026–27 to FY 2028–29).
- **Tariff incentives & metering reality:** Domestic metered tariffs (`₹1.40 / 2.45 / 4.20 / 4.60 per kWh`, fixed `₹10/kW/month`) sit beside flat-rate unmetered domestic billing (`₹284/quarter-kW` up to `2 kW`). In KPDCL's FY 2025–26 audit (`p.94`), `503,348` LT consumers out of `1,294,733` (`38.9%`) remain unmetered.
- **AT&C Accounting Rule Shift (Major Finding):** Primary inspection of CEA circular **`F.no. CEA-GO-13-25/1/2023-DPR Division/-73` dated `30.06.2023`** (`cea_atc_methodology_pdf`, visually verified PNGs) establishes that:
  1. **Prior rule (`02.06.2017`):** *"Collection Efficiency of subsidy received and realization from sale of power together will be restricted to 100%."*
  2. **Revised rule (`30.06.2023`, effective FY 2023–24 onwards):** *"Collection Efficiency means the 'Actual Collection Efficiency of subsidy received and realization from sale of power together in the current financial year.'"* (Annexure-A Row J: $J = (F + G - I)/E \times 100$, uncapped).
  3. **Cross-source contradiction detected:** KPDCL's audited historical series reports **uncapped** values (`53.35%` FY 2022–23, `40.65%` FY 2023–24, `33.65%` FY 2024–25) — applying uncapped even to FY 2022–23 before the effective date — whereas **KPDCL Table 23's printed formula column** still writes `G = 1 - {(1-E) × Min(F, 100%)`, and **MoP's Rajya Sabha Unstarred Q.4148 (`30.03.2026`, `sansad_rs_au4148_rdss_jk`, p.2)** reports KPDCL FY 2024–25 AT&C loss as **`38.47%` (the capped figure = T&D loss)**, a **`4.82 pp` discrepancy**.
  4. **National benchmark context:** Kumar et al. (2026, *E3S Web of Conf.*, `10.1051/e3sconf/202676700146`, open-access abstract) analyze a 30-state PFC panel (FY 2018–19 to FY 2024–25), reporting national AT&C loss falling from `21.4%` to `15.0%` and estimating a two-way fixed-effects slope of `₹0.068/kWh` ACS–ARR gap reduction per percentage point of AT&C reduction.

### Q2 — Have winter electricity demand and DT failures been systematically modelled in previous research?

- **J&K winter electricity demand:** Literature is **extremely sparse** — `SRCH-OA-14` returned only **12** `title_and_abstract` hits globally. No peer-reviewed study found provides a curtailment-adjusted, feeder- or hourly-resolution winter electricity demand model for Kashmir Valley. Existing work is largely building-thermal or household-survey oriented (e.g., *Bhat & Rubab*, 2008/2009 household survey references in Kashmir; *Anees, Ahmad, Lone & Ganie*, 2024, *e-Prime* `10.1016/j.prime.2024.100872`, test-room solar air heater and retrofit windows reporting `45.69%` heating energy reduction).
- **Distribution transformer (DT) failures:**
  - Nationally, the CEA FY 2020–21 benchmark reported in `researchsquare_india_dt_benchmark_2026` (`7fe27a7def75`, p.4) places **KPDCL at `27.14%` (rank 24/24, worst)** and **JPDCL at `26.00%` (rank 23/24)** versus a 24-utility unweighted mean of `9.85%` (HPSEBL `3.03%`, KSEBL `1.90%`).
  - General DT reliability literature (`oa_weibull_dt_2023`, Attanayake & Ratnayake, 2023, *Future Internet* `10.3390/fi15020045`, CC-BY) and transformer thermal modelling (`oa_top_oil_model_2017`, Roslan et al., 2017, *Energies* `10.3390/en10111843`, CC-BY) are mature globally, **but we found zero peer-reviewed, validated DT-failure survival or electro-thermal overload models calibrated specifically on KPDCL or JPDCL distribution transformers.**
  - The sole J&K-utility transformer AI model identified (Wani et al., 2026, *IEEE TDEI*, `10.1109/tdei.2026.3757810`) covers **outdoor power transformers**, not pole-mounted/plinth-mounted 11/0.4 kV distribution transformers (see Section 3.2).

### Q3 — What methods, datasets, and validation practices dominate prior work?

| Domain | Predominant Methods | Typical Datasets | Validation Practices | Gap for J&K Distribution |
|---|---|---|---|---|
| DT reliability & replacement | Two-/three-parameter Weibull survival analysis (`oa_weibull_dt_2023`), hazard rates, CMMS digitization | Asset install/failure/repair logs, kVA rating, age | Goodness-of-fit, censored likelihood, out-of-sample reliability curves | KPDCL/JPDCL expose aggregate rate (`27.14%`) and workshop backlog (`824`), **no failure-age-cause dataset** |
| Transformer thermal aging | IEC 60076-7 / IEEE C57.91 exponential & Clause 7 models; thermal-electrical analogy (`oa_top_oil_model_2017`) | Winding/load profiles, ambient temp, top-oil temp | RMSE/MAE against in-service sensor traces | Cold-ambient oil viscosity effects and cyclic curtailment-rebound spikes poorly tested on KPDCL DTs |
| Transformer Health Index (HI) | Hybrid GRA-AHP-ANN (`10.1109/tdei.2026.3757810`) | DGA, oil BDV, furans, moisture, insulation resistance | MSE, RMSE, $R^2$, comparison vs IEEE C57.101/C57.106 | Applied to **power transformers**; routine DGA/furan testing rarely exists on 49k+ rural DTs |
| Utility AT&C / panel economics | Accounting identity decomposition, two-way FE panels (`10.1051/e3sconf/202676700146`) | PFC annual reports, BEE audit tables | Cross-state $\beta$-convergence, p-values | Sensitive to unflagged `Min(F, 100%)` rule shift and internal audit table errors |
| Space heating / demand | Building energy tests (`10.1016/j.prime.2024.100872`), household surveys | Small test rooms or cross-sectional surveys | Room $\Delta T$ measurements, energy-saving % | No hourly curtailed vs unrestricted demand identification model |

---

## 3. Mandatory Deep-Dive Verifications (Amendment 6)

### 3.1 IIT Jammu – KPDCL / JPDCL Transformer-Failure Collaboration
- **Status:** **MoU confirmed signed; 2022–2026 outcomes unverified / unpublished.**
- **Verified facts:** On **1 November 2021**, IIT Jammu signed an MoU with KPDCL and JPDCL (chaired by then-Principal Secretary Power Rohit Kansal) targeting at least a **15% reduction in transformer failure/breakdown rates** via technical support in procurement, data analytics, preventive/real-time monitoring, damage analysis, Joint Working Groups (JWGs), and engineer training (`SRCH-WEB-02`, *Times of India* URL returned HTTP `403` to automated `httpx`; content verified via search index).
- **Methodology & outcomes check:** `SRCH-WEB-02`, `SRCH-WEB-03`, and OpenAlex queries across IIT Jammu EE faculty profiles (*Dr. Priyanka Mishra*, *Dr. Arun Kumar Verma*, *Dr. Anup Shukla*) returned **zero public evaluation reports, failure-reduction KPIs, open datasets, or joint KPDCL/JPDCL DT-failure publications**. Note that Dr. Priyanka Mishra's transformer work focuses on inrush/protection relaying and Dr. Anup Shukla lists JPDCL/KPDCL as stakeholder beneficiaries of renewable/grid research — not published MoU outcome evaluations.
- **Classification:** Logged as `GAP-IITJ-MOU-OUTCOMES` (`unrecorded-after-search`, 3 search refs). Requires direct inquiry (see [`technical_expert_questions.md`](technical_expert_questions.md)).

### 3.2 Cold-Climate Transformer Health-Index Research
- **Status:** **Verified active peer-reviewed publication (closed-access; abstract-only inspection).**
- **Key paper:** *Nasir Ul Islam Wani* (NIT Srinagar), *Chilaka Ranga* (NIT Raipur), *Neeraj Gupta* (NIT Srinagar), *Aluri Aiswarya* (NIT Raipur), **"A Hybrid GRA-AHP Artificial Intelligence Framework for Assessing the Overall Health Index for Outdoor Power Transformers in Cold Climatic Environments,"** *IEEE Transactions on Dielectrics and Electrical Insulation* (2026), DOI: `10.1109/tdei.2026.3757810` (`data/evidence/key_paper_metadata.json`).
- **Verified methodology (from public OpenAlex abstract only):** Combines **Grey Relational Analysis (GRA)** for inter-attribute correlation and `"smaller-the-better"` / `"larger-the-better"` normalization, **Analytic Hierarchy Process (AHP)** for attribute prioritization, and an **Artificial Neural Network (ANN)** to estimate Overall Health Index (OHI). Evaluated using MSE, RMSE, and $R^2$, benchmarked against **IEEE C57.101-2019** and **IEEE C57.106-2016**, on diagnostic records of **730 real outdoor power transformers owned by KPDCL and HPSEB**, reporting **`97.12%` accuracy**.
- **Critical limitations (do NOT overclaim):**
  1. **Closed access:** Full text, feature lists, exact cold-climate thresholds, train/test split (spatial/utility leakage check), and class imbalance were **not inspected**.
  2. **Asset class mismatch:** Covers **outdoor power transformers** (33 kV+ / substation class), **not** 25–630 kVA 11/0.4 kV distribution transformers (which lack routine DGA/furan diagnostics).
  3. **Literature sparsity:** `SRCH-OA-16` found only **9** precision hits worldwide combining `transformer`, `health index`, and cold/winter/sub-zero/altitude keywords.

### 3.3 J&K Winter Electricity-Demand Modelling
- **Status:** **Severely under-researched; zero public hourly curtailment-free dataset identified.**
- **Verified literature:** Only **12** `title_and_abstract` OpenAlex hits (`SRCH-OA-14`). Verified recent peer-reviewed entry: *Anees, Ahmad, Lone & Ganie* (2024, *e-Prime*, `10.1016/j.prime.2024.100872`, gold OA; Elsevier returned JS redirect to `httpx`, metadata/abstract verified via OpenAlex), measuring solar air heater temperature rise (`+10 °C` in 1 h) and low-cost window retrofits (`45.69%` heating energy reduction) on a `12×8×10 ft` insulated test room.
- **Key data boundary:** Utility audit reports record **restricted/supplied energy (`MU`)**, not **unrestricted demand (`MW`)** (`ASM-CURTAIL-TRUNC`). Press reports cite typical winter Kashmir peak demand of `1,700–2,400 MW` with `4–8+ h` curtailment (`SRCH-WEB-06`), while `kpdcl_audit_fy25_26_signed` reports only connected load (`3,538.31 MW`), not coincident peak MW.

### 3.4 Departmental SCADA / ADMS Deployments
- **Status:** **Twin-city contracts awarded (2019); Bemina Data Centre ISO/IEC 27001 certified (Oct 2024); live operational feeder coverage & public data APIs unpublished.**
- **Srinagar (KPDCL, Bemina):** Contract awarded under R-APDRP Part-A to **M/s GE T&D India Ltd.** for **`₹79.26 crore`** (incl. 5-year O&M), launched **28 December 2019** with an 18-month completion target (`press_kashmirlife_scada_srinagar`, link-only secondary). Scope: remote monitoring/control of Srinagar's 33/11 kV receiving stations and 11 kV feeders from the Bemina control centre. In **October 2024**, the Bemina Data Centre earned **ISO/IEC 27001** certification (covering SCADA, smart metering, Call Centre, Bill Sahuliyat, and Performance Portals per `SRCH-WEB-04` / Daily Excelsior).
- **Jammu (JPDCL):** Parallel R-APDRP Part-A SCADA/DMS contract to **GE T&D India Ltd.** (~`₹93.73 crore`, late 2019 LOA, 18-month target) experienced delays linked to COVID-19, cyber incidents, and substation scope revisions (`SRCH-WEB-11`).
- **RDSS smart metering integration:** Primary parliamentary answer **RS Unstarred Q.4148 (`30.03.2026`, `sansad_rs_au4148_rdss_jk`)** reports **`₹1,064 Cr`** sanctioned for smart metering and **`₹5,034 Cr`** for loss reduction in J&K (`14.97 lakh` sanctioned; **`13.39 lakh`** installed across various schemes, **`6.8 lakh`** under RDSS; sunset `31.03.2028`). A subsequent press report of a Lok Sabha reply (`press_kashmirlife_smart_meters_2026`, `25.12.2026`, as of `30.11.2026`, secondary) lists **`14,97,690` sanctioned** (`14,07,045` consumer, `88,037` DT, `2,608` feeder) and **`12,84,310` installed** (`12,38,168` consumer incl. `10,37,244` prepaid, **`44,664` DT**, **`1,478` feeder**). This scheme-scope gap (`various schemes` vs `RDSS`-specific breakdown) is tracked as `CLM-SMART-METER-TEMPORAL-SCOPE`.
- **Operational data caveat:** Even where DT meters are physically deployed, KPDCL's signed FY 2025–26 audit explicitly states after October 2025 field visits: *"very few DT meters are functional. No monitoring of DT meters is in place."* (`CLM-KPDCL-DT-METER-NONFUNC`). Live operational SCADA feeder coverage % remains `GAP-SCADA-OPERATIONAL-COVERAGE`.

---

## 4. Key Audited Document Discrepancies Uncovered During Review

Cross-document NotebookLM synthesis followed by direct local verification uncovered four major internal contradictions in KPDCL's **signed** FY 2025–26 Energy Audit (`5348a851a425`) and one in the Winter Preparedness Handbook `2026–27` (`84ca46f072ad`):

| Discrepancy | Source A | Source B | Delta / Note | Evidence ID |
|---|---|---|---|---|
| KPDCL DT metering (FY 2025–26, total `48,716`) | Tables 12 & 36: `16,383` comm. / `32,333` unmetered (`33.6%`, matches Table 10 `"34%"`) | Signed Annexure XII image (p.94): `26,365` comm. / `22,351` unmetered | Exact **`9,982`-DT** shift (visually verified PNG) | `CLM-KPDCL-ANNEX12-CONFLICT` |
| KPDCL purchase energy (FY 2025–26) | Sec. 3.4.6 text: `11,246.23 MU` | Tables 1, 10, 15, 22, 23, 37: `11,255.66 MU` | `9.43 MU` (SECI `9.4408 MU` row) | `kpdcl_audit_fy25_26_signed` |
| KPDCL quarterly vs monthly sums (FY 2025–26) | Table 22 monthly sum Q1=`2,493.65`, Q3=`3,363.16 MU` | Table 23 Q1=`2,880.65`, Q3=`2,684.24 MU` (Q1–Q4 sum=`11,196.17`) | Q1 `+387.00 MU`, Q3 `-678.92 MU`, Annual `-59.49 MU` | `CLM-KPDCL-T22-T23-MISMATCH` |
| KPDCL circle net input (FY 2025–26, total `10,783.80 MU`) | Table 25 Circle-1st: `1,330.05 MU` | Table 38 Circle-1st: `1,573.26 MU` | `+243.21 MU` (all 6 circles differ) | `CLM-KPDCL-T25-T38-MISMATCH` |
| KPDCL installed DTs (Nov 2026) | Winter Handbook overview: `49,935 DTs` (`5,901.610 MVA`) | Winter Handbook division table sum: `49,008 DTs` | **`927` DTs** | `CLM-KPDCL-WH-DT-MISMATCH` |
| KPDCL FY 2024–25 AT&C loss | Audited Table: `33.65%` (uncapped, CEA 2023 rule) | MoP RS Q.4148 (`30.03.2026`): `38.47%` (capped) | **`4.82 pp`** | `CLM-MOP-RS4148-CONFLICT` |
| KPDCL Q1–Q4 voltage-wise losses (FY 2025–26, scanned PDFs) | Annual Table 24: **blank** | Q1–Q4 signed scans (`p.6/p.4`): `33 kV = 0.00 MU`, `11 kV = 5.00%` of sales (`49.43 MU` total), `LT = 3,707.96 MU` (`98.68%` residual!) | **Imputed norm, not metered!** | `CLM-QTR-VOLTAGE-IMPUTED-5PCT` |

> **Q1–Q4 signed-scan cross-check:** Visually verifying `kpdcl_q1..q4_fy25_26_audit` (`p.2`, `p.4/p.6`, `Q4 p.5`) established three additional facts: (1) Q1–Q4 signed performance summaries match Annual **Table 23** identically (so the discrepancy sits between Table 22's monthly series and KPDCL's own signed quarterly filings); (2) signed **Q4 p.4** reports **`16,383` communicable / `32,333` unmetered DTs**, giving **3-to-1 primary consensus** that Annual Annexure XII p.94 (`26,365 / 22,351`) is an isolated `9,982`-DT transcription error (`CLM-Q4-CONFIRMS-DT-16383`); and (3) signed **Q4 p.5** computes **division-level AT&C losses uncapped** (`DIV Sumbal`: T&D `57%`, Coll Eff `110.02%`, AT&C `53%`; `DIV-II Basant Bagh`: `19%`, `106.53%`, `14%`), while Q4 Annexure-1 (`p.3`) is explicitly stamped **`(FORECASTED)`** (`CLM-Q4-DIV-UNCAPPED-ATC`).

---

## 5. Evaluation Hygiene & Infrastructure Performance Note

Under Workstream 1 (`scripts/retrieval_eval_v2.py`, zero `qid` routing, threshold calibrated strictly on `dev_cal`), Architecture B achieved on the held-out `v2` evaluation set (`evals/runs/eval_v2_heldout.json`): `any_doc_hit@5 = 1.00`, `all_required_evidence@5 = 0.8125`, `multi_doc_all_required@5 = 0.25`, `citation_validity = 1.00`, `correct_abstention_rate = 0.625`, `incorrect_abstention_rate = 0.125`. Independent `pdfplumber` cross-verification (`evals/runs/independent_verify_v2.json`) matched **`60/60` (`1.00`, 0 mismatches)**, and scope-aware conflict classification separated **`375` `temporal-change` pairs** with **`0` false `genuine-contradiction` alerts**.
