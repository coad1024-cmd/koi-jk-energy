# Fixed Before Running

Committed before any V1 result existed. Limits are my judgement. Results that fall between limits are reported as inconclusive.

## E1's rule, as I read the protocol (`adf7c8b`, `EXPERIMENTS.md`, E1)

| Part | Protocol wording | How I implement it |
|---|---|---|
| R1 | Lower MAE "in the latest eligible winter" | Final winter (Dec 2023) MAE falls |
| R2 | Lower MAE "in the equal-weight winter summary" | Mean MAE over outer winters 2014–2023 falls |
| R3 | "Does not consistently degrade cold-tail error" | **Undefined in the protocol.** I fail a run if error on days colder than the training 10th percentile worsens in more than half of the winters that have such days |
| R4 | "Direction stable under predeclared date policies" | **Policies not listed in the protocol.** I require R1 and R2 to hold again with weather shifted by one day |

Inner validation starts with winter 2013. Weather is real; energy is always synthetic. Real energy from 1 December 2023 onward stays masked.

## Three separate truths

- **Prediction:** the expected MAE change, averaged over simulations, is below zero in both R1 and R2.
- **Attribution:** day-to-day weather enters the synthetic energy.
- **Cause:** it enters through demand, not through supply.

## No-effect cases treated as plausible

All combinations of growth (linear, one step in 2019, saturating), winter shape (one harmonic, three harmonics, cold-hinge of *average* temperature) and noise (0.5, 1 and 1.5 times the calibrated level).

## Corrected design tested for power

- Baseline: weekday, linear trend and three harmonics, fitted on all past data or on the last three years.
- Added term: temperature departure from a 1980–2012 average, so nothing leaks from the test period.
- Rule: R1–R4 plus a one-sided paired t-test across winters at 5%.
- **Useful** means at least 80% power with at most 10% false passes, for effects of 0.15 to 0.6 GWh per K. That range is an assumption, not a literature value.

## What would reverse my conclusions

| Result | Consequence |
|---|---|
| In at least 80% of no-effect cases passing more than 10% of the time, expected error really falls | Withdraw "accepts false effects"; F8 becomes a baseline and attribution problem |
| Weather from another year passes at least 80% as often as real weather | Attribution criticism stands (50–80% inconclusive, below 50% it weakens) |
| The full rule passes under 10% in every plausible no-effect case | Withdraw F8 |
| Winter anomaly correlation with populated areas is 0.9 or higher | Downgrade F15 for prediction |
| That correlation is below 0.7 | F15 stands |
| The corrected design is useful, as defined above | STOP becomes "revise, low priority", if a decision-owner exists |
