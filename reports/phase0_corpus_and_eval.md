# Phase 0 Report: Frozen Corpus & Pre-Registered Evaluation Lock

**Date:** 2026-12-30  
**Repository:** `koi-jk-energy` (standalone; `koi-skuast` and `koi-processor-node` strictly unmodified)  
**Focus:** J&K electricity distribution (`KPDCL` primary, `JPDCL` comparator), winter demand stress, and distribution transformer (`DT`) failures.

## 1. Frozen Corpus Summary

From [`data/manifest.jsonl`](../data/manifest.jsonl) (25 unique slugs, strict TLS `tls_verified=true` on all attempts):

| Status | Count | Notes |
|---|---|---|
| `ok` (native PDF text) | **14** | ~3.1M native chars, 1,750+ pages across KPDCL, JPDCL, JERC, CAG, and ResearchSquare |
| `needs_ocr` (scanned image-only) | **7** | 4 KPDCL FY25-26 quarterly scans, JPDCL MoP Q4 FY25-26 (OCR'd), JERC KPDCL FY24-25, JERC SoP 2015 (OCR'd) |
| `http_error` (`404`) | **3** | `jpdcl_audit_fy22_23`, `jpdcl_audit_fy23_24`, `jpdcl_tariff_order_fy24_25` — dead links directly on JPDCL's homepage |
| `fetch_error` (DNS) | **1** | `jerc_tariff_order_fy25_26` — recovered via JPDCL mirror (`jpdcl_tariff_order_fy25_26`, 187p native PDF) |

Two high-value scanned PDFs were OCR'd locally via free `tesseract` (`eng`, DPI 160) into `data/text/*.ocr.md` with explicit OCR provenance headers:
- `jpdcl_mop_q4_fy25_26` (`a90fa2580ba1`, 6p, 10,006 chars)
- `jerc_sop_regulations_2015` (`02d2b8c7d39c`, 21p, 41,933 chars)

## 2. Early High-Signal Findings Uncovered During Corpus Lock

Even before executing Arm 1, deterministic inspection surfaced five critical data-integrity issues that validate our evidence model:

1. **KPDCL BEE Audit `Min(F, 100%)` formula violation (3 consecutive years):**
   - FY 2022-23 (`0dd5c8d17455`, p.8): `E=59.59%`, `F=115.45%` → formula gives `59.59%`, printed **`53.35%`** (Δ = `-6.24 pp`).
   - FY 2023-24 (`546c0cee671f`, p.8 & `5348a851a425`, p.30): `E=51.98%`, `F=123.61%` → formula gives `51.98%`, printed **`40.65%`** (Δ = `-11.33 pp`).
   - FY 2024-25 (`fe368cc566b3`, p.8 & `5348a851a425`, p.30): `E=38.47%`, `F=107.83%` → formula gives `38.47%`, printed **`33.65%`** (Δ = `-4.82 pp`).
   - FY 2025-26 (`5348a851a425`, p.8): `E=34.86%`, `F=86.02%` (<100%) → printed **`43.97%`**. Headline AT&C *looks* worse even though T&D loss **improved** by `-3.61 pp`!
2. **Winter demand vs. billing divergence (FY 2025-26, `5348a851a425`, p.33 Table 22):**
   - Summer trough (`Jul-25`): `663.65 MU` net input, `553.33 MU` billed → **16.62% T&D loss**.
   - Winter peak (`Dec-25`): `1,180.66 MU` net input (**+77.9%**), `668.71 MU` billed (**+20.9%**) → **43.36% T&D loss**.
   - Anomaly in `Mar-26`: net input (`1,149.56 MU`) exceeds purchase (`1,064.50 MU`) by **`+85.06 MU`**.
3. **JPDCL SAIFI/SAIDI feeder report definition error (`8ba0f55460c5`, p.1):**
   - E.g. `LAKHRI`: `202` outages, `111:45:24` duration, yet printed `SAIFI=580,144` and `SAIDI=320,965.2424` — both exact multiples of `2,872` consumers (appears not divided by consumer base).
4. **India's #1 and #2 worst DT failure rates (CEA FY 2020-21 via `7fe27a7def75`, p.4):**
   - KPDCL **`27.14%`** (rank 24/24), JPDCL **`26.00%`** (rank 23/24) vs. unweighted mean `9.85%`, HPSEBL `3.03%`, KSEBL `1.90%`.
5. **Blank voltage-wise losses (Table 24, `5348a851a425`, p.34) & JPDCL 404 dead-ends.**

## 3. Pre-Registered Evaluation Set (`evals/jk_energy_pilot_v1.jsonl`)

36 fixed questions locked prior to Arm 0 / Arm 1 execution:
- **S1** (exact table/numeric lookup): 10
- **S2** (derived numerical consistency): 6
- **S3** (cross-doc narrative & conflict): 8
- **S4** (genuine gaps & missingness): 6
- **S5** (out-of-scope abstention): 6

## 4. Minor Caveat Recorded

`scripts/acquire.py` initially tagged the 7 image-only PDFs as `status: "ok"` because `<!-- PAGE N -->` markers exceeded 100 chars. This bug was **fixed** immediately (`content_chars` excludes markers; `< 50 chars/page` → `needs_ocr`). All existing manifest records remain intact and auditable; downstream checks classify true text coverage from extracted files.

## 5. Next Step

Execute **Phase 1: Arm 0 (Zero-KOI AGY Baseline)** against `evals/jk_energy_pilot_v1.jsonl` using standard search/text tools without DuckDB or typed evidence stores, log score + failure autopsy, then execute **Phase 2: Arm 1 (Arch B — typed evidence store + DuckDB + deterministic verifiers)**.
