I can't build a final design yet. R-1 to R-64 and the Peters & Timmerhaus tables (labor and utility costs, Method C factors) weren't included, and PG netback isn't given. What follows is the design basis I'd build on, plus the open items.

## 1. Process selection
| Option | Verdict |
|---|---|
| **Vacuum distillation** (falling-film or packed column, about 100–115 °F at 1–2 psia) | **Recommended.** It is mature and fits the Peters & Timmerhaus costing methods. It also fits the instruction to optimize the "distillation system" by NPW. |
| Reverse osmosis or dialysis | Higher membrane cost. It also loses volatiles and needs water add-back. Keep it as the alternative to compare against. |
| Atmospheric distillation | Rejected. It scorches the beer and degrades taste. |

## 2. Flowsheet
1. Take regular beer (about 4.6 vol% ABV) from the brewery's finished-beer line, which is the feed. Keep it CO₂-blanketed and de-aerated, with no O₂ contact.
2. Preheat it by cross-exchange with the NA product, then trim with low-pressure steam.
3. Send it to the vacuum column. The overhead is an ethanol/water/volatiles stream. The bottoms are NA beer at less than 0.5 vol% ABV.
4. Cool the bottoms in the cross-exchanger and a glycol trim cooler.
5. Condense the overhead in a vent condenser, with a vacuum system sized by the Ryans & Roper and Gomez air-leakage methods.
6. Recover the aroma. Either strip the volatiles in a small first stage and add them back, or rectify the overhead and return the non-ethanol volatiles. This addresses "keep the volatiles in".
7. Add de-aerated water to restore the volume lost in the bottoms.
8. Re-carbonate, then send the NA beer to the existing filling line.
9. Sell or dispose of the ethanol byproduct, or send it to the brewery's bonded handling.

## 3. Design basis
- Ethanol is about 1.4 gal per bbl of feed, or about 9–10 lb/bbl. Removal is about 90% or more.
- The feed rate is set by the NA capacity, in bbl/yr. I'd evaluate 50,000 to 400,000 bbl/yr or more.
- Optimization variables:
  - Column pressure, which sets the bottoms temperature and the vacuum cost.
  - Number of stages.
  - Reflux ratio.
  - Heat-recovery approach temperature.
  - Ethanol recovery fraction.
- Simulate in HYSIM, PRO-II or ASPEN with an NRTL or UNIQUAC ethanol-water model. Use one stream numbering for both the simulation and the PFD.

## 4. Economics
- **Capital:** Scale by TCI = TCI₀·(cap/cap₀)^0.6. Equipment costs come from the specified figures, plus 5% freight and Method C factors.
- **Operating cost:** The brewing cost of the feed beer is the same as for regular beer, so charge it to NA. Add the Table 27 items, with one added operator position (4 operators per shift position).
- **Opportunity cost:** $5/bbl BTI for each bbl of Prairie Premium displaced, because the brewery is sold out.
- **Extraordinary advertising:** $350k, $250k, $150k and $90k in years 1–4.
- **Excise tax:**
  - Beer under 0.5% ABV is generally not taxed as beer.
  - I'd claim a drawback or refund on the tax already paid on the feed beer.
  - I'd then check the current federal and state rules, because the 1995 rates in the problem are outdated.
- **Cash flow:** 10-year life, 7-year MACRS, 40% combined tax rate, 1/1/99 costs. Startup is at full capacity on 1/1/99, with working capital recovered at the end.
- **Capacity vs. IRR:**
  - For each IRR from 12% to 20%, solve for the capacity where NPW = 0.
  - Do this first at equal netback with PG, then at +$3 and +$5/bbl.
  - The minimum viable capacity at each IRR is the deliverable.
- **Optimum:** Choose the design variables that maximize NPW at the chosen capacity. Show that designs 25–40% off the NPW optimum are clearly worse.
- **Inflation:** Capital quoted in current dollars is escalated at 2.5%/yr to 1/1/99.

## 5. What I need to go further
1. Table 23 (utility and labor rates), Table 26 and Table 27 values, and the Method C factors.
2. The PG netback and selling price, which sets the margin for NA.
3. The beer composition (volatiles) from R-61 to R-64, to set the aroma-recovery spec.
4. Your preference on the deliverable. I can build the Python or spreadsheet NPW/IRR model with the capacity sweep, and a shortcut or rigorous column model to optimize against. I can also draft the report sections in the required format, in English units.

I'd start with the NPW/IRR model and capacity sweep, using placeholder rates that you can overwrite once you send the tables.