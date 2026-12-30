"""Unit tests for the scientific evidence schema and numerical verifiers."""

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_evidence as ve  # noqa: E402
from evidence_schema import Assumption, Claim, Observation, ResearchGap  # noqa: E402


class TestAccountingIdentities(unittest.TestCase):
    def test_atc_identity_reconciles(self):
        # E_billed/E_input = 0.70, R_collected/R_billed = 0.85 -> 1 - 0.595 = 40.5%
        r = ve.check_atc_identity(1000, 700, 500, 425, reported_atc_pct=40.5)
        self.assertTrue(r["reconciled"])
        self.assertEqual(r["computed_atc_loss_pct"], 40.5)

    def test_atc_identity_flags_discrepancy(self):
        r = ve.check_atc_identity(1000, 700, 500, 425, reported_atc_pct=33.5)
        self.assertFalse(r["reconciled"])
        self.assertAlmostEqual(r["delta_pp"], 7.0)

    def test_dt_failure_rate(self):
        r = ve.check_dt_failure_rate(1500, 30000, reported_rate_pct=5.0)
        self.assertTrue(r["reconciled"])

    def test_dt_stock_flow_conservation(self):
        ok = ve.check_dt_stock_flow(opening_backlog=100, failed=50, repaired=40, scrapped=5, closing_backlog=105)
        self.assertTrue(ok["reconciled"])
        bad = ve.check_dt_stock_flow(opening_backlog=100, failed=50, repaired=40, scrapped=5, closing_backlog=110)
        self.assertFalse(bad["reconciled"])
        self.assertEqual(bad["delta"], 5)

    def test_revenue_gap_identity(self):
        r = ve.check_revenue_gap(arr_approved_cr=10200, tariff_revenue_cr=6500, ut_subsidy_cr=3000, reported_gap_cr=700)
        self.assertTrue(r["reconciled"])


class TestSchemaValidation(unittest.TestCase):
    def test_valid_objects(self):
        sha = "a" * 64
        obs = Observation(
            id="OBS-TEST-1",
            artifact_sha256=sha,
            locator="page=1,table=1",
            entity_ref="KPDCL",
            geography="Kashmir",
            time_period="FY2025-26",
            metric="atc_loss_pct",
            value=38.5,
            unit="%",
            raw_text="38.5%",
            measurement_basis="reported",
            extracted_by="manual",
        )
        clm = Claim(
            id="CLM-TEST-1",
            statement="KPDCL AT&C loss in FY2025-26 was 38.5%",
            claim_kind="empirical",
            epistemic_status="reported-single-source",
            evidence_refs=[obs.id],
            scope="KPDCL FY2025-26",
            as_of_date="2026-12-30",
        )
        asm = Assumption(
            id="ASM-TEST-1",
            statement="All unmetered load is excluded from billed energy.",
            category="accounting",
            status="plausible",
            sensitivity_note="Shifts billing efficiency directly.",
            falsification_test="Check feeder-level BEE audit notes.",
            attached_to=[clm.id],
        )
        gap = ResearchGap(
            id="GAP-TEST-1",
            question_or_metric="Circle-wise DT failure causes",
            gap_type="not-in-pilot-corpus",
            impact="high",
            next_acquisition_path="RTI or KPDCL workshop register",
        )
        self.assertEqual(obs.entity_ref, "KPDCL")
        self.assertEqual(asm.attached_to, ["CLM-TEST-1"])
        self.assertEqual(gap.gap_type, "not-in-pilot-corpus")


if __name__ == "__main__":
    unittest.main()
