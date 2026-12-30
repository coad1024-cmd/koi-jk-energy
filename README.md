# koi-jk-energy — J&K Electricity Distribution, Winter Demand & Transformer Failures

An **evidence-grounded, reproducible research pilot** investigating electricity distribution (**KPDCL** primary, **JPDCL** comparator), winter demand stress, and distribution transformer (**DT**) failures in Jammu & Kashmir.

Built as a disciplined next iteration following our retrospective of the SKUAST-Kashmir KOI experiment — keeping both prior repositories (`koi-skuast`, `koi-processor-node`) **strictly unmodified** and empirically testing whether lightweight structured tools beat a zero-KOI baseline before adopting heavier infrastructure.

---

## Investigation v2 — Scientific Deliverables (`investigation-v2` branch)

Preserves `pilot-v1` (`ef6ccb4`) untouched and delivers Workstreams 1–4 of the approved scientific investigation plan:

- [`reports/systematic_literature_review.md`](reports/systematic_literature_review.md) — PRISMA accounting, Q1–Q3 synthesis, 4 deep-dive verifications (IIT Jammu MoU, cold-climate HI, winter demand, SCADA/ADMS), and audited internal contradictions.
- [`reports/model_and_framework_catalogue.md`](reports/model_and_framework_catalogue.md) — 9-field dossiers for 7 shortlisted models (`MOD-ATC-01-CAPPED`/`UNCAPPED`, `MOD-DT-01`, Weibull, top-oil thermal ODE, GRA-AHP-ANN benchmark, censored demand, staggered DiD) plus neutral open-source framework matrix.
- [`reports/institutions_systems_and_people_map.md`](reports/institutions_systems_and_people_map.md) — physical/institutional diagram, deployed IT/OT status, and publicly cited NIT Srinagar / IIT Jammu / IUST / departmental roles.
- [`reports/dataset_and_source_inventory.md`](reports/dataset_and_source_inventory.md) — derived Parquet/DuckDB inventory, 38-row manifest, and redistribution audit.
- [`reports/research_gap_register.md`](reports/research_gap_register.md) — typed, search-log-backed research gaps (`11` gaps, `32` unique logged searches).
- [`reports/research_opportunities_shortlist.md`](reports/research_opportunities_shortlist.md) — ranked tractable opportunities with decision utility, institutional users, operational benefits, MVP scope, and commercial feasibility.
- [`reports/technical_expert_questions.md`](reports/technical_expert_questions.md) — role-targeted questions and **DRAFT (NOT SENT)** RTI/data request templates.
- [`reports/research_progress_and_adr_log.md`](reports/research_progress_and_adr_log.md) — chronological progress log, unresolved questions (`UQ-01..11`), and ADRs (`ADR-001..008`).

**Current evidence store counts (`investigation-v2`):** `128` `OBS`, `5` `DS`, `23` `CLM`, `3` `MOD`, `3` `ASM`, `11` `GAP`, `32` `SearchLog` entries (`pytest`: `13/13` passed; `pdfplumber` cross-check: `108/108`, `0` mismatches). Raw PDFs/HTML (`data/raw/`) and copyright-restricted press text (`data/text_restricted/`) are gitignored and excluded from this public repository.

---

## Pilot Verdict (`pilot-v1`, preserved at `ef6ccb4`)

**Architecture B promoted** (immutable SHA-256 artifact ledger + typed scientific evidence model + DuckDB/Parquet + deterministic accounting verifiers). **Unmodified KOI (`Arm 2`) was not triggered** because plain lexical BM25 (`Arm 0`) already hit **`100%` doc recall@5** on `S1–S3` across the 25-document technical corpus in `112 ms`.

| Metric | Arm 0 (Zero-KOI BM25) | Arm 1 (Arch B: DuckDB + Evidence Store) |
|---|---:|---:|
| S1 doc hit@1 / hit@5 | 0.80 / **1.00** | Direct DB / `OBS` |
| S1 numeric anchor recall@5 | 0.9833 | **1.0000** |
| S2 identity reconciliation rate | 0.00 | **1.00** |
| S3 conflict detection rate | 0.00 | **1.00** |
| S4 typed gap reporting rate | 0.00 | **1.00** |
| S5 out-of-scope abstention rate | 0.00 (max FP score: `16.17`) | **1.00** |
| Provenance completeness | Page hit only | **1.00** |
| Runtime (36 queries, 0 daemons, $0) | `112.4 ms` | **`29.4 ms`** |

*Methodological note:* Arm 1 tests the structured evidence store, deterministic verifiers, and typed gap/abstention contracts via explicit query bindings (not an unseen NL-to-SQL router). See [`reports/architecture_decision_memo.md`](reports/architecture_decision_memo.md).

---

## Key Verified Findings

1. **KPDCL AT&C formula violation (3 consecutive years):** FY 2022-23, FY 2023-24, and FY 2024-25 BEE Energy Audit tables print `G = 1 - {(1-E) × Min(F, 100%)}` yet fail to cap `F > 100%` — shifting headline AT&C by **−6.24 pp**, **−11.33 pp**, and **−4.82 pp**. As a result, FY 2025-26 (`43.97%`) *looks* worse than FY 2024-25 (`33.65%`) even though true T&D loss **improved** (`38.47% → 34.86%`).
2. **Winter demand vs. billing gap (FY 2025-26):** Net input surged **+77.90%** from Jul-25 (`663.65 MU`) to Dec-25 (`1,180.66 MU`), while billed energy rose only **+20.85%** (`553.33 → 668.71 MU`), pushing monthly T&D loss from **16.62% → 43.36%**. `Mar-26` shows net input exceeding purchase by **+85.06 MU**.
3. **DT failure benchmark (CEA FY 2020-21 preprint):** **KPDCL `27.14%` (rank 24/24, worst)** and **JPDCL `26.00%` (rank 23/24)** vs. 24-utility mean `9.85%` and neighboring **HPSEBL `3.03%`**. In Mar 2026, **66.4% (`32,333 / 48,716`)** of KPDCL's DTs remained unmetered.
4. **Visual OCR catch on JERC SoP 2015:** DT replacement SLA is `24h` urban / `48h` rural / `60h` remote, penalty `₹150/day/consumer`, overall compliance target **`≥ 95%`** (Tesseract OCR misread as `93%`; corrected visually against the Gazette PDF).
5. **Additional anomalies & gaps:** JPDCL Oct 2026 SAIFI/SAIDI values appear multiplied by consumer count (`2,872×` on `LAKHRI`); KPDCL FY24-25 Table 23 Q1–Q4 sum exceeds annual total by `+30.15 MU`; KPDCL Table 24 voltage-wise losses are blank; 3 JPDCL homepage audit/tariff PDF links return HTTP `404`.

Full cited brief: [`reports/pilot_findings_jk_electricity.md`](reports/pilot_findings_jk_electricity.md)

---

## Scientific Evidence Model

Every record belongs to one of six typed Pydantic classes stored in `data/evidence/`:
- **`OBS`** (`observations.jsonl`, `103` records) — raw reported values verified against exact PDF page text (`span_ok` or `visual_verified`).
- **`DS`** (`datasets.jsonl`, `5` Parquet datasets + `jk_energy.duckdb`) — versioned derived tables with SHA-256 & generator command.
- **`CLM`** (`claims.jsonl`, `10` records) — falsifiable propositions with explicit `epistemic_status` (`verified` / `disputed` / etc.).
- **`MOD`** (`models.jsonl`, `2` records) — formal accounting identities linked to executable unit tests.
- **`ASM`** (`assumptions.jsonl`, `3` records) — explicit contested/untested premises attached to models/claims.
- **`GAP`** (`gaps.jsonl`, `6` records) — typed missingness (`unrecorded`, `dead-end`, etc.) with next acquisition paths.

---

## Reproduce Locally

```bash
uv sync
uv run pytest -v                              # schema, identity, referential-integrity & DuckDB tests
uv run python scripts/verify_evidence.py      # SHA-256 + redirect-URL provenance check
uv run python scripts/build_evidence_store.py # rebuild Parquet, DuckDB & evidence JSONL
uv run python scripts/arm0_baseline.py        # zero-KOI BM25 baseline
uv run python scripts/arm1_query.py           # Arch B query evaluation
uv run python scripts/eval_harness.py         # side-by-side comparison + Arm 2 trigger check
```

Raw PDFs (`189 MB`) are excluded from git; every canonical URL and SHA-256 hash lives in [`data/manifest.jsonl`](data/manifest.jsonl). Re-acquire with `uv run python scripts/acquire.py --batch data/pilot_sources.json`.

---

## Reports & Artifacts

- [`reports/pilot_findings_jk_electricity.md`](reports/pilot_findings_jk_electricity.md) — full public research brief with tables & citations
- [`reports/architecture_decision_memo.md`](reports/architecture_decision_memo.md) — Arm 0 vs Arm 1 decision & Arm 2/Arch D triggers
- [`reports/phase0_corpus_and_eval.md`](reports/phase0_corpus_and_eval.md) — frozen corpus & pre-registered eval lock
- [`evals/jk_energy_pilot_v1.jsonl`](evals/jk_energy_pilot_v1.jsonl) — 36-question 5-stratum benchmark suite
- [`evals/runs/comparison_arm0_vs_arm1.json`](evals/runs/comparison_arm0_vs_arm1.json) — machine-readable comparison report
