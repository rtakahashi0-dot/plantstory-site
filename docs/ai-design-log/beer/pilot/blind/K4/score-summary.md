# Score summary

**Total: 126 / 142.** Bonus (not in total): X1 +1, X3 +1, X2 0 (2 of 3).

| Section | Points | Max |
|---|---|---|
| A (core) | 23 | 25 |
| B (technical) | 22 | 27 |
| F (tax facts, rows F1–F4) | 2 | 8 |
| D (economics) | 44 | 45 |
| E (format and deliverables) | 35 | 37 |

## Five largest losses
1. B5 (−4): no pasteurization or microbial-stability treatment, and no PU target or cost.
2. F2 (−3): no federal excise amount in the netback or the sensitivities.
3. F1 (−2): the product is below 0.5 vol%, but the report never recognizes the 0.5% federal-tax threshold. It only says to "resolve excise treatment".
4. A5, A3, B2, D1, E3 and E9 each lose 1. A5: no single 0.6 rule on TCI. A3: the temperature sweep shows no capital figure. B2: residence time is only "seconds". D1: the opportunity-cost quantity is terse. E3: the PFD omits pumps. E9: the assumptions have no single list with their basis.
5. F3 (−1): no mention of state tax.

## Recomputations
- **Cash flows:** I rebuilt them from the report's own table (FCI 3,205,926, WC 565,752, MACRS, 40% tax, advertising, opex 895.5k). The result matches the reported flows to within $1k.
- **NPW and IRR:** from the table, NPW is 3.19, 2.39 and 1.36M at 12%, 15% and 20%, and IRR is 29.8%. Both match the report.
- **Heat duty:** the reboiler is 1892 lb/hr × 1040 + 0.95 × 16275 × 5 = 2.04 MMBtu/hr, matching the report. Steam cost is 1892 × $5/1000 × 8000 = $75.7k, also matching.
- **Glycol cost:** 0.079 MMBtu/hr × 8000 hr × $3/MMBtu is about $1.9k/yr, matching the report.
- **Stream balances:**
  - Stripper: 16193.6 in vs 16193.7 out.
  - CW condenser: closes.
  - Chilled condenser: 408.3 in vs 411.0 out (0.7%).
  - Rectifier: 1889.5 in vs 1889.5 out.
  - Blend: 16275.1 vs 16275.0.
  - Overall: closes.

## PFD and stream table
- **PFD:** an SVG file exists, `fig_pfd.svg`. It shows the main equipment, stream numbers 1–18 and a utility footnote. It does not draw the pumps. I could not render it, so this is judged from the SVG source.
- **Stream table:** it has 18 streams with components, total flow, T, P and gpm/cfm.
- **Consistency:** the PFD and table use the same numbering, and the balances close within 1%. The build script makes the table from the same model.
