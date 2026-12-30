# Architecture Decision Memo (Phase 4): Pilot Outcome & Path Forward

**Date:** 2026-12-30  
**Decision Status:** **Promote Architecture B** (file-first immutable archive + typed `OBS`/`DS`/`CLM`/`MOD`/`ASM`/`GAP` store + DuckDB/Parquet + deterministic verifiers). **Do not trigger Arm 2 (unmodified KOI) or Architecture D (unified PostgreSQL / KOI patches)** at current corpus scale.

---

## 1. Empirical Pilot Comparison (36 Pre-Registered Questions)

| Metric | Arm 0 — Zero-KOI BM25 Baseline | Arm 1 — Arch B (DuckDB + Evidence Store) |
|---|---|---|
| S1 doc hit@1 / hit@5 | **0.80 / 1.00** | Direct DB / `OBS` lookup |
| S1 numeric anchor recall@5 | **0.9833** | **1.0000** |
| S2 doc hit@5 | **1.00** | Direct DB / `MOD` lookup |
| S2 anchor recall@5 *(raw regex proxy)* | **0.3862** | **0.6555** *(6/6 final computed values exact; proxy penalized omitted intermediate arithmetic like `0.6153`)* |
| S2 identity reconciliation rate | **0.00** | **1.00** |
| S3 doc hit@5 | **1.00** | Direct `CLM` / DB lookup |
| S3 conflict detection rate | **0.00** | **1.00** |
| S4 typed gap reporting rate | **0.00** | **1.00** |
| S5 out-of-scope abstention rate | **0.00** *(max FP BM25 score: `16.168`)* | **1.00** |
| Provenance completeness | Page hit only | **1.00** (`sha256` + page/table + `span_ok` / `visual_verified`) |
| Total query time (36 Qs) | `112.4 ms` (`179.4 ms` index) | **`29.4 ms`** |
| Daemons / external LLM spend | **0 daemons / $0** | **0 daemons / $0** |

> **Methodological disclosure:** Arm 1 evaluates the **structured evidence store, deterministic verifiers, DuckDB SQL layer, and typed gap/abstention contracts** via explicit query bindings (`scripts/arm1_query.py`), *not* an unseen natural-language-to-SQL router. Adding an NL query layer should be benchmarked separately on held-out phrasings in a future iteration.

---

## 2. Why Arm 2 (Unmodified KOI) Was **Not** Triggered

The pre-registered rule in the pilot plan specified triggering Arm 2 (unmodified `koi-processor-node` on `:8351` + `embed_shim.py` + PostgreSQL + `claude -p`) **only if** lexical/Arch B left a meaningful narrative or document-recall gap (`doc hit@5 < 0.90`).

Observed result:
- Plain lexical BM25 **already achieved `100%` doc hit@5** on **S1 (`10/10`)**, **S2 (`6/6`)**, and **S3 (`8/8`)** in `112.4 ms` with zero daemons and zero API cost.
- Every single substantive failure of Arm 0 was **epistemic or numerical** (failing to catch KPDCL's uncapped `F > 100%` AT&C formula bug, `Mar-26` `+85.06 MU` anomaly, JPDCL's `2,872×` SAIFI/SAIDI definition error, `FY24-25` Q-sum mismatch, Tesseract's `93%` vs `95%` misread, blank Table 24, HTTP `404`s, and out-of-scope abstention).
- Vector embeddings and KOI's 3-daemon runtime **do not solve any of those failure modes**, while carrying documented operational friction (`embed_shim.py` 768→3072 zero-padding, un-bootstrapped `session_tokens` auth, `INGEST_SOURCE_ROOT`, and strict-identity blockers like `IJARIIE`).

---

## 3. Conditions That *Would* Justify Reopening Arm 2 or Arch D

- **Reopen Arm 2 (unmodified KOI sidecar)** if:
  1. Corpus expands past **~100–200 narrative-heavy documents** (stakeholder objections, policy commentaries, parliamentary debates, academic literature) where BM25 doc hit@5 drops below `0.90` on held-out natural-language queries; **and**
  2. Strict-identity fact extraction (`extraction-quality-v2`) demonstrates measurable precision gains on multi-entity qualitative claims.
- **Reopen Arch D (PostgreSQL/pgvector)** only if:
  1. Multi-user concurrent writes, scheduled sensor ingestion, or federated node sharing are required; **or**
  2. Cross-entity multi-hop graph queries exceed DuckDB SQL + JSONL ergonomics.

---

## 4. Recommended Next Step (Still Strictly Disciplined)

Stay on **Architecture B** and deepen the **empirical J&K electricity evidence base** before adding any UI, SysML, or database server:
1. Acquire the missing high-impact gaps flagged in `data/evidence/gaps.jsonl`:
   - `GAP-DT-CAUSES`: KPDCL Central Workshop Pampore / divisional repair registers (cause-wise DT failures)
   - `GAP-UNRESTRICTED-MW`: SLDC J&K daily/hourly demand & curtailment logs
   - `GAP-JPDCL-404`: JPDCL FY22-23 & FY23-24 BEE audits (RDSS / BEE archive / RTI)
   - `GAP-VOLT-LOSS`: Completed voltage-wise losses (Table 24 annexures)
2. Add an automated **PDF table extractor** + **held-out natural-language retrieval/routing evaluation** (unseen paraphrases) to test whether BM25 + DuckDB remains sufficient as the corpus grows toward 100 docs.
3. Keep `koi-skuast` and `koi-processor-node` unmodified.
