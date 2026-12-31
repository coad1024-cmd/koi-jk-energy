# M0 Findings Register

> **Correction, 31 December 2026.** Parts of this M0 review have been withdrawn or changed. In particular, the claim that E1's success rule "accepts false effects" is **withdrawn**: the 97.8% shows a weak baseline and a gain that cannot be credited to actual weather. The recommendation not to run E1 as written still stands.
> See the [reassessment](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/1_REASSESSMENT.md) for every changed finding, and the [later response](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/6_RESPONSE.md) for further corrections. The text below is kept as published.

Paths are on `c2b9a9d` (AGY) or `adf7c8b` (Codex) unless stated. "Overturned by" says what would change the finding.
**Changed** marks a finding that differs from the approved plan.

| Severity | Findings |
|---|---|
| Critical | F1, F2, F8, F15 |
| Major | F3, F4, F5, F6, F7, F9, F10, F11 |
| Minor | F12, F13, F14 |
| Unresolved | F16, F17 |

## Critical

### F1. E1 cannot support its stated decision
- **Evidence:** `EXPERIMENTS.md` E1 targets energy *supplied* to combined J&K–Ladakh. The series carries no curtailment flag. Kashmir peaks in winter and Jammu in summer. Hunt and Bloomfield already report a weather association on this data.
- **Consequence:** Success and failure both have ordinary explanations unrelated to heating demand.
- **Test:** Decision table in M0_REVIEW; simulations A1–A3 in `v3b.json`.
- **Resolution:** Drop E1 as a decision experiment and request curtailment logs.
- **Overturned by:** A named decision-owner who would act differently on each E1 outcome.

### F2. The overload → heat → winter failure chain is unproven (Changed)
- **Evidence:**
  - The local cause evidence is administrative. CAG 2011 (PDF p.122) attributes 60–68% of failures to overloading over five years, using data furnished by the divisions.
  - December 2025 input averages 1,587 MW against 5,902 MVA of transformer capacity, or about **0.27 pu**. Overload must therefore be concentrated in particular units or hours.
  - At −5 °C, a 110 °C hot spot needs about 1.40 pu steady load, versus 1.00 pu at 40 °C (illustrative constants).
- **What changed:** I had said cold works against the chain. That holds for steady load and moderate pickup. A unit already at 1.2 pu with a large, slow pickup still reaches about 160 °C, so the mechanism is possible but unproven.
- **Consequence:** E2, thermal instrumentation and staggered restoration may target the wrong cause.
- **Test:** Rival-mechanism table; `v4.json`, `v1b.json`.
- **Resolution:** Obtain teardown-verified causes before instrumenting anything.
- **Overturned by:** Load histories showing that failed units were heavily overloaded and comparable survivors were not.
- **Caveat:** 0.27 pu is a monthly mean. It includes energy not passing through these transformers, assumes unity power factor, and uses November 2026 capacity.

### F8. E1's success rule accepts false effects (Changed: raised from Major)
- **Evidence:** Pass rates over 1,000 simulations and 9 test winters (`v3b.json`):

  | Synthetic truth | E1 as written | With trend, 3 harmonics, temperature anomaly |
  |---|---|---|
  | No effect, baseline correct | 12.1% | 17.5% |
  | No effect, growth | 67.5% | 14.8% |
  | No effect, winter shape | 15.6% | 16.4% |
  | **No effect, growth and shape** | **97.8%** | 16.9% |
  | Real effect, cancelled because cold cuts supply | 99.9% | 7.1% |

  Real winter means rose from 39.0 to 60.4 GWh/day between 2013–14 and 2022–23, but the baseline has no trend. It under-predicts winters by about 9 GWh/day in the combined case.
- **What changed:** I estimated 30–35% for pure noise. Simulation gives 12–17%, because an unneeded term usually hurts slightly. The growth-and-shape problem is far worse than I expected.
- **Consequence:** A positive E1 result would carry almost no information.
- **Test:** `v3b_e1_rule_simulation.py`.
- **Resolution:** Any descriptive rerun needs a trend, a richer season, temperature *anomalies*, a minimum effect size and a most-winters rule.
- **Overturned by:** A baseline fixed in advance that keeps false positives under 10% in these scenarios.

### F15. E1's weather file does not represent J&K's population (Changed: was Unresolved)
- **Evidence:** 2022 monthly means (`v1b.json`):

  | | E1 file | Srinagar | Jammu | Leh |
  |---|---|---|---|---|
  | January | −13.7 °C | −2.5 | 10.8 | −8.5 |
  | July | 12.9 °C | 21.9 | 28.5 | 17.9 |

  The paper says it adopted population weighting, and Codex's `INV-CODEX-hunt-weather` record repeats that. This published file does not behave that way. An area mean dominated by high mountains would fit, but I had not confirmed the cause at first publication.
- **Cause identified since:** an unweighted ERA5 average over the GADM 3.6 J&K state boundary, which includes Ladakh, reproduces the file to within 0.1 °C in all four months tested (January 2014, 2020 and 2022; July 2022). That boundary file is in the authors' own repository. Days run on UTC (`v5.json`).
- **Also audited:** the raw file has 3,955 rows, 55 repeated dates (7 conflicting), 236 missing dates, and 5 rows that differ from the corrected file. Temperatures are in kelvin. Fifteen dates sit more than 40% from the local median.
- **Consequence:** Temperature thresholds would have no physical meaning for heating.
- **Test:** `v3a_e1_data_audit.py`, `v1b_followups.py`, `v5_gate_checks.py`.
- **Resolution:** Rebuild weather from ERA5 with explicit population weights on the Indian operating day. Ask the authors whether their models used this file or a weighted one.
- **Overturned by:** A population weighting that reproduces these values equally well.

## Major

### F3. The Stage A validator does not use the audit's numbers, and its controls cannot fail
- **Evidence:**
  - `scripts/stage_a_audit_validator.py` gives JPDCL FY21-22 as 100 / 60 / 94.57%. The audit prints 7,668.45 / 4,792.65 / **90.78%** (p.8), and 94.57 does not appear in that PDF.
  - KPDCL FY22-23 and FY23-24 inputs also differ from the audits. All reproduce the printed percentages, which is consistent with back-solving, though intent is unknown.
  - `check_temporal_control` returned "no error" for a change from 1 to 1,000,000,000.
- **Consequence:** "Catches known contradictions, 0 false positives" is circular. The substantive JPDCL conclusion survives with the correct inputs.
- **Test:** `v2_test_audit.py`.
- **Resolution:** Load inputs from the evidence store. Score on withheld filings with seeded errors and controls that can fail.
- **Overturned by:** A source document containing the validator's inputs.

### F4. The model tests do not test the models
- **Evidence:** All 20 tests pass, and all 20 still pass after each of 7 breakages. These include reversing the AT&C cap inside the validator and nearly doubling a stored energy value. The M3, M4 and M6 tests define their own equations, so three breakages of the written specification are invisible by design.
- **Consequence:** Gate VG-SE4 shows self-consistency only.
- **Test:** `v2.json`, mutations.
- **Resolution:** Put each equation in one module that both specification and tests use. Add limiting cases and an external reference trace.
- **Overturned by:** A suite that fails on these 7 changes.

### F5. Traceability and conflict detection are weaker than claimed
- **Evidence:** 11 of 12 matrix rows name a test that does not exist under that name. 9 of 12 cited model IDs and 5 of 29 evidence IDs do not resolve in AGY's store; some are Codex IDs. The conflict detector reports 0 non-temporal conflicts, although the store holds both 16,383 and 26,365 for the same meter count.
- **Consequence:** Gate VG-SE2 passes with broken links.
- **Test:** `v2.json`, traceability.
- **Resolution:** Resolve every ID in the test, including cross-branch ones, and add canonical metric names (AGY's own UQ-11).
- **Overturned by:** A resolver that finds every cited ID.

### F6. Curtailment sits on both sides of the boundary
- **Evidence:** SE-0 brings curtailment in through ICD-01. The SE-2 diagram draws it as caused by internal overload.
- **Consequence:** Supply shortage and local overload call for opposite remedies but would share one variable.
- **Test:** Document comparison; check whether real logs separate the two causes.
- **Resolution:** Use two variables with separate cause codes.
- **Overturned by:** Logs showing that one cause is negligible.

### F7. The censored-demand model omits an independence condition (Changed: narrowed)
- **Evidence:** SE-5 §2.4 assigns full outages no information. With a true mean of 100, the estimate is 95.3 when outages are likelier at high demand, and 99.0 when the ceiling falls as demand rises.
- **What changed:** Known *partial* availability causes no bias (99.9), because demand can be recovered exactly. The problem is limited to full outages and demand-linked ceilings.
- **Consequence:** Latent demand can be biased even with perfect records of cuts.
- **Test:** `v4.json`, F7.
- **Resolution:** State the condition explicitly, or report bounds.
- **Overturned by:** Evidence that outage timing is independent of demand given the covariates.

### F9. The energy balance cannot be falsified
- **Evidence:** SE-2 §2.1 has five unobserved terms (three technical losses, commercial loss, error) in one equation, leaving four free dimensions.
- **Consequence:** Any data will balance, so balancing proves nothing.
- **Test:** `v4.json`, F9.
- **Resolution:** Report one combined residual until boundary meters exist.
- **Overturned by:** Independent measurement of the components.

### F10. E2's main hypothesis is nearly built in
- **Evidence:** With a fixed pickup fraction and constant base load, staging never raised the peak in 5,000 random cases. It did when pickup grew with outage length (5.23 → 6.23) or base load was rising (5.80 → 6.30).
- **Consequence:** A reported "benefit" would restate the assumption.
- **Test:** `v4.json`, F10.
- **Resolution:** Make the question "when does staging backfire?"
- **Overturned by:** An E2 design where realistic inputs can produce either result.

### F11. Agreement between agents is presented as validation
- **Evidence:** AGY's comparative review calls convergence the "strongest possible validation". The JPDCL finding uses the identical PDF, and both failure-rate figures come from the same CEA table. Of Codex's 12 "independently corroborated" rows, several cite only one agent's sources (such as ATC-09, ATC-10, DT-05 and DEM-04). DEM-01 is the clearest case of separate primary sources.
- **Consequence:** Confidence is overstated.
- **Test:** `v1b.json`, shared sources.
- **Resolution:** Count distinct primary sources, not agents.
- **Overturned by:** A source map showing separate origins.

## Minor

### F12. The held-out retrieval test is small and not independent
- **Evidence:** Questions and evaluator were committed together (`e0750d8`). There are 24 questions, and correct abstention is 5 of 8.
- **Consequence:** Little can be generalised, though no electricity conclusion depends on it.
- **Test:** Commit history and `eval_v2_heldout.json`.
- **Resolution:** Have someone else write new questions.

### F13. The README contradicts the disagreement register
- **Evidence:** It still reports a three-year AT&C "formula violation", and a test asserts it, while D01 leaves the applicable rule unresolved. It also lists 128 observations; the store has 139.
- **Consequence:** Public readers see a stronger claim than the evidence supports.
- **Test:** Compare the README with D01 and the store.
- **Resolution:** Say "printed formula and printed values disagree", and update the counts.

### F14. The one parser mismatch is harmless (Changed: explained)
- **Evidence:** The recorded 113/114 comes from `10841.3` in the store versus `10,841.30` in the PDF (p.30).
- **Consequence:** No data error. The README's 108/108 is simply out of date.
- **Test:** Direct page read.
- **Resolution:** Compare numbers as numbers.

## Unresolved

### F16. JPDCL multipliers are very probably customer counts (Changed: strengthened)
- **Evidence:** The 1,301 feeder multipliers sum to **1,093,107**. JPDCL's audit lists **1,107,695** consumers in FY21-22, a ratio of 0.987. The PDF text never mentions consumers.
- **Consequence:** If right, October 2026 averages about 139 interruptions and 99 hours per customer on the listed feeders. These figures are conditional and should not be quoted yet.
- **Test:** `v1b.json`; repeat on other months and compare feeder by feeder.
- **Resolution:** Ask JPDCL for the column definition and customer count per feeder.

### F17. The two oil-temperature equations disagree when conditions change
- **Evidence:** They match under constant ambient with the unit energized. They differ by up to 6.5 K when ambient falls 15 K in 6 hours, and 10.5 K over a 12-hour outage (illustrative constants). Codex raised the difference first.
- **Consequence:** Cold snaps and outages, the cases of interest, are where the choice matters.
- **Test:** `v4.json`, F17; compare both with a measured trace.
- **Resolution:** Adopt one form, with an explicit energization flag.
