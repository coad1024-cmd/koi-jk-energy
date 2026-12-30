# Shortlist of Scientifically Tractable Research Opportunities (J&K Electricity Systems)

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Policy (Amendment 5):** Each opportunity evaluates scientific tractability, required vs available data, **practical decision-making utility, potential institutional users, measurable operational benefits, minimum viable implementation (MVP), and commercial feasibility**. No digital twin or `cadCAD` platform is assumed; each item starts with the smallest defensible model.

---

## Opportunity 1 (Rank 1 — Highest Near-Term ROI): Automated Statutory Energy-Audit & Regulatory Reconciliation Engine

- **Scientific / engineering question:** How can DISCOMs, accredited auditors, and JERC eliminate internal contradictions (e.g., `9,982`-DT Annexure XII shift, `±678.92 MU` quarterly mismatch, `±243.21 MU` circle reallocation, `Min(F,100%)` formula drift, unnormalized SAIFI) *before* statutory PDFs are signed and tabled in Parliament?
- **Modelling approach:** Deterministic accounting identities (`MOD-ATC-01-CAPPED` / `UNCAPPED`, `MOD-DT-01`), BEE 2026 Annexure-II/III schema validation, cross-table sum assertions, and scope-aware conflict detection (already prototyped in `scripts/verify_evidence.py` and `scripts/independent_verify.py`).
- **Practical decision-making utility:** Prevents conflicting loss claims between UT audits and MoP parliamentary replies (`4.82 pp` gap on KPDCL FY 2024–25) that directly affect **RDSS grant-release eligibility** (`₹5,034 Cr` loss-reduction + `₹1,064 Cr` smart-meter funds, sunset `31.03.2028`), JERC true-up petitions, and tariff-gap calculations.
- **Potential institutional users:** KPDCL & JPDCL Energy Audit Cells, JERC J&K & Ladakh, BEE-accredited energy auditors, PFC/REC RDSS monitoring teams, State Designated Agencies (SDAs) across all Indian states implementing BEE's `30.11.2026` Gazette regulations.
- **Measurable operational benefits:**
  - `100%` automated detection of table-sum/cross-annexure mismatches pre-signature (vs manual PDF audits).
  - Elimination of IEEE 1366 denominator bugs (`LAKHRI` `2,872×` defect) and dual-spec ambiguity (`capped` vs `uncapped`).
  - Reduced audit preparation/reconciliation cycle time during the statutory 60-day quarterly / 6-month annual BEE 2026 filing window.
- **Minimum viable implementation (MVP):** Package the existing Python/DuckDB verifier + Pydantic BEE 2026 Annexure-II/III schemas into a lightweight CLI/Excel-ingestion validator (`2–4 weeks` engineering; zero ML or GPU needed).
- **Commercial feasibility:** **High (immediate B2G / B2B SaaS or consulting tool).** Every Indian DISCOM designated consumer (60+ utilities) faces identical mandatory BEE 2026 quarterly/annual filings and RDSS compliance audits. Low capital requirement, deterministic trust profile, fast path to paid pilot with an accredited energy-auditing firm.

---

## Opportunity 2 (Rank 2 — Highest Operational Impact for Kashmir): Winter DT Overload, Repair-Queue & Buffer-Stock Optimization

- **Scientific / engineering question:** Which divisions and kVA ratings face the highest winter failure risk and JERC SoP SLA breach risk (`24h` urban / `48h` rural / `60h` remote; `₹150/day/consumer` penalty), and what pre-winter buffer allocation minimizes unserved energy and repair cost?
- **Modelling approach:** Coupled **Weibull / recurrent-event survival hazard** (`M3`, `lifelines`) + **discrete-time stock-flow & repair-queueing model** (`M2`, `MOD-DT-01`). **Not** a full grid digital twin.
- **Data gate:** Requires 2–3 years of anonymized division-wise monthly failure, rewind/repair, and buffer issue logs from Central Workshop Pampore + divisional stores (draft RTI / MoU in [`technical_expert_questions.md`](technical_expert_questions.md)).
- **Practical decision-making utility:** Turns the static `KPDCL Winter Preparedness Handbook` (`1,096` buffer DTs, `824` backlog, e.g., `ED Kupwara` holding only **`3` buffer DTs** for **`2,713` installed DTs** = `0.11%`, vs `ED Shopian` holding `115` for `2,398` = `4.80%`!) into a risk-weighted pre-winter staging and workshop staffing plan.
- **Potential institutional users:** KPDCL Chief Engineer (Distribution), Central Workshop Pampore, Divisional Executive Engineers, JPDCL Jammu workshop, JERC compliance wing.
- **Measurable operational benefits:**
  - Press-reported repair cost is `₹2.0–2.5 lakh/DT` (`press_kashmirlife_dt50_winter`); avoiding even **`5%`** of an indicative `1,043` peak-month failures saves `~₹1.0–1.3 cr` per winter month (order-of-magnitude estimate requiring primary workshop cost verification!).
  - Reduced DT replacement SLA breaches against JERC SoP 2015 (`24h/48h/60h`, `≥95%` target).
- **Minimum viable implementation (MVP):** Division × kVA risk-buffer workbook + Python queuing script trained on 24 months of Pampore repair logs (`4–6 weeks` post-data-access; runs on a laptop).
- **Commercial feasibility:** **Medium–High** as a utility asset-management module or RDSS loss-reduction advisory deliverable for cold-climate hill DISCOMs (KPDCL, JPDCL, HPSEBL, UKPCL, Sikkim/NE states).

---

## Opportunity 3 (Rank 3 — High Scientific Novelty): Cold-Ambient DT Thermal-Aging & Rebound-Loading Study (Pilot Instrumented Cohort)

- **Scientific / engineering question:** Does post-curtailment **rebound loading** (simultaneous heating appliances reconnecting after 4–8 h cuts) combined with **sub-zero oil viscosity** accelerate DT winding loss-of-life beyond standard IEC 60076-7 / IEEE C57.91 predictions — and can simple functional DT-meter load profiles prevent burnouts without laboratory DGA?
- **Modelling approach:** Nonlinear top-oil thermal-electrical ODE (`M4`, `oa_top_oil_model_2017`) calibrated on 15–30 instrumented Kashmir DTs across one winter (15-min phase currents + ambient/top-oil sensors + ERA5).
- **Practical decision-making utility:** Tests whether **staggered feeder/DT restoration** (10–20 min phase-shifted re-energization) and proactive load-limiting on hot-spot DTs cut peak winter burnouts far more cheaply than wholesale DT oversizing. Also resolves why KPDCL's audit reports *"very few DT meters are functional"* (cable damage + zero monitoring).
- **Potential institutional users:** KPDCL Distribution/IT Circles, NIT Srinagar (extending Wani/Gupta power-TX work *down* to DTs), IIT Jammu (under/reviving 2021 MoU), IS 1180 / CEA cold-climate specification committees.
- **Measurable operational benefits:** Quantifiable reduction in peak-hour trip/burnout events during power restoration; verified ROI for repairing existing DT-meter cabling vs procuring new meters.
- **Minimum viable implementation (MVP):** Instrument **10–20 representative DTs** (urban metered vs rural unmetered, 63 & 100 kVA) with existing/repaired DT meters + low-cost PT100 oil-pocket loggers across one Nov–Feb winter season; fit viscosity-adjusted ODE in `scipy`.
- **Commercial feasibility:** **Medium** (research grant / CSR / pilot-funded first via DST/SERB/MoP/IIT-NIT collaboration; commercializes as low-cost edge DT-overload alert firmware for AMISP vendors).

---

## Opportunity 4 (Rank 4 — High Policy Value): Quasi-Experimental Evaluation of Smart Metering & Prepaid Tariff Rollout

- **Scientific / engineering question:** How much of KPDCL's observed T&D improvement (`38.47% → 34.86%` FY 2024–25 to FY 2025–26) and winter-peak moderation is causally driven by prepaid smart meters (`10.37L` consumer prepaid reported as of Nov 2026) versus weather, supply curtailment, or billing adjustments?
- **Modelling approach:** Staggered Difference-in-Differences / Callaway–Sant'Anna event study (`M7`) on feeder/DT-level billing cohorts.
- **Practical decision-making utility:** Directly informs the `₹1,064 Cr` RDSS smart-metering investment (sunset `31.03.2028`), JERC tariff design (unmetered `₹284/qtr-kW` vs metered slabs + winter ToD), and consumer-acceptance communication.
- **Potential institutional users:** MoP / PFC / REC, JERC J&K & Ladakh, KPDCL/JPDCL Commercial Wings, policy think tanks (CEEW, Prayas, CSEP).
- **Measurable operational benefits:** Evidence-backed prioritization of remaining `~2.13L` sanctioned smart meters and `~43.4k` pending DT meters to the highest-yield feeders/circles; accurate payback estimates per meter installed.
- **Minimum viable implementation (MVP):** Anonymized monthly cohort panel (50–200 feeders, 24–36 months) analyzed via `statsmodels` / R `did` (`4–6 weeks` post-data-access).
- **Commercial feasibility:** **Medium (policy/advisory grant or multilateral evaluation contract — World Bank / ADB / PFC / philanthropic climate-energy funders).**

---

## Opportunity 5 (Rank 5 — Long-Term Strategic): Censored / Curtailed Winter Demand Identification & Seasonal Resource Adequacy

- **Scientific / engineering question:** What is J&K's **true unrestricted hourly winter peak demand (MW)** and its temperature elasticity ($\text{MW}/^\circ\text{C}$), once scheduled/unscheduled curtailment (`4–8+ h`) and self-supplied diesel/inverter backup are separated out?
- **Modelling approach:** Tobit / right-censored HDD regression (`M6`) using SLDC hourly load + curtailment logs + ERA5 temperature, optionally feeding a UT-scale `PyPSA` seasonal hydro/import/BESS dispatch model.
- **Practical decision-making utility:** Corrects downward bias in peak-demand forecasts used for power-purchase contracting (`₹4.59/kWh` bus-bar) and CEA 2035–36 Resource Adequacy / storage planning.
- **Potential institutional users:** JKPTCL / SLDC J&K, JKPCL (power procurement), CEA, JERC.
- **Measurable operational benefits:** Reduced short-term winter market price exposure and better-timed banking/hydro/BESS procurement.
- **Minimum viable implementation (MVP):** Single-winter daily/hourly SLDC + ERA5 censored regression (`3–4 weeks` post-SLDC-access); defer UT-wide `PyPSA` until unrestricted MW series is validated.
- **Commercial feasibility:** **Low–Medium** (public-sector planning & donor/regulatory consulting; harder to monetize without utility data-sharing agreement).

---

## Summary Priority Matrix

| Rank | Opportunity | Data Readiness Today | MVP Timeline | Commercial Feasibility | Requires Digital Twin / `cadCAD`? |
|---:|---|---|---|---|---|
| **1** | BEE 2026 Audit & Reconciliation Engine | **Ready now** | 2–4 weeks | **High** (B2G/B2B SaaS) | **No** |
| **2** | Winter DT Failure Queue & Buffer Staging | Partial (need Pampore logs) | 4–6 weeks post-data | **Medium–High** | **No** |
| **3** | Cold-Ambient DT Thermal-Aging Pilot | Needs 1-winter pilot sensors | 1 winter season | **Medium** (R&D → AMISP edge) | **No** |
| **4** | Smart-Meter Staggered DiD Evaluation | Needs AMISP/billing cohorts | 4–6 weeks post-data | **Medium** (policy/multilateral) | **No** |
| **5** | Curtailed Winter Demand (Tobit/HDD) | Blocked (`GAP-UNRESTRICTED-MW`) | 3–4 weeks post-SLDC | **Low–Medium** | **No** |
