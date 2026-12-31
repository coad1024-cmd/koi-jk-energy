# Research Feasibility and Evidence Matrix

**H / M / L** = High / Medium / Low. "Identifiable" and "Data" mean **with what is public today**. Novelty is provisional, because no new literature review was done. I give no total score: importance cannot make up for a question the data cannot answer.

## The question missing from both programmes

**Q0. Do transformer failures per unit in service actually rise in winter?** Both programmes assume so. I found no monthly series that shows it.
- The only recent monthly count in the evidence store is a press figure: 1,043 damaged in November 2024.
- KPDCL's reported 27.14% yearly rate (FY2020-21) on 48,716 units (March 2026) would average about **1,102 a month all year**.
- Those figures come from different years and definitions, so this does **not** show that winter is normal. It shows that one month cannot establish an excess.

## Matrix

| Question | Science | Identifiable | Data | Operations | Falsifiable | Novelty | Outcome |
|---|---|---|---|---|---|---|---|
| **Q0** Winter excess of failures | H | L | L | H | H | L | **Ask first**, extract 3 |
| **RQ-01, Codex M0** Reconciling loss figures | M | H | H | H | H | L | **Pursue now** |
| **RQ-02** Installed vs usable telemetry | M | M | M | H | H | L | **Pursue now**, through AGY's assessment |
| **RQ-03a, M1, E1** Energy *supplied* and weather | M | M | H | L | H | L | **Reframe**: corrected baseline, low priority |
| **RQ-03b** Demand that went *unserved* | H | L | L | H | M | M | **Wait** for extracts 1 and 2; expect bounds, not one number |
| **RQ-04, M3** Failure rates and causes | H | L | L | H | H | M | **Wait** for extracts 3 to 5 |
| **RQ-05, M3** Spares and repair capacity | M | L | L | H | H | L | **Wait** for extract 6 |
| **RQ-06, M2** Transformer heating | M | L | L | M | H | M | **Defer** until overload is supported |
| **E2** Staged restoration | M | M (synthetic) | M | M | H | L | **Reframe**: when does staging backfire? |
| **RQ-07** Metering and tariffs | H | L | L | H | H | M | **Separate project**; needs billing data |
| **RQ-08** Heating fuel choice | H | L | L | M | M | M | **Drop here**; needs a household survey |
| **JPDCL reliability** from public outage reports | M | M | H | H | H | L | **Pursue once** JPDCL confirms the customer-count column |

**Ratings most open to challenge**
- **RQ-03a, operations L:** a day-ahead operator needs feeder or hourly data, not one daily total for J&K and Ladakh.
- **RQ-03b, falsifiable M:** bounds can be checked only where some supply was unrestricted.
- **RQ-06, importance M:** it rises to H if overload is confirmed.

## Is overload the dominant winter mechanism?

**Verdict: the leading *recorded* cause, but not a verified one, and never shown to be specific to winter.**

*For:*
- CAG 2011 (PDF p.122) attributes 60–68% of failures to overloading in each year from 2006-07 to 2010-11.
- KPDCL's 2026–27 winter handbook lists a review of overloaded transformers "prone to repetitive damage".

*Against relying on it:*
- The CAG figures are yearly, over 15 years old, cover the former state, and were furnished by the divisions. The passage gives no method for assigning causes.
- "Overload" is the convenient label for a burnt unit. A low-voltage short circuit or a poor rewind can also leave burnt windings.
- CAG also names lightning, high wind and heavy rain, and blames theft and missing meters for the overloading.
- Cold air lets a transformer carry more load before overheating.

| Mechanism | Prediction that sets it apart | Extracts |
|---|---|---|
| Sustained overload | Failed units ran above rating for hours beforehand; survivors did not | 3, 4, 5 |
| Surge of load after an outage | Failures cluster within hours of restoration | 1, 3, 4 |
| Short circuit or line fault | Follows wind, snow or a line fault; windings deformed, not evenly aged | 1, 5 |
| Poor rewinding | Repeat failures soon after repair, in every season | 3 |
| Moisture or low oil | Failed oil test or low level, at ordinary load | 5 |
| Phase imbalance | One winding damaged; total load looks normal | 4, 5 |
| Switching or lightning surge | Insulation punctured near the high-voltage end; follows switching or storms | 1, 5 |
| Protection fault | Fuse wrong, bypassed or not operated | 5 |
| Reporting artefact | Counts follow entry dates or repair funding, not failure dates | 3 |

These predictions are engineering reasoning, not J&K findings. A distribution engineer should check them.

**What would settle it** (limits are my proposal):
- **Supports overload:** the odds of being loaded above rating beforehand are at least 3 times higher for failed units than for comparable survivors, *and* inspection finds heat damage without a short-circuit cause in over half.
- **Counts against it:** similar loading in both groups, or most failures traced to other causes.
- **Mixed:** report the shares and do not name a dominant cause.
