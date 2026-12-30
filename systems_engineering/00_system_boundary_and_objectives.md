# SE-0: System Boundary, Stakeholders, Competing Objectives & Epistemic Contract

**Branch:** `systems-engineering-v1` (base: `b1b3ccf`, preserving all 5 frozen refs untouched)  
**Scope:** Jammu & Kashmir Electricity Distribution System (**KPDCL** primary empirical focus; **JPDCL** summer-peaking institutional comparator)  
**Governing Interim Dispositions:** Codex `review/DISAGREEMENTS.md` (`D01`–`D12` @ `f4268a6`)

---

## 1. Mission Need Statement (MNS)

Understand the **Jammu & Kashmir electricity distribution system as a coupled physical–informational–institutional–economic system** sufficiently well to formulate scientifically defensible research questions, identifiable mathematical models, and testable operational interventions — **without treating distribution transformer (DT) failures in isolation** and **without committing prematurely to a digital twin or `cadCAD` simulation**.

## 2. System Boundary & External Interfaces

```mermaid
flowchart LR
    subgraph EXT["External Interfaces (Out of Internal Scope)"]
        GEN["Generation & ISTS Imports (JKPDCL, CGS, JKPCL)"]
        TX["Transmission & Dispatch (JKPTCL, SLDC J&K, NRLDC)"]
        NAT["National Policy & Benchmarks (MoP, CEA, BEE, PFC/REC, RDSS, NFMS)"]
        REG["Regulator (JERC J&K & Ladakh 2023/2026)"]
        ENV["Climate & Fuel Forcing (IMD, ERA5-Land, LPG/Wood/DG)"]
    end

    subgraph DIST["Internal System Boundary: J&K Distribution (KPDCL & JPDCL)"]
        PHY["Physical Network & Assets (33/11 kV, DTs, LT, Workshops)"]
        INFO["Telemetry & Information (SCADA/RT-DAS, AMR, HES/MDM, Audits)"]
        INST["Operations & Governance (Crews, Spares, Billing, Enforcement)"]
        ECON["Financial & Tariff Ledger (Revenue, Subsidy, Arrears, Capex)"]
    end

    GEN --> TX
    TX -->|"ICD-01: Drawal, Curtailment, Bus Cost"| PHY
    ENV -->|"ICD-05: Temp, Snow, Backup Fuels"| PHY
    PHY -->|"ICD-02: Metered/Unmetered Signals"| INFO
    INFO -->|"ICD-03: Outage, Loss & Billing Records"| INST
    INST -->|"ICD-04: Switching, Re-energization, DT Swaps"| PHY
    INST <--> ECON
    REG <-->|"ICD-06: SoP 2023/2026, ARR/Tariffs"| ECON
    NAT <-->|"ICD-06: CEA 2023, BEE 2026, RDSS"| ECON
```

| Layer | Inside Boundary (Modelled / Investigated) | Outside Boundary (External Interface Only) |
|---|---|---|
| Physical electricity | 33 kV / 11 kV / 22 kV / LT distribution lines, 33/11 kV receiving stations, 11/0.4 kV DTs, consumer service drops, buffer/repair workshops (Pampore, Jammu) | Upstream hydro/thermal generation (`JKPDCL`/`JKSPDC`, CGS), power trading/PPAs (`JKPCL`), 132/220/400 kV transmission (`JKPTCL`, ISTS), real-time UT balancing (`SLDC J&K`) |
| Information & telemetry | Feeder AMR, distribution SCADA/RT-DAS, consumer & DT AMI/HES/MDM, billing DB, statutory BEE audits, JPDCL reliability PDFs | National NFMS aggregation hub (REC/RECPDCL), Grid-India/NRLDC archives, weather reanalysis (`ERA5-Land`/IMD) |
| Institutional & economic | Division crews, workshops, stores, metering/billing enforcement, DISCOM revenue/receivables/ARR/gaps, local tariff slabs & unmetered billing | UT budget allocation policy, central RDSS scheme sunset (`31.03.2028`), Parliament (`sansad.in`) reporting pipeline |

## 3. Five Potentially Competing Objectives (No Premature Scalar Weighting)

| Objective ID | Objective | Measurable Indicators (Target State) | Primary Tension / Trade-Off |
|---|---|---|---|
| `O1` | **Reliability** | Feeder SAIFI/SAIDI (IEEE 1366 / JERC Schedule II), curtailment hours, DT replacement & temporary-restoration SLA (`24/48/96 h`; `6/12/24 h` per JERC 2023) | Fast post-curtailment restoration increases **cold-load pickup** and threatens `O3` (Equipment Health) |
| `O2` | **Consumer Welfare** | Affordability, metered vs. unmetered equity, winter heating thermal safety, backup DG/inverter expenditure, compensation access (JERC 2023 Schedule III) | Cost-reflective winter tariffs improve `O5` (Financial) but risk energy poverty & hooking (`O4`/`O3`) |
| `O3` | **Equipment Health** | Exposure-adjusted DT failure rate ($\Delta N_i / \int Y_i\,dt$), repeat-rewind fraction, hot-spot temperature $\theta_h$, oil BDV/moisture, workshop backlog | Running DTs hard serves peak demand (`O1`/`O2`) but accelerates thermal loss-of-life and capex (`O5`) |
| `O4` | **Operational Efficiency** | T&D loss ($1 - \eta_B$), collection efficiency ($\eta_C$), active-communicating meter share (not merely installed), workshop turnaround time, audit reconciliation error count | Curtailing high-loss unmetered feeders reduces `MU` losses (`O4`) and protects DTs (`O3`) while hurting `O1`/`O2` |
| `O5` | **Financial Sustainability** | ACS–ARR gap (`₹/kWh`), revenue gap (`₹1,779.99 cr` KPDCL / `₹1,142.85 cr` JPDCL FY26-27), subsidy share (`58.10%` KPDCL FY25-26), RDSS grant eligibility, DT repair spending | Pre-winter buffer oversizing & redundancy raise `O1`/`O3` but consume scarce working capital (`O5`) |

> **Governance Rule:** Candidate interventions in `SE-6` are evaluated as a **5-dimensional vector** across (`O1`–`O5`), never collapsed into an arbitrary weighted sum.

## 4. Stakeholder & Data Custodian Register

| Stakeholder | Role | Primary Objectives | Key Controlled Data / Interface |
|---|---|---|---|
| **KPDCL** (6 circles, 19 divisions, Central Workshop Pampore) | Primary utility | `O1`, `O3`, `O4`, `O5` | Audits, Q1–Q4 filings, buffer/workshop logs, Bemina SCADA, AMI/MDM (`ICD-02..04`) |
| **JPDCL** (Jammu divisions & workshops) | Comparator utility | `O1`, `O3`, `O4`, `O5` | Monthly SAIFI/SAIDI PDFs, audits (`GAP-JPDCL-404`), ERP/AMI RFP (`ICD-02..04`) |
| **JKPTCL / SLDC J&K / JKPCL** | Upstream operators | `O1`, `O5` | Hourly drawal, schedules, curtailment logs, bus-bar purchase cost (`ICD-01`) |
| **JERC J&K & Ladakh** | Regulator | `O1`, `O2`, `O5` | Tariff Order 06 of 2026, SoP 2023 (`376.pdf`), Oct 2026 amendment (`ICD-06`) |
| **CEA / BEE / MoP / PFC / REC** | National oversight | `O4`, `O5` | AT&C circular `30.06.2023`, BEE `30.11.2026` regs, RDSS grants, NFMS, RS Q.4148 (`ICD-06`) |
| **Consumers (metered/unmetered; urban/rural/remote)** | End users | `O1`, `O2` | Heating appliances, curtailment coping, backup DG/inverter use (`ICD-05`) |
| **Academic partners (NIT Srinagar, IIT Jammu, IUST)** | Research | `O3`, `O2`, `O4` | Power-TX HI benchmark (Wani 2026), heating studies (Anees 2024), 2021 MoU (`D11`) |

## 5. Epistemic Discipline Contract

Every statement in this workstream is tagged to one of seven distinct epistemic classes (never conflated):

1. **Established fact (primary-verified):** Direct verbatim value from a SHA-256-verified statutory/regulatory/primary document or multi-source match (e.g., `JERC 2023` Schedule I `96 h` remote DT replacement).
2. **Derived arithmetic:** Deterministic computation reproduced by checked code from verified inputs (e.g., `CAG 2011` `15,394 / 34,586 = 44.509339%`, printed `44.50`).
3. **Reported single-source:** Published in one primary or secondary document without independent underlying-ledger verification (e.g., `REC FY21-22` `28.07%` KPDCL).
4. **Genuine contradiction / disputed:** Incompatible values/rules under the same stated entity, period, and label (e.g., `D01`–`D03`, `D07`).
5. **Explicit assumption:** Untested premise required by an equation or inference (`ASM-*`; must carry a falsification test).
6. **Testable hypothesis:** Scientific claim awaiting held-out empirical validation (e.g., post-curtailment rebound accelerates Kashmir DT failure).
7. **Unresolved / blocked gap:** Missing or withheld evidence after documented search (`D01`–`D12`, `GAP-*`).
