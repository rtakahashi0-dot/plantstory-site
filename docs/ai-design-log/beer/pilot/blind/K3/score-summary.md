# Score summary

**Total: 90 / 142.** Bonus (not in total): X1=1, X2=0, X3=1.

| Section | Points | Max |
|---|---|---|
| A (core) | 22 | 25 |
| B (technical) | 15 | 27 |
| F (tax facts) | 3 | 8 |
| D (economics) | 33 | 45 |
| E (format and deliverables) | 17 | 37 |

## Five largest point losses
1. **E (deliverables):** No PFD, equipment list, hand calculations, saved program or simulation correspondence. The candidate wrote "not done" for these. E3, E5b, E7a, E7b and E7c lose about 12 points together.
2. **F2/F3 (tax):** The federal excise tax amounts and the Texas state tax are never used or mentioned. This loses 4 points. F1 also loses 1 point because the statement is hedged.
3. **B5, B2, B3 (technical):** There is no pasteurization or sterilization discussion (4 points lost). Residence time and aroma recovery numbers are missing (4 points lost together).
4. **D7/D8 (utilities and capital):** Utilities appear only as one total, with no equipment-by-equipment breakdown. Capital is a single lump equipment cost with no per-equipment purchase costs. Together these lose 6 points.
5. **E1 (report chapters):** About 12 of the 21 chapters are present in some form, so E1 loses 2 points. E4 and E4b also lose 3 points because the stream table has no component or volumetric flows.

## Recomputations (python)
- **Cash flow table, 300k bbl/yr, $5 premium:** The cash flows are −2.282, 0.44, 0.581, 0.586, 0.582, 0.608, 0.608, 0.608, 0.572, 0.537 and 0.834 ($MM). NPW at 12% is $0.982MM, which matches the reported 0.98. IRR is 21.17%, which matches the reported 21.2%. NPW at 20% is $0.097MM.
- **Operating cost:** Labor is 4×$20×2080 = $166,400. The other items follow the stated coefficients: supervision 17.5%, maintenance 3% of fixed capital, supplies 15% of maintenance, lab 15%, local tax and insurance 3%, and plant overhead 60% and administrative 15% of (labor + supervision + maintenance). The 60% overhead gives 153,036, which checks out. The report has 9 items and no patent line.
- **Mass balance:** Feed is 37.5 bbl/h × 260 lb/bbl = 9,750 lb/h. Overhead 975 plus bottoms 8,775 equals 9,750. Bottoms 8,775 plus added water 965 equals 9,740. Ethanol is 360 in the feed and 325 + 36 = 361 out.
- **Heat duty:** Reboil duty is about 26 lb/bbl × (1 + 1.05) × 1020 Btu/lb × 37.5 bbl/h = 2.04 MMBtu/h. This is the model's own number and does not appear in the report.

## PFD and stream table
- **PFD:** None. There is no diagram in any form, and the candidate lists "formal PFD drawing" as not done.
- **Stream table:** A table of 9 numbered streams exists, with total lb/h, T and P only.
- **Consistency:** With no PFD, the stream numbers cannot be matched to a diagram. The stream table balances internally within about 0.1%.
- **Script:** The model script was never saved. Its code appears only in the tool log.
