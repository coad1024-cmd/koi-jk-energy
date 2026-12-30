# Comparative evidence matrix

Frozen AGY `b1b3ccf90f4d982c6eb870d38ec99cb5167adf2d` and frozen Codex `7410059d3ff96d7b58cb79513648f6f5a01279e1`. Each row receives one primary classification. Independently corroborated includes a fresh check of the same source, which provides independent transcription or arithmetic and leaves source lineage shared. Newly discovered evidence refers to something surfaced by one investigation or during this review. An apparent contradiction has an unresolved scope, definition, vintage or method difference. Genuine contradiction means conflicting values or formula use within the same stated reporting scope. Methodological disagreement concerns the suitability or specification of an inference. Unresolved means the available evidence does not pass the stated test.

The prefixes `A:` and `C:` identify original sources in the frozen AGY acquisition manifest and the frozen Codex source register. `R:` identifies [additional sources reviewed here](review_sources.json). The machine-readable matrix carries stable evidence/model IDs. Short report references are to the respective frozen Git objects. [Frozen AGY files](https://github.com/coad1024-cmd/koi-jk-energy/tree/b1b3ccf90f4d982c6eb870d38ec99cb5167adf2d) · [Frozen Codex files](https://github.com/coad1024-cmd/koi-jk-energy/tree/7410059d3ff96d7b58cb79513648f6f5a01279e1) · [Recomputed checks](verification_results.json)

## AT&C

**ATC-01 · Independently corroborated. CEA removed the collection-efficiency cap for FY 2023–24 onward.**

The formal accounting change is documented in the circular. It does not establish which specification every downstream reporting pipeline used. Preserve the effective fiscal year and the actual numerator treatment, including in-year receipts of tariff subsidy arrears.

A:cea_atc_methodology_pdf p. 1 and amended annex · R:CEA-FORM. AGY IDs `CLM-CEA-ATC-SHIFT-2023`, `OBS-CEA-ATC-REV-DATE`, `MOD-ATC-01-CAPPED`, `MOD-ATC-01-UNCAPPED`. Verification `atc`.

**ATC-02 · Methodological disagreement. The frozen AGY implementation defaults to a capped display even after the rule change.**

AGY check_atc_identity returns both variants but defaults cap_collection_efficiency=True and can use a simple receipt/billing ratio or a reported efficiency. It verifies conditional arithmetic rather than ledger-level implementation of F+G−I. Specify source rule, period and ledger boundary at each lookup. A fixed 0.5 pp tolerance can mask smaller cap effects.

A:cea_atc_methodology_pdf p. 1 and amended annex. AGY IDs `MOD-ATC-01-CAPPED`, `MOD-ATC-01-UNCAPPED`, `ASM-ATC-CAP`. Verification `atc`.

**ATC-03 · Genuine contradiction. KPDCL published values disagree with its printed capped formula when collection efficiency exceeds 100%.**

The printed series is 53.35%, 40.65%, 33.65% against capped reconstructions of 59.59%, 51.98%, 38.47%. Uncapped arithmetic matches within display precision. The 2022–23 value predates the stated effective year, so preserve it as reported and as a separately calculated historical variant. An authorized restatement has not been shown.

A:kpdcl_audit_fy22_23 p. 8 · A:kpdcl_audit_fy23_24 p. 8 and historical table · A:kpdcl_audit_fy24_25_unverified pp. 8, 34 · C:SRC-CODEX-kpdcl-audit. AGY IDs `CLM-KPDCL-FY202223-ATCBAD`, `CLM-KPDCL-FY202324-ATCBAD`, `CLM-KPDCL-FY202425-ATCBAD`, `MOD-ATC-01-CAPPED`, `MOD-ATC-01-UNCAPPED`. Verification `atc`.

**ATC-04 · Apparent contradiction. KPDCL FY 2024–25 AT&C is 38.47% in the parliamentary answer and 33.65% in the utility audit.**

The difference is 4.82 percentage points. It is consistent with the cap applied to the audit's inputs, but the parliamentary answer cites the utility submission and states no formula. Alternative ledger definitions remain possible. The November audit P&L or a single year-end collection-rate field cannot verify the source submission.

A:sansad_rs_au4148_rdss_jk p. 2 · A:kpdcl_audit_fy24_25_unverified Table 23 · A:cea_atc_methodology_pdf. AGY IDs `CLM-MOP-RS4148-CONFLICT`, `GAP-CEA-ATC-PARL-CONFLICT`, `OBS-MOP-RS4148-KPDCL-ATC2425`. Codex IDs `SRC-CODEX-kpdcl-audit`. Verification `atc`.

**ATC-05 · Newly discovered evidence. JPDCL FY 2021–22 supplies a second historical series discrepancy that capping cannot explain on the audited inputs.**

The audit gives 43.26% and the MoP answer gives 49.81%. The audit's collection efficiency is 90.78%, so its capped and uncapped calculations are the same. Investigate the return's data vintage and billing/collection coverage before benchmarking declines.

A:jpdcl_audit_fy21_22 Table 1 p. 8 · A:sansad_rs_au4148_rdss_jk p. 2. AGY IDs `OBS-JPDCL-FY202122-NETIN`, `OBS-JPDCL-FY202122-BILLED`, `OBS-JPDCL-FY202122-COLL`, `OBS-JPDCL-FY202122-PATC`. Verification `atc`.

**ATC-06 · Genuine contradiction. KPDCL's FY 2024–25 Table 23 annual net input and FY 2025–26 Tables 22/23 purchase inputs do not reconcile at their stated scopes.**

FY 2024–25 quarterly net input adds to 10,725.35 MU, 30.15 MU above annual. FY 2025–26 Table 23 June-quarter and December-quarter purchases differ from Table 22 monthly rollups by +387.00 and −678.92 MU respectively. Quarterly purchases total 59.49 MU below its annual entry. Distinct signed filings may share a workbook, so concordance within that lineage does not resolve the discrepancy. Preserve exceptional/embedded adjustments explicitly.

A:kpdcl_audit_fy24_25_unverified p. 34 · A:kpdcl_audit_fy25_26_signed pp. 33–34. AGY IDs `CLM-FY2425-QSUM-DIFF`, `CLM-KPDCL-T22-T23-MISMATCH`, `OBS-KPDCL-FY2425-QSUM`, `DS-KPDCL-MONTHLY-FY2526`. Codex IDs `SRC-CODEX-kpdcl-audit`. Verification `reconciliations`.

**ATC-07 · Genuine contradiction. KPDCL FY 2025–26 circle allocation conflicts within the same annual audit.**

Circle-1st values differ by 243.21 MU while both tables sum to 10,783.80 MU. A matching grand total does not establish a correct allocation. Require the dated circle mapping and reconciliation workbook before fitting circle-level losses.

A:kpdcl_audit_fy25_26_signed Tables 25 and 38 · Circle-1st and Total rows. AGY IDs `CLM-KPDCL-T25-T38-MISMATCH`, `OBS-KPDCL-T25-C1-IN`, `OBS-KPDCL-T38-C1-IN`. Verification `reconciliations`.

**ATC-08 · Apparent contradiction. The March 2026 net input exceeds the purchase column in the same monthly table.**

Net input exceeds the displayed purchase field by 85.06 MU. The sign alone cannot diagnose negative physical losses or a transcription error. Establish treatment of trading, banking, embedded energy and allocation timing in the monthly workbook.

A:kpdcl_audit_fy25_26_signed Table 22 p. 33. AGY IDs `CLM-MAR26-ANOMALY`, `OBS-KPDCL-M-Mar26-PUR`, `OBS-KPDCL-M-Mar26-IN`. Verification `reconciliations`.

**ATC-09 · Independently corroborated. The KPDCL voltage split is an allocation in the reported tables and cannot calibrate measured voltage-level losses.**

The rounded 11 kV cells follow a flat 5% of sales and put about 98.68% of the residual in LT, while the annual voltage table is blank. This arithmetic supports an imputation hypothesis rather than a measured LT loss share. Q4 division arithmetic also supports uncapped calculations at the displayed precision. The separate subsidy annex is forecast-labelled.

A:kpdcl_q1_fy25_26_audit p. 6 · A:kpdcl_q2_fy25_26_audit and A:kpdcl_q3_fy25_26_audit image tables · A:kpdcl_q4_fy25_26_audit pp. 3–5 · A:kpdcl_audit_fy25_26_signed Table 24. AGY IDs `CLM-QTR-VOLTAGE-IMPUTED-5PCT`, `GAP-VOLT-LOSS`, `OBS-KPDCL-Q1-11KV-LOSS`, `CLM-Q4-DIV-UNCAPPED-ATC`. Codex IDs `SRC-CODEX-kpdcl-audit`. Verification `voltage`.

**ATC-10 · Independently corroborated. The KPDCL MoP pro forma reports substantial subsidies and grants for its Q4 column.**

117,001.65 lakh divided by 201,379.63 lakh is 58.10%. Carry the label Q4 and the precise subsidy-booked basis. Neither the share nor receipt of cash for each item should be generalized to a full-year series without confirming whether the pro forma is quarter-only or cumulative.

A:kpdcl_mop_q4_fy25_26 p. 1 Table 1. AGY IDs `CLM-SUBSIDY-SHARE-2526`, `OBS-KPDCL-MOP-SUBS`, `OBS-KPDCL-MOP-TOTREV`. Verification `reconciliations`.

**ATC-11 · Independently corroborated. JERC's approved revenue gaps are estimates at the existing tariff, with a different basis than realized cash or losses.**

FY 2026–27 order lists Rs. 1,779.99 crore for KPDCL and Rs. 1,142.85 crore for JPDCL at existing tariff, versus the FY 2025–26 order's Rs. 1,200.54 crore and Rs. 287.19 crore. The scenario basis belongs in the data keys. These amounts do not establish realized deficits or the return on individual interventions.

A:jerc_tariff_order_fy26_27 executive summary · A:jpdcl_tariff_order_fy25_26 p. 6 · C:SRC-CODEX-jerc and C:SRC-CODEX-jerc-2025. AGY IDs `DS-JERC-ARR-FY2527`. Codex IDs `SRC-CODEX-jerc`, `SRC-CODEX-jerc-2025`. Verification `sources`.

## Winter demand

**DEM-01 · Independently corroborated. Kashmir's winter rise and Jammu's warm-season peak are supported directionally by separate documents.**

KPDCL July–December net input grew 77.90%. Billed energy grew 20.85%. CEA's system study describes coincident demand (MW). AGY's tables describe monthly energy (MU). The reports give complementary aggregation levels, may share operator provenance, and support no common quantitative peak amplitude.

A:kpdcl_audit_fy25_26_signed Table 22 · A:jpdcl_audit_fy21_22 p. 19 and monthly table · C:SRC-CODEX-cea-transmission §§2.1–2.2 · C:SRC-CODEX-cea-generation §3.2. AGY IDs `CLM-WINTER-SURGE`, `DS-KPDCL-MONTHLY-FY2526`. Codex IDs `CLM-CODEX-seasonal-peak`, `CAT-CODEX-jk-transmission`. Verification `winter`.

**DEM-02 · Newly discovered evidence. The frozen AGY review calls the JPDCL August/November 766.69 and 541.67 MU pair net input. The raw audit labels them SLDC purchases.**

The same rows list Energy Input of 769.5 and 536.5 MU. Direction is preserved, but observables and magnitudes differ. This text-level classification error must be corrected in any unified dataset.

A:jpdcl_audit_fy21_22 §3.3 discussion and monthly SLDC/Energy Input table. Codex IDs `CLM-CODEX-seasonal-peak`. Verification `winter`.

**DEM-03 · Newly discovered evidence. Hunt and Bloomfield provide a peer-reviewed daily weather model for combined J&K and Ladakh.**

This qualifies the survey-heavy description of J&K research. The target is reported grid energy supplied, adjusted in mean and variance. SHAP and cold-weather associations do not recover latent heating demand, response to restoration, or feeder-hour peak distributions.

C:SRC-CODEX-hunt §§2.1.4, 2.2–2.3, 3.1–3.2, fig. 7, appendix A · C:SRC-CODEX-hunt-data. AGY IDs `GAP-UNRESTRICTED-MW`, `ASM-CURTAIL-TRUNC`. Codex IDs `CLM-CODEX-served-daily`, `CLM-CODEX-predictors`, `CAT-CODEX-hunt`. Verification `hunt`.

**DEM-04 · Independently corroborated. The Hunt public release has repeated/conflicting dates and calendar gaps.**

Re-downloaded three archived CSVs with digest checks. Each contains 3,955 rows, 3,900 dates, 55 repeated dates and 236 absent calendar dates. The J&K value conflicts on seven energy-met, seven peak-met and five peak-unmet repeated dates. Inferring data were missing at random or treating peak-unmet zeros as proof of no shortage is unsupported.

C:SRC-CODEX-hunt-data v1.0, corrected daily met/peak files. Codex IDs `CLM-CODEX-daily-gaps`, `DS-CODEX-hunt-release-audit`, `GAP-CODEX-release-calendar`. Verification `hunt`.

**DEM-05 · Apparent contradiction. The Hunt figure-summary metric and the paired release prediction file give different scores for the same state label.**

Verified the summary CSV's R Value of 0.807524, whose square reproduces 0.652095. The date-aligned prediction file and test flags give r² 0.632451, and the 134 DJF test rows give 0.397102. Distinct predictions, split versions or preprocessing may be involved. The DJF subset came from random-day tests, so it does not validate a held-out cold winter. The coefficient of determination and squared correlation are recorded separately.

C:SRC-CODEX-hunt-code pinned outputs/model_results_xg.csv, predictions and split flags · C:SRC-CODEX-hunt Figure 2. Codex IDs `CLM-CODEX-published-vs-outputs`, `GAP-CODEX-forecast-validation`, `CAT-CODEX-hunt`. Verification `hunt`.

**DEM-06 · Methodological disagreement. AGY's M6 observation equation and censored likelihood use different scales; Codex's simple minimum relation is only a stylized observation model.**

For a positive known multiplier a=1−c with Y=a min(D,S), the observed censoring point is aS and the latent threshold in the tail probability is S=Y/a. An uncensored observation also must be transformed. Zero availability or unknown a gives weak or no information. A curtailment flag or one winter of readings does not guarantee identification. See formal critique.

AGY reports/model_and_framework_catalogue.md M6 · Codex independent/LITERATURE_REVIEW.md data requirements · C:SRC-CODEX-cea-generation §§3.2 and 5. AGY IDs `ASM-CURTAIL-TRUNC`, `GAP-UNRESTRICTED-MW`. Codex IDs `ASM-CODEX-availability`, `GAP-CODEX-latent-demand`. Verification `identification`.

**DEM-07 · Unresolved or insufficiently supported. Neither corpus identifies a public locally validated feeder-hour model of unrestricted winter demand or its heating elasticity.**

Monthly supplied energy and regional maximum measures with unknown timing cannot identify latent hourly peaks. The CEA annual table's 400 MW difference in published peaks is not independently verified as a coincident interval shortfall. A localized literature gap is a bounded search outcome rather than an institutional nonexistence claim.

C:SRC-CODEX-hunt · C:SRC-CODEX-cea-generation Table 5 · C:SRC-CODEX-jerc §§4.15 and 5.46–5.49. AGY IDs `GAP-UNRESTRICTED-MW`, `GAP-BACKUP-GEN`. Codex IDs `GAP-CODEX-latent-demand`, `GAP-CODEX-heating-mix`. Verification `winter`.

**DEM-08 · Newly discovered evidence. An IUST experimental space-heating study and Québec winter load baselines add distinct local and analog evidence.**

The Kashmir study tests a room heating and retrofit design with a study-scope energy reduction. It is not metered population demand. The Québec study tested hourly pseudo-events in 1,178 screened homes and found some adjusted averages comparable to weather regressions. The separate substation dataset is noncommercial. Compare approaches. Neither supplies a Kashmir population response parameter.

A:oa_iust_kashmir_heating_2024 author abstract · C:SRC-CODEX-quebec-study §§2–5 · C:SRC-CODEX-quebec-dr API metadata. Codex IDs `CAT-CODEX-quebec`, `INV-CODEX-quebec-dr`, `GAP-CODEX-heating-mix`. Verification `sources`.

## Transformer failures

**DT-01 · Independently corroborated. The two reviews recover high FY 2020–21 DT failure percentages for KPDCL and JPDCL.**

CEA's original 24-utility table gives KPDCL 27.14%, JPDCL 26.00% and unweighted mean 9.8521%. The preprint reproduces the same underlying table. This is source-lineage corroboration and not a census or independent validation of each utility's numerator.

C:SRC-CODEX-cea-dt PDF p. 8 rows 19–21 · A:researchsquare_india_dt_benchmark_2026 p. 4. AGY IDs `DS-INDIA-DT-BENCH-FY2021`, `ASM-DT-DENOM`. Codex IDs `CLM-CODEX-cea-rate`. Verification `failure`.

**DT-02 · Newly discovered evidence. The historical CAG audit supplies counts and administrative overload attribution, while REC gives a second benchmark vintage.**

CAG covers 27 of 31 former-state divisions. 15,394/34,586 gives 44.5093%, or 44.51% at two decimals, while the CAG displays 44.50%. Codex prose wrongly calls the display an exact recomputation. The 9,310 overload assignments are 60.4781% of those historical reports. REC's FY 2021–22 edition lists KPDCL 28.07% and JPDCL 27.85%, but its narrative also mentions FY-21 for some comparisons. No pooled trend, modern cause risk or winter fraction follows.

C:SRC-CODEX-cag2011 printed p. 106 Tables 1.4.13–1.4.14 · C:SRC-CODEX-rec-ratings §2.2.1(c). AGY IDs `GAP-DT-CAUSES`, `MOD-DT-01`. Codex IDs `CLM-CODEX-historical-cag`, `CLM-CODEX-rec-rate`, `OBS-CODEX-cag-failure`, `OBS-CODEX-cag-stock`, `OBS-CODEX-cag-overload`, `GAP-CODEX-label-periods`. Verification `failure`.

**DT-03 · Unresolved or insufficiently supported. Overload and cold restoration effects as drivers of current DT failures remain plausible hypotheses.**

Historical administrative cause labels and current press incident counts are distinct from independently adjudicated cause-specific exposure. Cold can reduce hot-spot temperature at constant loading, but outages, current surge, moisture, protection and asset quality can change realized risk. Collect outcomes and nonfailed comparisons before causal attribution.

C:SRC-CODEX-cag2011 Table 1.4.14 · C:SRC-CODEX-gao Table 8 · A:press_kashmirlife_dt50_winter. AGY IDs `GAP-DT-CAUSES`, `ASM-DT-DENOM`. Codex IDs `GAP-CODEX-asset-risk`, `GAP-CODEX-causal-link`, `ASM-CODEX-failure-label`. Verification `sources`.

**DT-04 · Apparent contradiction. Installed DT counts vary across annual and preparedness snapshots and within the handbook.**

48,716 is a different period than the handbook's 49,935, so +1,219 cannot be read as verified net fleet growth. The handbook division summation is 49,008, 927 below its summary. Coverage/exclusions have not been authoritatively reconciled. Preserve both denominators.

A:kpdcl_audit_fy25_26_signed Table 12 · A:kpdcl_winter_handbook_2026_27 pp. 2, 5–7. AGY IDs `CLM-DT-ASSET-DIFF`, `CLM-KPDCL-WH-DT-MISMATCH`, `OBS-KPDCL-DT-AUDIT-26`, `OBS-KPDCL-DT-HB-26`, `OBS-KPDCL-HB-DIVSUM-DT`, `DS-KPDCL-WINTER-STOCK-2026`. Codex IDs `GAP-CODEX-asset-risk`. Verification `reconciliations`.

**DT-05 · Independently corroborated. The handbook records 1,096 buffer units and 824 units listed for repair.**

These are planning snapshots. Installed failure, workshop intake, repair completion, approved stock issue and field restoration are different transitions. Prioritize event timestamps, backlog opening/closing and returns and usable stock by rating to validate any queue model.

A:kpdcl_winter_handbook_2026_27 buffer-stock and repair tables. AGY IDs `DS-KPDCL-WINTER-STOCK-2026`, `MOD-DT-01`. Codex IDs `OPP-CODEX-spares`. Verification `sources`.

**DT-06 · Methodological disagreement. Event-per-stock, probability of first damage, recurring workshop jobs and incidence per asset-time are separate estimands.**

Use in-service asset-days and stable serial/site identifiers. A year-end stock ratio need not be bounded by 100% when sites or assets fail repeatedly. Weibull with censoring must include left truncation and repair/replacement transitions if present. Five hundred assets or even a larger fleet does not establish usable event counts, variation, positivity or informative exit correction.

AGY reports/model_and_framework_catalogue.md M2–M3 · A:oa_weibull_dt_2023 §3.3 · C:SRC-CODEX-cag2011. AGY IDs `MOD-DT-01`, `ASM-DT-DENOM`, `GAP-DT-CAUSES`. Codex IDs `GAP-CODEX-asset-risk`, `GAP-CODEX-label-periods`, `CAT-CODEX-sri-lanka`. Verification `identification`.

**DT-07 · Newly discovered evidence. The applicable J&K/Ladakh 2023 performance regulation supersedes the 2015 template as a local planning baseline.**

The local 2023 text sets failed-DT replacement at 24/48/96 h and temporary supply at 6/12/24 h for urban/rural/remote. Its Schedule II has different aggregate criteria and Schedule III uses Rs. 30 or Rs. 15 per day according to affected-event category. Do not use 60 h or Rs. 150/day as the current local parameters. Verify subsequent orders and applicability before any compliance or optimization claim.

R:JERC-SOP-2023 Schedule I item 6, Schedule II item 4, Schedule III item 6 · R:JERC-SOP-2026 amendments to Schedule II Reg. 19–21. AGY IDs `CLM-SOP-OCR-CORRECTED`, `OBS-JERC-SOP-DT-REMOTE`, `OBS-JERC-SOP-DT-PEN`, `MOD-DT-01`. Verification `regulatory`.

## Models and validation

**MOD-01 · Newly discovered evidence. CEA uses ORDENA generation resource adequacy and PSS/E transmission models, while JERC uses subscriber/category sales projections.**

Reasons, costs and reserve constraints in the mixed-integer ORDENA and Monte Carlo planning run are documented. PSS/E addresses transmission cases and contingencies and the sales forecast is a different annual model. Their results do not establish feeder deployment, hourly forecast accuracy, or low-voltage failure prediction.

C:SRC-CODEX-cea-generation §§4.1–7 · C:SRC-CODEX-cea-transmission §2.1 · C:SRC-CODEX-cea-ladakh · C:SRC-CODEX-jerc §§4.15, 5.46–5.49. AGY IDs `GAP-UNRESTRICTED-MW`. Codex IDs `CLM-CODEX-model-uses`, `CLM-CODEX-reporting-duty`, `CAT-CODEX-ordena`, `CAT-CODEX-jk-transmission`, `CAT-CODEX-jerc`, `CAT-CODEX-ladakh`. Verification `sources`.

**MOD-02 · Independently corroborated. The Attanayake and Ratnayake Weibull study is an external DT failure-record case, with in-sample fit on recorded failures.**

The article explicitly fits complete times and excludes right-censored units. It supplies a digitization and failure-time fitting precedent. Both teams should separate authors' in-sample fit from the censored-likelihood fleet proposal. No open fleet risk set was independently obtained.

A:oa_weibull_dt_2023 §3.3, Tables 3–5 · C:SRC-CODEX-sri-lanka. AGY IDs `GAP-DT-CAUSES`. Codex IDs `CAT-CODEX-sri-lanka`. Verification `sources`.

**MOD-03 · Newly discovered evidence. Thermal models have measured comparator evidence and cold-climate health-index studies are a different asset class.**

Roslan validates top oil on seven reference transformers, reporting highest maximum/RMS error of 6.66/2.76 °C. Gao's dynamic test compares parameter choices for an instrumented DT. Wani's abstract concerns a health index for 730 outdoor power transformers, and its 97.12% performance label has no inspected metric definition or split. The Korean Cox and additive Weibull records remain abstract-level. Do not transfer coefficients or infer failure probabilities from temperature or health-index skill.

A:oa_top_oil_model_2017 Tables 3–4 and tested configurations · R:WANI IEEE DOI and indexed abstract · C:SRC-CODEX-gao Tables 7–8 · C:SRC-CODEX-falcon trials · C:SRC-CODEX-alliander. AGY IDs `CLM-WANI-2026-POWER-TX`. Codex IDs `CAT-CODEX-gao`, `CAT-CODEX-falcon`, `CAT-CODEX-alliander`, `CAT-CODEX-korea`, `CAT-CODEX-additive`, `GAP-CODEX-thermal-transfer`. Verification `sources`.

**MOD-04 · Methodological disagreement. The proposed thermal and hazard specifications contain unidentified parameters and mixed validation endpoints.**

M4 lists a winding time constant with a static winding rise expression and calls equivalent ageing time a loss-of-life fraction. A nameplate or efficiency class supplies bounds or selected ratings, not all heat-run parameters. Codex's schematic also omits mechanisms and local validation. M3 gives a Cox PH expression, not a general AFT equation. Separate sensor validation, thermal dose, condition label and event hazard.

AGY reports/model_and_framework_catalogue.md M3–M5 · A:oa_top_oil_model_2017 · C:SRC-CODEX-gao §2 · C:SRC-CODEX-alliander upstream documentation. AGY IDs `MOD-DT-01`. Codex IDs `CAT-CODEX-gao`, `CAT-CODEX-alliander`, `GAP-CODEX-thermal-transfer`. Verification `identification`.

**MOD-05 · Methodological disagreement. Published evidence and software verification cover different questions; neither benchmark externally validates a scientific forecast.**

AGY native PDF substring check matches 108/108 with 15 OCR observations skipped. It does not establish exact table coordinates, units or meanings. AGY heldout any-hit is 1.0 but all-required is 0.8125, multidoc all-required 0.25 and anchor recall 0.6562. Codex checked seven hashes, internal references and released metrics. It did not retrain or perform externally held-out forecast evaluation. Keep extraction, retrieval, arithmetic, predictive and causal validation labels separate.

AGY evals/runs/eval_v2_dev_cal.json and eval_v2_heldout.json · evals/runs/independent_verify_v2.json · scripts/independent_verify.py · Codex independent/verification_results.json. Codex IDs `DS-CODEX-hunt-release-audit`. Verification `protocol`.

**MOD-06 · Newly discovered evidence. The AGY scope detector reports zero non-temporal conflicts despite manually verified incompatible table cells.**

Exact entity/metric grouping plus literal time, geography and definition strings misses cross-table incommensurability and aggregate constraints. This explains a detection limitation rather than refuting identified contradictions. Add same-cell semantic keys and period aggregation tests with an independent holdout.

AGY scripts/independent_verify.py detect_scope_aware_conflicts · evals/runs/independent_verify_v2.json · A:kpdcl_audit_fy25_26_signed Tables 25/38 and p. 94. AGY IDs `CLM-KPDCL-ANNEX12-CONFLICT`, `CLM-KPDCL-T25-T38-MISMATCH`. Codex IDs `GAP-CODEX-label-periods`. Verification `protocol`.

**MOD-07 · Methodological disagreement. The investigations identify complementary tools, but documentation or computational speed does not establish local suitability.**

pandapower and GridLAB-D support electrical scenarios, and the Alliander implementation provides a thermal calculation candidate. Each needs appropriate network or transformer inputs and validation traces. The U.S. synthetic building data and noncommercial Québec data are analogs with geography and license limits. Module documentation and illustrative compute claims can rank setup options only. Select complexity by the specific decision and available measurements.

AGY reports/model_and_framework_catalogue.md framework table · C:SRC-CODEX-pandapower · C:SRC-CODEX-gridlab · C:SRC-CODEX-alliander · C:SRC-CODEX-era5-land · C:SRC-CODEX-eulp. AGY IDs `MOD-DT-01`. Codex IDs `CAT-CODEX-pandapower`, `CAT-CODEX-gridlab`, `CAT-CODEX-alliander`, `INV-CODEX-era5`, `INV-CODEX-eulp`. Verification `sources`.

## Monitoring

**MON-01 · Independently corroborated. KPDCL reports partial operational feeder/consumer telemetry and incomplete DT monitoring at a later field visit.**

The older audit's 315 AMR feeder meters, 400 SCADA/RT-DAS status points and over 250,000 HES-to-MDM consumer meter reports are different layers and can overlap. The newer signed audit describes functioning AMR at eight visited substations, hourly operating logbooks, temperature channels and sparse functional DT meters. Neither establishes persistent asset-level telemetry across the fleet.

C:SRC-CODEX-kpdcl-audit pp. 55, 61 · A:kpdcl_audit_fy25_26_signed p. 27 · C:SRC-CODEX-nfms. AGY IDs `CLM-KPDCL-DT-METER-NONFUNC`, `GAP-SCADA-OPERATIONAL-COVERAGE`. Codex IDs `CLM-CODEX-utility-coverage`, `DEP-CODEX-kpdcl-amr`, `DEP-CODEX-kpdcl-scada`, `DEP-CODEX-kpdcl-ami`, `GAP-CODEX-rollout`. Verification `sources`.

**MON-02 · Genuine contradiction. KPDCL's annual FY 2025–26 body and signed annexure report different communicable/unmetered categories for the same advertised total.**

Visually confirmed annual 26,365/22,351 versus Q4 16,383/32,333. Both add to 48,716 and annual body matches Q4. The signed annual document is self-inconsistent on the face of these labels. Related documents and repeated tables can share an underlying register, so voting 3:1 cannot diagnose an isolated typo or prove authoritative status.

A:kpdcl_audit_fy25_26_signed Tables 12/36 and image p. 94 · A:kpdcl_q4_fy25_26_audit signed scan p. 4. AGY IDs `CLM-KPDCL-ANNEX12-CONFLICT`, `CLM-Q4-CONFIRMS-DT-16383`, `OBS-KPDCL-Q4-DT-COMM`, `OBS-KPDCL-AX12-DT-COMM`. Codex IDs `GAP-CODEX-rollout`. Verification `reconciliations`.

**MON-03 · Apparent contradiction. J&K smart-meter installations reported in March and November differ, with programme and time scope unresolved.**

March primary reply says 13.39 lakh across various schemes and 6.8 lakh under RDSS. Later 12,84,310 is secondary and separately date- and meter-type scoped. No measured decline or operative fraction follows. A source report can count installed, communicating, commissioning-passed and historically retrievable differently.

A:sansad_rs_au4148_rdss_jk p. 1 · A:press_kashmirlife_smart_meters_2026 articles referencing parliamentary reply. AGY IDs `CLM-SMART-METER-TEMPORAL-SCOPE`, `OBS-MOP-RS4148-SM-INST-ALL`, `OBS-MOP-RS4148-SM-INST-RDSS`, `OBS-PRESS-KL-SM-NOV26`. Codex IDs `GAP-CODEX-rollout`. Verification `sources`.

**MON-04 · Independently corroborated. JPDCL's October feeder export repeatedly shows a row-specific weighting in columns labelled SAIFI/SAIDI.**

Both reviewed exactly the same digest. Lakhri's 580,144/202 factor is 2,872, and the Codex check confirms the matching count/duration signature in 1,301 positive parsed rows. The numbers are consistent with weighted intermediate totals. Neither source proves the population represented by each factor.

A:jpdcl_saifi_saidi_oct_2026 PDF p. 1 and batch · C:SRC-CODEX-jpdcl-rel · R:JERC-SOP-2026 Schedule II text. AGY IDs `CLM-JPDCL-SAIFI-BUG`, `OBS-JPDCL-LAKHRI-SAIFI`, `OBS-JPDCL-LAKHRI-SAIDI`. Codex IDs `CLM-CODEX-jpdcl-field-multipliers`, `OBS-CODEX-jpdcl-row-1-count`, `INV-CODEX-jpdcl-reliability`. Verification `feeder`.

**MON-05 · Unresolved or insufficiently supported. Standards noncompliance, complete live SCADA coverage and operational deployment of an asset-risk predictor are unverified.**

The local amendment specifies monthly licensee-level aggregation, feeder classifications and customer denominators, reinforcing the need to see the reported aggregate and intended export. Publication fell late in the October reporting month. Confirm transition scope. Procurement, data-centre certificates, feeder-report availability and national inauguration do not establish acceptance, historical completeness or predictor deployment.

R:JERC-SOP-2023 Schedule II §19 · R:JERC-SOP-2026 changed §§19–21 · C:SRC-CODEX-jpdcl-portal · C:SRC-CODEX-tcil public procurement record · C:SRC-CODEX-nfms. AGY IDs `CLM-JPDCL-SAIFI-BUG`, `GAP-SCADA-OPERATIONAL-COVERAGE`. Codex IDs `GAP-CODEX-outage-definitions`, `DEP-CODEX-jpdcl-scada`, `DEP-CODEX-nfms`. Verification `regulatory`.

## Data and identifiability

**DAT-01 · Unresolved or insufficiently supported. Missing monthly audits and utility data should be recorded as inaccessible or unverified, not nonexistent.**

HTTP 404 proves failure at the archived endpoint only. Internal series may be concurrently absent, restricted, inaccurate or operationally retrievable. Reanalysis values are grid-cell estimates and require station/site checks. Named public software and third-party processed feeds are assets for prototyping, not substitutes for validated local joins.

A:jpdcl_audit_fy22_23 and A:jpdcl_audit_fy23_24 manifest status · C:SRC-CODEX-jpdcl-portal · C:SRC-CODEX-kpdcl-audit · C:SRC-CODEX-era5-land. AGY IDs `GAP-JPDCL-404`, `GAP-UNRESTRICTED-MW`, `GAP-SCADA-OPERATIONAL-COVERAGE`, `GAP-DT-CAUSES`. Codex IDs `GAP-CODEX-rollout`, `GAP-CODEX-asset-risk`, `INV-CODEX-local-assets`, `INV-CODEX-local-interval`. Verification `protocol`.

**DAT-02 · Methodological disagreement. Joined records do not automatically identify smart-meter causal effects or winter heat sensitivity.**

M7's generic unit/time fixed-effects event-study expression differs from cohort-time ATT identification. Installation, activation, prepaid switch and functioning meter dates differ. Rollout changes measurement and outages may select coverage. Require common support, a stable or calibrated measurement target, intervention dates, appropriate controls and an interference analysis. Pretrend tests alone cannot prove the assumptions.

AGY reports/model_and_framework_catalogue.md M6/M7 · C:SRC-CODEX-hunt appendices · C:SRC-CODEX-jerc §§5.46–5.49. AGY IDs `GAP-UNRESTRICTED-MW`, `GAP-DT-CAUSES`. Codex IDs `ASM-CODEX-availability`, `GAP-CODEX-latent-demand`, `GAP-CODEX-heating-mix`. Verification `identification`.

**DAT-03 · Unresolved or insufficiently supported. The 2021 IIT Jammu MoU is a press-supported institutional lead whose technical outputs and effects remain unverified.**

Distinguish announced target from achieved reduction. A signed agreement or official university release plus a work product, provenance and outcome methods would advance confidence. No output absence is inferred beyond the bounded public search.

A:press_iit_jammu_mou_2021 · A:press_iit_jammu_mou_toi_2021. AGY IDs `CLM-IITJ-MOU-NO-OUTCOMES`, `GAP-IITJ-MOU-OUTCOMES`. Codex IDs `GAP-CODEX-asset-risk`. Verification `sources`.

**DAT-04 · Methodological disagreement. Neither search result total estimates the whole literature.**

AGY's selected precise OpenAlex result totals affected by query terms, and Codex's combined search pages lack per-string attribution. Neither count establishes completeness. Recall differed materially, as shown by Hunt versus the IUST and Wani finds. Use a common cross-index protocol plus local institutional and technical references.

AGY reports/systematic_literature_review.md §1 and data/evidence/search_log.jsonl · Codex independent/search_log.jsonl and screening.jsonl. Codex IDs `GAP-CODEX-forecast-validation`. Verification `protocol`.

## Research opportunities

**OPP-01 · Independently corroborated. An audit reconciliation tool has a documented regulatory use case; commercial readiness is unverified.**

BEE 2026 specifies annual and quarterly accounting for designated entities, with six months and sixty days respectively and commencement on Gazette publication. This supports a reporting customer problem. AGY's 100% detection, elapsed implementation time or high uptake claims have no external validation or buyer evidence. Test exact issue classes and false positives against signed prior filings.

A:bee_discom_audit_regulations Regs. 1, 3, 4 and Annexures II–III · A:kpdcl_audit_fy25_26_signed · C:SRC-CODEX-jpdcl-rel. AGY IDs `CLM-KPDCL-T22-T23-MISMATCH`, `CLM-MOP-RS4148-CONFLICT`. Codex IDs `OPP-CODEX-data-quality`. Verification `regulatory`.

**OPP-02 · Unresolved or insufficiently supported. Stock, thermal rating, winter forecasting and tariff evaluation have plausible users and conditional value, but claimed savings and deployment schedules are speculative.**

AGY's press-based avoided-repair illustration assumes an intervention efficacy and pricing that are uncalibrated. Codex ranks feasibility qualitatively and similarly has no procurement, cost or pilot validation. Start with achievable measurement and baseline comparisons at supported scale. Treat feasibility as conditional on authorization, cost, workflow and performance against service or research outcomes.

AGY reports/research_opportunities_shortlist.md ranks 2–5 · A:kpdcl_winter_handbook_2026_27 · R:JERC-SOP-2023 · C:SRC-CODEX-gao · C:SRC-CODEX-quebec-study. AGY IDs `MOD-DT-01`, `GAP-DT-CAUSES`, `GAP-UNRESTRICTED-MW`. Codex IDs `OPP-CODEX-winter-ops`, `OPP-CODEX-thermal`, `OPP-CODEX-spares`, `OPP-CODEX-heating-flex`. Verification `identification`.
