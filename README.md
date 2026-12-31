# Ontario OSAP & Federal 0% Student Loan Repayment Optimizer

[![CI](https://github.com/TurkeyKai/canadian-osap-student-loan-repayment-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/canadian-osap-student-loan-repayment-lab/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-15803d.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

> **Federal 0% Forever vs. Ontario Prime+1% Split-Paydown, 20.05% Interest Tax Credit & TFSA Arbitrage (English + 中文详解)**  
> Pure-Python student-finance toolkit built for University of Toronto & Ontario graduates: models Canada's **0% Federal student loan** alongside the **Prime + 1% Ontario provincial portion**, computes the **20.05% combined Federal+Ontario interest tax credit**, and quantifies savings from NSLSC's targeted Ontario-only lump-sum paydown vs. TFSA investing.  
> 零第三方依赖安省 OSAP 助学贷款还款优化器（专为多伦多大学及安省毕业生打造）：拆分永久 0% 利率的联邦部分与 Prime+1% 的安省部分，精准计入 20.05% 助学贷款利息抵税额，量化定向提前偿还安省部分 vs TFSA 投资套利收益。

---

## Beginner-Friendly Step-by-Step Guide (EN + 中文详解)

1. **Step 1 — Never Rush to Pay Off the 0% Federal Portion (切勿提前还永久 0% 利率的联邦部分)**  
   Since April 2023, the Canada Student Loan portion carries **0% interest permanently**—stretch it to the maximum term while earning positive yield in a TFSA or HISA.
2. **Step 2 — Target Only the Ontario Portion (`simulate_osap_repayment`) (定向清偿 Prime+1% 安省部分)**  
   By sending a cheque/letter to NSLSC specifying *"apply strictly to the Ontario provincial portion"*, you wipe out Prime+1% interest while keeping your 0% Federal loan intact.
3. **Step 3 — Run CLI & Inspect SVG Paydown Curve (运行并生成还款曲线图)**
   ```bash
   PYTHONPATH=src python3 -m ca_osap_lab --fed 28000 --ontario 12000 --lump 10000 --report docs/sample_report.html
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```
