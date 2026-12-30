# Public Research Brief: J&K Electricity Distribution, Winter Demand & Transformer Failures (Pilot v1)

**Date:** 2026-12-30  
**Scope:** Primary-source pilot covering **KPDCL** (Kashmir Division, primary focus) and **JPDCL** (Jammu Division, comparator), plus **JERC J&K & Ladakh** regulations and a national **CEA FY 2020-21** DT-failure benchmark.  
**Data Integrity Standard:** Every observation below is anchored to an immutable SHA-256 PDF hash in [`data/manifest.jsonl`](../data/manifest.jsonl), verified programmatically against exact PDF page text (`data/evidence/observations.jsonl`) or visually against rendered scan images. Missing or broken records are logged explicitly as typed gaps (`data/evidence/gaps.jsonl`).

---

## 1. Headline Verified Findings

### 1.1 KPDCL's AT&C Loss Series Contains a Three-Year Formula Violation

Every KPDCL BEE Annual Energy Audit Report prints the standard AT&C loss formula:

$$\text{AT\&C} = \left(1 - (1 - E) \times \min(F, 100\%)\right) \times 100\%$$

where $E$ is T&D loss (%) and $F$ is collection efficiency (%). **In FY 2022-23, FY 2023-24, and FY 2024-25, $F$ exceeded 100% (due to arrears recovery), and the table failed to apply $\min(F, 100\%)$:**

| Utility | FY | Net Input (MU) | Billed (MU) | T&D Loss $E$ (%) | Collection Eff. $F$ (%) | Printed AT&C (%) | Capped Formula (%) | Delta (pp) | Source (`sha256`#page) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| KPDCL | FY2021-22 | 10,466.13 | 3,845.29 | 63.26 | 93.61 | 65.61 | 65.61 | 0.00 | `8345c0e64f3c`#p.8 |
| KPDCL | FY2022-23 | 10,661.88 | 4,308.55 | 59.59 | **115.45** | **53.35** | **59.59** | **+6.24** | `0dd5c8d17455`#p.8 |
| KPDCL | FY2023-24 | 10,841.30 | 5,205.55 | 51.98 | **123.61** | **40.65** | **51.98** | **+11.33** | `546c0cee671f` / `5348a851a425`#p.30 |
| KPDCL | FY2024-25 | 10,695.20 | 6,581.22 | 38.47 | **107.83** | **33.65** | **38.47** | **+4.82** | `fe368cc566b3` / `5348a851a425`#p.30 |
| KPDCL | FY2025-26 | 10,783.80 | 7,024.58 | **34.86** | 86.02 | **43.97** | 43.97 | 0.00 | `5348a851a425`#p.8 |
| JPDCL | FY2021-22 | 7,668.45 | 4,792.65 | 37.50 | 90.78 | 43.26 | 43.26 | 0.00 | `b486f7e4719f`#p.8 |

**Why this matters:** Reading only headline printed AT&C makes FY 2025-26 look like a sharp deterioration (`33.65% → 43.97%`), when **underlying T&D loss actually improved by 3.61 pp (`38.47% → 34.86%`)**. Conversely, FY 2023-24's true operational loss under the capped formula was `51.98%`, not `40.65%` — an **11.33 pp swing** that explains conflicting figures quoted across parliamentary and press sources.

### 1.2 Winter Demand Surge Drives a Severe Billing & Loss Divergence (FY 2025-26)

From KPDCL's signed FY 2025-26 Energy Audit Report (`5348a851a425`#p.33, Table 22):

- **Summer trough (`Jul-25`):** Net input `663.65 MU`, billed `553.33 MU` → **16.62% T&D loss**
- **Winter peak (`Dec-25`):** Net input `1,180.66 MU` (**+77.90%**), billed `668.71 MU` (**+20.85%**) → **43.36% T&D loss**
- **Caveat (`ASM-CURTAIL-TRUNC`):** Observed net input reflects *supplied/restricted* energy, **not** unrestricted winter heating demand (load shedding truncates the peak).
- **Anomaly flagged (`CLM-MAR26-ANOMALY`):** `Mar-26` lists Purchase Energy `1,064.50 MU` vs. Net Input `1,149.56 MU` (**+85.06 MU / +7.99%**, opposite of typical transmission-loss sign; requires annexure verification).

Full 12-month series is reproducible in [`data/derived/kpdcl_monthly_fy25_26.parquet`](../data/derived/kpdcl_monthly_fy25_26.parquet) and DuckDB (`kpdcl_monthly_fy25_26`).

### 1.3 Distribution Transformer (DT) Failure Rates & Asset Readiness

- **Historical national benchmark (CEA FY 2020-21 via `researchsquare_india_dt_benchmark_2026`, `7fe27a7def75`#p.4):**
  - **#24 / 24 (worst in dataset): KPDCL — `27.14%`**
  - **#23 / 24 (2nd worst): JPDCL — `26.00%`**
  - 24-utility unweighted mean: `9.85%` (median `8.57%`)
  - Neighboring mountain state **HPSEBL: `3.03%`** (rank 5) — **~9× lower** than KPDCL
  - Best: **KSEBL (Kerala): `1.90%`** (rank 1)
  - *Caveat (`ASM-DT-DENOM`):* Secondary historical source; denominator/counting definitions across utilities are unverified in this pilot.
- **Metering blind spot (`5348a851a425`#p.19, Table 12, as on 31 Mar 2026):** Out of **48,716** DTs, **32,333 (`66.4%`) are unmetered**; `16,383` have communicable meters.
- **Asset count discrepancy (`CLM-DT-ASSET-DIFF`):** Winter Preparedness Handbook (`84ca46f072ad`#p.2, Nov 2026) reports **49,935 DTs (`5,901.610 MVA`)** (+1,219 DTs vs. Mar 2026), `135 × 33 kV` feeders (vs. `187` in audit), and `1,334 × 11 kV` feeders (vs. `1,291` in audit).
- **Buffer stock snapshot (`84ca46f072ad`#p.9, as on 01.11.2026):** `1,096` issuable DTs across ratings (led by `411 × 63 kVA`, `335 × 100 kVA`, `107 × 250 kVA`, `103 × 25 kVA`) and `343` barrels fresh transformer oil.

### 1.4 Statutory DT Standards (OCR Corrected Visually!)

From **JERC Standard of Performance Regulations, 2015** (`02d2b8c7d39c`):
- **Replacement SLA (p.8, Schedule-I, item 6):** Urban **24h**, Rural **48h**, Remote **60h** (temp restoration via mobile/backup: `8h / 12h / 18h`).
- **Overall compliance target (p.11, Schedule-II, item 3):** **≥ 95%** *(visually verified against Gazette scan image — Tesseract OCR misread `95%` as `93%`!)*.
- **Default penalty (p.16, Schedule-III, item 18):** **₹150 per day per affected consumer**.

### 1.5 Financial Gap & Subsidy Dependence

- **JERC approved revenue gap (at existing tariff):**
  - **FY 2025-26** (`50892262f523`#p.6): JPDCL ARR `₹3,865.89 cr` (gap `₹287.19 cr`); KPDCL ARR `₹4,093.13 cr` (gap `₹1,200.54 cr`).
  - **FY 2026-27** (`51d998926529`#p.7): JPDCL gap **`₹1,142.85 cr`** (`+₹855.66 cr`); KPDCL gap **`₹1,779.99 cr`** (`+₹579.45 cr`).
- **KPDCL MoP Q4 FY 2025-26 signed P&L (`9d01bcb3bcd0`#p.1, converted lakh → crore):** Operational revenue `₹841.62 cr`, subsidies & grants `₹1,170.02 cr` (**58.10%** of `₹2,013.80 cr` total revenue).

### 1.6 Additional Data-Quality Anomalies Flagged

- **JPDCL Oct 2026 SAIFI/SAIDI definition bug (`8ba0f55460c5`#p.1):** E.g., `LAKHRI` reports `202` outages and `111:45:24` duration, yet prints `SAIFI = 580,144` and `SAIDI = 320,965.2424` — both exact multiples of `2,872` consumers (numerator appears unnormalized by consumer base).
- **KPDCL FY 2024-25 unverified quarterly sum mismatch (`fe368cc566b3`#p.34, Table 23):** `Q1–Q4` net input sums to `10,725.35 MU` vs. printed annual `10,695.20 MU` (`+30.15 MU`).

---

## 2. Typed Research Gaps (What the Public Record Does *Not* Show)

| Gap ID | Missing Evidence | Gap Type | Impact | Next Acquisition Path |
|---|---|---|---|---|
| `GAP-VOLT-LOSS` | KPDCL voltage-wise losses (`132/33/11 kV/LT`) — Table 24 is completely blank | `unrecorded` | High | Completed annexures / smart-DT feeder balance |
| `GAP-JPDCL-404` | JPDCL FY22-23 & FY23-24 BEE audits + FY24-25 tariff order (HTTP `404` on homepage) | `dead-end` | High | RDSS / BEE national archive / RTI |
| `GAP-DT-CAUSES` | Cause-wise DT failure breakdown (overload, insulation, phase imbalance, oil) | `unrecorded` | High | Central Workshop Pampore / divisional registers |
| `GAP-UNRESTRICTED-MW` | Unrestricted hourly winter peak demand (MW) separated from curtailment | `unrecorded` | High | SLDC J&K daily/hourly load & curtailment logs |
| `GAP-KPDCL-QTR-SCANS` | KPDCL Q1–Q4 FY25-26 quarterly PDFs are image-only scans | `unrecorded` | Medium | Local OCR + visual verification if needed |
| `GAP-BACKUP-GEN` | Household diesel/inverter backup consumption (MU) during curtailment | `unrecorded` | Medium | Household energy surveys / field studies |

---

## 3. Reproducibility

```bash
uv sync
uv run pytest -v
uv run python scripts/verify_evidence.py
uv run python scripts/build_evidence_store.py
uv run python scripts/arm0_baseline.py
uv run python scripts/arm1_query.py
uv run python scripts/eval_harness.py
```

Raw PDFs (`189 MB`) are gitignored; [`data/manifest.jsonl`](../data/manifest.jsonl) records every canonical URL and SHA-256 hash so all source bytes can be re-fetched and cryptographically verified.
