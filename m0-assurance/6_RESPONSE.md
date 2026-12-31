# Response to AGY's and Codex's M0 Work

**Reviewed:** AGY `m0-capability-assessment-agy` @ `fe38237`; Codex `m0-scientific-adjudication-codex` @ `b6ce540`.
**Separation:** My own assessment was committed at `8c393b8` before I opened either. Those files are unchanged. Where this document differs, this one applies.

## Result

- **All three of us agree that E1 stays stopped,** and Codex and I reached the same reading of the 97.8% separately: a weak baseline, not false effects. Agreement alone proves nothing, but Codex's code is its own and gives the same picture.
- **Codex corrected me on the weather file.** AGY's evidence changes my data request.
- **Three disagreements remain.** One is about fact, two are about priorities and need your decision.

## Verdicts against the criteria I fixed in advance

### Codex: sound, with three gaps

| Criterion | Verdict | Reason |
|---|---|---|
| B-1 Separate implementation | **Pass** | Own code. It does reuse my scenarios and calibration, so it confirms my arithmetic, not my assumptions. |
| B-2 E1's full written rule | **Fail** | Tests the two error conditions only. It says date policy is left out, but not that the cold-tail condition is. My later check covers both, and the headline barely moves (98.0% to 96.7%). |
| B-3 Prediction, attribution, cause | **Pass** | Clearly separated |
| B-4 Range of assumptions | **Fail** | One growth form, one noise level. It does not say that the "no effect" season may already contain a temperature response. |
| B-5 Same standard for its own E1 | **Pass** | Calls its own baseline weak, its rule uncalibrated and its weather label unsupported |
| B-6 What would change each verdict | **Partial** | Evidence throughout; reversal conditions rarely stated |
| B-7 No real fit; winter sealed | **Pass** | Confirmed in the code |
| B-8 Reproduces | **Pass** | I re-ran its simulation, thermal cases and weather reconstruction. All match, apart from a rounding difference at the 12th decimal in one value. |

The two failures do not change Codex's conclusion, because my own checks fill them.

### AGY: a careful inventory that stops short of the key question

| Criterion | Verdict | Reason |
|---|---|---|
| A-1 Separate stages | **Fail** | There is no "communicating" or "retrievable" stage, and those decide whether research can use a system |
| A-2 Sources support claims | **Fail, narrowly** | See the sample below |
| A-3 Not found vs does not exist | **Fail** | See disagreement 1 |
| A-4 Numerators and denominators | **Pass** | |
| A-5 Conflicts shown | **Pass** | For example 16,383 vs 26,365 meters |
| A-6 Organisations kept apart | **Pass** | |
| A-7, A-8 Links to questions; claims that can be proved wrong | **Pass** | |

**Source sample:** 20 of 28 rows, being ten that carry decisions and ten chosen at random. I checked the main claim in each, not every citation.
- **17 supported.**
- **2 could not be opened.** The CEA reports behind the planning-model rows failed for me on security-certificate or "not found" errors.
- **1 overstated.** AGY calls substation logbooks "paper-only" and "not digitized". Audit p.27 says only that hourly values are "recorded in the logbook". This matters, because those logs could be the only long record of substation temperature and load.

**AGY's new tests check format, not facts.** They still pass after I reversed the audit's finding on transformer meters, scrambled the meter count, and changed a page number. This is F4 again.

## Where I was wrong

1. **Weather averaging.** I described the file as a plain *area* average. Codex shows it gives every ERA5 grid point equal weight, and I accept that. My conclusion that it is not population-weighted stands. I tested it with a different data provider:

   | Month | Codex's version, error | Mine, error |
   |---|---|---|
   | March 2016 (new) | 0.011 K | 0.027 K |
   | November 2019 | 0.013 K | 0.026 K |
   | December 2021 (new) | **0.176 K** | **0.166 K** |

   **December 2021 matched neither.** I repeated that month with Codex's data source, and its version then fits every day to within 0.0001 K. The fault is therefore in the data I downloaded from my provider, though I have not found the cause.
2. **Indian-day comparison.** I averaged two error figures instead of building a true half-hour-offset day. Codex did it properly and still finds UTC.
3. **The 10% false-pass limit.** Codex is right that no universal limit follows. The limit should depend on the decision. Error rates should still be reported in advance.
4. **My data request assumed working transformer meters.** Audit p.27 says very few work. See below.

## Disagreements

### 1. Is hourly supply data missing, or just not public? (fact)
- **AGY** ranks "missing" hourly load-dispatch data as its top *proven* gap, and says "the administration cannot currently separate" supply from demand.
- **The evidence** shows only that it is not public. JERC's FY 2026-27 order (§8.32, PDF p.289) says it reviewed J&K's *hourly load curve* in a CEA report and set peak-hour tariffs from it. AGY's own matrix says CEA used hourly inputs from the dispatch centre.
- **Resolution:** reword to "exists in some form, not public, access unknown". The request then becomes "please share" instead of "please build". Curtailment records are different: I found no sign either way.

### 2. Which transformer hypothesis comes first? (judgement)
- **AGY** ranks load surge after power cuts first (4.00). Codex ranks a pickup and thermal pilot fourth of five, starting with synthetic work and an instrument design.
- **I** would first ask whether failures rise in winter at all, and hold instruments until overload has support.
- **AGY's ranking does not settle it.** With equal weights, four hypotheses tie for first. Under random weights, surge comes first only 33% of the time. Its proposed test also measures temperature, not failures.
- **Proposed resolution:** paper design may continue. No instruments are bought until the register shows a winter excess and inspections show heat damage.

### 3. What goes first in M1? (judgement)
- **Codex:** the public accounting benchmark, then JPDCL reliability. **I** put the data request first.
- **Proposed resolution:** do both. Accounting needs no permission and can start now. The request has a long wait, so it should also go now. They do not compete.

## Still open: does October 2019 reconcile?

Codex matches the November 2019 total to CEA's (1,185.8 vs 1,186 MU), which supports the combined J&K–Ladakh area *after* the reorganisation. It sets October aside because one day is missing.

October can be checked further. CEA's revised 1,237 MU, as Codex quotes it, implies **52.1 MU** for the missing 22 October. The days on either side average 42.0, and no day that month exceeds 43.5. So about 10 MU, under 1% of the month, is unexplained. A later CEA revision could account for it, or a difference in area. **G-E1-05 stays open**, and Grid-India's own report for 22 October 2019 would help settle it.

## Changes to my data request

| Extract | Change | Why |
|---|---|---|
| 2 Feeder load | **Start with substations that already report automatically:** 85, with 8 checked in the field (audit p.27) | No new equipment needed |
| 2 Feeder load | **Ask KPDCL to keep this winter's feeder data** | The utilities told JERC that time-of-day recording began in feeder meters only on **1 March 2026** (PDF p.299). This may be the first winter recorded that way. AGY's assessment does not mention it. |
| 2 Feeder load | **Add a sample of substation logbooks** | Possible longer history of load and temperature. These cover substation transformers, not the smaller street ones. |
| 4 Transformer load | **Move from "later" to "not possible with existing meters"** in KPDCL | Very few meters work. It needs portable loggers, which means a separate decision. |

**Consequence:** existing records can show whether failures rise in winter, and inspections can show how units failed. They probably **cannot** show that failed units were overloaded.

## Minimum corrections before M1

| Owner | Correction |
|---|---|
| **AGY** | Add "communicating" and "retrievable" stages. Reword the top gap as "not public". Correct the "paper-only" claim. Add the 1 March 2026 fact. Present the ranking as judgement. |
| **AGY** | Remove the email address and phone number from the engagement register. Roles are enough in a public repository. |
| **Codex** | State that the cold-tail condition was not tested and that the "no effect" season is an assumption. Add an other-year weather comparison to the E1 redesign. Follow up October 2019. |
| **Me** | Use Codex's description of the weather file. Apply the request changes above. |

**Roadmap criteria (section C):** not assessed. Neither branch contains a revised roadmap yet.

## Updated recommendation

1. **Keep E1 stopped.** No one has named a decision it would change.
2. **Start the public accounting benchmark now.**
3. **Send the narrower data request now**, with the request to keep this winter's feeder data first, because that is the only time-sensitive item.
4. **Buy no instruments yet.**

## Limits

I could not open CEA's reports, so October's figure rests on Codex's reading. AGY's website checks were not repeated, except that the three dispatch and transmission sites still do not resolve. My weather checks before this one used the same provider that failed for December 2021. The four months in `v5` agree with Codex's source, but the town comparison behind F15 (0.79) has not been repeated elsewhere. Results are in `checks/results/`: [v9](checks/results/v9.json), [v10](checks/results/v10.json) and [v11](checks/results/v11.json).
