# Addendum: Review of the Codex and AGY M0 Branches

> **Correction, 31 December 2026.** Parts of this M0 review have been withdrawn or changed. In particular, the claim that E1's success rule "accepts false effects" is **withdrawn**: the 97.8% shows a weak baseline and a gain that cannot be credited to actual weather. The recommendation not to run E1 as written still stands.
> See the [reassessment](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/1_REASSESSMENT.md) for every changed finding, and the [later response](https://github.com/coad1024-cmd/koi-jk-energy/blob/m0-assurance-claude/m0-assurance/6_RESPONSE.md) for further corrections. The text below is kept as published.

**Reviewed:** Codex `e1-m0-codex` @ `86e3434`; AGY `milestone-m0-se` @ `13e929e`. Both appeared after my review began.
**Purpose:** Answers Codex's verification packet and AGY's IV&V checklist. Final sign-off belongs to the programme lead.

## Disposition: STOP

I agree with Codex that E1 is blocked, and I recommend going further. **Passing all seven gates would not make E1 worth running.** No gate tests the success rule, which accepted a false effect in 97.8% of simulations (F8), or asks whether any result would change a decision (F1).

## New result: how the weather file was made

Codex left the weather window and mask open for lack of documentation. The data itself answers both. I averaged hourly ERA5 temperatures over candidate areas and compared them with the published file for January 2022:

| Area, no population weighting | ERA5 mean | Published mean | Daily mismatch (SD) |
|---|---|---|---|
| **GADM 3.6 J&K state, including Ladakh** | **−13.72 °C** | **−13.69 °C** | **0.07 K** |
| J&K UT + Ladakh, including claimed areas | −15.79 | −13.69 | 0.35 K |
| J&K UT only | −1.83 | −13.69 | 1.41 K |

- **Same match in other periods:** the GADM area is within 0.1 °C in January 2014, January 2020 and July 2022.
- **Weather days are UTC days.** Using Indian days raises the January 2022 mismatch from 0.07 to 0.77 K.
- **The file is not population-weighted**, although the paper, Codex's README and `sources.json` describe it that way. High, sparsely populated terrain dominates it.

## E1 gates

| Gate | Codex | My verdict | Basis |
|---|---|---|---|
| G-E1-01 Source integrity | Pass | **Pass** | Digests match; licence is CC BY 4.0 |
| G-E1-02 Dates and conflicts | Pass | **Pass** | Rebuilt separately: 3,955 rows, 3,900 dates, 236 missing, 7 conflicting, 3,891 paired |
| G-E1-03 Clocks and units | Open | **Insufficient evidence, narrowed** | Kelvin and UTC weather days confirmed; the parser already subtracts one day. If the energy day runs midnight to midnight IST, the two are 5.5 hours apart. I have no primary source for the energy day. |
| G-E1-04 Weather mask | Open | **Footprint resolved; fails on purpose** | It covers J&K and Ladakh and matches in every period tested, but it ignores population. The gate as worded does not check weighting. |
| G-E1-05 Reporting area | Open | **Insufficient evidence** | Median energy rose 10.6% across 31 October 2019, inside the 4.0–34.4% range of eight other years. No visible step, but that does not prove the definition stayed the same. |
| G-E1-06 Winter folds | Pass, provisional | **Pass, provisional** | Rebuilt separately: development winters 2014–2022, final winter 2023 with 91 days, all designs full rank |
| G-E1-07 Labels | Pass | **Pass with one correction** | Remove "population-weighted" |

**Sign convention:** AGY uses weather minus calendar error, so negative favours weather. Codex uses the reverse. My simulations follow AGY's sign.

## Codex's audit (`86e3434`)

**Sound.** Its 5 tests pass, and the audit, exclusions and manifest reproduce byte for byte. I found no use of held-out energy values in fold selection. Two points:

- **A1 (Minor). "BLOCKED" is an input, not a computed result.** `audit.py` copies the three open gates from `sources.json`, so it reports BLOCKED whatever the data shows. *Resolution:* say so in the README.
- **A2 (Major). The weather description is wrong**, as shown above. *Consequence:* a reader would interpret a fitted temperature threshold as something people experience. *Resolution:* correct the README and `sources.json`.

## AGY's checklist (`13e929e`)

| Item | Verdict | Reason |
|---|---|---|
| IV&V-01 Scope | **Pass** | Only five files in `m0_baseline/` changed |
| IV&V-02 Four quantities | **Partial** | A3 and A4 |
| IV&V-03 Gate sufficiency | **Fail** | A5 |
| IV&V-04 Thermal equations | **Pass** | The three differences are correctly identified and match my F17. Adopting the absolute-temperature form resolves the specification conflict; measured validation is still needed. |
| IV&V-05 No overclaim | **Partial** | A6. Causal arrows and pilot sizes are now properly labelled as hypotheses and proposals. |
| IV&V-06 Links and hygiene | **Pass** | Both relative links and all five cited commits resolve; no home paths found |

- **A3 (Major). Capacity still mixes two causes.** `A(t)` combines import quota, hydro and local equipment ratings in one number, which repeats F6. *Resolution:* separate the supply limit from the local network limit.
- **A4 (Major). Outages are still said to carry no information about demand.** That holds only if outage timing is unrelated to demand (F7). *Resolution:* state the condition.
- **A5 (Major). The gates are necessary but not sufficient.**
  - They miss the success rule, weather weighting and decision value.
  - G-E1-05 also lets a "declared stratified sensitivity" pass, while Codex's protocol calls for recording the ambiguity as a block.
  - *Resolution:* add gates for false-positive rate, population weighting and a named decision.
- **A6 (Minor). The risk register relies on the Stage A validator to "flag all 5" contradictions.** The validator checks numbers typed into its own code (F3). *Resolution:* cite the source pages instead.

## What would change this disposition

- A named decision-maker who would act differently on E1's result, **and**
- a redesigned success rule with a false-positive rate under 10%, **and**
- population-weighted weather on the energy operating day, **and**
- a primary source for the 2019 reporting area.

## Reproduce

`checks/v5_gate_checks.py` rebuilds dates, folds and the 2019 comparison without using Codex's code. Add `--fetch` to repeat the ERA5 comparison; otherwise the recorded values are kept. It uses a 0.5° grid through Open-Meteo and four single months, so other periods are untested. No temperature–energy model was fitted, and final-winter energy values stayed masked.
