# Research Progress Log, Unresolved Questions & Architectural Decision Records (`investigation-v2`)

**Primary Agent Branch:** `investigation-v2` (worktree: `/home/hash/Hub/Projects/koi-jk-energy`)  
**Frozen Pilot Baseline:** `pilot-v1` tag at `ef6ccb4` (`main`, unmodified)  
**Parallel Independent Branch:** `independent-research` (separate Codex worktree — **not modified, not merged**)  
**Merge Policy:** Submit findings for human review and adjudication before merging `investigation-v2` into `main`.

---

## 1. Chronological Research Progress Log

| Date (UTC/EST) | Commit / Ref | Phase / Workstream | Actions Completed | Verification State |
|---|---|---|---|---|
| 2026-12-30 | `43a4601` (`pilot-v1`) | Pilot Phase 0 | Built `uv` env, SHA-256 ledger (`acquire.py`), 6-class Pydantic schema, 25-doc corpus, 36-Q frozen eval | `manifest.jsonl` verified |
| 2026-12-30 | `165a565` (`pilot-v1`) | Pilot Phase 1 | Ran Arm 0 zero-KOI BM25 baseline (`1.00` doc recall@5, `112.4 ms`); visual OCR fix `93% → 95%` on JERC SoP 2015 p.11 | Verified via PNGs |
| 2026-12-30 | `83df530` (`pilot-v1`) | Pilot Phase 2 | Built Arm 1 DuckDB/Parquet evidence store (5 derived tables, 103 OBS, 10 CLM, 6 GAP); Arm 2 not triggered | `9/9` pytest |
| 2026-12-30 | `ef6ccb4` (`pilot-v1`) | Pilot Phase 4 | Published architecture decision memo, pilot findings brief, and `README.md`; tagged `pilot-v1` | Pushed to `origin/main` |
| 2026-12-30 | `e0750d8` | Phase A (WS1) | Reconciled dual AT&C specs (`MOD-ATC-01-CAPPED`/`UNCAPPED`), added redistribution gate (`data/text_restricted/`), scope-aware conflict detector, `search_log_refs` validator, `dev_cal` (16 Q) / `heldout` (24 Q) `v2` eval (zero `qid` routing) | `13/13` pytest; `60/60` `pdfplumber` |
| 2026-12-30 | `4ee85db` | Phases B–D (WS2/WS3) | Acquired & OCR'd CEA `30.06.2023` AT&C circular (`51f11f286f9a`), RS Q.4148 (`bf2fc6ea913f`), BEE `30.11.2026` Gazette, MDPI CC-BY Weibull & top-oil papers, 4 link-only press refs; cross-checked NotebookLM anomalies locally (`p.94` PNG, Table 22/23/25/38, Winter Handbook `49,935` vs `49,008`); upserted `121` OBS, `20` CLM, `11` GAP, `32` unique `SearchLog` entries | `13/13` pytest; `verify_evidence.py ok=true` |
| 2026-12-30 | `5031d49` | Phase E (WS4) | Published all 7 scientific deliverables under `reports/`, updated `README.md`, ran secret/`/home/hash` leak audit, pushed `investigation-v2` to `origin` | `0` leaks; `v1` evals unchanged |
| 2026-12-30 | *(commit pending)* | Phase F+ (WS1/WS2 hardening) | OCR'd pp.1–6 & visually verified PNGs of KPDCL Q1–Q4 FY 2025–26 scans: (1) confirmed Table 23 matches signed Q1–Q4; (2) exposed **imputed 0% (33 kV) / 5.00% (11 kV) / 98.68% residual (LT)** voltage-wise losses; (3) confirmed **16,383/32,333** DT metering on signed Q4 p.4 (3-to-1 over Annexure XII p.94); (4) verified Q4 p.5 uses **uncapped** division AT&C & p.3 is marked `(FORECASTED)`. Fixed `independent_verify.py` `p.N` regex (`60 → 108` checked!) and 3 locator/text strings | Updating & testing |

---

## 2. Unresolved Scientific & Accounting Questions

| ID | Question | Current Evidence / Blocker | Resolution Trigger / Next Step |
|---|---|---|---|
| `UQ-01` | Why does MoP RS Unstarred Q.4148 (`30.03.2026`) report KPDCL FY 2024–25 AT&C as `38.47%` (capped) despite CEA `30.06.2023` removing the 100% cap effective FY 2023–24? | `GAP-CEA-ATC-PARL-CONFLICT` (`disputed`) | Draft clarification query to MoP/PFC RDSS cell (pending human approval) |
| `UQ-02` | Which KPDCL FY 2025–26 DT metering count is authoritative: `16,383`/`32,333` (Tables 12/36) or `26,365`/`22,351` (signed Annexure XII p.94)? | `GAP-KPDCL-ANNEX12-CONFLICT` (`disputed`) | KPDCL Energy Audit cell corrigendum / RTI Draft A |
| `UQ-03` | What explains the Table 22 vs Table 23 quarterly energy mismatch (Q1 `+387.00 MU`, Q3 `−678.92 MU`) and Table 25 vs Table 38 circle mismatch (`+243.21 MU` Circle-1st)? | `GAP-KPDCL-T22-T23-T25-T38` (`disputed`) | Compare against OCR'd Q1–Q4 source PDFs (`GAP-KPDCL-QTR-SCANS`) + Excel workbook via RTI Draft A |
| `UQ-04` | Did the 1 Nov 2021 IIT Jammu–KPDCL/JPDCL MoU achieve its `≥15%` DT failure-reduction target, and do any anonymized datasets exist? | `GAP-IITJ-MOU-OUTCOMES` (`unrecorded-after-search`) | Direct outreach / RTI pending user approval |
| `UQ-05` | What % of Srinagar (Bemina) & Jammu 33/11 kV stations and 11 kV feeders actively telemeter live load into SCADA/ADMS today? | `GAP-SCADA-OPERATIONAL-COVERAGE` (`unrecorded-after-search`) | Technical inquiry / RTI to KPDCL IT/SCADA Circle & JPDCL SCADA cell |
| `UQ-06` | What is J&K's true unrestricted hourly winter peak demand (MW) separate from 4–8+ h curtailment and backup DG/inverter generation? | `GAP-UNRESTRICTED-MW`, `GAP-BACKUP-GEN` | SLDC J&K / NRLDC hourly drawal + curtailment logs; stratified survey |
| `UQ-07` | What are the cause-wise annual failure counts and repeat-rewind histories at Central Workshop Pampore and Jammu workshops? | `GAP-DT-CAUSES` (`unrecorded-after-search`) | RTI Drafts A & B / research MoU |
| `UQ-08` | Where are JPDCL's FY 2022–23..FY 2025–26 BEE audits and FY 2024–25 Tariff Order (3 homepage links HTTP `404`)? | `GAP-JPDCL-404` (`dead-end`) | JPDCL RTI Draft B / BEE national archive |
| `UQ-09` | In Wani et al. (2026, *IEEE TDEI*, `10.1109/tdei.2026.3757810`), what are the exact feature list, KPDCL/HPSEB split, and validation protocol? | Closed-access PDF (abstract-only inspected) | Institutional library access or author correspondence (pending approval) |
| `UQ-10` | Why is `multi_doc_all_required_at_5 = 0.25` in `eval_v2_heldout.json`? | Top-5 *page* BM25 naturally packs pages from the single highest-scoring PDF | Test document-diverse retrieval (`max k pages/slug`) on `dev_cal` first; never tune against `heldout` |
| `UQ-11` | Can conflict detection catch semantically identical metrics with different `metric` labels (e.g., `"DTs with communicable meters (Annexure XII)"` vs main-table label)? | Exact `(entity_ref, metric)` grouping in `independent_verify.py` | Add optional `canonical_metric` tag in schema before scaling beyond 121 `OBS` |

---

## 3. Architectural Decision Records (ADRs)

| ADR | Decision | Rationale | Status |
|---|---|---|---|
| `ADR-001` | Preserve `koi-skuast` and `koi-processor-node` unmodified | Isolate historical baseline; avoid confounding domain research with upstream refactoring | Accepted |
| `ADR-002` | Adopt Architecture B (SHA-256 ledger + typed JSONL + DuckDB/Parquet + deterministic verifiers); defer Arm 2 (KOI) | Arm 0 BM25 hit `1.00` doc recall@5 (`112.4 ms`); Architecture B eliminates hallucinated math/provenance with zero daemons | Accepted (`pilot-v1`) |
| `ADR-003` | Dual versioned AT&C model specs (`MOD-ATC-01-CAPPED` & `MOD-ATC-01-UNCAPPED`) | Official CEA rule shifted `30.06.2023`, yet Table 23 & MoP RS Q.4148 still show capped semantics | Accepted & validated |
| `ADR-004` | Enforce `redistribution_policy` routing (`data/text/` vs gitignored `data/text_restricted/`) | Prevent copyright-restricted press full-text from leaking into public GitHub repo while retaining SHA-256 provenance | Accepted (Amendment 7) |
| `ADR-005` | Require `≥ 3` valid `search_log_refs` for `unrecorded-after-search` gaps | Prevent conflating *not yet searched* with *does not exist* | Accepted (Pydantic validator) |
| `ADR-006` | Separate `dev_cal` (16 Q) from `heldout` (24 Q); forbid `qid` routing | Honest measurement of unseen paraphrases, multi-doc recall, and abstention errors (AST-tested) | Accepted |
| `ADR-007` | Defer digital twins, `cadCAD`, UI, and SysML integration | Data observability (`~66.4%` unmetered DTs, non-functional meters, missing failure causes) is the binding constraint, not simulator fidelity | Accepted |
| `ADR-008` | Maintain parallel `investigation-v2` and Codex `independent-research` branches strictly isolated | Independent replication increases scientific rigor; integration occurs only after human adjudication | Active |
