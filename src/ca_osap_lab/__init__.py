"""Ontario OSAP & Federal 0% Student Loan Split-Paydown & Tax Credit Optimizer."""

from .engine import (
    OSAPComparisonResult,
    OSAPLoanSpec,
    simulate_osap_repayment,
)
from .report import render_osap_report_html

__all__ = [
    "OSAPLoanSpec",
    "OSAPComparisonResult",
    "simulate_osap_repayment",
    "render_osap_report_html",
]
