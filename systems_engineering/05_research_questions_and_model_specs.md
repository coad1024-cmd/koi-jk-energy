# SE-5: System-Level Research Questions & Corrected Mathematical Specifications

**Branch:** `systems-engineering-v1`  
**Policy:** Incorporates every mathematical correction identified in Codex's `review/METHODOLOGICAL_CRITIQUE.md` (`f4268a6`) and preserves all `D01`–`D12` interim dispositions. **No forecasting or survival model is claimed as locally validated yet.**

---

## 1. Eight System-Level Research Questions (`RQ-01`..`RQ-08`)

| RQ | System Question | Objectives | Estimand Type | Primary Dispositions | Current Identifiability |
|---|---|---|---|---|---|
| `RQ-01` | How do AT&C rule shifts (`CEA 2017 → 2023`), internal table errors (`T22/T23/T25/T38`), imputed voltage losses (`0%/5%`), and parliamentary discrepancies (`KPDCL FY24-25`, `JPDCL FY21-22`) distort utility performance comparisons and RDSS eligibility? | `O4`, `O5` | Accounting / audit identity | `D01`, `D02`, `D03`, `D10` | **Reproducible** on dual specs; **policy-unresolved** pending MoP/utility workbooks |
| `RQ-02` | What is the actual gap between *sanctioned*, *installed*, *commissioned*, *communicating*, and *historically retrievable* telemetry across KPDCL/JPDCL feeders, DTs, and consumers — and how does reliability reporting (`JPDCL Oct 2026`, `JERC 2023/2026`) map to customer-normalized indices? | `O1`, `O4` | Measurement / data-linkage audit | `D07`, `D08`, `D10` | **Partially auditable**; needs AMISP/MDM uptime & JPDCL customer denominators |
| `RQ-03` | In Kashmir's winter-peaking system (vs. Jammu summer), what is *served* day-ahead feeder/regional demand versus *unrestricted latent demand* once curtailment, outages, behind-the-meter backup, and cold-load pickup are separated? | `O1`, `O2`, `O3` | Predictive (served) + counterfactual/bounded (latent) | `D04`, `D05` | **Weak at monthly/aggregate daily scale**; needs hourly SLDC/feeder + outage flags |
| `RQ-04` | What are exposure-adjusted DT failure rates ($\Delta N_i / \int Y_i\,dt$), repeat-rewind rates, and verified failure causes across divisions, kVA classes, and seasons? | `O1`, `O3`, `O5` | Survival / recurrent-event hazard | `D06`, `D07`, `D11` | **Unidentifiable publicly**; requires serial-level workshop + census risk sets |
| `RQ-05` | How should pre-winter DT buffer stocks and workshop repair capacity be allocated across divisions (`ED Kupwara` vs. `ED Shopian`) to meet **JERC 2023** (`24/48/96 h`, `6/12/24 h` temp) SLAs at minimum working-capital cost? | `O1`, `O3`, `O5` | Queueing / stochastic inventory control | `D06`, `D08` | **Needs 24-mo repair/dispatch lead-time flows** |
| `RQ-06` | Under winter post-curtailment rebound spikes and sub-zero ambient temperatures, how accurately do calibrated 2-state IEC 60076-7 (*Alliander v0.7.0*) vs. viscosity-adjusted nonlinear (*Roslan 2017*) thermal models predict measured top-oil and hot-spot temperatures? | `O3`, `O1` | Physical ODE parameter ID | `D09` | **Unidentifiable without 10–20 instrumented DTs** |
| `RQ-07` | How do staggered prepaid smart-meter adoption, tariff-slab switching (`₹284/qtr-kW → metered`), and billing-estimation changes *separately* affect consumption, collection, hooking displacement, and consumer welfare? | `O2`, `O4`, `O5` | Causal inference (staggered cohorts) | `D11`, `D12` | **Needs AMISP go-live dates + billing cohorts** |
| `RQ-08` | How do winter heating fuel substitutions (LPG, wood, kangri, DG/inverter) interact with electric curtailment, tariff design, and health/welfare outcomes across urban/rural/altitude strata? | `O2`, `O1`, `O5` | Empirical survey / structural welfare | `D12` | **Unrecorded publicly**; requires stratified survey |

---

## 2. Corrected Mathematical Specifications

### 2.1 Triple-Field AT&C Reconciliation (`MOD-ATC-01`, `D01`–`D02`)
For every `(utility, fiscal_year, source_document)`:
- Store **five separate fields**: `printed_atc_pct`, `capped_recomputed_pct`, `uncapped_recomputed_pct`, `effective_rule_date`, `filing_rule_applied` (plus `accounting_boundary` and `subsidy_arrears_included`).
- With $b = E_{\text{sold}} / E_{\text{net\_in}}$ and $c = (F + G - I) / E$:
  $$\text{AT\&C}_{\text{capped}} = 100(1 - b \min(c, 1)), \quad \text{AT\&C}_{\text{uncapped}} = 100(1 - bc), \quad \Delta_{\text{cap}} = 100\,b\,\max(c - 1, 0)$$
- **Hard diagnostic:** When $c \le 1$, both specs agree identically (e.g., KPDCL FY 2025–26, `c = 0.8602`) and **cannot** identify which rule the publisher used. When a gap exists despite $c \le 1$ (e.g., **JPDCL FY 2021–22: RS Q.4148 `49.81%` vs. Audit `43.26%`**), the discrepancy **cannot** be attributed to capping!

### 2.2 Corrected Delayed-Entry & Right-Censored Survival Model (`MOD-SURVIVAL-M3`, `D06`)
Let $Y_i(t) \in \{0,1\}$ be verified in-service at-risk status and $N_i(t)$ event count for **unique serial** $i$:
- Crude exposure-adjusted incidence: $\hat{\lambda} = \frac{\sum_i \Delta N_i}{\sum_i \int Y_i(t)\,dt}$ (reported **before** fitting parametric hazards!).
- For independent **delayed entry** at service age $e_i \ge 0$ and event/censoring time $t_i > e_i$ with failure indicator $\delta_i \in \{0,1\}$:
  $$\ell(\theta) = \sum_{i} \Bigl[\delta_i \ln f(t_i; \theta) + (1 - \delta_i) \ln S(t_i; \theta) - \ln S(e_i; \theta)\Bigr]$$
- **Mandatory caveat:** *Attanayake & Ratnayake (2023)* (`10.3390/fi15020045`) explicitly **excluded right-censored surviving units** (*"The data were fitted with complete data and not with incomplete (right censored) data."*). Its parameters **cannot** be used as fleet survival curves.
- For **rewound / repeatedly repaired DTs**, use multi-state or Andersen–Gill / gap-time recurrent-event bookkeeping rather than treating repeat episodes as independent first failures.

### 2.3 Corrected 2-State Transformer Thermal ODE (`MOD-THERMAL-2STATE-M4`, `D09`)
*(Replaces AGY `b1b3ccf` `M4`, which listed $\tau_w$ without a winding dynamic state and omitted reference-life normalization!)*

1. **Top-oil temperature rise** above ambient $\theta_a(t)$ (time constant $\tau_o$):
   $$\tau_o \frac{d(\Delta\theta_o)}{dt} = \Delta\theta_{o,r}\!\left(\frac{1 + K(t)^2 R}{1 + R}\right)^{n} - \Delta\theta_o(t)$$
2. **Hot-spot-to-top-oil gradient** (winding time constant $\tau_w$, load exponent $m$; or explicitly labelled 1-state quasi-steady limit $\tau_w \to 0$):
   $$\tau_w \frac{d(\Delta\theta_h)}{dt} = \Delta\theta_{h,r}\,K(t)^{2m} - \Delta\theta_h(t)$$
   *(Note: full IEC 60076-7 Eq. 2–5 uses two-exponential hot-spot factors $k_{21}, k_{22}$ — use `Alliander transformer-thermal-model` v0.7.0 as the IEC reference implementation and compare against Roslan 2017's viscosity-dependent $R_{\text{oil}}(\theta_o, \theta_a)$!)*
3. **Total hot-spot & normalized fractional Loss-of-Life (LOL):**
   $$\theta_h(t) = \theta_a(t) + \Delta\theta_o(t) + \Delta\theta_h(t)$$
   $$V(t) = \exp\!\left(\frac{15000}{383} - \frac{15000}{\theta_h(t) + 273}\right), \qquad \text{LOL}_{\text{frac}}(T) = \frac{1}{L_{\text{ref}}} \int_0^T V(t)\,dt$$
   where $L_{\text{ref}}$ is the stated reference insulation life (e.g., IEC thermally upgraded paper at $110^\circ\text{C}$, $L_{\text{ref}} \approx 180{,}000\text{ h}$ — **explicitly parameterized**, not left unnormalized). Thermal ageing remains strictly separate from all-cause mechanical/oil-theft/fault failures.

### 2.4 Corrected Censored / Curtailed Demand Observation Likelihood (`MOD-DEMAND-CENSORED-M6`, `D04`)
*(Replaces AGY `b1b3ccf` `M6`, which mistakenly evaluated the tail CDF at $Y_t$ instead of latent cap $S_t$ and omitted the $1/a_t$ Jacobian!)*

For observed supplied load $Y_t = a_t \min(D_t, S_t)$ with known availability fraction $a_t = 1 - c_t \in [0, 1]$ and continuous latent demand $D_t \mid x_t$ having density $f_D$ and CDF $F_D$:
- **Case $a_t > 0$ (active or partially available interval):**
  $$\mathcal{L}_t = \begin{cases} f_D(y_t / a_t \mid x_t) / a_t, & y_t < a_t S_t \quad (\text{uncensored interior}) \\ 1 - F_D(S_t \mid x_t), & y_t = a_t S_t \quad (\text{right-censored at latent ceiling } S_t) \end{cases}$$
- **Case $a_t = 0$ (full interruption / zero supply):** **Degenerate** — observation contributes **zero likelihood information** about $D_t$ ($\mathcal{L}_t \equiv 1$, excluded from fitting!).
- **Mandatory extra observation states (never lumped into $c_t$):** `telemetry_loss` (missing, possibly informative), `partial_restoration`, and `cold_load_rebound` (lagged state post-outage). If no uncurtailed cold observations exist, latent peak outputs **must** be reported as assumption-bounded intervals, not point estimates.
- **Validation rule:** Blocked **full-winter** and **territory/feeder** holdouts, evaluated strictly with **as-issued** forecasts and weather (never random-day splits or full-series detrending!).

### 2.5 Staggered Metering / Tariff Causal Evaluation (`MOD-DID-COHORT-M7`, `D12`)
- Separate treatment dates for: (a) physical installation, (b) live communication, (c) prepaid switching, (d) billing-estimation change.
- Use cohort-time estimators (e.g., Callaway–Sant'Anna $\text{ATT}(g,t)$), **never** raw TWFE event-study coefficients alone.
- Mandatory falsification checks: pre-trend tests, anticipation windows, spillover/hooking displacement on adjacent unmetered feeders, and missing-meter attrition bounds.
