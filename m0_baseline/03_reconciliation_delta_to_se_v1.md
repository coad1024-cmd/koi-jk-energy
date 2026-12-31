# M0-4: Reconciliation Delta Against `systems-engineering-v1` (`c2b9a9d`)

**Branch:** `milestone-m0-se`  
**Purpose:** Thin **patch table** (NOT a duplicate copy) reconciling the four joint adjudication points raised in `mathematical-research-codex@adf7c8b:mathematical-research/INTERFACES.md` against `systems-engineering-v1@c2b9a9d`, while keeping all `D01`–`D12` interim dispositions **unchanged (`unresolved-preserved`)**.

> Frozen files on `c2b9a9d` are **not** modified by this delta. Downstream M1+ work must apply these interpretations when reading `SE-2`..`SE-6`.

---

## 1. Patch Table (`INTERFACES.md` §1–4 Reconciliation)

| Delta ID | Target File (`c2b9a9d`) | Issue Flagged by `adf7c8b` | Required Interpretation / Patch (Apply in M1+) | Dispositions |
|---|---|---|---|---|
| `DEL-01` | `SE-4` CSV (`D04`, `D05`) & `SE-6` Stage `C1` | `E1` (public daily realized-weather hindcast, combined J&K+Ladakh) was **not** separated from `C1` (issue-time utility-hour shadow forecast, KPDCL/JPDCL) | Split traceability row `C1` into **`E1` (precursor macro hindcast, `M1`/`ICD-01E`/`ICD-05E`)** and **`C1` (blocked operational shadow forecast, requires frozen issue-time weather + SLDC hourly MW)**. Never mark `C1` passed via `E1`. | `D04`, `D05` |
| `DEL-02` | `SE-5 §2.3` (`MOD-THERMAL-2STATE-M4`) | Writes **top-oil *rise* $\Delta\theta_o$** without the ambient-temperature derivative term $\tau_o \dot\theta_a$ (diverges under varying $\theta_a$!) and without **core energization flag $e \in \{0,1\}$** (diverges during de-energized outages!). Also uses winding exponent $K^{2m}$ vs. `M2b`'s $K^{m}$. | **Adopt `M2b` absolute-temperature form** ($\tau_o \dot\theta_o = [\theta_a + e\,\Delta_{o,r}((1+RK^2)/(1+R))^n] - \theta_o$) as canonical for outage/variable-ambient runs; retain explicit $m_{\text{M2b}} = 2\,m_{\text{SE-5}}$ conversion note; keep `LOL_frac = H_eq / L_ref` normalization from `SE-5 §2.3`! Flag oil-rise approximation as valid **only** when $\dot\theta_a \approx 0$ and $e = 1$. | `D09` |
| `DEL-03` | `SE-5` (`RQ-04..06`) & `SE-6` (`C2`, `D1`) | Heuristic numbers (`10–20` instrumented DTs, `24 mo` workshop logs, `2–4 wk` MVPs) read like locked engineering requirements | Reclassify all numeric pilot counts/durations as **`provisional proposals`** pending statistical power, event-frequency, design-class coverage, and sensor-placement checks with actual custodians. | `D06`, `D09`, `D12` |
| `DEL-04` | `SE-2 §1` feedback diagram & `SE-6` coupling arrows | Causal arrows (unmetered tariff → heating → overload → burnout → curtailment → rebound → revenue resistance) could be read as established local mechanisms | Tag **every** causal/behavioural arrow in `SE-2 §1` as a **`testable hypothesis`**, distinct from **accounting/conservation laws** in `SE-2 §2`. Specifically: thermal exposure (`M2`) → failure hazard (`M3`) is unproven locally (`D09`); repair completion → restored service requires stock/dispatch/transport/installation/availability steps. | `D04`, `D06`, `D09`, `D12` |

## 2. Preserved `D01`–`D12` Status Confirmation

Zero disagreements from `f4268a6:review/DISAGREEMENTS.md` were closed or downgraded by M0:
- `D01`–`D03` (AT&C rules, parliamentary KPDCL/JPDCL discrepancies, `T22/T23/T25/T38`, `0%/5%/98.68%` imputed voltage norms): **unresolved-preserved**
- `D04`–`D05` (served vs. latent demand, observation likelihood, Hunt duplicate/missing/conflicting dates & `r²` artifact mismatch): **unresolved-preserved**
- `D06`–`D08` (DT denominators/CAG `44.50` vs `44.5093%`, Annexure XII vs T12/T36/Q4 & `p.61/p.63` stale prose, JERC 2023/Oct 2026 amendment & JPDCL `1,301`-row SAIFI/SAIDI): **unresolved-preserved**
- `D09`–`D12` (thermal/HI transfer, retrieval/parser limits, access/IIT Jammu MoU outcomes, causal AMI/commercial value): **unresolved-preserved**
