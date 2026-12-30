# Mathematical & Computational Model Catalogue and Open-Source Framework Assessment

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Policy (Amendment 4):** Every shortlisted mathematical or computational model is documented across all nine required fields: **equations, state variables, parameters, assumptions, required datasets, available datasets, parameter identifiability, validation methodology, and computational requirements**. **No assumption is made that a digital twin or `cadCAD` is the required solution**; modelling recommendations follow evidence and data availability.

---

## 1. Model Selection Principle

In J&K distribution research today, the binding constraint is **not solver sophistication** — it is **data observability and accounting validity** (`~66.4%` unmetered DTs per Audit Tables 12/36, non-functional DT meters per Oct 2025 field audit, missing cause-wise failure logs, and absent unrestricted MW demand series). Complex agent-based or whole-grid digital twins (`cadCAD`, full co-simulation) would be **unidentifiable** against currently public J&K data and risk manufacturing false precision.

---

## 2. Shortlisted Model Dossiers (9-Field Specification)

### M1 — Dual Versioned AT&C Loss Accounting Identity (`MOD-ATC-01-CAPPED` & `MOD-ATC-01-UNCAPPED`)

- **Equations:**
  - Billing Efficiency: $\eta_B = \frac{E_{\text{billed}}}{E_{\text{input}}}$, where T&D loss is $L_{T\&D} = (1 - \eta_B) \times 100$.
  - Collection Efficiency (CEA Annexure-A Row J, `30.06.2023`): $\eta_C = \frac{F + G - I}{E}$, where $F$ = adjusted revenue (subsidy-received basis), $G$ = opening debtors, $I$ = adjusted closing debtors (incl. write-offs), $E$ = revenue from sale of energy (incl. subsidy booked).
  - **Capped spec (`CEA 02.06.2017` / KPDCL Table 23 printed formula / MoP RS Q.4148):**
    $$\text{AT\&C}_{\text{capped}} = \left(1 - \eta_B \cdot \min(\eta_C, 1)\right) \times 100$$
  - **Uncapped spec (`CEA 30.06.2023`, effective FY 2023–24 onwards):**
    $$\text{AT\&C}_{\text{uncapped}} = \left(1 - \eta_B \cdot \eta_C\right) \times 100$$
- **State variables:** $E_{\text{input}}$ (MU), $E_{\text{billed}}$ (MU), $E, F, G, I$ (₹ cr), $\eta_B, \eta_C \in \mathbb{R}_+$.
- **Parameters:** Cap rule flag $\kappa \in \{\text{true}, \text{false}\}$; reconciliation tolerance $\tau = 0.5\text{ pp}$.
- **Assumptions:** `ASM-ATC-CAP` (status: `contested`) — open access/wheeling excluded from $E_{\text{input}}$ and $E_{\text{billed}}$; unbilled revenue excluded from debtors; arrears subsidy included in $F$.
- **Required datasets:** Annual/quarterly audited energy balance ($A$–$D$) and receivable/subsidy schedules ($E$–$I$).
- **Available datasets:** `data/derived/discom_annual_losses.parquet` (KPDCL FY 2021–22 to FY 2025–26, JPDCL FY 2021–22), `sansad_rs_au4148_rdss_jk` (FY 2021–22 & FY 2024–25). Missing: JPDCL FY 2022–23 & FY 2023–24 (`GAP-JPDCL-404`).
- **Parameter identifiability:** **Exactly identified** once $\kappa$ is fixed; **policy-ambiguous** across sources until MoP/PFC reconciles RS Q.4148 (`38.47%`) vs CEA 2023 (`33.65%`).
- **Validation methodology:** Implemented and tested in `scripts/verify_evidence.py::check_atc_identity()`; unit-tested in `tests/test_workstream1_hardening.py` (verifies KPDCL FY 2022–23..2025–26 dual outputs).
- **Computational requirements:** $O(1)$ arithmetic per utility-year; runs in `< 1 ms` in Python/DuckDB.

---

### M2 — Distribution Transformer Failure Rate & Workshop Stock-Flow Balance (`MOD-DT-01`)

- **Equations:**
  - Annualized failure rate: $r_t = \frac{N_{\text{fail}, t}}{N_{\text{inst}, t}} \times 100$.
  - Stock-flow conservation (workshop/buffer):
    $$S_{t+1} = S_t + N_{\text{new}, t} + N_{\text{repaired}, t} - N_{\text{issued}, t} - N_{\text{scrapped}, t}$$
    $$W_{t+1} = W_t + N_{\text{fail}, t} - N_{\text{repaired}, t} - N_{\text{condemned}, t}$$
- **State variables:** $S_t$ (buffer stock DTs), $W_t$ (damaged/repairable workshop backlog), $N_{\text{inst}, t}$ (installed fleet).
- **Parameters:** Failure rate $r_t$, workshop repair throughput rate, scrap fraction, lead time $L$ (days) vs JERC SoP 2015 SLA (`24h` urban, `48h` rural, `60h` remote).
- **Assumptions:** `ASM-DT-DENOM` (`untested`) — consistent definition of "failure" (winding burn vs minor oil top-up) and denominator ($N_{\text{inst}, t}$ average vs year-end).
- **Required datasets:** Annual/monthly $N_{\text{fail}, t}$, $N_{\text{repaired}, t}$, $N_{\text{condemned}, t}$, $S_t$, $W_t$, disaggregated by division and kVA rating.
- **Available datasets:** `data/derived/india_dt_benchmark_fy20_21.parquet` (`27.14%` KPDCL, `26.00%` JPDCL, no denominators); `data/derived/kpdcl_winter_stock_nov2026.parquet` (`1,096` buffer, `824` backlog, `49,008`/`49,935` installed snapshot). **Missing:** continuous monthly flows ($N_{\text{fail}}, N_{\text{repaired}}$) and cause splits (`GAP-DT-CAUSES`).
- **Parameter identifiability:** **Partially identifiable** (stock snapshots exist; flow rates missing, except single press figure `1,043` in Nov 2024).
- **Validation methodology:** Conservation check in `verify_evidence.py::check_dt_stock_flow()` + JERC SoP SLA stress simulation (queueing model) once monthly flow logs are obtained.
- **Computational requirements:** Negligible (`< 10 ms` discrete-time Python/NumPy; queuing Monte Carlo `< 2 s` for 10,000 winters).

---

### M3 — Two-/Three-Parameter Weibull Survival & Hazard Model for DT Fleets

*(Source: Attanayake & Ratnayake, 2023, Future Internet, `10.3390/fi15020045`, `oa_weibull_dt_2023`, CC-BY)*

- **Equations:**
  - Reliability function (2-parameter Weibull): $R(t) = \exp\!\left(-\left(\frac{t}{\eta}\right)^{\beta}\right)$, failure probability $F(t) = 1 - R(t)$.
  - Hazard (failure) rate: $h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$ ($\beta < 1$: infant mortality; $\beta \approx 1$: random; $\beta > 1$: wear-out).
  - With right-censoring (in-service surviving DTs), log-likelihood:
    $$\ell(\beta, \eta) = \sum_{i \in \mathcal{F}} \ln f(t_i; \beta, \eta) + \sum_{j \in \mathcal{C}} \ln R(t_j; \beta, \eta)$$
  - Optional Cox PH / Accelerated Failure Time (AFT) extension for winter loading covariates $x_i$: $h(t \mid x_i) = h_0(t)\exp(\gamma^\top x_i)$.
- **State variables:** Time-to-failure $t \ge 0$ (years or winter-cycles), censoring indicator $\delta_i \in \{0, 1\}$.
- **Parameters:** Shape $\beta > 0$, scale/characteristic life $\eta > 0$, optional location $t_0$ (3-parameter) and covariate vector $\gamma$ (kVA rating, rural/urban, metering status, division, peak load ratio).
- **Assumptions:** Independent lifetimes conditional on covariates; non-informative censoring; stationary failure mechanism unless time-varying covariates are included.
- **Required datasets:** Unit-level DT registry with commission/manufacture date, kVA, location, failure date (or surviving census date), repair/rewind indicator, and ideally cause code.
- **Available datasets:** **Not publicly available** for KPDCL/JPDCL (`GAP-DT-CAUSES`). Publicly reproducible only on external benchmarks (e.g., Ceylon Electricity Board workflow in `oa_weibull_dt_2023`).
- **Parameter identifiability:** **Unidentifiable** from aggregate `27.14%` rate alone; **strongly identifiable** once anonymized Pampore/Jammu workshop + commissioning registry ($n \ge 500$ DTs) is obtained. Note: distinguishing **repairable recurrent events** (NHPP / Andersen-Gill) from single-failure replacement is critical for rewound KPDCL DTs.
- **Validation methodology:** Temporal/division cross-validation, Anderson-Darling / KS goodness-of-fit, concordance index ($C$-index), Brier score calibration across winter holdout years.
- **Computational requirements:** Trivial (`lifelines` / `scipy.stats` / `scikit-survival`); fits `50,000` units in `< 2 s` on 1 CPU core.

---

### M4 — Transformer Thermal-Electrical Aging & Top-Oil Model (Cold-Ambient Extended)

*(Sources: Roslan et al., 2017, Energies, `10.3390/en10111843`, `oa_top_oil_model_2017`, CC-BY; IEC 60076-7 / IEEE C57.91-2011)*

- **Equations:**
  - Thermal-electrical analogy ODE (top-oil temperature $\theta_o$):
    $$\tau_o \frac{d\theta_o}{dt} = \left[\Delta\theta_{o,r}\left(\frac{1 + K(t)^2 R}{1 + R}\right)^{n} + \theta_a(t)\right] - \theta_o(t)$$
  - Nonlinear oil-to-tank thermal resistance (Roslan et al., 2017): $R_{\text{oil}} = \frac{1}{h(\theta_o, \theta_a) A}$, where convection coefficient $h$ depends on oil viscosity $\mu(\theta_o)$ (critical in sub-zero Kashmir winters!).
  - Winding hot-spot temperature: $\theta_h(t) = \theta_o(t) + \Delta\theta_{h,r} K(t)^{2m}$.
  - Arrhenius relative aging rate (IEC 60076-7 thermally upgraded paper):
    $$V(t) = \exp\!\left(\frac{15000}{383} - \frac{15000}{\theta_h(t) + 273}\right), \quad \text{LOL} = \sum_t V(t)\,\Delta t$$
- **State variables:** $\theta_o(t)$ (°C), $\theta_h(t)$ (°C), cumulative loss-of-life $\text{LOL}(t)$.
- **Parameters:** Load ratio $K(t) = I(t)/I_r$, ambient temperature $\theta_a(t)$, load-to-no-load loss ratio $R$, oil/winding time constants $\tau_o, \tau_w$, exponents $n, m$, oil viscosity curve parameters.
- **Assumptions:** Homogeneous winding current (ignores **3-phase unbalance** unless phase-level currents supplied); steady oil level (invalid for oil-theft/leaking DTs); ignores rapid dielectric breakdown from moisture/condensation.
- **Required datasets:** 15-min or hourly DT phase-current load profiles $K(t)$, local ambient temperature $\theta_a(t)$, DT kVA/loss nameplate ($R, \Delta\theta_{o,r}, \Delta\theta_{h,r}$), optional IR/sensor $\theta_o$ for calibration.
- **Available datasets:** Ambient $\theta_a(t)$ is publicly available (IMD / ERA5 reanalysis). **DT load profiles $K(t)$ exist inside functional smart DT meters (`16,383`–`26,365` reported installed, though audit flags non-functionality) and are NOT public.**
- **Parameter identifiability:** Nameplate parameters $(R, \Delta\theta_{o,r})$ fixed by IS 1180 / BEE star rating; $\tau_o, n$ identifiable only with pilot sensor logging on 10–30 instrumented DTs across a Kashmir winter (especially testing post-curtailment **rebound loading** spikes!).
- **Validation methodology:** Out-of-sample RMSE/MAE of predicted $\theta_o(t)$ vs thermocouple/PT100 sensors over cold-snap curtailment-restoration cycles (comparing standard IEC 60076-7 vs viscosity-adjusted thermal resistance).
- **Computational requirements:** Extremely low (`scipy.integrate.solve_ivp` / Euler step); simulating `50,000` DTs for 1 year at 15-min steps takes `< 30 s` vectorized in NumPy.

---

### M5 — Hybrid GRA-AHP-ANN Transformer Health Index (Power Transformer Benchmark)

*(Source: Wani, Ranga, Gupta & Aiswarya, 2026, IEEE TDEI, `10.1109/tdei.2026.3757810` — **closed-access abstract only**)*

- **Equations (abstract-level conceptual summary; exact weights/hyperparameters NOT publicly inspected):**
  - GRA grey relational coefficient $\xi_i(k) = \frac{\Delta_{\min} + \rho\Delta_{\max}}{\Delta_i(k) + \rho\Delta_{\max}}$ (normalizing `"smaller-the-better"` and `"larger-the-better"` test metrics).
  - AHP pairwise weighting vector $\mathbf{w}$ across diagnostic attributes ($\sum w_k = 1$).
  - ANN mapping $\widehat{\text{OHI}} = f_\theta(\mathbf{w} \odot \boldsymbol{\xi})$.
- **State variables:** Diagnostic attribute vector (not disclosed in abstract; typically DGA, BDV, moisture, acidity, furans for power transformers).
- **Parameters:** Distinguishing coefficient $\rho$, AHP pairwise matrix, ANN weights $\theta$.
- **Assumptions:** Routine laboratory oil/diagnostic tests exist per asset; IEEE C57.101/C57.106 baselines apply.
- **Required datasets:** Multi-attribute diagnostic oil/electrical records for hundreds of transformers.
- **Available datasets:** Private KPDCL + HPSEB dataset (`730` **power transformers**); **not public**, and **not available for KPDCL DTs**.
- **Parameter identifiability:** Unreproducible externally without the full paper and KPDCL/HPSEB dataset. **Do not adopt as a DT model** without verifying whether DT-level diagnostic inputs exist (currently they do not).
- **Validation methodology:** Reported in abstract as MSE, RMSE, $R^2$, and `97.12%` accuracy vs IEEE C57.101-2019 & C57.106-2016 (full train/test split and cross-utility generalization uninspected).
- **Computational requirements:** Light (minutes on CPU for $n=730$ tabular ANN).

---

### M6 — Censored / Curtailed Winter Demand Decomposition Model (Proposed Candidate)

- **Equations:**
  - Observed supplied energy $Y_t = \min(D_t^*, S_t) \cdot (1 - c_t)$ where $D_t^*$ is latent unrestricted demand, $S_t$ is feeder/grid supply cap, and $c_t \in [0, 1]$ is scheduled/unscheduled curtailment fraction.
  - Latent heating demand specification (HDD regression / Tobit-censored model):
    $$D_t^* = \alpha_0 + \alpha_1\,\text{HDD}_t(T_{\text{base}}) + \alpha_2\,\text{HDD}_t^2 + \mathbf{z}_t^\top\boldsymbol{\beta} + \varepsilon_t$$
    where $\text{HDD}_t = \max(0, T_{\text{base}} - T_{\text{amb}, t})$.
  - Right-censored log-likelihood when feeder is curtailed ($I_t = 1$): $\ln\bigl(1 - \Phi((Y_t - \mu_t)/\sigma)\bigr)$, uncensored otherwise.
- **State variables:** Latent unrestricted demand $D_t^*$ (MW or MU), curtailment indicator $I_t$, supplied load $Y_t$.
- **Parameters:** Base temperature $T_{\text{base}}$ (e.g., 15–18 °C), heating sensitivity $\alpha_1, \alpha_2$, calendar/daylight controls $\boldsymbol{\beta}$, noise $\sigma$.
- **Assumptions:** `ASM-CURTAIL-TRUNC` (`plausible`) — curtailment schedules are conditionally exogenous to short-term temperature noise *or* explicitly observed; rebound demand after restoration is modelled separately (lagged $c_{t-1}$ term).
- **Required datasets:** Daily/hourly feeder or SLDC drawal $Y_t$, curtailment/outage logs $c_t$ or $I_t$, meteorological temperature $T_{\text{amb}, t}$.
- **Available datasets:** Monthly KPDCL net input (`data/derived/kpdcl_monthly_fy25_26.parquet`, 12 rows — **too coarse** for Tobit/hourly identification); public ERA5/IMD temperature. **Missing:** SLDC hourly load + curtailment logs (`GAP-UNRESTRICTED-MW`).
- **Parameter identifiability:** **Weak at monthly resolution** (12 points, confounded with metering/theft); **strongly identifiable** with 1+ winter of daily/hourly feeder SCADA/SLDC traces plus published curtailment schedule.
- **Validation methodology:** Holdout cold-snap weeks, check predicted vs actual supply on **un-curtailed** feeders (control group), compare implied rebound spikes post-restoration.
- **Computational requirements:** Seconds on 1 CPU core (`statsmodels` / `scipy.optimize` / `PyMC`).

---

### M7 — Quasi-Experimental Evaluation of Smart Metering & Prepaid Tariff Effects

- **Equations (Difference-in-Differences / Staggered Adoption Event Study):**
  $$y_{it} = \alpha_i + \lambda_t + \sum_{k \neq -1} \delta_k \cdot \mathbf{1}[t - g_i = k] + \theta X_{it} + u_{it}$$
  where $y_{it}$ = feeder billed energy, billing efficiency $\eta_{B,it}$, or DT failure count for feeder/DT $i$ in month $t$, and $g_i$ is smart-meter rollout cohort date.
- **State variables:** Treatment cohort $g_i$, monthly outcome $y_{it}$, weather/season controls $X_{it}$.
- **Parameters:** Cohort-time ATTs $\delta_k$ (Callaway–Sant'Anna estimator to avoid TWFE bias).
- **Assumptions:** Parallel pre-trends; no spillovers across adjacent feeders (verify load transfers/hooking displacement).
- **Required datasets:** Feeder/DT-level panel covering rollout dates, billed MU, input MU (from working meters), and DT failures.
- **Available datasets:** **Not public yet** (held internally in KPDCL/JPDCL AMISP/MDM and Billing DB).
- **Parameter identifiability:** High once phased rollout cohort dates (`12.38L` consumer smart meters installed) are joined with billing & feeder ledgers.
- **Validation methodology:** Pre-trend F-tests, placebo rollout dates, spillover tests on neighbouring unmetered feeders.
- **Computational requirements:** Seconds in Python (`statsmodels` / `linearmodels`) or R (`did`).

---

## 3. Neutral Open-Source Framework Matrix

| Framework | Primary Use Case | Fits J&K Data Today? | Key Pros | Key Limitations / Verdict |
|---|---|---|---|---|
| **DuckDB + Python (`scipy`/`statsmodels`/`lifelines`)** | Accounting checks, panel DiD, Weibull survival, Tobit demand, thermal ODEs | **Yes (now)** | Zero-server, fast, reproducible, already deployed in Arch B | **Primary recommended stack** for all Phases 1–2 empirical work |
| **`pandapower`** | 11/33 kV AC load flow, voltage drop, $I^2R$ technical loss separation | **Partial** (needs feeder GIS/R-X) | Pure Python, great for feeder-level studies & RDSS reinforcement tests | Cannot run without representative feeder topology; use on 3–10 pilot feeders |
| **`OpenDSS`** | Unbalanced 3-phase LT/11 kV distribution, harmonic/heating rebound | **Partial** (needs LT topology) | Industry-standard unbalanced 3-phase solver; Python COM/Direct | High topology data requirement; justified only for instrumented pilot DTs |
| **`GridLAB-D`** | End-use thermal heating + feeder distribution co-simulation | **No (deferred)** | Couples building HVAC physics with distribution grid | Steep calibration burden; no public Kashmir end-use load curves yet |
| **`PyPSA` / `oemof` / `Calliope`** | UT-wide seasonal hydro/import dispatch, BESS/storage sizing, RA | **Yes (UT scale)** | Open, linear/MILP, well-suited for CEA 2035-36 Resource Adequacy cross-check | Overkill for DT-level failure modelling; useful for **winter peak/import** track |
| **`cadCAD` / Digital Twin** | Complex coupled stateful agent-based mechanism simulations | **No (NOT justified)** | Useful for multi-agent feedback rules when micro-parameters are known | **Defer.** Premature without validated failure causes, load curves, or behavioral elasticities |
