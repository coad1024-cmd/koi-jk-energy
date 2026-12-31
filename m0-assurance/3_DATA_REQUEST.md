# Minimum Departmental Data Request

**DRAFT. Not sent to anyone.** Sending it needs the research director's approval.

## What to ask for first

**One KPDCL division, 12 months, extracts 1 to 3.** Existing records in any format are enough.

- **Why 12 months, not one winter:** a winter excess can only be seen against the other months.
- **Why one division:** it tests record quality cheaply. At KPDCL's FY2020-21 rate, a division the size of Shopian (2,398 units) would log about 650 failures a year. Detecting a winter rate 1.5 times higher needs about 190; a rate 1.25 times higher needs about 635.
- **Which division:** ideally one with both working feeder metering and a kept workshop register. KPDCL should advise.

Ask for extracts 4 to 6 only if the first three pass the checks below.

| Extract | Unmet demand | Loading | Failure cause | Outage duration | Restoration | Maintenance |
|---|---|---|---|---|---|---|
| 1 Interruption log | ● | | ● | ● | ● | |
| 2 Feeder load | ● | ○ | | ○ | ● | |
| 3 Transformer register and failures | | | ● | | ○ | ● |
| 4 Transformer load sample | | ● | ● | | ○ | |
| 5 Inspection sheet | | | ● | | | ● |
| 6 Maintenance, spares, dispatch | | | | | ● | ● |

● essential, ○ helpful

## Fields

**Every extract:** pseudonymised asset ID that stays the same across extracts, division, and times in IST to the minute. State whether each time is *when it happened* or *when it was entered*.

### 1. Interruption and curtailment log: every event
| Field | Unit or values |
|---|---|
| Feeder ID | code |
| Start, end | date and time |
| **Type** | scheduled supply cut / unscheduled supply cut / local overload trip / fault / planned work / unknown |
| Whole feeder or part | whole / part |
| Restored in stages? | yes / no / unknown |

*Useful:* estimated MW cut, customers affected. **The type field matters most**: supply shortage and local overload need opposite remedies.

### 2. Feeder load: every interval
| Field | Unit or values |
|---|---|
| Feeder ID, interval end | code, time |
| Energy or average power | kWh or kW |
| **Status** | measured / estimated / no communication / de-energised |

*Resolution:* 15 minutes preferred, 30 acceptable. If a restoration surge fades over about 30 minutes, 15-minute averages show 79% of it, 30-minute 63% and hourly 43%. *Useful:* voltage.

### 3. Transformer register: every unit, including those that did not fail
| Field | Unit or values |
|---|---|
| Unit ID, **separate from location ID** | code |
| Rating | kVA |
| Feeder | code |
| In-service from, to | dates |
| Failure date, removal date, return date | dates |
| Previous repairs | count, or dates |
| Recorded cause, as written | text |

*Useful:* age, maker, repair workshop. **Units that did not fail are essential.** Without them no failure rate can be calculated.

### 4. Transformer load: a sample
- **Units:** about 50 failed units, each with 2 survivors of the same rating and area. That can detect 3-times-higher odds of overload if at least 20% of survivors are also overloaded. If only 10% are, about 70 failed units are needed.
- **Fields:** current **per phase** (A), voltage (V), status, 15- or 30-minute, for the 30 days before failure and the same dates for the survivors.
- **Limit:** only units that already had working meters can be sampled, so results may not describe the rest.

### 5. Inspection sheet: a sample of failures
| Field | Unit or values |
|---|---|
| Unit ID, inspection date | code, date |
| Winding damage | even burning / one phase / deformed / punctured / none |
| Oil level; breakdown voltage | normal / low / empty; kV |
| Fuse or breaker | correct / wrong size / bypassed / not operated |
| Inspector's cause, confidence | mechanisms in the matrix, or **unknown**; high / low |
| Photograph | file |

*Sample:* 145 failures give each cause's share within about ±10 points, or 65 within ±15, allowing for some similarity within workshops. Choose units by a fixed rule, such as every nth arrival. Have 50 inspected twice, by people who do not see each other's answer.

### 6. Maintenance, spares and dispatch: every event
| Field | Unit or values |
|---|---|
| Unit or location ID | code |
| Maintenance type, date done, planned or reactive | list, date, flag |
| Fault reported, crew sent, replacement energised | date and time |
| Spares issued, received, in stock | count by kVA, daily |

*Useful:* reason for delay.

## Acceptance checks on arrival

| Check | Minimum | If it fails |
|---|---|---|
| IDs match between extracts 1 and 2, and between 3, 4 and 5 | 90% | Stop and fix IDs before any analysis |
| End after start; no overlapping events on one feeder | 98% | Return with examples |
| Interruptions in log 1 appear as zero or missing load in 2 | 80% | Treat the log as incomplete; do not estimate unmet demand |
| Stock balances: in service at start + added − removed = in service at end | within 2% | Do not calculate failure rates |
| Failure dates differ from entry dates, or are confirmed as true dates | documented | Do not test for season or restoration timing |
| Cause "unknown" is used at all | above 0% | Suspect forced labelling |
| Two inspectors agree on cause | 70% | Do not publish cause shares |

The minimums are proposals, to be adjusted after the first division.

## What each question can and cannot yield

| Question | With this data | Still not possible |
|---|---|---|
| Unmet winter demand | Upper and lower bounds by feeder | A single figure, because cuts are likelier when demand is high |
| Transformer loading | Load relative to rating, for metered units | Unmetered units |
| Failure mechanisms | Shares by inspected cause; overload odds | Proof for any single unit |
| Outage duration | Median within ±20% from about 260 events, if durations vary widely | Causes of delay, without extract 6 |
| Restoration effectiveness | Time to restore; load surge after restoration | Benefit of staging, unless both methods were used in similar conditions |
| Maintenance performance | Failure rate before and after, by group | Fair comparison if the worst units are maintained first |

## Left out on purpose

- **Consumer names, meter numbers, bills and household readings:** not needed.
- **Precise locations:** division and feeder are enough.
- **Dissolved-gas tests, oil temperature and full network maps:** only if overload is supported.
- **From the earlier AGY and Codex drafts:** audit reconciliation, tariff, university agreement and AT&C questions. They are reasonable but do not serve these six topics, and would slow the request.
