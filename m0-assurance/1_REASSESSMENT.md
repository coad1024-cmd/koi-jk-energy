# Reassessment of My M0 Conclusions

**Reviewed:** my own M0 work, `independent-validation-claude` @ `5f29d1a`. That text stays as published; this document replaces the statements listed at the end.
**Written before** reading AGY's or Codex's adjudication work. Limits and rules were committed first, in [checks/PREREGISTERED.md](checks/PREREGISTERED.md).

## Result

- **I still recommend not running E1 as written, but my main reason was wrong.** The 97.8% does not show that E1 "accepts false effects".
- **It shows a misspecified baseline.** E1's calendar model has no growth term and too simple a winter. A temperature term improves on it even when day-to-day weather plays no part.
- **Three of my four Critical findings drop to Major** (F1, F8, F15). Only F2 stays Critical. F9 drops to Minor, and F10 is withdrawn as a criticism of E2.

## What does 97.8% establish?

| Possible meaning | Verdict | Evidence |
|---|---|---|
| Predictive validation failed | **No** | Error really does fall in that case, by 5.6% on average. E1 claims only better prediction, so the pass is correct on its own terms. |
| Causal identification failed | **Not tested by that number** | E1 disclaims causal conclusions. Separately, the simulations confirm that E1 cannot tell demand from supply effects. |
| Baseline misspecified | **Yes, the main cause** | With growth and winter shape both present, the rule passes 98.0%. With growth alone 53.9%, with shape alone 16.5%. |
| Gain cannot be credited to actual weather | **Yes, and this matters to E1's own decision** | Temperatures from 11, 17 or 23 years earlier pass 99.3% of the time, against 97.8% for the real ones (first three conditions). |

**Why the last row matters.** E1 is meant to decide whether weather inputs are worth collecting. If the wrong year's weather does as well, a pass cannot answer that.

**A better calendar beats the temperature term.** In the same case, adding growth and a richer season cuts average error from 9.15 to 2.86 GWh/day. E1's temperature term cuts it by about 6%.

## Results against the limits I set

| Test | Result | Consequence |
|---|---|---|
| Where E1 passes over 10% of the time with no weather effect, does expected error really fall? (limit 80%) | 18 of 21 cases (86%) | **"Accepts false effects" is withdrawn** |
| Does other-year weather pass at least 80% as often? | 98.4% vs 98.3%, even when daily cold truly drives demand | **Attribution criticism stands** |
| Does the full rule pass under 10% in every no-effect case? | No. Range 0–100%; 21 of 27 cases exceed 10% | F8 is not withdrawn outright |
| Does the weather file track populated areas in winter? (0.7 to 0.9 is inconclusive) | Correlation 0.79 | **Inconclusive** |
| Is a corrected design useful for effects of 0.15 to 0.6 GWh/K? | False passes 0–5%. Power 7%, 32% and 86% at 0.15, 0.3 and 0.6 | **Not across the range**, so STOP does not become "revise" |

**The first result is close.** In two of the 18 cases the final-winter gain is too small to tell from zero. Without them the share is 76%, under my limit. Average error fell in all 21, so I still withdraw the claim.

## Weaknesses in my simulation

1. **I tested part of the rule.** I left out the cold-tail and date-policy conditions. Adding them changes the headline little (98.0% to 96.7%), but cuts the growth-only case from 53.9% to 3.9%. My 67.5% for that case was misleading.
2. **Two of those conditions are not defined in the protocol.** My versions are my own reading.
3. **"No effect" was an assumption.** I took winter shape from real energy data, which may already contain the temperature response. A world where average cold sets the season and one where actual daily cold does look almost the same to E1 (98.6% and 97.8%).
4. **The effect size was my choice.** If daily cold drives demand as strongly as the seasonal pattern could suggest, a corrected design finds it 94% of the time. My earlier "40%" depended on assuming 0.3 GWh/K.
5. **My first corrected design leaked.** It used a temperature average that included test years. The new one uses 1980–2012 only.
6. **The corrected design is fragile.** If growth levels off, a straight-line trend gives almost no power. Using only the last three years mostly fixes that.
7. **Test winters did not match Codex's schedule.** They do now.
8. **Noise comes from real residuals**, which may contain weather effects. That would understate power.

## Status of every finding

| Finding | Was | Now | Reason |
|---|---|---|---|
| F1 E1 cannot support its decision | Critical | **Narrowed, Major** | E1 does name a decision. The problem is that a pass cannot answer it. Whether anyone would act on it is a judgement. |
| F2 Overload chain unproven | Critical | **Stands, evidence corrected** | The 0.27 pu fleet average says nothing about individual units, so I withdraw it as evidence. A winter excess of failures is itself unproven (see the feasibility matrix). |
| F3 Validator inputs and controls | Major | **Stands** | |
| F4 Tests do not exercise the models | Major | **Stands, narrowed** | I chose the seven breakages. "0 of 7" is not a general detection rate. |
| F5 Traceability | Major | **Stands** | |
| F6 Curtailment on both sides | Major | **Stands** | AGY's M0 text still merges supply and local limits |
| F7 Outages and hidden demand | Major | **Stands** | |
| F8 Success rule | Critical | **Reworded, Major** | Baseline and attribution problem, as above |
| F9 Energy balance cannot be falsified | Major | **Narrowed, Minor** | Too strong. Losses cannot be negative, so some data *would* fail. March 2026 net input exceeds purchases by 85 MU. The parts still cannot be separated. |
| F10 E2's result is built in | Major | **Withdrawn as a criticism of E2** | It holds only for fixed pickup. Codex's M2b makes pickup depend on outage length, and E2 lets either result occur. |
| F11 Agreement as validation | Major | **Stands** | It applies to my work too |
| F12, F13, F14 | Minor | **Stand** | |
| F15 Weather file | Critical | **Downgraded, Major** | A constant offset does not harm prediction. Daily tracking is moderate: 0.67–0.86 for Kashmir towns, 0.50–0.59 for Jammu ones. Fitted thresholds still cannot be read as local temperatures. |
| F16 JPDCL multipliers | Unresolved | **Stands, unresolved** | |
| F17 Oil equations | Unresolved | **Resolved on paper** | AGY adopted the absolute form; no measured check yet |
| A1–A4, A6 | — | **Stand** | |
| A5 Gates not sufficient | Major | **Narrowed** | The missing gates are baseline adequacy and weather attribution, not "false effects" |

## What would reverse what remains

| Conclusion | Reversed by |
|---|---|
| Do not run E1 as written | A baseline with growth and a richer season, an other-year weather comparison, **and** someone who would act on the answer |
| E1 cannot credit actual weather | Real temperatures clearly beating other-year temperatures under a corrected baseline |
| Overload is unproven | Failed units loaded above rating far more often than comparable survivors, plus heat damage found on inspection |
| Hidden demand cannot be recovered | Dated curtailment records showing cuts unrelated to demand level, or narrow bounds without that assumption |

## Statements replaced

- `M0_REVIEW.md`: "The success rule accepts false effects", "No E1 result would change a decision", and the power figures under "Can E1 be repaired?"
- `FINDINGS.md`: the severity table, and F1, F2 (0.27 pu), F8, F9, F10 and F15 as above.
- `ADDENDUM_M0_BRANCHES.md`: "accepted a false effect in 97.8% of simulations", and the 10% false-positive condition in "What would change this disposition".

## Limits

All energy was synthetic. No real weather–energy relationship was fitted, and final-winter energy stayed masked. Town temperatures are ERA5 grid values, not station readings, so F15 compares ERA5 with itself.
