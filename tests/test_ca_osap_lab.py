"""Unit tests for Ontario OSAP & Federal 0% Student Loan Optimizer."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from ca_osap_lab import OSAPLoanSpec, render_osap_report_html, simulate_osap_repayment
from ca_osap_lab.cli import main as cli_main


class TestCAOSAPLab(unittest.TestCase):
    def test_federal_only_loan_accrues_zero_interest(self) -> None:
        res = simulate_osap_repayment(OSAPLoanSpec(federal_balance=30_000.0, ontario_balance=0.0))
        self.assertAlmostEqual(res.baseline_total_interest, 0.0, places=2)

    def test_tax_credit_reduces_effective_ontario_rate_by_20_05_pct(self) -> None:
        res = simulate_osap_repayment(OSAPLoanSpec(prime_rate=0.05))
        # Nominal = 6.0%, After-tax = 6.0% * (1 - 0.2005) = 4.797% -> 4.80%
        self.assertAlmostEqual(res.ontario_nominal_rate_pct, 6.0, places=2)
        self.assertAlmostEqual(res.ontario_after_tax_rate_pct, 4.80, places=2)

    def test_targeting_ontario_portion_saves_substantial_interest(self) -> None:
        res = simulate_osap_repayment(OSAPLoanSpec(ontario_balance=12_000.0, lump_sum_available=12_000.0))
        self.assertAlmostEqual(res.targeted_after_tax_interest, 0.0, places=2)
        self.assertGreater(res.interest_saved_by_targeting_on, 2_500.0)

    def test_higher_prime_rate_increases_interest_cost(self) -> None:
        low = simulate_osap_repayment(OSAPLoanSpec(prime_rate=0.035))
        high = simulate_osap_repayment(OSAPLoanSpec(prime_rate=0.065))
        self.assertGreater(high.baseline_total_interest, low.baseline_total_interest)

    def test_loan_balance_reaches_zero_at_maturity(self) -> None:
        res = simulate_osap_repayment(OSAPLoanSpec())
        self.assertAlmostEqual(res.yearly_balances[-1][1], 0.0, places=2)

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            simulate_osap_repayment(OSAPLoanSpec(federal_balance=-500.0))

    def test_warm_svg_report_renders(self) -> None:
        res = simulate_osap_repayment(OSAPLoanSpec())
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "osap.html"
            html = render_osap_report_html(res, out)
            self.assertTrue(out.exists())
            self.assertIn("<svg", html)
            self.assertIn("OSAP", html)

    def test_cli_runs_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rc = cli_main(["--fed", "25000", "--ontario", "10000", "--report", str(Path(tmp) / "osap.html")])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
