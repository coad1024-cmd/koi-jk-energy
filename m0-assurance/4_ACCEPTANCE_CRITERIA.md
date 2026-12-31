# Acceptance Criteria for AGY, Codex and the Revised Roadmap

**Status:** Written before reading either agent's adjudication work. I noticed that a Codex adjudication worktree exists on this machine, with one uncommitted change. I have not opened it.
**Verdicts:** Pass, Fail, or Insufficient evidence. A **blocking** failure means the affected claim cannot support an M1 decision.

## A. AGY's capability assessment

| ID | Pass if | Blocking |
|---|---|---|
| A-1 | Each system is graded separately as announced, installed, commissioned, communicating and retrievable. A contract award or press report supports only "announced". | Yes |
| A-2 | Each capability cites a source, page and as-of date that I can open and that says what is claimed. | Yes |
| A-3 | "Not found", "does not exist" and "not public" are kept apart, with the places searched listed. | Yes |
| A-4 | Coverage gives a numerator and a denominator from the same date and population. | Yes |
| A-5 | Known source conflicts are shown, not averaged or silently chosen. Example: 16,383 vs 26,365 communicating meters. | Yes |
| A-6 | KPDCL, JPDCL, transmission and load dispatch are not used as evidence for one another. | Yes |
| A-7 | Each capability says which research question it unlocks, and what is still missing. | No |
| A-8 | At least one claim is stated that a department could easily prove wrong. | No |

*My sampling:* every claim that carries a roadmap decision, plus ten others chosen by a recorded random seed. One unsupported decision-carrying claim fails A-2.

## B. Codex's adjudication

| ID | Pass if | Blocking |
|---|---|---|
| B-1 | My results are reproduced from a separate implementation. Re-running my scripts counts as a repeat, not independent confirmation. | Yes |
| B-2 | E1's full written rule is tested, with undefined parts named and defined. | Yes |
| B-3 | Prediction, attribution and cause are judged separately. | Yes |
| B-4 | The "no effect" cases are justified, and results are shown over a range of assumptions with simulation error. | Yes |
| B-5 | Codex applies the same standard to its own E1 protocol as to my review, and says what in E1 was wrong, if anything. | Yes |
| B-6 | Each finding is upheld, narrowed or rejected with evidence, and with what would change that verdict. | Yes |
| B-7 | No real weather–energy fit is run and the final winter stays sealed. | Yes |
| B-8 | Results reproduce from one command and pinned inputs. | No |

## C. The revised roadmap

| ID | Every proposed experiment must state | Blocking |
|---|---|---|
| C-1 | A named role that owns the decision, and the action that changes under each outcome | Yes |
| C-2 | Whether its claim is descriptive, predictive or causal, and the exact quantity estimated | Yes |
| C-3 | A result that would count against it | Yes |
| C-4 | False-pass rate and power, estimated before real outcomes are examined | Yes |
| C-5 | Data confirmed as retrievable, not merely installed | Yes |
| C-6 | Rival explanations, and which observation separates them | Yes |
| C-7 | A stopping rule | Yes |
| C-8 | The cheapest alternative that could answer the same question | No |

**Roadmap-level tests**
- **C-9 (blocking):** No transformer programme assumes overload is the main winter cause without inspected failures *and* load records for surviving units.
- **C-10 (blocking):** Work that depends on departmental data has a fallback if the data never arrives.
- **C-11:** Agreement between agents is not listed as evidence.

## How disagreements are settled

1. State the disputed claim in one sentence that both sides accept.
2. Classify it as a disagreement of fact, method, definition or judgement.
3. Fact: open the primary source. Method: run the smallest test that separates the positions. Definition: write both and show whether the decision changes. Judgement: pass it to the research director with both cases.
4. If the evidence cannot settle it, record it as unresolved.

**I hold my own reassessment to section B.** If Codex shows that it fails one of these tests, I will change it.
