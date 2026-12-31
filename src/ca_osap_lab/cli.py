"""CLI entrypoint for Ontario OSAP & Federal 0% Student Loan Optimizer."""

from __future__ import annotations

import argparse
from typing import Sequence

from .engine import OSAPLoanSpec, simulate_osap_repayment
from .report import render_osap_report_html


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ca-osap-lab", description="Ontario OSAP & Federal 0% Student Loan Optimizer.")
    parser.add_argument("--fed", type=float, default=28_000.0)
    parser.add_argument("--ontario", type=float, default=12_000.0)
    parser.add_argument("--prime", type=float, default=0.0545)
    parser.add_argument("--lump", type=float, default=10_000.0)
    parser.add_argument("--report", default=None)
    args = parser.parse_args(argv)

    res = simulate_osap_repayment(
        OSAPLoanSpec(federal_balance=args.fed, ontario_balance=args.ontario, prime_rate=args.prime, lump_sum_available=args.lump)
    )
    print(
        f"OSAP Lab: ON_Rate={res.ontario_nominal_rate_pct:.2f}% (AfterTax={res.ontario_after_tax_rate_pct:.2f}%), "
        f"Pmt=C${res.baseline_monthly_payment:,.2f}/mo, SavedByTargetingON=C${res.interest_saved_by_targeting_on:,.0f}"
    )
    if args.report:
        render_osap_report_html(res, args.report)
    return 0
