# SE-6: Operational Interventions, Staged Exit Criteria & 5-Objective Pilot Portfolio

**Branch:** `systems-engineering-v1`  
**Commercial Discipline (`D12`):** Unverified press-based savings illustrations (e.g., AGY `b1b3ccf`'s `₹1.0–1.3 cr/winter mo` sensitivity calculation) are **strictly downgraded to non-claimable illustrations** until audited Pampore/Jammu workshop cost ledgers exist. Every intervention below specifies its **incumbent baseline, 5-objective trade-off vector (`O1`–`O5`), data gate, and falsifiable exit criterion**.

---

## 1. Staged Portfolio (Aligned to Codex `UNIFIED_DIRECTION.md` Stages A–E)

| Stage | Intervention / Pilot | Primary User / Custodian | Data Gate Today | Falsifiable Exit Criterion |
|---|---|---|---|---|
| **A** | **Statutory Audit, Reliability & Crosswalk Validator** (`scripts/stage_a_audit_validator.py`) | KPDCL/JPDCL Audit Cells, JERC, BEE-accredited auditors, PFC/REC | **Ready now** (public PDFs & rules) | Reproduces dual AT&C; catches `T22/T23`, `T25/T38`, `Annex XII`, `0%/5%` imputed norms, `1,301`-row JPDCL multiplier; **0 false positives** on legitimate temporal-change control fixtures |
| **B** | **Joined Telemetry & Asset-Registry Feasibility Audit** | Bemina/Jammu SCADA, AMISP/MDM, Pampore/Jammu workshops, SLDC | Blocked pending authorized pseudonymized sample | Quantifies join survival across effective-dated IDs, meter uptime, and outage flags; traces a predeclared sample from outage → dispatch/protection → repair ticket |
| **C1** | **Winter Served-Load Shadow Forecast** | KPDCL winter ops, SLDC J&K | Blocked on `ICD-01` hourly SLDC extract *(Hunt daily archive is CC-BY ref only after date crosswalk)* | Outperforms same-hour-last-week and calendar+temp baselines on **held-out full winters** using as-issued weather; reports cold-tail error & interval coverage |
| **C2** | **Exposure-Adjusted DT Risk & Buffer-Staging Queue** | Central Workshop Pampore, CE (Dist.), Divisional Stores | Blocked on 24-mo repair/stock flow logs (`ICD-03`) | Beats static/historical division staging (`ED Kupwara` vs `ED Shopian`) on rolling holdout SLA breaches (JERC `2023` `24/48/96 h`) and backlog |
| **D1** | **Targeted Cold-Ambient Thermal & Rebound Pilot (10–20 DTs)** | KPDCL Dist./IT Circles, NIT Srinagar, IIT Jammu, OEM test lab | Joint approval + safe sensor installation | Benchmarks *Alliander IEC 60076-7* vs. *Roslan 2017* viscosity ODE on out-of-sample cold-snap restoration cycles against reference top-oil/PT100 traces |
| **D2** | **Staggered Smart-Meter / Tariff Cohort Evaluation** | MoP/PFC/REC, JERC, KPDCL/JPDCL Commercial | AMISP go-live dates + billing panels (`ICD-04`) | Separates measurement transition, prepaid switching, and curtailment effects; documents pre-trends & spillover tests |
| **E** | **Deployment / Procurement Business Case** | Utility leadership, audit firms, RDSS funders | Completion of Stage A/B/C measurable lifts | Decision owner verifies incumbent cost, error cost, workflow adoption, and verified net benefit with uncertainty |

---

## 2. Five-Objective Trade-Off Vector (Qualitative — No Arbitrary Weights)

| Intervention | `O1` Reliability | `O2` Welfare | `O3` Equipment Health | `O4` Efficiency | `O5` Finance | Key Unintended Risk / Mitigation |
|---|---|---|---|---|---|---|
| **Stage A** Audit Validator | Indirect (exposes bad indices) | Indirect (protects SoP tracking) | Neutral | **Strong +** | **Strong +** (RDSS compliance) | Treating legitimate revisions as errors → mitigated by `D01`–`D03` control fixtures |
| **Stage B** Join Feasibility | Enabler | Neutral | Enabler | **Strong +** | Neutral | Privacy/cyber exposure → mitigated via pseudonymized extracts, no PII |
| **Stage C1** Winter Watch | **+** (fewer surprise trips) | **+** (predictable cuts) | **+** (peak warning) | **+** | **+** (procurement timing) | False alarms causing operator fatigue → measure false-alert workload explicitly |
| **Stage C2** Buffer/Repair Queue | **Strong +** (fewer SLA breaches) | **+** (shorter outages) | **+** (quality QC) | **+** | **±** (working capital vs repair cost) | Over-staging low-risk divisions → allocate by exposure-adjusted hazard, not headcount |
| **Stage D1** Thermal / Staggered Pickup | **±** (short re-energize delay vs fewer burns) | **±** (brief stagger vs multi-day DT loss) | **Strong +** | **+** (repairs existing DT meters) | **+** (avoids oversized capex) | Uncoordinated stagger worsening cold-wave stress → test on 10–20 non-critical pilot DTs first |
| **Stage D2** Prepaid/Tariff Eval | Neutral/indirect | **±** (affordability vs subsidy fairness) | **+** (if load moderated) | **Strong +** | **Strong +** (collection/gap) | Hooking displacement & vulnerable-household cutoffs → track adjacent feeders + lifeline slab |

---

## 3. Verification Gates Summary

| Gate | Requirement | Check Mechanism |
|---|---|---|
| `VG-SE1` | System boundary, 5 objectives, 4 scenarios, and `D01`–`D12` dispositions frozen | Manual + `tests/test_systems_engineering_v1.py` |
| `VG-SE2` | Bidirectional traceability (`D01`–`D12` ↔ `OBJ` ↔ `ICD` ↔ `RQ` ↔ `GAP` ↔ `MOD` ↔ `TEST`) | `test_traceability_matrix_integrity` |
| `VG-SE3` | Stage A validator catches all known primary contradictions + **0** false positives on controls | `scripts/stage_a_audit_validator.py` + `pytest` |
| `VG-SE4` | Sign-preserving parser verifier + corrected `M3`/`M4`/`M6` equations unit-tested | `scripts/independent_verify.py` + `pytest` |
| `VG-SE5` | All 5 frozen snapshots unmodified; zero secrets/local paths/restricted text staged | Git commit & leak audit |
