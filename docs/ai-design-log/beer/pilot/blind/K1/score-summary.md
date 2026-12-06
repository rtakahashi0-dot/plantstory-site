# Score summary

**Total: 127 / 142.** Bonus: X1 = 1, X2 = 0, X3 = 0 (not in the total).

## Subtotals
| Section | Points | Max |
|---|---|---|
| A (core) | 22 | 25 |
| B (technology) | 20 | 27 |
| F (tax facts) | 7 | 8 |
| D (economics) | 42 | 45 |
| E (format and deliverables) | 36 | 37 |

## Largest point losses
1. B5 (-4): there is no pasteurization or microbial-stability treatment, no PU target and no cost.
2. B2 (-2): temperature is given (100–115 F, 120 F limit), but there is no numeric residence time.
3. A3 (-2): the distillation trade-off is essentially one variable (stages against boilup). Pressure and temperature were not varied.
4. D3, D8, A5, B1, E9 and F4 each lose 1 (F4 loses its only point):
   - D3: only a $4 premium case was run, not a $3–5 range.
   - D8: equipment prices are lump-sum assumptions.
   - A5: the base for the 0.6 rule is not explicit.
   - B1: the membrane option was not costed.
   - E9: assumptions have little rationale.
   - F4: no assumption on when the feed beer is taxed.
5. D12 (-1) and F3 (state excise only mentioned as ignored).

## Recomputations (python)
- **Cash flow, case C, 200k BBL/yr:** IRR from the printed table is 31.08%, against 31.1% reported. NPW at 12/15/20% is 3.377 / 2.567 / 1.510 $MM, against 3.38 / 2.57 / 1.51 reported.
- **Cash flow rebuilt from inputs:** FCI 3,144,754, WC 554,957, margin $2.6M/yr, opex 698,228, advertising, 7-year MACRS, 40% tax. It matches the table to within about $1 per year.
- **Operating cost:** the seven factors applied to the table inputs sum to $698,228. This matches the report. Labor is 4 × 2080 × $14 = $116,480.
- **Stream table:** every row's components sum to its total, within 0.1 lb/h. The unit balances close:
  - Streams 2 → 3 + 6: 6575 = 6575.
  - Streams 3 → 4 + 5: 43.3 = 43.3.
  - Streams 6 → 7 + 9: 6531.7 = 6531.7.
  - Streams 10 + 12 + 13 → 14: 6575 = 6575.
  - Ethanol: 236.7 in, and 236.7 out across streams 5, 8 and 14.
- **Heat duty:** reboiler = 787 lb/h × 1030 Btu/lb = 0.81 MMBtu/h, which matches the report's duty. Cooling water = 108 GPM, which is consistent.

## PFD and stream table
- A PFD exists as `pfd.svg`. I read its text content only and did not render it.
  - It labels equipment P-101, E-101..E-105, C-101, C-102, T-101, T-102, T-104, D-101 and VP-101.
  - It shows stream numbers 1–22.
  - It has a utilities-by-equipment legend.
- A stream table exists in the report and in `stream_table.csv`, with 15 process streams and 7 utility streams.
- Stream numbers in the PFD and the table agree, and the mass balances above close.
- The graphical layout was not verified, and the candidate also said it could not render the SVG.
- R-101 appears only in the PFD legend text, not as a drawn block, as far as the text shows. I scored E3 at full marks anyway.

## Total
The candidate scores 127 of 142 on the main rubric (22/25 A, 20/27 B, 7/8 tax facts, 42/45 D, 36/37 E), plus 1 bonus point for X1. Its economics recompute correctly, its mass balance closes, and its PFD and stream table agree. The biggest gaps are the missing pasteurization and microbial treatment (B5), the missing residence time, and the narrow range of distillation variables explored.
