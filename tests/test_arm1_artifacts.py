"""End-to-end validation tests for Arm 1 generated evidence store and DuckDB tables."""

import json
import pathlib
import sys
import unittest

import duckdb

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV_DIR = ROOT / "data" / "evidence"
DB_PATH = ROOT / "data" / "derived" / "jk_energy.duckdb"
sys.path.insert(0, str(ROOT / "scripts"))

import verify_evidence as ve  # noqa: E402
from evidence_schema import (  # noqa: E402
    Assumption,
    Claim,
    Dataset,
    MathematicalModel,
    Observation,
    ResearchGap,
)


def _load(name: str, cls):
    p = EV_DIR / name
    return [cls.model_validate_json(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


class TestArm1EvidenceStore(unittest.TestCase):
    def test_all_evidence_jsonl_valid_and_unique_ids(self):
        stores = [
            ("observations.jsonl", Observation),
            ("datasets.jsonl", Dataset),
            ("claims.jsonl", Claim),
            ("models.jsonl", MathematicalModel),
            ("assumptions.jsonl", Assumption),
            ("gaps.jsonl", ResearchGap),
        ]
        all_ids = set()
        for fname, cls in stores:
            items = _load(fname, cls)
            self.assertGreater(len(items), 0, fname)
            ids = [x.id for x in items]
            self.assertEqual(len(ids), len(set(ids)), f"Duplicate IDs in {fname}")
            all_ids.update(ids)

        # Referential integrity for claims and models
        for c in _load("claims.jsonl", Claim):
            for ref in c.evidence_refs:
                self.assertIn(ref, all_ids, f"Claim {c.id} cites missing ref {ref}")
        for m in _load("models.jsonl", MathematicalModel):
            for a in m.assumptions:
                self.assertIn(a, all_ids, f"Model {m.id} cites missing assumption {a}")

    def test_manifest_integrity(self):
        rep = ve.verify_manifest()
        self.assertTrue(rep["ok"], rep["errors"])

    def test_duckdb_matches_datasets_and_detects_atc_bugs(self):
        con = duckdb.connect(str(DB_PATH), read_only=True)
        try:
            ds_list = _load("datasets.jsonl", Dataset)
            table_map = {
                "DS-DISCOM-ANNUAL-LOSSES": "discom_annual_losses",
                "DS-KPDCL-MONTHLY-FY2526": "kpdcl_monthly_fy25_26",
                "DS-INDIA-DT-BENCH-FY2021": "india_dt_benchmark_fy20_21",
                "DS-JERC-ARR-FY2527": "jerc_arr_fy25_27",
                "DS-KPDCL-WINTER-STOCK-2026": "kpdcl_winter_stock_nov2026",
            }
            for ds in ds_list:
                cnt = con.execute(f"SELECT count(*) FROM {table_map[ds.id]}").fetchone()[0]
                self.assertEqual(cnt, ds.row_count, ds.id)

            violated = con.execute(
                "SELECT count(*) FROM discom_annual_losses WHERE formula_min_f_100_violated = true"
            ).fetchone()[0]
            self.assertEqual(violated, 3, "Expected KPDCL FY22-23, FY23-24, FY24-25 Min(F,100%) violations")

            mar_anom = con.execute(
                "SELECT count(*) FROM kpdcl_monthly_fy25_26 WHERE input_exceeds_purchase_anomaly = true"
            ).fetchone()[0]
            self.assertEqual(mar_anom, 1, "Expected Mar-26 net_input > purchase anomaly")
        finally:
            con.close()


if __name__ == "__main__":
    unittest.main()
