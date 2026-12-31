# M0 Review: Independent Verification and Validation

> **Correction, 31 December 2026.** Parts of this M0 review have been withdrawn or changed. In particular, the claim that E1's success rule "accepts false effects" is **withdrawn**: the 97.8% shows a weak baseline and a gain that cannot be credited to actual weather. The recommendation not to run E1 as written still stands.
> See the [reassessment](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/1_REASSESSMENT.md) for every changed finding, and the [later response](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/6_RESPONSE.md) for further corrections. The text below is kept as published.

**Reviewed:** AGY `systems-engineering-v1` @ `c2b9a9d`; Codex `mathematical-research-codex` @ `adf7c8b`; earlier branches as cited.
**Status:** M0 complete, awaiting the research director's decision. Nothing on another branch was changed.
**Updated after first publication (`15c8a4c`):** the dates statement below was too strong and is corrected, and the weather-file cause is now identified. See [ADDENDUM_M0_BRANCHES.md](ADDENDUM_M0_BRANCHES.md), which also reviews AGY's and Codex's own M0 branches.
**Detail:** [FINDINGS.md](FINDINGS.md) gives evidence, consequence, test and resolution for each finding. Results are in [checks/results](checks/results).

## Verdict on E1: abandon it as a decision experiment

The rule fixed before the checks says *abandon* if no result would change a decision, and *revise* if the success rule passes more than 10% of no-effect simulations. Both were triggered, and abandon takes precedence. The first of these is a judgement, not a computed result.

1. **No E1 result would change a decision.** E1 is meant to decide whether weather inputs merit collection.

   | E1 result | Why it does not settle the question |
   |---|---|
   | Temperature helps | Growth, winter shape or rationing schedules can produce the same result |
   | Temperature does not help | Rationing or mixing Jammu with Kashmir can hide a real response |

   Weather data is also already public and cheap, so either way it would be kept.

2. **The success rule accepts false effects.** On synthetic data with *no* temperature effect but realistic growth and winter shape, E1 declares success in **97.8%** of 1,000 simulations. 

3. **The specified weather file is unsuitable.** It averages −13.7 °C in January 2022 and 12.9 °C in July. That is colder than Leh in both months (−8.5 and 17.9 °C), so it cannot represent where J&K's population lives. The cause is now known: it is a plain area average over J&K *and* Ladakh, not a population-weighted one.

**Correction.** I first wrote that dates and units could be resolved apart from 7 conflicting dates. That went too far. Units are confirmed (kelvin), and there are enough winters (11, with 76 to 91 days each). Two date questions were still open: which 24 hours the weather covers, now answered (UTC days), and whether Grid-India's reporting area changed in 2019, still open. So the dates trigger is **not cleared**.

**Can E1 be repaired?** Only as a description of supplied energy. Adding a trend, a richer season and a stricter rule cut false positives to about 0%. The repaired version then finds a real 0.3 GWh/K effect 40% of the time, 10% under a winter supply ceiling, and never when cold also cuts supply.

## Answers to the eight questions

| # | Question | Answer |
|---|---|---|
| 1 | Are the questions well posed? | **Partly.** RQ-01 is answerable now and RQ-02 partly. RQ-03 mixes served and latent demand. RQ-04 to RQ-08 are reasonable but cannot be answered without utility or survey data. |
| 2 | Are the boundaries defensible? | **Not yet.** Curtailment is both an outside input and an internal effect (F6). |
| 3 | Can the observations identify the quantities? | **No** for latent demand, separate loss components, failure hazard and thermal parameters. **Yes** for accounting identities, supplied energy and probably JPDCL reliability indices (F16). |
| 4 | Do genuine tests support the validation claims? | **Mostly not.** All 20 AGY tests pass, and all 20 still pass after each of 7 deliberate breakages (F3–F5). Codex's frozen checks reproduce, and it claims no empirical validation. |
| 5 | Does the mathematics match the mechanisms? | **The algebra holds; the mechanisms are assumed.** Key gaps are demand-dependent outages (F7), an unfalsifiable energy balance (F9) and a staging benefit built into the model (F10). |
| 6 | Is E1 worth executing? | **No**, as above. |
| 7 | What else could explain the results? | See the two tables below. |
| 8 | What could invalidate the direction? | (a) Overload heating is not the main cause of winter failures. (b) Supply, not weather, sets winter energy. (c) Utility logs never arrive, or cannot be joined. |

## Rival explanations

**A temperature–energy association** could come from heating demand, load growth, winter shape, seasonal rationing schedules, low winter hydro output, or Jammu and Kashmir moving in opposite directions. Dated curtailment records separate most of these.

**Winter transformer failures.** The predictions below are engineering reasoning for designing a test, not findings from J&K data.

| Mechanism | What it predicts | Record that separates it |
|---|---|---|
| Sustained overload heating | Failures concentrate on units loaded far above rating for hours | Load history plus winding inspection |
| Pickup after outages | Failures cluster within hours of restoration | Switching times plus failure times |
| Low-voltage short circuits | Failures follow wind, snow and line faults; mechanical winding damage | Fault log plus teardown |
| Poor rewinding quality | Repeat failures soon after repair, in any season | Serial number plus repair history |
| Moisture or low oil | Failures track oil condition, not load | Oil tests |
| Phase imbalance | One winding damaged while total load looks normal | Per-phase current |
| Reporting artefact | Counts move with paperwork or repair funding | Failure date versus entry date |

## What should happen next

1. **Do not start E1, and do not fall back to E2 automatically.** E2's main hypothesis is nearly guaranteed by its own formula (F10).
2. **Request two small samples:** dated curtailment and dispatch logs, and about one winter of workshop records with serial number, teardown cause and dates. These test the assumptions everything else rests on.
3. **Rebuild the Stage A audit validator** to read stored evidence, then score it on filings it has not seen. This is the strongest work possible with public data.
4. **Consider reconstructing JPDCL reliability from its public monthly PDFs.** It needs no utility access if JPDCL confirms the customer-count reading (F16).

## Limits of this review

- The weather comparison uses ERA5 point values for three towns in one year, fetched through Open-Meteo.
- Simulated growth, season and noise were set from real energy data before December 2023. No real temperature–energy relationship was fitted, and energy values from the final winter were never examined.
- The simulation tries 15 temperature thresholds per fold rather than every observed value.
- Thermal numbers use illustrative constants from AGY's own test, not Kashmir transformers.
- V1 re-read selected key numbers, not every number in the evidence store. Scanned pages, including the Annexure XII meter count, were not re-read.
- I am also an AI reviewer. Someone with distribution-engineering experience should check F2 and the mechanism table.
