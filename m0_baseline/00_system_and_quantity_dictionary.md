# M0-1: Canonical System & Four-Quantity Dictionary

**Branch:** `milestone-m0-se` (base: `systems-engineering-v1` @ `c2b9a9d`)  
**Pinned References:** `mathematical-research-codex` @ `adf7c8b` · `comparative-review-codex` @ `f4268a6` (`D01`–`D12`) · `investigation-v2` @ `b1b3ccf` · `independent-research` @ `7410059`  
**Scope:** Delta clarification only — does **not** duplicate [`systems_engineering/00_system_boundary_and_objectives.md`](../systems_engineering/00_system_boundary_and_objectives.md).

---

## 1. Two Distinct System Boundaries Currently in Use

| System Label | Geography & Boundary | Primary Use | Valid Claims | Invalid Extrapolations |
|---|---|---|---|---|
| **Distribution Utility System** (`SE-0`) | **KPDCL** (primary) and **JPDCL** (comparator), inside DISCOM periphery (`33/11 kV`, DTs, LT, workshops, billing) | Architecture, `SE-0..SE-6`, `ICD-01..06`, `E2`/`E3` (future) | Utility energy accounting, asset stock-flow, SoP obligations, operational controls | Treating upstream `JKPTCL`/`SLDC`/`JKPCL` or J&K+Ladakh aggregates as internal |
| **Macro Supply-Proxy System** (`E1` only, `adf7c8b`) | **Combined J&K + Ladakh** Grid-India/POSOCO reporting area (daily energy supplied) | **Experiment `E1`** retrospective realized-weather hindcast | Whether a cold-temperature term reduces paired whole-winter daily MAE for combined supplied energy | Claiming KPDCL-only, Kashmir-only, feeder-hour peak, or **unrestricted consumer demand** |

```mermaid
flowchart LR
    subgraph MACRO["E1 Macro Proxy Boundary (Combined J&K + Ladakh)"]
        GI["Daily Energy Supplied (Grid-India/POSOCO, MU/day = GWh/day)"]
        WX["ERA5 State Weather Proxy (2m_temperature_mean)"]
        WX -->|"Realized covariate (hindcast only)"| GI
    end

    subgraph EXT["External Upstream Interfaces (ICD-01)"]
        TX["JKPTCL / ISTS / Local Hydro / SLDC J&K"]
    end

    subgraph DIST["Internal Distribution System (SE-0: KPDCL & JPDCL Separately)"]
        PER["DISCOM Periphery (Net Input)"]
        NET["33/11 kV Feeders, DTs, LT Lines"]
        END["Consumers (Metered / Prepaid / Unmetered)"]
        PER --> NET --> END
    end

    MACRO -.->|"NOT interchangeable with"| DIST
    TX -->|"Drawal, curtailment, bus cost"| PER
```

> **Boundary rule for `E1`:** `E1` executes strictly inside the **Macro Proxy Boundary** (`combined J&K + Ladakh daily supplied energy`). Outputs from `E1` enter `SE-0` solely as a **precursor diagnostic** on weather-signal value — never as KPDCL/JPDCL observations (`adf7c8b:mathematical-research/INTERFACES.md`).

---

## 2. Mandatory Four-Quantity Separation

Every dataset, equation, report table, and IV&V check **must** label which of these four physically distinct quantities it measures. Never substitute one for another.

| Quantity | Symbol & Units | Operational Definition | Typical Proxy / Dataset in Programme | Common Conflation to Prohibit |
|---|---|---|---|---|
| **1. Electricity Supplied** | $P^s(t)$ (MW) or $E^s_i = \int_{t_i}^{t_{i+1}} P^s(t)\,dt$ (MWh / GWh = MU) | Active power/energy **actually delivered** past a specified meter/periphery boundary under realized supply & outage conditions | Hunt `daily_energy_met_MU.csv` (J&K+Ladakh); KPDCL Table 22 net input (`10,783.80 MU`) — **includes technical + commercial losses** | Calling supplied MU or `daily_energy_met` *"consumer demand"* or *"end-use consumption"* |
| **2. Consumer Demand** | $D(t)$ (MW) or $E^D_i$ (MWh) | Counterfactual active power/energy consumers **would request** at the boundary under **unconstrained supply**, holding tariff, weather, heating mix, and backup fuels fixed | **None publicly observed** for J&K winters (`GAP-UNRESTRICTED-MW`, `D04`) | Estimating $D(t)$ from curtailed winters or monthly net input without availability flags |
| **3. Network / Supply Capacity** | $A(t)$ or $S_t$ (MW, kVA, A) | Binding or non-binding **physical/contractual ceiling** at that exact boundary (import quota + available hydro + feeder/DT thermal rating) | **No public interval series**; connected load (`3,538.31 MW` KPDCL) is **not** available capacity or coincident peak | Treating connected load, nameplate DT MVA sum (`5,901.61 MVA`), or `peak_met_MW` as $A(t)$ |
| **4. Unmet Demand / ENS** | $U(t) = [D(t) - A(t)]_+$ (MW) or $\text{ENS}_i = \int U(t)\,dt$ (MWh) | Unserved power/energy **during binding constraints** ($P^s(t) < D(t)$) at the same timestamp and boundary | Hunt `peak_unmet_MW` (**non-coincidence & zero-semantics unverified**, `D05`); CEA `ORDENA` `91 MU` / `400 MW` (`D04`, coincidence unverified) | Treating `peak_unmet_MW`, curtailment hours, or **post-restoration rebound** as $\text{ENS}_i$ |

### Additional Observation States (Never Collapsed into the 4 Quantities)
- **`de_energized` ($e = 0$):** Full interruption; grid flow $= 0$, $D(t)$ carries **zero likelihood information** ($\mathcal{L}_t \equiv 1$ in `M1`).
- **`telemetry_loss`:** Missing measurement (potentially informative during snowstorms); **must remain `NULL`/`missing`**, never imputed to `0`.
- **`partial_restoration`:** Subset of blocks energized; scalar multiplier $a_t$ is valid **only** if intra-interval demand is constant (`D04`).
- **`cold_load_rebound`:** Post-close transient load exceeding steady baseline $P^0_b(t)$; **not** steady-state unconstrained demand $D(t)$.
- **`billed_energy` ($E^{\text{sold}}$):** Commercial/assessed revenue-meter quantity; excludes technical + commercial losses and mixes metered with flat-assessed estimates.
