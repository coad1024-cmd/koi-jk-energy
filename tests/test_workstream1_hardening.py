"""Workstream 1 hardening tests (Amendments 1, 2, 3, 7 + no-qid lint)."""

import pathlib
import re
import sys
import unittest

from pydantic import ValidationError

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import independent_verify as iv  # noqa: E402
import verify_evidence as ve  # noqa: E402
from evidence_schema import Observation, ResearchGap  # noqa: E402


class TestWorkstream1Hardening(unittest.TestCase):
    def test_atc_dual_spec_reconciliation(self):
        # KPDCL FY2024-25: E=38.47%, F=107.83%, printed=33.65%
        capped = ve.check_atc_identity(10695.20, 6581.22, collection_efficiency_pct=107.83, reported_atc_pct=33.65, cap_collection_efficiency=True)
        self.assertTrue(capped["cap_applied"])
        self.assertAlmostEqual(capped["capped_atc_loss_pct"], 38.47, places=2)
        self.assertAlmostEqual(capped["uncapped_atc_loss_pct"], 33.65, places=2)
        self.assertFalse(capped["matches_capped"])
        self.assertTrue(capped["matches_uncapped"])

        uncapped = ve.check_atc_identity(10695.20, 6581.22, collection_efficiency_pct=107.83, reported_atc_pct=33.65, cap_collection_efficiency=False)
        self.assertFalse(uncapped["cap_applied"])
        self.assertTrue(uncapped["reconciled"])

    def test_unrecorded_after_search_requires_logs(self):
        with self.assertRaises(ValidationError):
            ResearchGap(
                id="GAP-BAD",
                question_or_metric="Missing metric",
                gap_type="unrecorded-after-search",
                impact="high",
                search_log_refs=["SRCH-1"],
                next_acquisition_path="RTI",
            )
        ok = ResearchGap(
            id="GAP-OK",
            question_or_metric="Missing metric",
            gap_type="unrecorded-after-search",
            impact="high",
            search_log_refs=["SRCH-1", "SRCH-2", "SRCH-3"],
            next_acquisition_path="RTI",
        )
        self.assertEqual(len(ok.search_log_refs), 3)

    def test_scope_aware_conflict_classification(self):
        sha = "a" * 64
        base = dict(artifact_sha256=sha, locator="p1", entity_ref="KPDCL", geography="Kashmir", metric="installed_dts", unit="count", raw_text="x", measurement_basis="reported", extracted_by="t")
        o_mar = Observation(id="OBS-A", time_period="2026-03-31", value=48716, **base)
        o_nov = Observation(id="OBS-B", time_period="2026-11-01", value=49935, **base)
        o_same = Observation(id="OBS-C", time_period="2026-03-31", value=48000, **base)
        conflicts = iv.detect_scope_aware_conflicts([o_mar, o_nov, o_same])
        classes = {(c["obs_a"]["id"], c["obs_b"]["id"]): c["conflict_class"] for c in conflicts}
        self.assertEqual(classes[("OBS-A", "OBS-B")], "temporal-change")
        self.assertEqual(classes[("OBS-A", "OBS-C")], "genuine-contradiction")

    def test_retrieval_eval_v2_has_no_qid_routing(self):
        src = (ROOT / "scripts" / "retrieval_eval_v2.py").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"Q-S\d|HOLD-\d|CAL-\d|qid\s*==", src), "retrieval_eval_v2.py must not route on question IDs")


if __name__ == "__main__":
    unittest.main()
