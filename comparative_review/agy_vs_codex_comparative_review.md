# Independent Comparative Scientific Review: AGY (`investigation-v2`) vs. Codex (`independent-research`)

**Date:** 2026-12-30  
**Review Branch / Worktree:** `comparative-review-agy` (isolated review worktree), branched neutrally from `pilot-v1` (`ef6ccb46b78e68b7512dac7e89428c026a222465`)  
**Frozen AGY Snapshot:** `investigation-v2` @ `b1b3ccf90f4d982c6eb870d38ec99cb5167adf2d` (**unmodified**)  
**Frozen Codex Snapshot:** `independent-research` @ `7410059d3ff96d7b58cb79513648f6f5a01279e1` (**unmodified**)  
**Adjudication Rule:** Neither frozen investigation is modified, merged, or silently reconciled. All conflicting claims and methodological differences are preserved explicitly for human adjudication.

---

## 1. Classification Taxonomy

Every material finding is assigned exactly one label:

- **Independently corroborated** — reached by both investigations from primary/matching sources (even if using different vintages or checks).
- **Newly discovered evidence** — substantiated by one investigation and missed by the other (not conflicting).
- **Apparent contradiction** — numerical difference attributable to distinct geography, time window, document revision, denominator, or scheme scope.
- **Genuine contradiction** — conflicting values/rules under the same stated scope, period, and entity (either inside a signed primary document or across authoritative institutions).
- **Methodological disagreement** — divergent analytical, evidentiary, evaluation, or commercial-sizing standard between AGY and Codex.
- **Unresolved or insufficiently supported** — claim/gap whose resolution requires withheld utility records, institutional access, or expert adjudication.

---

## 2. Executive Synthesis

The two frozen investigations are **strikingly complementary — and each exposed real blind spots in the other**.

- **Convergent core verdict (strongest possible validation):** Both agents independently concluded that **no publicly verifiable J&K model links interval demand, transformer loading, weather, and exposure denominators to diagnosed DT failures with held-out winter validation**, and both independently ranked **utility data reconciliation & reliability/audit reporting** as **Opportunity #1**, deferring digital twins / `cadCAD` until data observability and accounting integrity are fixed.
- **Where Codex outperformed AGY:** Peer-reviewed daily dataset discovery (**Hunt & Bloomfield 2025 + Zenodo `14983362`**, audited down to 55 duplicate dates, 236 missing days, and random-day vs DJF $r^2$), **CEA Generation Adequacy v2.0 (ORDENA)** and **CEA J&K Transmission Adequacy (PSS/E)**, **REC FY 2021–22** and **CAG 2011** DT benchmarks, **Gao et al. (2016)** / **Project FALCON** / **Alliander `transformer-thermal-model` v0.7.0** / **Hydro-Québec DR dataset**, fleet-wide **1,301-row** JPDCL Oct 2026 SAIFI/SAIDI check, **extracting KPDCL `p.61` operational SCADA/RT-DAS/AMR/HES counts**, and **catching that Attanayake & Ratnayake (2023) excluded right-censored units**.
- **Where AGY outperformed Codex:** **Entire AT&C methodology & historical comparability audit** (official CEA `30.06.2023` circular abolishing the 100% cap vs MoP RS Q.4148 `38.47%` capped vs KPDCL `33.65%` uncapped + BEE `30.11.2026` Gazette), **signed FY 2025–26 KPDCL audit & Q1–Q4 scanned PDFs** (exposing the `9,982`-DT Annexure XII typo resolved 3-to-1, `±678.92 MU` T22/T23 mismatch, `±243.21 MU` T25/T38 mismatch, **`0%` 33 kV / flat `5.00%` 11 kV / `98.68%` LT residual imputed losses**, uncapped Q4 division AT&C, and Q4 `(FORECASTED)` stamp), **Winter Preparedness Handbook `2026–27`** (`49,935` vs `49,008` DTs, `1,096` buffer, `824` backlog), **JERC SoP 2015** (visually verified `95%`), **Wani et al. (2026, *IEEE TDEI*, 730 KPDCL+HPSEB power transformers)**, **IIT Jammu Nov 2021 MoU**, **MoP RS Q.4148 (`₹5,034 Cr` + `₹1,064 Cr` RDSS)**, **IUST 2024**, and **formal Architecture B retrieval/abstention evaluation (`dev_cal`/`heldout`, `108/108` `pdfplumber`, AST no-`qid` test)**.

---

## 3. Comparative Evidence Matrix (All 7 Priority Domains)

### Domain 1 — AT&C Calculation Methodology & Historical Comparability

| Finding / Evidence | AGY (`b1b3ccf`) | Codex (`7410059`) | Classification | Source Trace & Verification |
|---|---|---|---|---|
| CEA `02.06.2017` cap (`Min(F,100%)`) vs CEA `30.06.2023` uncapped rule (`FY 2023–24+`) | Found & visually verified (`CLM-CEA-ATC-SHIFT-2023`, `OBS-CEA-ATC-REV-DATE`, `ASM-ATC-CAP`) | **Not investigated** (`0` hits on AT&C/CEA 2023 in `independent/`) | **Newly discovered evidence (AGY)** | `cea_atc_methodology_pdf` (`51f11f286f9a`, `F.no. CEA-GO-13-25/1/2023-DPR Division/-73`, 3 PNGs inspected) |
| KPDCL FY 2024–25 AT&C: `33.65%` (audited, uncapped) vs `38.47%` (MoP RS Q.4148, capped) | Flagged (`CLM-MOP-RS4148-CONFLICT`, `GAP-CEA-ATC-PARL-CONFLICT`, `4.82 pp` delta) | **Not investigated** | **Genuine contradiction** (cross-institutional) | `kpdcl_audit_fy24_25_unverified` (`fe368cc566b3`) & `kpdcl_audit_fy25_26_signed` (`5348a851a425`) vs `sansad_rs_au4148_rdss_jk` (`bf2fc6ea913f`, `30.03.2026`, p.2) |
| KPDCL FY 2022–23..2024–25 printed `Min(F,100%)` formula text vs uncapped printed values (`−6.24 / −11.33 / −4.82 pp`) & FY 2025–26 Q4 div sheet uncapped (`DIV Sumbal`: `53%`) | Quantified & unit-tested (`MOD-ATC-01-CAPPED` / `UNCAPPED`, `CLM-Q4-DIV-UNCAPPED-ATC`) | **Not investigated** | **Genuine contradiction** (internal statutory reporting) | `scripts/verify_evidence.py::check_atc_identity()`, `tests/test_workstream1_hardening.py`, Q4 `p.5` PNG (`ba8f6cae733e`) |
| BEE `30.11.2026` Gazette superseding 2021 DISCOM audit regulations | Acquired & inspected (`3792e59679d2`, confirms format defines distribution loss, not AT&C) | **Not investigated** | **Newly discovered evidence (AGY)** | `bee_discom_audit_regulations` (`3792e59679d2`, 16p) |
| KPDCL FY 2025–26 signed audit internal mismatches (T22 vs T23 `Q1 +387.00 / Q3 −678.92 MU`; T25 vs T38 `Circle-1st +243.21 MU`; `Mar-26 +85.06 MU`; Q1–Q4 match T23; Q4 `p.3` `(FORECASTED)`) | Documented & cross-checked (`CLM-KPDCL-T22-T23-MISMATCH`, `CLM-KPDCL-T25-T38-MISMATCH`, `CLM-MAR26-ANOMALY`) | **Not investigated** (used FY 2024–25 `"Unverified"` draft only) | **Genuine contradiction** (internal signed audit) | `kpdcl_audit_fy25_26_signed` (`5348a851a425`), Q1–Q4 scans (`2b1822..`, `c4d7bf..`, `901198..`, `ba8f6c..`) |
| KPDCL Q1–Q4 voltage-wise losses = imputed `0%` (33 kV) / flat `5.00%` of sales (11 kV) / `98.68%` residual (LT) | Visually verified (`CLM-QTR-VOLTAGE-IMPUTED-5PCT`, `3,707.96 / 3,757.39 MU` in LT) | **Not investigated** | **Newly discovered evidence (AGY)** | Q1–Q3 `p.6` PNGs, Q4 `p.4` PNG (`4.998%–5.002%` exact ratio) |
| KPDCL FY 2025–26 subsidy share (`₹1,170.02 cr / ₹2,013.80 cr = 58.10%`) & JERC FY 2026–27 gaps (`₹1,779.99 cr` KPDCL, `₹1,142.85 cr` JPDCL) | Verified (`CLM-SUBSIDY-SHARE-2526`, `DS-JERC-ARR`) | Verified JERC Order 06 of 2026 for sales/forecasting duty, omitted revenue gaps/subsidies | **Newly discovered evidence (AGY)** / partial overlap on JERC | `kpdcl_mop_q4_fy25_26` (`9d01bcb3bc`), `jerc_tariff_order_fy26_27` (`51d9989265`) |

---

### Domain 2 — Winter Electricity Demand & Supplied vs. Unrestricted Demand

| Finding / Evidence | AGY (`b1b3ccf`) | Codex (`7410059`) | Classification | Source Trace & Verification |
|---|---|---|---|---|
| Opposite seasonal regimes (Kashmir winter-peaking vs. Jammu summer-peaking) | Verified (`Jul-25 663.65 → Dec-25 1,180.66 MU`, `+77.90%`, T&D `16.62% → 43.36%`; JPDCL FY21-22 peak Aug) | Verified (`CLM-CODEX-seasonal-peak`, CEA J&K transmission study Ch.2; Jan peak combined J&K+Ladakh) | **Independently corroborated** | `kpdcl_audit_fy25_26_signed` Table 22; `jpdcl_audit_fy21_22`; `SRC-CODEX-cea-transmission`, `SRC-CODEX-cea-generation` |
| Observed supply ≠ unrestricted latent demand ($L_t^{\text{served}} = \min(D_t, A_t)$) | Formulated (`ASM-CURTAIL-TRUNC`, `M6` Tobit/HDD, `GAP-UNRESTRICTED-MW`) | Formulated (`GAP-CODEX-latent-demand`, `ASM-CODEX-availability`, explicitly warns of behind-meter & rebound failures) | **Independently corroborated** | Both converge; Codex adds explicit warning against assuming availability independence |
| **Hunt & Bloomfield (2025) daily J&K+Ladakh dataset & XGBoost audit** (`3,955` rows, `55` duplicate dates, `236` missing days, `7` conflicting energy-met dates; `r²` summary `0.652` vs released test `0.632` vs DJF `0.397`) | **Completely missed** | Discovered & reproduced (`CLM-CODEX-served-daily`, `CLM-CODEX-daily-gaps`, `CLM-CODEX-published-vs-outputs`, `DS-CODEX-hunt-release-audit`) | **Newly discovered evidence (Codex)** | `10.1088/2753-3751/adc7bc`, Zenodo `14983362` (CC BY 4.0), GitHub pin `888794c9...`, `independent/verification_results.json` |
| CEA Generation Adequacy v2.0 (Nov 2025, `20,374 MU` req / `20,283 MU` sup / `3,236 MW` peak vs `2,836 MW` met, `ORDENA`) | **Missed** (`cea.nic.in/resource-adequacy-plan/` 404 stopped AGY) | Retrieved & checked (`91 MU` annual diff, `400 MW` peak diff; flags coincidence caveat) | **Newly discovered evidence (Codex)** | `SRC-CODEX-cea-generation` (`cea.nic.in/api/dashboardReports/view-pdf/en/fb88026d...`) |
| J&K-specific heating literature (*Anees et al.* 2024 *e-Prime*, test-room solar air heater + window retrofit `45.69%`) | Verified metadata/abstract (`10.1016/j.prime.2024.100872`) | Not retrieved (only *Mir et al.* 2013 descriptive appraisal) | **Newly discovered evidence (AGY)** | `data/evidence/key_paper_metadata.json` (`SRCH-OA-14`) |
| Cold-climate analogue: Hydro-Québec winter DR baseline study + CC BY-NC 4.0 substation dataset (`64,605` records) | Not covered | Retrieved & scoped (`CAT-CODEX-quebec`, `INV-CODEX-quebec-dr`, `10.3390/en15124441`) | **Newly discovered evidence (Codex)** | `SRC-CODEX-quebec-study`, `SRC-CODEX-quebec-dr` |
| Household DG/inverter backup energy (MU) in Kashmir | Logged `GAP-BACKUP-GEN` (`unrecorded-after-search`, 3 searches) | Flagged qualitatively in `GAP-CODEX-heating-mix` / latent-demand caveat | **Unresolved or insufficiently supported** | No empirical Kashmir MU survey located by either agent |

---

### Domain 3 — Transformer Failure Rates, Causes & Exposure Denominators

| Finding / Evidence | AGY (`b1b3ccf`) | Codex (`7410059`) | Classification | Source Trace & Verification |
|---|---|---|---|---|
| CEA FY 2020–21 DT failure rates: **KPDCL `27.14%`**, **JPDCL `26.00%`** | Verified (`7fe27a7def75`, p.4, rank 24/24 & 23/24; HPSEBL `3.03%`, mean `9.85%`) | Verified (`SRC-CODEX-cea-dt`, PDF p.8, rows 19–21) | **Independently corroborated** | Same underlying CEA FY 2020–21 table via ResearchSquare preprint (AGY) & direct CEA PDF (Codex) |
| REC FY 2021–22 DT failure rates: **KPDCL `28.07%`**, **JPDCL `27.85%`** | **Missed** | Retrieved (`CLM-CODEX-rec-rate`, flags vintage ambiguity vs nearby `"FY-21"` wording) | **Newly discovered evidence (Codex)** | `SRC-CODEX-rec-ratings` (`recindia.nic.in/...co-usri-crsd-report-fy-21-22-dt120423.pdf`, p.32) |
| CAG 2011 former-state FY 2010–11 DT failures: `15,394 / 34,586` (`60.48%` assigned overload) | **Missed** (pilot had 2020 CAG report only) | Retrieved (`CLM-CODEX-historical-cag`, `OBS-CODEX-cag-failure/stock/overload`) | **Newly discovered evidence (Codex)** — **note minor rounding slip** (`44.50%` in prose vs **`44.51%`** true rounding of `44.509339%` in Codex's own JSON) | `SRC-CODEX-cag2011` (`f02eea0539f5...`, tables 1.4.13–1.4.14) |
| KPDCL Winter Handbook `2026–27` (`49,935` summary vs `49,008` div sum; `1,096` buffer; `824` backlog; `ED Kupwara` `3/2,713 = 0.11%`) | Verified (`CLM-KPDCL-WH-DT-MISMATCH`, `DS-KPDCL-STOCK-NOV26`) | **Missed** | **Newly discovered evidence (AGY)** (contains internal `927`-DT contradiction) | `kpdcl_winter_handbook_2026_27` (`84ca46f072ad`, p.5–7) |
| KPDCL FY 2025–26 DT metering: `16,383` comm. / `32,333` unmetered (`T12/T36`, `T10 "34%"`, signed `Q4 p.4`) vs `26,365` / `22,351` (`Annexure XII p.94`) | Found & resolved 3-to-1 (`CLM-Q4-CONFIRMS-DT-16383`, `GAP-KPDCL-ANNEX12-CONFLICT`) | **Missed** | **Genuine contradiction** (internal signed audit; 3-to-1 consensus favors `16,383 / 32,333`) | `5348a851a425` p.94 PNG vs T12/T36 & `ba8f6cae733e` p.4 PNG |
| Exposure denominators, repeat-rewind counting & verified cause codes missing | `ASM-DT-DENOM`, `GAP-DT-CAUSES` | `ASM-CODEX-stock`, `ASM-CODEX-failure-label`, `GAP-CODEX-asset-risk`, `GAP-CODEX-label-periods` | **Independently corroborated** | Neither agent found a serial-level, cause-verified, exposure-denominator public DT dataset |
| JERC SoP 2015 DT replacement SLA (`24h/48h/60h`, `₹150/day`, `≥95%` visually corrected) | Verified (`CLM-SOP-OCR-CORRECTED`) | **Not covered** | **Newly discovered evidence (AGY)** | `jerc_sop_regulations_2015` (`02d2b8c7d39c`, PNGs verified) |
| IIT Jammu–KPDCL/JPDCL `01.11.2021` MoU (`≥15%` DT failure-reduction target) | Verified signing; **0** public 2022–2026 outcomes (`GAP-IITJ-MOU-OUTCOMES`) | **Not covered** | **Newly discovered evidence (AGY)** / **Unresolved** outcomes | `SRCH-WEB-02`, `SRCH-WEB-03` (`403`/`404` on press; zero `iitjammu.ac.in` reports) |

---

### Domain 4 — Existing Mathematical Models & Validation

| Finding / Evidence | AGY (`b1b3ccf`) | Codex (`7410059`) | Classification | Source Trace & Verification |
|---|---|---|---|---|
| **Attanayake & Ratnayake (2023) Weibull DT study (`10.3390/fi15020045`)** | Cited in `M3` **alongside a right-censored likelihood without flagging that the paper excluded right-censored units!** | Caught verbatim: **complete failure-only cases; right-censored units excluded** (`CAT-CODEX-sri-lanka`) | **Methodological disagreement / AGY omission** (confirmed verbatim against AGY's own `d3a2092390da` text!) | `"The data were fitted with complete data and not with incomplete (right censored) data."` |
| **Wani, Ranga, Gupta & Aiswarya (2026, *IEEE TDEI*, `10.1109/tdei.2026.3757810`)** — GRA-AHP-ANN on 730 KPDCL+HPSEB **power** transformers (`97.12%`, abstract-only) | Found & properly bounded (`CLM-WANI-2026-POWER-TX`, `M5`) | **Missed** | **Newly discovered evidence (AGY)** (closed-access; power tx ≠ DT) | `data/evidence/key_paper_metadata.json` |
| **Gao et al. (2016, `10.1049/iet-gtd.2016.0722`)**, **Project FALCON (2014)** & **Alliander `transformer-thermal-model` v0.7.0 (MPL-2.0)** | Missed (AGY used Roslan et al. 2017 `10.3390/en10111843` instead) | Retrieved & documented (`8.15 K` IEC default vs `4.16 K` fitted dynamic error; `CAT-CODEX-gao/falcon/alliander`) | **Newly discovered evidence (Codex)** — complements AGY's `M4` (Roslan et al. 2017) | `SRC-CODEX-gao`, `SRC-CODEX-falcon`, `SRC-CODEX-alliander` |
| **CEA ORDENA (MILP) & PSS/E (AC load flow)** + **JERC Order 06 of 2026 sales CAGR projections** | Not catalogued | Catalogued (`CAT-CODEX-ordena`, `CAT-CODEX-jk-transmission`, `CAT-CODEX-jerc`) | **Newly discovered evidence (Codex)** | `SRC-CODEX-cea-generation/transmission`, `SRC-CODEX-jerc` |
| **South Korea Cox weather-DT (`10848080`) & Additive Weibull (`S0378779626008357`)** (abstract-only) | Not catalogued | Logged honestly as abstract-only (`CAT-CODEX-korea/additive`) | **Newly discovered evidence (Codex)** | Abstract-only; transfer unverified |
| **Digital twin / `cadCAD` premature & unidentifiable today** | Deferred (`ADR-007`, `model_and_framework_catalogue.md`) | Deferred (explicitly omits digital twins; no deployed twin evidenced) | **Independently corroborated** | Both reject premature simulation complexity |

---

### Domain 5 — Departmental Monitoring & Modelling Systems

| Finding / Evidence | AGY (`b1b3ccf`) | Codex (`7410059`) | Classification | Source Trace & Verification |
|---|---|---|---|---|
| **KPDCL `p.61` SCADA/RT-DAS/AMR/HES counts (`315` AMR 11 kV feeders, `400` SCADA/RT-DAS feeders, `>250k` smart meters via HES→MDM)** | **Missed** (even though AGY held both PDFs locally!) | Extracted from `fe368cc566b3` FY 2024–25 `"Unverified"` audit (`CLM-CODEX-utility-coverage`) | **Independently corroborated — *AND* stale copy-paste exposed!** | Re-verified in review: **identical sentence appears verbatim in signed FY 2025–26 audit `5348a851a425`**, contradicting its own Table 12 (`683,046` LT smart/prepaid meters)! |
| **KPDCL FY 2025–26 Oct 2025 field audit: *"very few DT meters are functional. No monitoring of DT meters is in place."*** | Found verbatim (`CLM-KPDCL-DT-METER-NONFUNC`) | Missed (used FY 2024–25 PDF only) | **Newly discovered evidence (AGY)** — tempers optimistic hardware counts! | `5348a851a425` |
| **JPDCL Oct 2026 SAIFI/SAIDI unnormalized defect** | Spot-checked 1 feeder (`LAKHRI`: `2,872×`, `CLM-JPDCL-SAIFI-BUG`) | **Fleet-wide proof across all `1,301` nonzero rows** (integer factor `1.0` to `5,792.0`, 100% match!) | **Independently corroborated** (Codex's check is strictly stronger!) | `8ba0f55460c5` (shared SHA-256!) |
| **Bemina Srinagar R-APDRP (`₹79.26 cr`, GE T&D, Dec 2019; ISO/IEC 27001 Oct 2024) & RDSS smart meters (`RS Q.4148`: `13.39L` all schemes / `6.8L` RDSS; Nov 2026 press LS reply: `12.84L`)** | Documented (`CLM-SMART-METER-TEMPORAL-SCOPE`, `GAP-SCADA-OPERATIONAL-COVERAGE`) | Documented JPDCL Nov 2024 Cloud ERP RFP (`tcil.net.in`) & NFMS 2024 PIB launch (`DEP-CODEX-nfms`, `DEP-CODEX-jpdcl-erp`) | **Apparent contradiction / scope complement** (`250k` stale audit prose vs `683k` FY25-26 table vs `13.39L` all-UT all-schemes Mar-26 vs `12.84L` Nov-26 LS press) | `sansad_rs_au4148_rdss_jk`, `5348a851a425`, `SRC-CODEX-tcil`, `SRC-CODEX-nfms` |

---

### Domain 6 — Data Availability & Parameter Identifiability

- **Independently corroborated:** Both investigations prove that **aggregate accounting totals exist**, while **asset-to-feeder effective-dated IDs, serial-level exposure/non-failed DT histories, verified failure causes, and uncurtailed hourly MW demand are absent from public records**, making DT survival hazards, thermal viscosity models, and digital twins **currently unidentifiable** without utility data releases or instrumented pilots.
- **Key nuance (Apparent contradiction resolved):** Both agents show J&K actually has *more* public artifacts than naive keyword searches find (`Hunt` Zenodo `2013–2024` daily data found by Codex; `Q1–Q4` scanned division-level sheets found by AGY), yet **neither** resolves the missing asset/exposure/unrestricted-MW joins.

---

### Domain 7 — Scientifically Tractable & Commercially Relevant Opportunities

| Rank | AGY (`research_opportunities_shortlist.md`) | Codex (`opportunities.jsonl`) | Alignment |
|---:|---|---|---|
| **1** | BEE 2026 Audit & Reconciliation Engine (`2–4 wk` MVP, High B2G/B2B feasibility) | Utility data reconciliation & reliability reporting (`OPP-CODEX-data-quality`) | **Identical Rank #1** |
| **2** | Winter DT Failure Queue & Buffer Staging | Cold-weather feeder peak & overload watch (`OPP-CODEX-winter-ops`) | **Methodological disagreement** on sequencing (spares vs watch forecast) |
| **3** | Cold-Ambient DT Thermal-Aging Pilot (`10–20` DTs) | Targeted DT thermal characterisation & refit (`OPP-CODEX-thermal`) | **Identical Rank #3** |
| **4** | Smart-Meter Staggered DiD Evaluation | Recurrent-event reliability & restoration stock planning (`OPP-CODEX-spares`) | Complementary (Codex splits spares #4; AGY includes RDSS DiD causal eval #4) |
| **5** | Curtailed Winter Demand (Tobit/HDD) | Winter heating load & flex verification (`OPP-CODEX-heating-flex`) | Complementary |

> **Commercial sizing disagreement (`Methodological disagreement`):** AGY gave an illustrative order-of-magnitude saving (`~₹1.0–1.3 cr/winter month` assuming 5% avoided of `1,043` Nov 2024 press-reported failures at `₹2.0–2.5 lakh/DT`). Codex explicitly refused to estimate savings (*"no target error or savings assumed"*). AGY's figure should be clearly downgraded to **unverified press-based sensitivity illustration** until primary workshop cost ledgers are obtained.

---

## 4. Rigorous Self-Critique & Mutual Methodological Critique

### 4.1 Critiques of **AGY (`investigation-v2`, `b1b3ccf`)**
1. **Missed high-value primary & peer-reviewed sources:** Missed *Hunt & Bloomfield (2025)* + Zenodo CC-BY daily data, *CEA Generation Adequacy v2.0 (ORDENA)*, *CEA J&K Transmission Adequacy (PSS/E)* (stopped at a 404 URL instead of hitting CEA's `api/dashboardReports` endpoint), *REC FY 2021–22*, *CAG 2011*, *Gao et al. (2016)*, *Alliander v0.7.0*, *Project FALCON*, and *Hydro-Québec DR*.
2. **Missed internal evidence inside its own PDFs:** Had `fe368cc566b3` and `5348a851a425` locally on disk yet failed to extract **`p.61` (`315` AMR, `400` SCADA/RT-DAS, `>250k` HES→MDM)**, leaning instead on secondary press coverage for Bemina SCADA status.
3. **Critical model-critique omission in `M3`:** Cited *Attanayake & Ratnayake (2023)* in `model_and_framework_catalogue.md` next to a right-censored likelihood without flagging that the paper **explicitly excluded right-censored surviving DTs**.
4. **Under-powered JPDCL check:** Spot-checked only 1 feeder (`LAKHRI`, `2,872×`), whereas Codex verified all `1,301` nonzero rows (`1.0×` to `5,792.0×`).
5. **Retrieval multi-doc gap (`UQ-10`) & conflict-detector key gap (`UQ-11`):** Held-out `multi_doc_all_required@5 = 0.25` (page-level BM25 packing) and exact `(entity_ref, metric)` grouping in `independent_verify.py` misses renamed-metric contradictions.
6. **Illustrative commercial math from press source:** `₹1.0–1.3 cr/winter month` estimate relies on secondary press figures (`1,043` failures, `₹2.0–2.5 lakh/DT`) rather than audited workshop ledgers.
7. **Over-broad initial OpenAlex queries (`SRCH-OA-03..10`):** Unparenthesized `OR` filters created millions of noise hits before correction in `SRCH-OA-13..20`.

### 4.2 Critiques of **Codex (`independent-research`, `7410059`)**
1. **Major domain blind spot — zero AT&C methodology coverage:** Did not examine CEA `02.06.2017` vs `30.06.2023`, `Min(F, 100%)`, BEE `30.11.2026` Gazette, or MoP RS Q.4148 (`38.47%` vs `33.65%`) — leaving **Domain 1** completely blank.
2. **Stale audit vintage:** Relied on KPDCL's `"Unverified"` FY 2024–25 draft (`fe368cc566b3`) instead of the **signed FY 2025–26 audit (`5348a851a425`)** and **Q1–Q4 scanned PDFs**, missing the `9,982`-DT Annexure XII conflict, `±678.92 MU` T22/T23 mismatch, `±243.21 MU` T25/T38 mismatch, `0%/5%/98.68%` imputed voltage-wise losses, and the `"very few DT meters are functional"` Oct 2025 field finding!
3. **Missed key J&K operational & academic artifacts:** Missed *KPDCL Winter Handbook `2026–27`*, *JERC SoP 2015*, *Wani et al. (2026, IEEE TDEI, 730 KPDCL+HPSEB power transformers)*, *IIT Jammu Nov 2021 MoU*, *MoP RS Q.4148*, *KPDCL MoP Q4 subsidy share (`58.10%`)*, and *IUST 2024*.
4. **Minor rounding slip:** `LITERATURE_REVIEW.md` and `CLM-CODEX-historical-cag` state `44.50%` for `15,394 / 34,586`, truncating `44.509339%` (true rounded value: **`44.51%`**, matching Codex's own `verification_results.json`).
5. **Opaque batched search provenance:** `Q-CODEX-s01..s04` combine 24–32 queries into 4 aggregated batches (`reported_total: null`, no query-to-result mapping), reducing exact screening reproducibility.
6. **Stale prose risk in `CLM-CODEX-utility-coverage`:** Accepted `>250,000` consumer smart meters from `p.61` without cross-checking `fe368cc566b3`'s own Table 12 (`69,400 + 307,719 = 377,119`!) — exact same audit copy-paste defect later repeated in FY 2025–26 (`683,046`)!
7. **No formal retrieval/abstention evaluation harness:** Focused on source reproduction (`checks.py --reproduce`), without testing automated query/abstention accuracy on unseen questions.

---

## 5. Unresolved Disagreement Register (Do Not Silently Reconcile)

| ID | Topic | AGY Position (`b1b3ccf`) | Codex Position (`7410059`) | Evidence Needed to Adjudicate |
|---|---|---|---|---|
| `UD-01` | **AT&C cap rule post-FY 2023–24** | CEA `30.06.2023` mandates uncapped; MoP RS Q.4148 (`38.47%`) conflicts with KPDCL audited (`33.65%`); keep dual specs | Not examined | Written MoP/PFC RDSS reconciliation (`Draft D`) |
| `UD-02` | **KPDCL live smart-meter / SCADA count** | FY25-26 Table 12 (`683,046` LT smart/prepaid); Oct 2025 field audit: *"very few DT meters functional"*; RS Q.4148 `13.39L` all-UT | Audit `p.61`: `>250k` smart meters HES→MDM, `315` AMR, `400` SCADA/RT-DAS (stale copy-paste across FY24-25 & FY25-26!) | Monthly AMISP/MDM uptime & live-telemetry export by feeder (`EXPERT-CODEX-ami` / AGY §1.3) |
| `UD-03` | **Commercial benefit quantification** | Provides illustrative press-based estimate (`₹1.0–1.3 cr/winter mo` at 5% avoided) | Explicitly declines savings estimates prior to primary cost data | Audited Pampore workshop repair cost per DT & failure class |
| `UD-04` | **Opportunity #2 ordering & scope** | DT failure queue & buffer staging (#2); RDSS smart-meter DiD (#4) | Shadow winter peak/overload watch (#2); spares/repair stock (#4) | Human stakeholder priority + whichever custodian releases data first (Pampore vs SLDC) |
| `UD-05` | **DT failure-rate trend** (`2010–11` → `2020–21` → `2021–22`) | Only cited CEA FY20-21 (`27.14%` / `26.00%`) | Added CAG 2011 (`44.51%`, former state) & REC FY21-22 (`28.07%` / `27.85%`); warns against trend claims | Denominator/vintage/repeat-repair definitions from CEA, REC, KPDCL, JPDCL |
| `UD-06` | **External analogue for DT thermal pilot** | Roslan et al. (2017) nonlinear oil-viscosity ODE (`M4`) | Gao et al. (2016) + Alliander `transformer-thermal-model` v0.7.0 (`IEC 60076-7`) | Head-to-head benchmark once 1-winter Kashmir instrumented DT trace is collected |
| `UD-07` | **Hunt & Bloomfield `r²` artifact mismatch** | Not examined | `0.6521` (notebook summary) vs `0.6325` (released test CSV) / `0.3971` (DJF subset) | Author crosswalk + Grid-India PDF audit of 55 duplicate / 7 conflicting dates |

---

## 6. Recommended Unified Research Direction (For Human Approval)

> **Do NOT merge `investigation-v2` and `independent-research` automatically.** Approve the following **staged integration & next-phase plan** after reviewing this document:

1. **Stage 1 — Adjudicated Unified Evidence Store (`main` PR after approval, ~1 day):**
   - Start from AGY's Architecture B infrastructure (`scripts/`, `tests/`, `verify_evidence.py`, dual AT&C specs, `redistribution_policy` gate).
   - **Ingest Codex's newly discovered primary & verified artifacts** (`Hunt & Bloomfield` Zenodo audit, `CEA ORDENA` & `PSS/E`, `REC FY21-22`, `CAG 2011` rounded to `44.51%`, `Gao et al. 2016`, `Alliander v0.7.0`, `Project FALCON`, `Hydro-Québec DR`, `JPDCL TCIL RFP` scope, `NFMS PIB`, **and** Codex's `1,301`-row JPDCL SAIFI/SAIDI check).
   - **Apply self-corrections to AGY:** update `M3` (`Attanayake & Ratnayake 2023`) to explicitly flag excluded right-censoring; add `p.61` stale copy-paste claim (`>250k` vs `377k` FY24-25 / `683k` FY25-26); downgrade press-based `₹1.0–1.3 cr` commercial figure to unverified sensitivity note; add optional `canonical_metric` to conflict detector.
2. **Stage 2 — Execute Zero-External-Wait Quick Wins (1–2 weeks):**
   - **Track A (Opportunity #1 — Immediate MVP):** Build the **BEE `30.11.2026` Statutory Energy-Audit & Reliability Reconciliation Validator** combining AGY's dual AT&C / T22–T23–T25–T38 / `0%–5%` imputed-norm detectors with Codex's **1,301-row JPDCL SAIFI/SAIDI numerator detector** and **Hunt duplicate-date auditor**.
   - **Track B (Public Daily Baseline):** Crosswalk Hunt's `55` duplicate / `7` conflicting dates against Grid-India daily archives and run a **true held-out-winter** baseline (rolling-origin winter split + calendar/ERA5-Land) — explicitly labelling it *supplied energy for J&K+Ladakh*, never *unrestricted Kashmir MW*.
3. **Stage 3 — Approve Targeted Outreach / RTI Package (Human Gate):**
   - Combine AGY's Drafts A–D (`technical_expert_questions.md`) with Codex's `expert_questions.jsonl` (`EXPERT-CODEX-authors` for Hunt, `EXPERT-CODEX-benchmarks` for CEA/REC, `EXPERT-CODEX-asset` for serial IDs) into one non-duplicative package. **Do not send until explicitly approved.**
4. **Stage 4 — Contingent Empirical Modelling (Post-Data-Access Only):**
   - **If Pampore workshop logs arrive:** Run recurrent-event hazard + buffer-staging queue (comparing `ED Kupwara` vs `ED Shopian`).
   - **If 10–20 DTs are instrumented:** Benchmark **Alliander IEC 60076-7 (Codex)** head-to-head against **viscosity-adjusted nonlinear top-oil ODE (AGY/Roslan 2017)** over post-curtailment rebound spikes.
   - **Defer** full digital twins / `cadCAD` / `GridLAB-D` until Stages 1–3 resolve asset IDs, live meter uptime, and uncurtailed demand.
