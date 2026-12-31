# M0-2: Experiment E1 Interface & Data-Gate Contract (Delta to `ICD-01` / `ICD-05`)

**Branch:** `milestone-m0-se`  
**Links:** Delta addendum to [`systems_engineering/03_interface_control_documents.md`](../systems_engineering/03_interface_control_documents.md) (`ICD-01`, `ICD-05`) and `mathematical-research-codex@adf7c8b:mathematical-research/EXPERIMENTS.md#e1`.  
**Execution Status:** **SPECIFICATION ONLY — `E1` has NOT been run and Zenodo CSVs have NOT been fetched in M0.**

---

## 1. E1 Exact Input / Output Contract

| Side | Artifact / Field | Required Metadata & Constraints | Current Status |
|---|---|---|---|
| **Target (`ICD-01E`)** | Zenodo `14983362` **v1.0** (CC BY 4.0): raw `daily_energy_met_MU.csv`, cols `Date`, `Jammu and Kashmir` | SHA-256 digest logged; **raw** file primary (distinct from **corrected** file kept strictly as paired sensitivity!) | **UNAUDITED** (Codex `7410059` audited *corrected* CSV + peaks only!) |
| **Covariate (`ICD-05E`)** | Zenodo `14983362` **v1.0**: `Jammu_and_Kashmir.csv`, cols `date`, `2m_temperature_mean` | Verify: (a) unit (`K` vs. `°C`), (b) UTC-to-IST day aggregation window, (c) spatial mask vs. J&K+Ladakh reporting area | **UNVERIFIED** (first row consistent with K; metadata/mask unverified) |
| **Reference only** | Hunt GitHub `outputs/Jammu_and_Kashmir.csv` & `data_splits.csv` (pin `888794c9...`) | Descriptive comparison only (`r² = 0.6521` summary vs. `0.6325` released / `0.3971` DJF, `D05`) | Audited in `7410059` (no repo code license verified) |
| **Output** | Per-winter MAE (GWh/day), equal-weight winter mean MAE, paired ΔMAE (`weather − calendar`), directional bias, floored-zero count, cold-tail exploratory diagnostics, exclusion table | Record code commit, Python/pkg versions, input SHA-256s, deterministic ordering, negative/inconclusive outcomes | Pending M1 (`E1` execution) |

## 2. Mandatory Time, Unit & Geography Rules

1. **Clocks:** Store reporting date as `YYYY-MM-DD` derived from official Grid-India IST reporting-day cutover; **never** silently shift UTC dates without documenting the offset. Keep `observation_date`, `source_version`, and `ingestion_utc` separate.
2. **Units:** Preserve raw numeric values in source units (`MU/day` = `GWh/day`; `K` or `°C` for `2m_temperature_mean`). Do **not** print a change-point threshold $T_b$ in `°C` until the `K` vs. `°C` unit is verified from upstream processing metadata.
3. **Geography:** Tag every row `reporting_area = "JK_plus_Ladakh_combined"`. Check for any step/label discontinuity around **October 2019** (UT reorganization / Ladakh split) in official Grid-India documentation before pooling pre- and post-2019 winters.
4. **No leakage:** Zero full-series detrending, rolling variance scaling, future-looking infill, or random-day splitting. Threshold $T_b$ selected strictly inside outer-training expanding winter folds.

## 3. Binary E1 Entry Gate — Explicit `GO` / `NO-GO (STOP)` Triggers

`E1` **MUST STOP** with an insufficiency / blocked report (do **not** silently patch and fit!) if **any** condition below fails during the M1 input audit:

| Gate ID | Condition Tested | `PASS (GO)` | `FAIL (NO-GO / STOP)` |
|---|---|---|---|
| `G-E1-01` | Raw `daily_energy_met_MU.csv` SHA-256 & column integrity | Version `1.0` checksum verified; cols `Date`, `Jammu and Kashmir` present | Checksum mismatch, schema drift, or missing license attribution |
| `G-E1-02` | Duplicate & conflicting-date audit on **raw** CSV | Byte/value-identical duplicates collapsed with provenance; **conflicting dates excluded** from primary cohort unless resolved by official Grid-India PDF | Unresolved conflicts silently averaged, kept arbitrarily, or undocumented |
| `G-E1-03` | Weather `2m_temperature_mean` unit & day alignment | Unit confirmed (or constant K/°C offset documented with unit-agnostic comparison); day alignment unambiguously matches `Date` | Variable/ambiguous unit shift or unresolved ±1 day UTC/IST misalignment |
| `G-E1-04` | Weather spatial mask continuity | Spatial mask documented as matching combined area (or explicitly declared external area proxy if fixed & stationary) | Spatial mask shifts mid-series or excludes major population/load centres undocumented |
| `G-E1-05` | Post-2019 reporting-area continuity | Pre-/post-Oct 2019 continuity confirmed against official reporting definition (or stratified sensitivity declared) | Unexplained structural break / Ladakh removal mid-series without crosswalk |
| `G-E1-06` | Complete-winter fold eligibility (Dec–Feb) | ≥1 independent development winter + ≥1 untouched final held-out winter, each having eligible observations in Dec, Jan, and Feb, common support, and full-rank training design | Insufficient complete winters, empty month in target fold, or rank-deficient matrix |
| `G-E1-07` | Non-unrestricted label check | Output explicitly states `supplied energy (combined J&K+Ladakh)` and `realized-weather hindcast` | Any label equating `E1` output with `KPDCL`, `Kashmir-only`, `unrestricted demand`, or `as-issued forecast` |
