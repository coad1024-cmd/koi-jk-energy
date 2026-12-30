# SE-1: Concept of Operations (ConOps) & Four Canonical Operational Scenarios

**Branch:** `systems-engineering-v1`  
**Purpose:** Define how J&K distribution (KPDCL winter-peaking; JPDCL summer-peaking) behaves across nominal, stressed, degraded-observability, and policy-transition regimes — ensuring models and interventions are tested against realistic operating states rather than idealized steady states.

---

## Scenario `S1` — Nominal Seasonal Regime

- **Context:** Kashmir mild summer trough (e.g., Jul 2025: `663.65 MU` net input, `553.33 MU` billed, `16.62%` T&D in `kpdcl_audit_fy25_26_signed` Table 22) and Jammu non-peak shoulder.
- **Physical state:** Local run-of-river hydro generation relatively strong; feeders generally below thermal limits; minimal scheduled curtailment on metered urban feeders.
- **Observability:** Best window for **uncensored baseline load estimation** (`D04` eligibility rule!) and calibrating meter-to-billing conversion without extreme heating/outage confounding.
- **Objective balance:** `O1` high, `O3` low thermal stress, `O4` lowest monthly T&D loss (`16.62%` vs. `43.36%` Dec 2025), `O5` lower power-purchase outlays.
- **Key risk:** Fitting models only on `S1` misrepresents winter stress and overestimates reliability.

## Scenario `S2` — Winter Stress / Cold-Snap Regime (Kashmir Primary; Jammu Summer Analogue)

- **Context:** Kashmir Nov–Feb cold wave (e.g., Dec 2025: `1,180.66 MU` net input, `+77.90%` vs. Jul 2025, billed only `+20.85%` to `668.71 MU`, T&D `43.36%`). Jammu counterpart peaks in summer (e.g., Aug 2021 `766.69 MU` vs. Nov 2021 `541.67 MU`, `jpdcl_audit_fy21_22`).
- **Physical dynamics:** Lean winter hydro drops local output sharply; ISTS imports supply the dominant share; space-heating load surges simultaneously across domestic/commercial/unmetered connections; feeders face **4–8+ h scheduled curtailments** (press-reported ranges, `D04` pending SLDC logs); **post-restoration cold-load pickup** (simultaneous resistive heating reconnection) spikes DT phase currents.
- **Operational cascade:** Overloaded/damaged DTs enter divisional & Central Workshop Pampore repair queues (`824` backlog snapshot `01.11.2026`); staging disparities matter (`ED Kupwara`: `3` buffer DTs / `2,713` installed = `0.11%` vs. `ED Shopian`: `115` / `2,398` = `4.80%`); snow/road closures extend remote restoration toward **JERC 2023 `96 h`** limit (`D08`).
- **Objective conflict:** Sharpest tension across **all 5 objectives** — `O1` (keep power on) vs. `O3` (prevent DT burnouts) vs. `O2` (heating comfort & equity) vs. `O4` (losses spike to `43.36%`) vs. `O5` (expensive winter imports + repair bills).

## Scenario `S3` — Degraded Telemetry, Unmetered & Disputed-Record Regime

- **Context:** Actual operating baseline for large parts of J&K today (not a rare edge case!).
- **Observability failures verified in primary sources:**
  - `66.4%` of KPDCL DTs unmetered (`32,333 / 48,716`, 3-to-1 primary consensus, `D07`), and Oct 2025 field audit explicitly reports *"very few DT meters are functional. No monitoring of DT meters is in place."*
  - Snow/cable damage causes **informative missingness**: meters drop offline precisely during cold-snap faults (`ASM-CODEX-availability`).
  - **Audit & reporting corruption:** Stale copy-paste prose (`p.61`: `>250k` smart meters vs. `377k` FY24-25 / `683k` FY25-26 Table 12), Annexure XII `9,982`-DT typo, `T22/T23` & `T25/T38` mismatches, **imputed `0%` 33 kV / `5.00%` 11 kV / `98.68%` LT residual losses** (`D03`), unnormalized JPDCL Oct 2026 SAIFI/SAIDI (`1,301/1,301` rows, `D08`), and dead JPDCL archive URLs (`GAP-JPDCL-404`, `D11`).
- **System rule:** In `S3`, models **must abstain or output explicit bounds**, never pretend imputed residuals or missing timestamps are zero-demand measurements.

## Scenario `S4` — Policy, Accounting & Technology Transition Regime

- **Context:** Concurrent structural shifts between FY 2022–23 and the **RDSS sunset (`31.03.2028`)**:
  - **AT&C formula regime change (`D01`–`D02`):** CEA `02.06.2017` (`Min(F,100%)`) $\to$ CEA `30.06.2023` (uncapped, effective FY 2023–24+), while MoP RS Q.4148 (`30.03.2026`) still shows `38.47%` (capped) for KPDCL FY24-25 and `49.81%` vs. `43.26%` for JPDCL FY21-22 (unexplained by cap!).
  - **BEE statutory filing shift:** `30.11.2026` Gazette supersedes 2021 rules (60-day quarterly / 6-month annual format with DRE, rooftop solar, BESS, star-rated DTs).
  - **JERC local SoP shift (`D08`):** Local `2023` regulations (`376.pdf`: `24/48/96 h` DT replacement, `6/12/24 h` temp restoration, Schedule III `Rs 30/15/day`) + **October 2026 reliability amendment**.
  - **AMI/prepaid rollout cohorts (`D07`, `D12`):** Phased consumer switching from flat unmetered (`₹284/quarter-kW`) to metered slabs / prepaid smart meters (`₹1,064 Cr` RDSS smart metering, `₹5,034 Cr` loss-reduction works).
- **Confounding risk:** Staggered policy, meter-status, and billing-estimation changes co-occur, making naive before/after AT&C or T&D comparisons invalid without cohort-level decomposition (`D12`).
