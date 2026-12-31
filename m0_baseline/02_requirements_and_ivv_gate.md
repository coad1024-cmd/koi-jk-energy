# M0-3: M0 Requirements & Independent Verification (IV&V) Gate Checklist

**Branch:** `milestone-m0-se`  
**Governance Separation:** Systems Engineering Lead authors M0 artefacts; **Independent Verification (IV&V)** (separate reviewer branch, e.g. `independent-validation-claude` / Codex) + **Human Programme Lead** execute sign-off. **No checkbox below may be self-certified by the author.**

---

## 1. Testable M0 Requirements (`REQ-M0-*`)

| Req ID | Requirement Statement | Verification Method | Satisfied By | Status |
|---|---|---|---|---|
| `REQ-M0-01` | Distinctly define and separate *electricity supplied*, *consumer demand*, *network/supply capacity*, and *unmet demand*, plus 5 auxiliary observation states | Document inspection against equations & terminology | `m0_baseline/00_system_and_quantity_dictionary.md` | `[ ]` IV&V pending |
| `REQ-M0-02` | Explicitly isolate `E1`'s combined J&K–Ladakh macro proxy boundary from `SE-0`'s KPDCL/JPDCL distribution boundary | Diagram + scope-table inspection | `m0_baseline/00_system_and_quantity_dictionary.md` | `[ ]` IV&V pending |
| `REQ-M0-03` | Specify binary `GO / NO-GO` input-audit gates for `E1` covering raw CSV integrity, duplicates/conflicts, K/°C unit, UTC/IST alignment, spatial mask, post-2019 continuity, and complete-winter folds | Gate-table audit vs. `EXPERIMENTS.md#e1` (`adf7c8b`) | `m0_baseline/01_e1_interface_and_data_gate.md` | `[ ]` IV&V pending |
| `REQ-M0-04` | Reconcile all 4 joint adjudication points in `adf7c8b:mathematical-research/INTERFACES.md` without duplicating `SE-0..SE-6` or `M0..M3` | Diff/patch audit vs. `c2b9a9d` & `adf7c8b` | `m0_baseline/03_reconciliation_delta_to_se_v1.md` | `[ ]` IV&V pending |
| `REQ-M0-05` | Preserve all `D01`–`D12` interim dispositions verbatim (`unresolved-preserved`); zero silent reconciliation | Cross-check vs. `f4268a6:review/DISAGREEMENTS.md` | `03_reconciliation_delta_to_se_v1.md`, `04_evidence_error_risk_register.md` | `[ ]` IV&V pending |
| `REQ-M0-06` | Classify existing evidence/validation errors into `E1`-blocking vs. non-`E1` programme-wide risks with concrete impact & remediation owner | Risk-register inspection vs. frozen verification files | `m0_baseline/04_evidence_error_risk_register.md` | `[ ]` IV&V pending |
| `REQ-M0-07` | Zero edits to any frozen branch/worktree, zero new infrastructure/code, zero E1 execution, zero comprehensive lit review, zero secrets or workstation paths | Git diff + worktree HEAD audit + grep scan | Git commit on `milestone-m0-se` | `[ ]` IV&V pending |

---

## 2. Independent Verification (IV&V) Sign-Off Checklist (M0 → M1 Transition)

- `[ ]` **IV&V-01 (Scope & Non-Duplication):** Confirm `git diff c2b9a9d..HEAD --stat` touches **only** `m0_baseline/` (5 Markdown files) and duplicates zero `SE-*` / `M*` documents.
- `[ ]` **IV&V-02 (Four-Quantity Rigor):** Spot-check every equation, symbol, and label in `M0-1` and `M0-2` for any conflation of supplied energy, latent demand, capacity, unmet demand, or billed energy.
- `[ ]` **IV&V-03 (`E1` Gate Sufficiency):** Confirm `G-E1-01`..`G-E1-07` match `mathematical-research-codex@adf7c8b` without loosening any eligibility or no-leakage requirement.
- `[ ]` **IV&V-04 (Thermal ODE Harmony):** Confirm `M0-4` accurately identifies the $\dot\theta_a$ derivative, energization flag $e \in \{0,1\}$, and winding-exponent (`m` vs. `2m`) delta between `SE-5 §2.3` (`c2b9a9d`) and `M2b` (`adf7c8b`).
- `[ ]` **IV&V-05 (No Overclaim / No Silent Resolution):** Confirm `D01`–`D12` remain `unresolved-preserved`, `10–20 DT`/`24 mo`/`2–4 wk` are tagged provisional, `SE-2` feedback arrows are tagged hypotheses, and press-based savings remain non-claimable illustrations.
- `[ ]` **IV&V-06 (Link & Hygiene Audit):** All relative Markdown links resolve, zero absolute user-home paths, zero secrets, all referenced commit hashes verified.
- `[ ]` **Human Programme Lead Approval:** Authorize advancing to **M1 (`E1` raw-data gate audit first; fit only if `G-E1-01..07` pass)**.

| Sign-Off Role | Reviewer / Branch | Decision | Date |
|---|---|---|---|
| Systems Engineering Lead | AGY (`milestone-m0-se`) | Submitted for IV&V (not self-approved) | 2026-12-31 |
| Independent Verification (IV&V) | *Assigned external reviewer (e.g., `independent-validation-claude`)* | Pending | — |
| Human Programme Lead | Programme Owner | Pending | — |
