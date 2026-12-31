"""Warm editorial HTML + inline SVG report for Ontario OSAP Student Loan Optimizer."""

from __future__ import annotations

from pathlib import Path

from .engine import OSAPComparisonResult


def render_osap_report_html(res: OSAPComparisonResult, output_path: str | Path) -> str:
    """Render standalone warm HTML/SVG OSAP balance paydown trajectory."""
    w, h = 760, 260
    pad_l, pad_r, pad_t, pad_b = 70, 34, 36, 40
    max_b = max(1000.0, max(b for _, b, _ in res.yearly_balances)) * 1.08
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    n = len(res.yearly_balances)

    def _xy(i: int, val: float) -> tuple[float, float]:
        x = pad_l + (i / max(1, n - 1)) * plot_w
        y = pad_t + plot_h * (1.0 - val / max_b)
        return x, y

    b_pts = " ".join(f"{_xy(i, b)[0]:.1f},{_xy(i, b)[1]:.1f}" for i, (_, b, _) in enumerate(res.yearly_balances))
    t_pts = " ".join(f"{_xy(i, t)[0]:.1f},{_xy(i, t)[1]:.1f}" for i, (_, _, t) in enumerate(res.yearly_balances))
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Ontario OSAP &amp; Federal 0% Student Loan Lab</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#fffaf4;color:#3d2b1f;max-width:860px;margin:32px auto;padding:0 20px}}
.card{{background:#fffdf9;border:1px solid #efd8c2;border-radius:14px;padding:22px;margin-bottom:20px}}
h1{{color:#7c2d12;margin:0 0 6px}} .sub{{color:#7c5a44;font-size:14px}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:16px 0}}
.kpi{{background:#fff5ea;border:1px solid #f3d5b5;border-radius:10px;padding:12px}}
.kpi b{{display:block;font-size:19px;color:#9a3412}} .kpi span{{font-size:12px;color:#7c5a44}}
</style></head><body>
<div class="card">
<h1>Ontario OSAP &amp; Federal 0% Student Loan Repayment Lab</h1>
<div class="sub">Federal Portion: 0.00% Forever · Ontario Portion: {res.ontario_nominal_rate_pct:.2f}% ({res.ontario_after_tax_rate_pct:.2f}% After 20.05% Tax Credit)</div>
<div class="kpis">
  <div class="kpi"><span>Monthly NSLSC Pmt</span><b>C${res.baseline_monthly_payment:,.2f}</b></div>
  <div class="kpi"><span>Baseline After-Tax Int</span><b>C${res.baseline_after_tax_interest:,.0f}</b></div>
  <div class="kpi"><span>Interest Saved (ON)</span><b>C${res.interest_saved_by_targeting_on:,.0f}</b></div>
  <div class="kpi"><span>After-Tax Hurdle</span><b>{res.ontario_after_tax_rate_pct:.2f}%</b></div>
</div>
<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="OSAP Loan Balance Trajectory">
  <rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="#fffaf3" stroke="#f0d9c2"/>
  <text x="{pad_l}" y="22" font-size="12" font-weight="700" fill="#7c2d12">Total NSLSC Balance (CAD): Baseline (Rust) vs Ontario-Targeted Lump Sum (Green)</text>
  <polyline fill="none" stroke="#c2410c" stroke-width="3" points="{b_pts}"/>
  <polyline fill="none" stroke="#15803d" stroke-width="3" points="{t_pts}"/>
  <text x="{pad_l}" y="{h - 14}" font-size="11" fill="#7c5a44">Year 0</text>
  <text x="{w - pad_r}" y="{h - 14}" text-anchor="end" font-size="11" fill="#7c5a44">Paid Off (Year {n - 1})</text>
</svg>
</div></body></html>"""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return html
