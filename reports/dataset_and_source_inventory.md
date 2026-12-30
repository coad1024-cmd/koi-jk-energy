# Verified Dataset and Source Inventory

**Date:** 2026-12-30  
**Branch:** `investigation-v2`  
**Redistribution Audit (Amendment 7):** Raw PDFs/HTML (`data/raw/`) and copyright-restricted press text extracts (`data/text_restricted/`) are **gitignored** and remain strictly outside the public GitHub repository. Only derived Parquet/DuckDB datasets, structured JSONL evidence metadata, short fair-use quotes, and public-gov/CC-BY text extracts are tracked.

---

## 1. Derived Quantitative Datasets (`data/derived/`, Committed)

| Dataset File | Evidence ID | Rows / Scope | Granularity & Cadence | Quality Flags / Notes |
|---|---|---|---|---|
| `data/derived/discom_annual_losses.parquet` | `DS-DISCOM-LOSSES` | KPDCL FY 2021–22..2025–26 + JPDCL FY 2021–22 | Annual, utility-level | Dual AT&C cols computed via `check_atc_identity()`. Missing JPDCL FY 2022–23/2023–24 (`GAP-JPDCL-404`) |
| `data/derived/kpdcl_monthly_fy25_26.parquet` | `DS-KPDCL-MONTHLY-FY2526` | 12 months (Apr-25..Mar-26) | Monthly, KPDCL | Contains **Mar-26 anomaly** (net input `1,149.56` > purchase `1,064.50 MU`) + **Table 22 vs Table 23 mismatch** |
| `data/derived/india_dt_benchmark_fy20_21.parquet` | `DS-INDIA-DT-FY2021` | 24 Indian DISCOMs | Annual snapshot (FY 2020–21) | No DT denominators, ratings, or failure causes (`ASM-DT-DENOM`) |
| `data/derived/jerc_arr_fy25_27.parquet` | `DS-JERC-ARR` | KPDCL & JPDCL (FY 2025–26, FY 2026–27) | Annual regulatory order | Approved ARR, revenue, and revenue gaps |
| `data/derived/kpdcl_winter_stock_nov2026.parquet` | `DS-KPDCL-STOCK-NOV26` | 21 divisions/stores × 11 kVA ratings | Point snapshot (`2026-11-01`) | Division installed sum `49,008` vs overview `49,935` (`-927` DTs); `1,096` buffer, `824` backlog |
| `data/derived/jk_energy.duckdb` | Unified store | All 5 tables above | Relational SQL views | Built deterministically by `scripts/build_evidence_store.py` |

---

## 2. Acquired Primary, Parliamentary, Peer-Reviewed & Press Corpus (`data/manifest.jsonl`, 38 rows / 37 unique slugs)

### 2.1 Public Primary & Open-Access Sources (Eligible for Reference / Public-Gov Archive)

| Slug | Tier | Status | Pages | SHA-256 (prefix) | License / Redistribution Policy |
|---|---|---|---:|---|---|
| `kpdcl_winter_handbook_2026_27` | `primary-utility` | `ok` | 16 | `84ca46f072` | Public UT gov (pilot `data/text/`) |
| `kpdcl_cost_data_2026_27` | `primary-utility` | `ok` | 130 | `13a8ed6d24` | Public UT gov (pilot `data/text/`) |
| `kpdcl_audit_fy21_22` | `primary-utility` | `ok` | 117 | `8345c0e64f` | Public UT gov (pilot `data/text/`) |
| `kpdcl_audit_fy22_23` | `primary-utility` | `ok` | 135 | `0dd5c8d174` | Public UT gov (pilot `data/text/`) |
| `kpdcl_audit_fy23_24` | `primary-utility` | `ok` | 113 | `546c0cee67` | Public UT gov (pilot `data/text/`) |
| `kpdcl_audit_fy24_25_unverified` | `primary-utility` | `ok` | 99 | `fe368cc566` | Public UT gov (**draft/unverified; Q-sum +30.15 MU**) |
| `kpdcl_audit_fy25_26_signed` | `primary-utility` | `ok` | 101 | `5348a851a4` | Public UT gov (**internal T12/AX12, T22/T23, T25/T38 conflicts**) |
| `kpdcl_q1_fy25_26_audit`..`q4` (4 files) | `primary-utility` | `ok` (image scans) | 27–32 | `2b1822` / `c4d7bf` / `901198` / `ba8f6c` | Public UT gov (OCR needed: `GAP-KPDCL-QTR-SCANS`) |
| `kpdcl_mop_q4_fy25_26` | `primary-utility` | `ok` | 8 | `9d01bcb3bc` | Public UT gov (signed MoP P&L) |
| `jpdcl_audit_fy21_22` | `primary-utility` | `ok` | 112 | `b486f7e471` | Public UT gov |
| `jpdcl_mop_q4_fy25_26` | `primary-utility` | `ok` | 6 | `a90fa2580b` | Public UT gov |
| `jpdcl_saifi_saidi_oct_2026` | `primary-utility` | `ok` | 30 | `8ba0f55460` | Public UT gov (**unnormalized SAIFI bug**) |
| `jpdcl_tariff_order_fy25_26` | `primary-utility` | `ok` | 187 | `50892262f5` | Public regulatory mirror |
| `jerc_tariff_kpdcl_fy24_25` | `primary-regulatory` | `ok` | 22 | `080a78f4b6` | Public regulatory |
| `jerc_tariff_order_fy26_27` | `primary-regulatory` | `ok` | 334 | `51d9989265` | Public regulatory |
| `jerc_sop_regulations_2015` | `primary-regulatory` | `ok` | 21 | `02d2b8c7d3` | Public regulatory (**p.11 `95%` visually verified**) |
| `cag_jk_psu_report_2020` | `primary-national` | `ok` | 244 | `7e2ed6d7b2` | Public CAG report |
| `researchsquare_india_dt_benchmark_2026` | `peer-reviewed` (preprint) | `ok` | 8 | `7fe27a7def` | Open preprint (pilot `data/text/`) |
| `bee_discom_audit_regulations` | `primary-national` | `ok` | 16 | `3792e59679` | `public-open-gov` (Gazette `30.11.2026`) |
| `cea_atc_methodology_pdf` | `primary-national` | `needs_ocr` → **OCR'd + visually verified** | 3 | `51f11f286f` | `public-open-gov` (CEA `30.06.2023` circular) |
| `sansad_rs_au4148_rdss_jk` | `primary-national` | `ok` | 2 | `bf2fc6ea91` | `public-open-gov` (RS Unstarred Q.4148 `30.03.2026`) |
| `oa_weibull_dt_2023` | `peer-reviewed` | `ok` | 17 | `d3a2092390` | `cc-by-or-open` (MDPI `10.3390/fi15020045`) |
| `oa_top_oil_model_2017` | `peer-reviewed` | `ok` | 15 | `ee23da7dc9` | `cc-by-or-open` (MDPI `10.3390/en10111843`) |

### 2.2 Restricted Local-Only, Failed, or Metadata-Only Entries

| Slug | Tier | Status | Redistribution Policy | Reason / Action |
|---|---|---|---|---|
| `press_kashmirlife_scada_srinagar` | `press` | `ok` | `restricted-local-only` (`data/text_restricted/`, gitignored) | Link/citation only in public repo |
| `press_kashmirlife_smart_meters_2026` | `press` | `ok` | `restricted-local-only` (`data/text_restricted/`, gitignored) | Link/citation only in public repo |
| `press_kashmirlife_dt50_winter` | `press` | `ok` | `restricted-local-only` (`data/text_restricted/`, gitignored) | Link/citation only in public repo |
| `press_saurenergy_atc_2023` | `press` | `ok` | `restricted-local-only` (`data/text_restricted/`, gitignored) | Corroborated by primary `cea_atc_methodology_pdf` |
| `oa_iust_kashmir_heating_2024` | `peer-reviewed` | `empty_extract` | `cc-by-or-open` (Elsevier JS redirect) | Metadata/abstract verified via OpenAlex (`data/evidence/key_paper_metadata.json`) |
| `wani_2026_tdei` (metadata only) | `peer-reviewed` | abstract-only | Closed-access IEEE (`10.1109/tdei.2026.3757810`) | Only public OpenAlex abstract cited |
| `jpdcl_audit_fy22_23`, `jpdcl_audit_fy23_24`, `jpdcl_tariff_order_fy24_25` | `primary-utility` | `http_error` (`404`) | — | Logged as `GAP-JPDCL-404` |
| `jerc_tariff_order_fy25_26` | `primary-regulatory` | `fetch_error` (DNS) | — | Recovered via `jpdcl_tariff_order_fy25_26` |
| `press_iit_jammu_mou_2021`, `press_iit_jammu_mou_toi_2021` | `press` | `http_error` (`404` / `403`) | `unknown-review-required` | Verified via search snippet; no local full-text committed |

---

## 3. Private Research Synthesis Store (Non-Public)

- **NotebookLM Notebook:** `3f6f255d-869d-4165-80b3-c17fec138308` (`title: koi-jk-energy-lit-review`, **private**, contains only 3 public primary PDFs: `KPDCL Winter Handbook 2026-27`, `researchsquare_india_dt_benchmark_2026`, `kpdcl_audit_fy25_26_signed`). Every anomaly surfaced by NotebookLM was **independently re-verified** directly in the local extracted text or rendered PNG images before entering `data/evidence/`.
