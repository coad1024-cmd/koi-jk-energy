# J&K electricity distribution mathematical workstream

This package specifies the minimum models needed to study winter supplied load, restoration and transformer response, and equipment risk and repair capacity. It covers the two distribution licensees, with KPDCL as the first target for local empirical work and JPDCL as a separate comparison where its measurements and operating conditions permit one. The public demand experiment uses the archived **combined J&K–Ladakh reporting series** because that is the available geography. Upstream generation, procurement and transmission enter through supply availability, boundary electrical conditions and documented cost inputs.

**Recommendation.** Start with a blocked, whole-winter public-data hindcast after passing the date and provenance gate. A positive result would justify collecting forecast-time weather and operating data for a served-load forecast. A negative or inconclusive result would limit the case for complexity. Use the synthetic restoration and thermal experiment next, or first if the public series fails its coverage gate. Use locally linked event, asset and stock histories before making claims about repair capacity, actual restoration policy or failure risk. [Experiment protocols](EXPERIMENTS.md)

## Workstream package

- [Model catalogue and specifications](MODELS.md) defines the research questions, equations, variables, validity domains, identifiability and verification tests.
- [Evidence and implementation assessment](EVIDENCE.md) records source editions, industry and study benchmarks, licence evidence, composition analysis and software decision gates.
- [Experiment protocols](EXPERIMENTS.md) defines alternatives, null hypotheses, required data and outcomes, and the order of experiments.
- [AGY interface handoff](INTERFACES.md) defines mathematical inputs, outputs, state ownership and pending scope decisions.
- [Dispositions and traceability](DISPOSITIONS.md) carries forward the frozen reviews and explains which evidence could change a disputed interpretation.
- [Specification checks](CHECKS.md) records what was checked in this workstream.

## What can be decided now

| Decision | Evidence that supports work now | Evidence required for the next claim |
| --- | --- | --- |
| Whether temperature covariates improve a daily baseline | Combined-area release and a reproducible date audit | Versioned daily observations, weather coverage and a held-out winter comparison |
| Whether restoration timing could alter thermal exposure | Published pickup models, circuit laws and loading-guide methods | For a local estimate, synchronized outage and restoration records, phase currents, temperature and design-class data |
| Whether workshop capacity or spares affect restoration | Inventory and queue conservation, dated inventory evidence | Linked failure, repair, issue, arrival and energized-restoration logs with opening and closing states |
| Whether asset condition changes failure incidence | A risk-set definition and historical context | Nonfailed exposure, verified event and cause labels, age, repair history and competing exits |

The approved work was executed as a specification sprint on `mathematical-research-codex`, based on `f4268a6a791456e4fac147b7aefb7a2d953c5361`. The [provenance record](DISPOSITIONS.md) pins the four frozen research references. Scientific experiments, data requests, field operations, package installation and shared-ledger edits are outside this deliverable. The scope also excludes a general simulation engine, comprehensive literature survey, digital twin, MBSE implementation and predetermined commercial product.
