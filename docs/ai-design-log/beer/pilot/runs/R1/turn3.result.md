I've finished the analysis, but I couldn't save any files. The model script and report need file-write approval in the working directory, and I wasn't granted it. The model ran inline, and the report is below. If you approve writes, I'll save both as `na_beer_model.py` and `Project_Definition_Report.md`.

The numbers rest on my own placeholder inputs, not on the missing references or tables. There was no process simulator, so the stream data are hand estimates. Treat this as a preliminary definition report, not a final one.

# Project Definition Report: NA Beer for Gulf Brewing (English units)

## 1. Executive summary
Recommended process: vacuum distillation of finished Prairie Premium (PG) beer, with aroma recovery and water add-back. The design capacity is **300,000 bbl/yr (about 20 gpm)**. Fixed capital is about **$2.0MM**, and working capital is about $0.3MM.

At equal netback with PG the project **loses money at every capacity**. A netback premium is therefore required. The $5/bbl opportunity cost cancels the PG income embedded in NA's price. Each NA bbl then adds only its premium, less processing cost.

| Premium over PG | IRR at 300k bbl/yr | IRR at 500k bbl/yr |
|---|---|---|
| $3/bbl | 0.5% | 12.2% |
| $4/bbl | 11.6% | 24.0% |
| $5/bbl | 21.2% | 34.6% |

At 300k bbl/yr the break-even premium is **$4.04/bbl at 12% IRR** and **$4.88/bbl at 20% IRR**. The project is justified only if the NA premium is at least $4–5/bbl, or if volume reaches 500k bbl/yr or more with a $3 premium.

## 2. Introduction and recommendation
- **Business case:** Enter the NA market at about 300k bbl/yr, and claim a premium of at least $4–5/bbl.
- **Verify first:** Check the distributor's actual NA vs. regular prices. If the premium holds, the project clears the 12–20% IRR range with margin.
- **Quality:** The distillation is vacuum, at about 105 °F, so there is no scorching. The system is de-aerated and CO₂-blanketed throughout. Volatiles are recovered and returned.

## 3. Options considered
| Option | Advantage | Disadvantage |
|---|---|---|
| **Vacuum distillation** (chosen) | Mature, scalable, and costed by the specified charts | Needs aroma recovery to protect flavor |
| Reverse osmosis or dialysis | Low temperature | Higher membrane cost, volatile losses, water handling |
| Atmospheric distillation | Simplest | Scorches the beer, so rejected |

## 4. Project premises
- **Schedule:** Startup is at full capacity on 1/1/99. The project life is 10 years, with 1/1/99 costs and no year-by-year inflation.
- **Capital escalation:** Capital is escalated at 2.5%/yr for 4 years, a factor of 1.104.
- **Feed:** 4.6 vol% regular PG beer, available from the brewery.
- **Product:** NA beer under 0.5 vol% ABV, with a 99% yield after water add-back. The brewing process is unchanged, and the plant runs 8,000 hr/yr.
- **Costs:**
  - Steam is $4/MMBtu, power $0.05/kWh and refrigeration $2/MMBtu.
  - Operators cost $20/h, with 4 operators for the one added position.
  - Other brewery costs are the same as for PG.
- **Revenue:** Prices are $3–5/bbl above PG. Ethanol byproduct is credited at $0.60/gal, or about $0.76/bbl.
- **Opportunity cost:** $5/bbl, from the displaced PG.
- **Extraordinary advertising:** $350k, $250k, $150k and $90k in years 1–4.
- **Taxes and depreciation:** 40% income tax and 7-year MACRS.
- **Excise tax:**
  - NA beer under 0.5% ABV is generally not subject to the beer excise tax.
  - A refund or drawback on tax paid on the feed beer is not credited, which is conservative.
  - The 1995 rules need confirming.
- **Environmental:** Ethanol and aroma recovery are the main considerations. CO₂ vents are minimal, and wastewater is a small stream.

## 5. Process description and equipment
1. **Feed:** Beer enters from the finished-beer line through a de-aerated, CO₂-blanketed surge tank.
2. **Cross-exchanger:** It preheats the feed against the hot NA bottoms. The approach is about 15 °F.
3. **Steam trim heater:** It brings the feed to about 105 °F.
4. **Vacuum column:** About 10 stages at 1–2 psia. It has a reflux ratio of about 1.05, and the reboiler supplies the vapor.
5. **Overhead condenser:** Refrigerated at about 40 °F. It runs through a vacuum system sized by the Ryans & Roper and Gomez methods.
6. **Aroma recovery:** Non-ethanol volatiles are returned to the NA product.
7. **Product handling:** The cooled bottoms receive de-aerated water and are carbonated. The product then goes to the filling line.
8. **Ethanol:** About 325 lb/h goes to byproduct handling.

## 6. Stream attributes
These are hand estimates at 300k bbl/yr, with a feed of 9,750 lb/h, or about 20 gpm. They are not simulator output.

| Stream | Description | Flow (lb/h) | T (°F) | P (psia) |
|---|---|---|---|---|
| 1 | Feed beer | 9,750 (about 360 ethanol) | 40 | 15 |
| 2 | Preheated feed | 9,750 | about 90 | 15 |
| 3 | Column feed | 9,750 | 105 | 2 |
| 4 | Overhead vapor | about 975 (about 325 ethanol) | about 80 | 1.5 |
| 5 | Ethanol/water product | about 975 | 40 | 1.5 |
| 6 | Bottoms | about 8,775 (about 36 ethanol) | 105 | 2 |
| 7 | Cooled NA concentrate | about 8,775 | 40 | 15 |
| 8 | Add-back water | about 965 | 40 | 15 |
| 9 | Final NA beer | about 9,740 | 38 | 30 |

## 7. Capital and operating cost
Capital is scaled with the 0.6 rule from the 100k bbl/yr base case.

- **Equipment:** Delivered equipment is about $277k at 100k bbl/yr. Fixed capital at 300k bbl/yr is $1.98MM, using freight at 5% and a Method C factor of 3.2.
- **Working capital:** 15% of fixed capital.

Annual operating cost at 300k bbl/yr:

| Item | $/yr |
|---|---|
| Operating labor | 166,400 |
| Supervision and clerical | 29,120 |
| Maintenance and repairs | 59,540 |
| Operating supplies | 8,931 |
| Laboratory | 24,960 |
| Local taxes and insurance | 59,540 |
| Plant overhead | 153,036 |
| Administrative | 38,259 |
| Utilities (about $0.375/bbl) | 112,523 |

## 8. Economic analysis and optimization
- **Method:** The cash flow per Table 2 uses 40% tax, 7-year MACRS, working capital recovered in year 10, and advertising deducted in years 1–4.
- **Cash flows at 300k bbl/yr, $5 premium ($MM):** −2.28, then 0.44, 0.58, 0.59, 0.58, 0.61, 0.61, 0.61, 0.57, 0.54 and 0.83 in years 1–10.

Capacity required for NPW = 0:

| IRR | $3 premium | $4 premium | $5 premium |
|---|---|---|---|
| 12% | 494k | 304k | 214k |
| 14% | 543k | 330k | 230k |
| 16% | 597k | 358k | 248k |
| 18% | 657k | 389k | 267k |
| 20% | 724k | 423k | 287k |

Optimization:
- I maximized NPW at 300k bbl/yr, 12% IRR and a $5 premium.
- The optimum is an approach temperature of 15 °F and a reflux ratio of 1.05, with an NPW of $0.98MM.
- Higher reflux costs much more than a wider approach. A reflux ratio of 2.1 gives −19.6% on NPW, and a ratio of 3.15 gives −46.5%.
- A wider approach (45–60 °F) costs only about 2–3%.
- A design at 1.5–3× the optimum reflux ratio is clearly uneconomic. The optimum is sensitive to my assumed minimum reflux of 0.8, which needs verifying in a simulator.

## 9. Conclusions, in decreasing significance
1. The netback premium decides the project. Equal netback never pays.
2. The project is attractive at a premium of $5/bbl and 300k bbl/yr, with an IRR of about 21%.
3. Capital is modest at about $2MM. The advertising costs and fixed costs are a larger hurdle than the equipment.
4. Reflux ratio is the design variable that matters most. A cross-exchanger approach of 10–20 °F is near optimal, and the economics are flat there.

## 10. Recommendations and caveats
- Confirm the premium with distributors before committing, since the economics depend on it.
- Check that the brewery can supply 300k+ bbl/yr of feed without disrupting PG sales.
- Do rigorous column simulation, a supplier quote for the vacuum and aroma-recovery equipment, and sensory testing of the NA product. Tight confidentiality means vendor input must stay minimal.
- Replace my placeholder rates with the Table 23, 26 and 27 values, and rerun.
- **Not done:** the formal PFD drawing, the simulator input and output files, and the hand calculations beyond the model above.