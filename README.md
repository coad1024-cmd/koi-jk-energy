# koi-jk-energy

Evidence-grounded research pilot investigating **Jammu & Kashmir electricity distribution (KPDCL / JPDCL), winter demand stress, and distribution transformer (DT) failures**.

This project follows the approved Revision 2 plan (`skuast_architecture_retrospective.md`):
- Both [`../koi-skuast`](../koi-skuast) and [`../koi-processor-node`](../koi-processor-node) remain **strictly unmodified** reference repositories.
- Competing architectures are evaluated empirically on a frozen 15–25 document pilot corpus before committing to any database, KOI integration, UI, or SysML layer.
- Every item in the research record belongs to one of six typed classes: `OBS`, `DS`, `CLM`, `MOD`, `ASM`, `GAP`.

## Conservative Phase 0 Defaults

- **Scope:** KPDCL primary focus + JPDCL comparator (winter-peak vs summer-peak contrast).
- **Time horizon:** FY 2019-20 through FY 2025-26 (where published; missingness recorded as typed `GAP`).
- **Arm 2 (unmodified KOI):** Conditional on an Arm 1 narrative-recall gap.
- **Compute:** Local free tools (`uv`, `httpx`, `trafilatura`, `pdfplumber`, `pymupdf`, `openpyxl`, `duckdb`, `pandas`, `pytest`). No external LLM API spend.
- **Data:** 100% public primary & secondary sources.

## Structure

- `data/pilot_sources.json` — curated canonical URLs for the frozen pilot corpus
- `data/raw/` — immutable content-addressed raw blobs (`<sha256>.<ext>`, gitignored)
- `data/text/` — deterministic markdown/page-marked text extracts (`<sha256>.md`)
- `data/manifest.jsonl` — append-only provenance ledger (SHA-256, canonical URL, redirect chain, TLS flag, HTTP status)
- `data/evidence/` — typed `OBS`/`DS`/`CLM`/`MOD`/`ASM`/`GAP` JSONL stores (Arm 1)
- `data/derived/` — versioned Parquet/CSV datasets generated from observations (Arm 1)
- `evals/jk_energy_pilot_v1.jsonl` — pre-registered 5-stratum benchmark suite
- `evals/runs/` — timestamped scoring reports
- `scripts/acquire.py`, `scripts/evidence_schema.py`, `scripts/verify_evidence.py`
