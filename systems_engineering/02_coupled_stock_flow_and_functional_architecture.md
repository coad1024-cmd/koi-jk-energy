# SE-2: Coupled Functional Architecture & 5-Domain Stock-Flow Consistency (SFC) Matrix

**Branch:** `systems-engineering-v1`  
**Core Principle:** Every conservation law must expose its **unobserved, residual, and error terms explicitly** — never force a stock or flow table to balance by silently absorbing discrepancies into a "loss" or "other" line (`D03`, `D06`, `D07`).

---

## 1. Coupled System Feedback Diagram (Why DT Failures Cannot Be Studied in Isolation)

```mermaid
flowchart TD
    UNM["Unmetered / Flat-Rate Share (38.9% LT KPDCL; Rs 284/qtr-kW)"] -->|"Low marginal price"| HEAT["Winter Electric Heating Load"]
    TEMP["Cold Ambient Temp (ERA5 / IMD)"] --> HEAT
    HEAT --> OVER["DT & 11 kV Feeder Overload"]
    OVER --> FAIL["DT Insulation Stress & Failure"]
    OVER --> CURT["Scheduled / Unscheduled Curtailment"]
    CURT -->|"Simultaneous appliance reconnect"| REBOUND["Post-Restoration Cold-Load Pickup"]
    REBOUND --> OVER
    FAIL --> QUEUE["Workshop Repair Backlog (824 units Nov 2026)"]
    QUEUE --> OUT["Prolonged Consumer Outage (vs. JERC 2023 24/48/96 h)"]
    OUT --> RES["Revenue Resistance, Hooking & Backup DG Use"]
    RES --> REV["Lower Collection & Higher Subsidy Share (58.10%)"]
    REV -->|"Constrained capex/spares"| QUEUE
    AMI["Prepaid AMI Rollout (RDSS Rs 1,064 Cr)"] -.->|"Intended breaker"| UNM
    AMI -.->|"Telemetry if maintained"| OVER
```

---

## 2. Five-Domain Stock-Flow Consistency (SFC) & Accounting Ledger

### 2.1 Domain A — Energy Balance (`MU`, per Period $t$)

$$E^{\text{purch}}_t - L^{\text{tx}}_t + E^{\text{emb}}_t - E^{\text{trade}}_t = E^{\text{net\_in}}_t$$
$$E^{\text{net\_in}}_t = E^{\text{bill,m}}_t + E^{\text{bill,u}}_t + L^{\text{tech}}_{33,t} + L^{\text{tech}}_{11,t} + L^{\text{tech}}_{\text{LT},t} + L^{\text{comm}}_t + R^{\text{err}}_t$$

| Term | Observed in Public Corpus? | Verified Defect / Disposition |
|---|---|---|
| $E^{\text{purch}}_t, E^{\text{net\_in}}_t$ | Monthly (Table 22) & quarterly (Q1–Q4 / Table 23) | **Contradiction (`D03`):** Q1 `+387.00 MU`, Q3 `−678.92 MU`, Q1–Q4 sum `11,196.17` vs `11,255.66 MU`; `Mar-26` net input exceeds purchase by `+85.06 MU`. |
| $L^{\text{tech}}_{33,t}, L^{\text{tech}}_{11,t}, L^{\text{tech}}_{\text{LT},t}$ | **No** (Annual Table 24 blank) | **Imputed norm (`D03`):** Q1–Q4 scans fix $L_{33} \equiv 0$, $L_{11} \equiv 0.05 \cdot E^{\text{bill}}_{11}$, dumping **`98.68%` (`3,707.96 MU`)** into LT residual — **must NOT be used as technical-loss ground truth.** |
| $R^{\text{err}}_t$ (unreconciled residual) | Implicitly hidden inside T&D / LT loss | **Required explicit column** in Stage A validator (`T25` vs `T38` circle mismatch = `±243.21 MU`!). |

### 2.2 Domain B — Cash, Subsidy & Receivables (`₹ Cr`, per Period $t$)

- Let $E$ = revenue from sale of energy (incl. subsidy booked), $F = E - S^{\text{booked}} + S^{\text{received}}$ (adjusted revenue, subsidy-received basis incl. tariff-subsidy arrears per CEA `30.06.2023` Addendum Row 3), $G$ = opening debtors (excl. unbilled revenue), $I = H_{\text{closing}} + W_{\text{writeoff}}$ (adjusted closing debtors).
- Billing efficiency $b = E^{\text{sold}} / E^{\text{net\_in}}$; Collection efficiency $c = (F + G - I) / E$.
- **Dual AT&C identity (`D01`–`D02`):**
  $$\text{AT\&C}_{\text{capped}} = 100\,(1 - b \min(c, 1)), \qquad \text{AT\&C}_{\text{uncapped}} = 100\,(1 - bc)$$
  $$\Delta_{\text{cap}} = \text{AT\&C}_{\text{capped}} - \text{AT\&C}_{\text{uncapped}} = 100\,b\,\max(c - 1, 0)$$
- **Mandatory schema rule:** Never collapse $b$, $c$, printed AT&C, capped AT&C, and uncapped AT&C into one column. Always store `effective_rule_date` separately from `filing_rule_applied`. Note **JPDCL FY 2021–22** (`49.81%` vs `43.26%`, `D02`) proves $\Delta_{\text{cap}}$ does *not* explain every cross-source discrepancy!

### 2.3 Domain C — DT Asset Fleet & Workshop Stock-Flow (`count`, per Division × kVA × Period $t$)

$$N^{\text{inst}}_{t+1} = N^{\text{inst}}_t + N^{\text{cap\_add}}_t + N^{\text{swap\_in}}_t - N^{\text{swap\_out}}_t - N^{\text{retire}}_t$$
$$S^{\text{buf}}_{t+1} = S^{\text{buf}}_t + N^{\text{new}}_t + N^{\text{rep\_out}}_t - N^{\text{issued}}_t - N^{\text{scrap}}_t$$
$$W^{\text{ws}}_{t+1} = W^{\text{ws}}_t + N^{\text{fail\_in}}_t - N^{\text{rep\_out}}_t - N^{\text{condemned}}_t$$

| State Distinction Required (`D06`–`D07`) | Why Critical |
|---|---|
| Unique serial asset vs. installation site (`site_id ≠ serial_id`) | Rewound/swapped DTs relocate across sites; confusing site failures with asset lifetimes breaks survival hazard fits. |
| First failure vs. repeat/recurrent failure episode | Annual failure rates (`27.14%` CEA, `28.07%` REC, `44.51%` CAG 2011) may double-count repeat failures on the same serial unit. |
| Workshop backlog stock $W^{\text{ws}}$ (`824` snapshot) vs. annual failure flow $N^{\text{fail\_in}}$ | Point-in-time queue cannot be converted to an annual failure rate without repair throughput $N^{\text{rep\_out}}$. |
| Exposure-time $Y_i(t) \in \{0,1\}$ (in-service asset-days) | Denominator for true hazard incidence $\sum_i \Delta N_i / \sum_i \int Y_i(t)\,dt$; excludes standby buffer units. |

### 2.4 Domain D — Meter & Telemetry Lifecycle State Machine (`count`, `D07`)

$$\text{Sanctioned} \xrightarrow{\text{AMISP/RDSS}} \text{Installed} \xrightarrow{\text{energized + bound}} \text{Commissioned} \xrightarrow{\text{HES heartbeat}} \text{Communicating} \xrightarrow{\text{archive + QA}} \text{Retrievable}$$

> **Strict Rule:** Reports must never conflate stages. A consumer/DT meter counted as *Installed* (`16,383` DT meters in KPDCL `T12/T36/Q4 p.4`) can simultaneously be **non-Communicating** (Oct 2025 audit: *"very few DT meters are functional"*).

### 2.5 Domain E — Regulatory Service Obligation & Penalty State Machine (`JERC 2023`, `D08`)

Every DT failure / outage event enters **three distinct, non-interchangeable legal tracks** under **JERC 2023 (`376.pdf`)** *(superseding the 2015 template for local planning)*:
1. **Temporary restoration clock (Schedule I, item 6):** `6 h` Urban / `12 h` Rural / `24 h` Remote (mobile DT or backup).
2. **Guaranteed replacement clock (Schedule I, item 6):** `24 h` Urban / `48 h` Rural / **`96 h` Remote** *(2015 template had `60 h`!)*.
3. **Overall compliance & compensation:** Schedule II item 4 (`≥95%` replaced within limits; separate aggregate targets `10/18/42 h`) and Schedule III item 6 (manual compensation — distinct from 2015 `₹150/day/consumer` template). **October 2026 amendment** adjusts reliability-reporting rules (`D08`: exact operative text still requires verification).
