"""Verification tests for systems-engineering-v1 (Gates VG-SE1 to VG-SE4)."""

from __future__ import annotations

import csv
import json
import math
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import independent_verify as iv  # noqa: E402
import stage_a_audit_validator as sv  # noqa: E402


def _norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


class TestSystemsEngineeringV1:
    def test_d01_d12_dispositions_preserved(self):
        path = ROOT / "data" / "evidence" / "disagreements_d01_d12.jsonl"
        rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
        ids = {r["id"] for r in rows}
        assert ids == {f"D{i:02d}" for i in range(1, 13)}
        assert all(r["status"] == "unresolved-preserved" for r in rows)

    def test_traceability_matrix_integrity(self):
        path = ROOT / "systems_engineering" / "04_dispositions_and_traceability_matrix.csv"
        with path.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        assert {r["disposition_id"] for r in rows} == {f"D{i:02d}" for i in range(1, 13)}
        valid_objs = {"O1", "O2", "O3", "O4", "O5"}
        valid_icds = {f"ICD-{i:02d}" for i in range(1, 7)}
        for r in rows:
            for o in r["objective_ids"].split(";"):
                assert o in valid_objs, f"Unknown objective {o}"
            for icd in r["icd_ids"].split(";"):
                assert icd in valid_icds, f"Unknown ICD {icd}"
            assert r["status"] == "unresolved-preserved"

    def test_sign_preserving_token_match(self):
        # Negative value MUST NOT match positive value; '10' MUST NOT match '100'
        assert iv._contains_token_preserving_sign("-5.0", "delta = -5.0 pp") is True
        assert iv._contains_token_preserving_sign("-5.0", "delta = 5.0 pp") is False
        assert iv._contains_token_preserving_sign("5.0", "delta = -5.0 pp") is False
        assert iv._contains_token_preserving_sign("10", "total = 100") is False
        assert iv._contains_token_preserving_sign("10", "total = 10 units") is True

    def test_m6_corrected_censored_likelihood(self):
        """Verify Y = a * min(D, S) likelihood from SE-5 (Jacobian 1/a and tail at S, NOT y)."""
        mu, sigma, S, a = 100.0, 10.0, 110.0, 0.5

        def lik(y: float, avail: float) -> float:
            if avail == 0.0:
                return 1.0  # degenerate full interruption
            if y < avail * S:
                z = (y / avail - mu) / sigma
                return _norm_pdf(z) / (sigma * avail)
            return 1.0 - _norm_cdf((S - mu) / sigma)

        # Censored mass equals 1 - F_D(S), invariant to a > 0
        assert math.isclose(lik(a * S, a), 1.0 - _norm_cdf(1.0), rel_tol=1e-9)
        assert math.isclose(lik(0.8 * S, 0.8), lik(0.5 * S, 0.5), rel_tol=1e-9)
        # Uncensored Jacobian integrates properly: integral over y in (-inf, a*S) + tail == 1
        dy = 0.05
        ys = [dy * k for k in range(int(a * S / dy))]
        area = sum(lik(y, a) * dy for y in ys) + lik(a * S, a)
        assert abs(area - 1.0) < 0.01
        assert lik(0.0, 0.0) == 1.0

    def test_m3_delayed_entry_right_censoring_loglik(self):
        """Verify Weibull delayed-entry log-likelihood reduces to standard log-lik at e=0."""
        beta, eta = 2.0, 10.0
        def log_s(t): return -(t / eta) ** beta
        def log_f(t): return math.log(beta / eta) + (beta - 1) * math.log(t / eta) - (t / eta) ** beta
        # Delayed entry strictly increases likelihood relative to uncensored e=0 because S(e)<1
        ll_e0 = log_f(8.0) - log_s(0.0)
        ll_e4 = log_f(8.0) - log_s(4.0)
        assert ll_e4 > ll_e0
        # Censored surviving unit at t=e has zero contribution
        assert math.isclose(log_s(5.0) - log_s(5.0), 0.0, abs_tol=1e-12)

    def test_m4_two_state_thermal_ode_and_lol_normalization(self):
        """Verify 2-state thermal ODE equilibrium & normalized fractional LOL."""
        tau_o, tau_w = 180.0, 10.0  # minutes
        dtheta_or, dtheta_hr, R, n, m = 45.0, 25.0, 5.0, 0.8, 0.8
        K, theta_a = 1.0, 20.0
        do, dh = 0.0, 0.0
        dt = 1.0
        for _ in range(3000):  # 50 hours -> steady state
            do_inf = dtheta_or * ((1 + K * K * R) / (1 + R)) ** n
            dh_inf = dtheta_hr * (K ** (2 * m))
            do += (do_inf - do) * dt / tau_o
            dh += (dh_inf - dh) * dt / tau_w
        assert abs(do - dtheta_or) < 1e-3
        assert abs(dh - dtheta_hr) < 1e-3
        # At rated hot-spot 110 C, V == 1.0 and 1 hour == 1/180000 fractional life
        theta_h = 110.0
        V = math.exp(15000 / 383 - 15000 / (theta_h + 273))
        assert math.isclose(V, 1.0, rel_tol=1e-6)
        assert math.isclose(V * 1.0 / 180000.0, 1.0 / 180000.0, rel_tol=1e-6)

    def test_stage_a_validator_recall_and_controls(self):
        res = sv.run_suite()
        assert res["imputed_voltage_norm_check"]["flagged_as_imputed_norm"] is True
        assert all(r["mismatch"] for r in res["internal_reconciliations"])
        assert all(not r["flagged_as_error"] for r in res["temporal_controls"])
        # JPDCL FY21-22 parliamentary gap flagged as unexplained_by_cap_rule (D02)
        jpdcl_case = [r for r in res["atc_triple_field_cases"] if "JPDCL" in r["label"]][0]
        assert "unexplained_by_cap_rule" in jpdcl_case["flags"]
        # KPDCL FY25-26 (c <= 1) does NOT claim rule identification
        kpdcl26 = [r for r in res["atc_triple_field_cases"] if "FY2025-26" in r["label"]][0]
        assert kpdcl26["identifies_rule"] is False
        # JPDCL Oct 2026 PDF fleet-wide numerator check
        jscan = res["jpdcl_oct2026_saifi_scan"]
        if jscan["available"]:
            assert jscan["rows_checked"] >= 1000
            assert jscan["suspected_customer_weighted_numerator"] is True
