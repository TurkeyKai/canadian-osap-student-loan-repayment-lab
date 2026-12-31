"""Pure-Python Ontario OSAP (Prime + 1%) vs Federal 0% NSLSC Student Loan Split-Paydown Engine."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OSAPLoanSpec:
    """Integrated NSLSC OSAP student loan (0% Federal + Prime+1% Ontario portion)."""

    federal_balance: float = 28_000.0       # Permanently 0% interest since April 2023
    ontario_balance: float = 12_000.0       # Floating Prime + 1.0% interest
    prime_rate: float = 0.0545              # Canadian Prime Rate
    term_months: int = 114                  # Standard NSLSC 9.5-year (114-month) amortization
    lump_sum_available: float = 10_000.0    # Cash available to pay down Ontario portion or invest in TFSA
    tfsa_expected_return: float = 0.065     # Expected annual tax-free TFSA return


@dataclass(frozen=True)
class OSAPComparisonResult:
    """Comparison of Standard NSLSC vs Ontario-Targeted Lump Sum vs TFSA Arbitrage."""

    ontario_nominal_rate_pct: float
    ontario_after_tax_rate_pct: float       # After 15% Fed + 5.05% ON student loan interest credit!
    baseline_monthly_payment: float
    baseline_total_interest: float
    baseline_after_tax_interest: float
    targeted_after_tax_interest: float
    interest_saved_by_targeting_on: float
    tfsa_arbitrage_net_gain: float          # Investing lump sum in TFSA vs paying Ontario portion
    recommended_strategy: str
    yearly_balances: list[tuple[int, float, float]]  # (year, baseline_total_bal, targeted_total_bal)


def _amort_pmt(bal: float, r_m: float, n: int) -> float:
    if bal <= 0:
        return 0.0
    if r_m <= 1e-12:
        return bal / n
    return bal * (r_m * (1.0 + r_m) ** n) / (((1.0 + r_m) ** n) - 1.0)


def _simulate_loan(fed_bal: float, on_bal: float, on_rate: float, n_months: int) -> tuple[float, float, list[float]]:
    r_m = on_rate / 12.0
    pmt_fed = _amort_pmt(fed_bal, 0.0, n_months)
    pmt_on = _amort_pmt(on_bal, r_m, n_months)
    f, o = fed_bal, on_bal
    tot_int = 0.0
    yr_bals = [f + o]
    for m in range(1, n_months + 1):
        # Federal 0% portion
        f = max(0.0, f - pmt_fed)
        # Ontario interest-bearing portion
        interest = o * r_m
        prin = min(o, max(0.0, pmt_on - interest))
        tot_int += interest
        o = max(0.0, o - prin)
        if m % 12 == 0 or m == n_months:
            yr_bals.append(round(f + o, 2))
    return round(pmt_fed + pmt_on, 2), round(tot_int, 2), yr_bals


def simulate_osap_repayment(spec: OSAPLoanSpec) -> OSAPComparisonResult:
    """Compare Standard NSLSC repayment vs Ontario-portion-only cheque vs TFSA investing."""
    if spec.federal_balance < 0 or spec.ontario_balance < 0 or spec.term_months < 12:
        raise ValueError("Invalid OSAPLoanSpec parameters.")
    on_rate = spec.prime_rate + 0.010
    # Non-refundable student loan interest tax credit: 15% Federal + 5.05% Ontario = 20.05%
    tax_credit_rate = 0.2005
    after_tax_on_rate = on_rate * (1.0 - tax_credit_rate)

    base_pmt, base_int, base_bals = _simulate_loan(spec.federal_balance, spec.ontario_balance, on_rate, spec.term_months)
    base_at_int = base_int * (1.0 - tax_credit_rate)

    # Strategy B: Send targeted cheque directly to NSLSC specifying Ontario portion ONLY!
    lump_to_on = min(spec.lump_sum_available, spec.ontario_balance)
    _, targ_int, targ_bals = _simulate_loan(spec.federal_balance, spec.ontario_balance - lump_to_on, on_rate, spec.term_months)
    targ_at_int = targ_int * (1.0 - tax_credit_rate)
    int_saved = base_at_int - targ_at_int

    # Strategy C: Keep minimum payments and invest lump_to_on in TFSA over the loan term
    term_yrs = spec.term_months / 12.0
    tfsa_gain = lump_to_on * (((1.0 + spec.tfsa_expected_return) ** term_yrs) - 1.0)
    # Net arbitrage = TFSA tax-free growth - after-tax Ontario interest saved (plus opportunity on freed cashflow)
    # Compare effective annual hurdle rate: TFSA return vs guaranteed after-tax Ontario rate
    tfsa_vs_on_net = round(tfsa_gain - int_saved, 2)
    rec = (
        "PAY OFF ONTARIO PORTION FIRST (Guaranteed After-Tax Return > TFSA Hurdle)"
        if after_tax_on_rate >= spec.tfsa_expected_return
        else "KEEP 0% FEDERAL FOREVER; INVEST IN TFSA OR TARGET ONTARIO PORTION FOR GUARANTEED RETURN"
    )

    k_len = min(len(base_bals), len(targ_bals))
    yearly = [(i, base_bals[i], targ_bals[i]) for i in range(k_len)]
    return OSAPComparisonResult(
        ontario_nominal_rate_pct=round(on_rate * 100.0, 2),
        ontario_after_tax_rate_pct=round(after_tax_on_rate * 100.0, 2),
        baseline_monthly_payment=base_pmt,
        baseline_total_interest=base_int,
        baseline_after_tax_interest=round(base_at_int, 2),
        targeted_after_tax_interest=round(targ_at_int, 2),
        interest_saved_by_targeting_on=round(int_saved, 2),
        tfsa_arbitrage_net_gain=tfsa_vs_on_net,
        recommended_strategy=rec,
        yearly_balances=yearly,
    )
