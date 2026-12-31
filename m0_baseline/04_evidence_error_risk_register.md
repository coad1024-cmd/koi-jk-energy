# M0-5: Evidence & Validation Error Risk Register

**Branch:** `milestone-m0-se`  
**Purpose:** Prioritized list of **existing evidence, regulatory, mathematical, and verification errors** that could materially alter programme conclusions, explicitly separating **`E1`-blocking** risks from **programme-wide (non-`E1`)** risks.

---

## 1. `E1`-Blocking Risks (Must Be Gated in M1 Before Any Fit)

| Risk ID | Defect / Unverified Item | Source Trace | Material Impact on `E1` | Required Resolution |
|---|---|---|---|---|
| `ERR-E1-01` | **Raw `daily_energy_met_MU.csv` unaudited** (`55` duplicate dates, `236` missing days, `7` conflicting dates were audited on the *corrected* CSV, not the *raw* primary E1 target!) | `7410059:independent/verification_results.json`; `adf7c8b:mathematical-research/EVIDENCE.md` | Wrong eligible winter cohort or unflagged duplicate/conflicting days corrupt paired MAE & rolling-origin folds | Run read-only raw-CSV checksum, duplicate/conflict, and monthly-coverage audit (`G-E1-01`, `G-E1-02`, `G-E1-06`) |
| `ERR-E1-02` | **`2m_temperature_mean` unit (K vs. °C), UTC/IST cutover & spatial mask unverified** | `adf7c8b:mathematical-research/EXPERIMENTS.md#e1` | Mis-stated Celsius threshold $T_b$, ±1 day weather lag error, or unrepresentative temperature proxy | Verify upstream ERA5 processing metadata; keep units raw unless offset proven (`G-E1-03`, `G-E1-04`) |
| `ERR-E1-03` | **Hunt `r² = 0.6521` summary vs. `0.6325` released test / `0.3971` DJF** (random-day split + full-series detrending) | `D05`; `7410059:CLM-CODEX-published-vs-outputs` | Overstates prospective winter forecasting skill and leaks future variance/trend if reused | Keep strictly as descriptive external reference; never compare directly against blocked whole-winter MAE |
| `ERR-E1-04` | **Post-2019 `"Jammu and Kashmir"` J&K–Ladakh label continuity unverified** | `adf7c8b:EXPERIMENTS.md#e1`; Appendix A of `10.1088/2753-3751/adc7bc` | Potential structural break across Oct 2019 UT split; misattributing combined supply to KPDCL/JPDCL | Verify official Grid-India reporting boundary across 2019; tag rows `JK_plus_Ladakh_combined` (`G-E1-05`, `G-E1-07`) |

---

## 2. Programme-Wide (Non-`E1`) Evidence & Validation Errors

| Risk ID | Defect / Error | Source Trace | Material Impact | Mitigation / Owner |
|---|---|---|---|---|
| `ERR-SYS-01` | **`SE-5 §2.3` top-oil *rise* ODE omits $\dot\theta_a$ & energization flag $e$** (+ winding exponent `2m` vs. `m`) | `DEL-02`; `adf7c8b:INTERFACES.md` §2 | Diverges from physical temperature during de-energized outages & rapid Kashmir ambient drops (`E2`/Stage D1) | Use `M2b` absolute-$\theta_o$ ODE with explicit $e \in \{0,1\}$ & `L_ref` normalization |
| `ERR-SYS-02` | **AT&C rule conflict + JPDCL FY21-22 non-cap gap (`49.81%` vs. `43.26%`)** | `D01`, `D02`; `c2b9a9d:CLM-JPDCL-FY2122-NONCAP-GAP` | Invalidates cross-year loss trends & RDSS compliance claims; proves gap is *not* solely `Min(F,100%)` | Triple-field AT&C storage; written MoP/PFC reconciliation (pending human approval) |
| `ERR-SYS-03` | **KPDCL FY25-26 internal contradictions** (`T22` vs `T23` `Q1 +387 / Q3 −678.92 MU`; `T25` vs `T38` `±243.21 MU`; `Mar-26 +85.06 MU`; `Q4 p.3 (FORECASTED)`; **`0%/5%/98.68%` imputed voltage losses**) | `D03`; `b1b3ccf:CLM-KPDCL-T22-T23-MISMATCH`, `CLM-QTR-VOLTAGE-IMPUTED-5PCT` | Corrupts quarterly energy baselines and prohibits training physical loss models on LT residuals | Stage A validator flags all 5; request underlying Excel annexures (RTI Draft A, unsent) |
| `ERR-SYS-04` | **DT metering contradiction + stale prose** (`Annex XII p.94` `26,365` vs `T12/T36/Q4 p.4` `16,383`; `p.61/p.63` `>250k` smart meters vs `377k`/`683k` Table 12; Winter HB `49,935` vs `49,008`) | `D07`; `c2b9a9d:CLM-KPDCL-P61-STALE-PROSE` | Distorts active-telemetry & DT fleet denominators; hides Oct 2025 *"very few DT meters functional"* | Keep installed ≠ communicating ≠ retrievable; treat `p.61/p.63` as stale prose |
| `ERR-SYS-05` | **JERC Oct 2026 amendment text & `Schedule-III` item 6 column headers unverified** + **JPDCL Oct 2026 `1,301/1,301` SAIFI/SAIDI numerator weighting** | `D08`; `c2b9a9d:OBS-JERC-2023-DT-COMP-SCH3`, `stage_a_validator_v3.json` | Misstates local compliance / compensation rules & confuses numerators with per-customer indices | Obtain operative Oct 2026 PDF + JPDCL customer denominators & worked example |
| `ERR-SYS-06` | **`independent_verify.py` substring-only validation** (`113/114`, `10841.3` vs `10841.30`, skips OCR, no cell-semantic check) | `D10`; `c2b9a9d:evals/runs/independent_verify_v2.json` | False-confidence risk when a matching number appears in a wrong column/row or scanned annexure | Require visual/cell-coordinate audit for critical scan cells before claiming verification |
| `ERR-SYS-07` | **Historical DT benchmarks non-comparable** (`CAG 2011` printed `44.50` vs exact `44.5093%`; `REC FY21-22` `"FY-21"` label drift; `CEA FY20-21` missing denominators/repeat rule; *Attanayake 2023* excluded right-censoring) | `D06`, `D09`; `c2b9a9d:CLM-CAG2011-ROUNDING-EXACT` | Biased fleet survival estimates & spurious multi-year failure-rate trend claims | Keep denominators/vintages unpooled until serial-level risk sets exist |
| `ERR-SYS-08` | **Unverified commercial savings** (`₹1.0–1.3 cr/winter mo` from press figures) & **closed-access `Wani 2026` power-TX HI** | `D09`, `D12` | Overstated ROI or misapplied power-TX model to distribution transformers | Downgrade press math to illustration; keep `Wani 2026` scoped strictly to power tx abstract |
