# Production of Non-Alcoholic Beer for Gulf Brewing Company
## Project Definition Report
**Prepared by:** B. A. Designer, C. H. Engineer, W. E. Optimize - PRO-D-ZINE, Inc. - AIChE 1996 Student Design Competition problem
**Units:** English throughout. **Dollars:** 1/1/99.

> **Status and limits of this report (read first).** The reference pack R-1..R-64 and the Peters & Timmerhaus charts (Figs 14-40, 14-58, 15-15, 16-28) were not available. All unit costs, equipment-cost correlations, ethanol-water K-values and the Table 23 labor/utility prices are **engineering assumptions** and are flagged as such. No commercial simulator (ASPEN/HYSIM/PRO-II) was available; Section 21 is an in-house sequential material/energy balance (Python, listed in the Appendix) with a one-to-one stream numbering to the PFD, not a rigorous VLE simulation. The base-case premium ($4/BBL) and the ethanol sale credit ($1.20/gal) are assumptions that the client has not confirmed; the economics depend strongly on them.

---
## 1. Title page / 2. Table of contents
3 Executive Summary - 4 Introduction - 5 Summary - 6 Conclusions - 7 Recommendations - 8 Project Premises - 9 PFD - 10 Stream Attributes - 11 Process Description - 12 Safety & Environmental - 13 Utility Summary - 14 Operating Cost Summary - 15 Equipment Summary - 16 Capital Estimate - 17 Economic Analysis - 18 Innovation & Optimization - 19 Engineering Calculations - 20 Computer Programs - 21 Process Simulation - Appendix.

## 3. Executive Summary
Gulf Brewing can make non-alcoholic beer by dealcoholizing finished Prairie Premium in a **closed, oxygen-free, cold vacuum-stripping unit** (105 F, 1.2 psia, seconds of residence), recovering and returning the aroma fraction, selling the ethanol, and restoring volume with deaerated water. Brewing is untouched; the unit sits between the bright-beer tank and packaging.

**Recommended project:** 500,000 BBL/yr (31.5 gpm feed), 6 theoretical stages (~9 trays, 3.5 ft ID x 25 ft), delivered equipment $0.71M, **total capital investment $3.77M** (fixed $3.21M + working capital $0.57M), one added operator position, 10-year life, startup 1/1/99.

**Economics (base case: $4/BBL premium over Prairie Premium netback, $1.20/gal ethanol):** IRR **29.8%**, NPW $3.19M at 12%, $2.39M at 15%, $1.35M at 20%. After the $5/BBL opportunity cost of displaced Prairie Premium and the $840k of extraordinary advertising, the project clears the whole 12-20% hurdle range.

**Key findings:**
1. At **equal netback the project loses money at every capacity** (IRR about -19% even with ethanol sales). Management must therefore claim a NA premium, as Big Boss anticipated.
2. With a $3-5/BBL premium and ethanol sales, break-even capacity for a 20% return is 240k-490k BBL/yr; 12% needs 180k-330k. Without ethanol sales the break-even capacities rise by roughly 50-70%.
3. The stripper stage count is economically optimized (flat optimum, 4-7 stages); a 2-stage design loses about 33% of NPW and a 10-stage design about 10%.
4. Biggest uncertainties: NA price premium, ethanol sale (bonded-alcohol/TTB handling), excise-tax treatment, and how many barrels Gulf can convert while sold-out.

## 4. Introduction
PRO-D-ZINE was asked (memos of 11/14-11/16/95) to define an economical project for Gulf Brewing to produce NA beer, retaining flavor volatiles, without heat damage or oxygen pickup, and to quantify the economics over a required-IRR range of 12-20%, including a $5/BBL opportunity cost, extraordinary advertising and excise tax considerations.

## 5. Summary
**Options considered.**
| Option | Advantages | Disadvantages | Decision |
|---|---|---|---|
| Cold vacuum stripping + aroma recovery/return (selected) | Proven, low temp, ethanol saleable, scalable, small capital | Needs vacuum system, aroma return, ethanol handling | **Selected** |
| Spinning-cone / falling-film single pass | Very short residence | Vendor-proprietary; client wants minimal outside input | Equivalent duty; keep as vendor alternative |
| Atmospheric distillation | Simple | Scorches beer; unacceptable | Rejected |
| Reverse osmosis + diafiltration | No heat | Large membrane area and water use, ethanol dilute (hard to sell), higher opex at scale | Not selected; check later |
| Vacuum with aroma loss (no recovery) | Cheapest | Flat, poor-tasting beer | Rejected |

Stripper design results: removal 91.3% (4.6 -> 0.4 vol%, spec < 0.5), V/L = 0.116, N = 6. Results in Sections 13-17.

## 6. Conclusions (decreasing significance)
1. Equal-netback NA beer is not economic; a premium of at least about $3/BBL plus ethanol sales (or about $4-5/BBL without ethanol sales) is needed to reach the 12-20% required returns at plant sizes of 300-500k BBL/yr.
2. At 500k BBL/yr with a $4 premium and ethanol sales the IRR is 30%, NPW positive at all required IRRs 12-20%.
3. Economy of scale is strong (0.6 rule): IRR rises from 9% at 200k to 30% at 500k and 46% at 1,000k BBL/yr (base prices). Capacity is limited by what Gulf can convert, not by process economics, above about 400k.
4. Ethanol sales are worth about 14 IRR points at 500k BBL/yr.
5. Utilities are about $191k/yr (0.38 $/BBL); the project is dominated by fixed charges, advertising (years 1-4) and the premium, not by energy.
6. Quality constraints (<= 110 F, no O2) are met by design; stripping at 110 F instead of 105 F would raise NPW only about 3%, and 110 F is the quality ceiling, so 105 F is kept as a margin.

## 7. Recommendations
- Proceed to detailed definition at **400-500k BBL/yr** (confirm brewery volume), with price claim of $4/BBL and an ethanol outlet.
- Verify with the distributor the real retail premium of NA over regular beer (netback, not retail).
- Resolve TTB/excise treatment of dealcoholized beer and of recovered ethanol (bonded storage, denaturing or sale as bulk 190 proof).
- Obtain vendor quotes (falling-film/spinning-cone) and a sensory panel/pilot run to verify aroma return (target: flavor-matched to regular beer less ethanol); product quality governs the business.
- Replace the assumed cost correlations with the Peters charts / vendor quotes and rerun the model (one-minute rerun).
- Process improvements: heat integrate stripper bottoms (included), consider reusing rectifier bottoms water as reconstitution water after polishing, evaluate chilled-seal-water liquid-ring vs ejector vacuum.

## 8. Project Premises
1. **Schedule / battery limits:** Design 1996, construction 1998, startup 1/1/99 at full capacity. Battery limit: bright beer tank outlet to packaging inlet; steam, CW, glycol, CO2, N2, power supplied by existing utilities (tie-ins in capital).
2. **Feed/product:** Feed = finished Prairie Premium, 4.6 vol% (3.6 wt%) EtOH, 4.4 wt% extract, 0.5 wt% CO2, 35 F. Product < 0.5 vol% EtOH (design 0.4), same volume, extract, CO2 and aroma as feed; no O2 pickup (< 50 ppb target). By-products: 190-proof ethanol, wastewater.
3. **Costs (assumed, 1/1/99):** LP steam $5.00/1000 lb; cooling water $0.15/MMBtu; chilled glycol $3.0/MMBtu; power $0.05/kWh; labor $15.0/hr; beer handling loss 1% at $30.0/BBL.
4. **Selling prices:** Initial case equal netback with Prairie Premium; claimed premium $3-5/BBL (base $4); ethanol $1.20/gal (190 proof, bulk, assumed).
5. **Economics:** 10-yr life, 7-yr MACRS, 34% federal + 6% state = 40% tax, startup 1/1/99, no year-by-year inflation, 2.5%/yr escalation 1995-1999 for capital (factor 1.077), required IRR 12-20%, working capital 15% of TCI (recovered year 10), no salvage, capital spent at t=0.
6. **Environmental:** No numeric limit supplied; design target VOC < 1 lb/hr, wastewater to the brewery treatment plant.
7. **Processing limits:** Beer temperature <= 110 F; no oxygen contact; keep volatiles; no changes to brewing.
8. **Existing brewery:** Sold out; Prairie Premium BTI $5.00/BBL is an opportunity cost on every barrel of NA produced; same ex-battery-limits costs as regular beer.
9. **Extraordinary costs:** Advertising $350k, $250k, $150k, $90k in years 1-4.
10. **Labor:** One added operator position = 4 operators at $15.0/hr x 2,080 hr = $124,800/yr.
11. **Quality:** Cold, short residence, closed system; aroma recovered and returned; carbonation restored; conservative design.

## 9. Process Flow Diagram
See `fig_pfd.svg` (stream numbers 1-18 match Section 10).

![PFD](fig_pfd.svg)

## 10. Stream Attributes (lb/hr)
| Stream | Name | EtOH | H2O | Extract | CO2 | Aroma | Air | Total lb/hr | T F | P psia | Flow |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Bright beer feed | 585.9 | 14,883.5 | 716.1 | 81.4 | 8.1 | 0.0 | 16,275.0 | 35 | 25 | 32.3 gpm |
| 2 | Preheated beer | 585.9 | 14,883.5 | 716.1 | 81.4 | 8.1 | 0.0 | 16,275.0 | 97 | 22 | 32.3 gpm |
| 3 | Degassed beer to stripper | 585.9 | 14,883.5 | 716.1 | 0.0 | 8.1 | 0.0 | 16,193.6 | 97 | 1.3 | 32.2 gpm |
| 4 | CO2 degas vent | 0.0 | 0.0 | 0.0 | 81.4 | 0.0 | 0.0 | 81.4 | 97 | 3.0 | 61.4 cfm |
| 5 | Stripper overhead vapor | 535.0 | 1,350.0 | 0.0 | 0.0 | 6.9 | 0.0 | 1,891.9 | 105 | 1.2 | 7,290.2 cfm |
| 6 | CW condensate | 187.2 | 1,296.0 | 0.0 | 0.0 | 0.3 | 0.0 | 1,483.6 | 95 | 1.1 | 3.1 gpm |
| 7 | Vapor to chilled condenser | 347.7 | 54.0 | 0.0 | 0.0 | 6.6 | 0.0 | 408.3 | 95 | 1.1 | 956.0 cfm |
| 8 | Chilled condensate | 346.0 | 54.0 | 0.0 | 0.0 | 5.9 | 0.0 | 405.9 | 40 | 1.0 | 1.0 gpm |
| 9 | Vacuum pump suction | 1.7 | 0.0 | 0.0 | 0.0 | 0.7 | 2.7 | 5.1 | 40 | 1.0 | 12.1 cfm |
| 10 | Stripper bottoms (dealcoholized) | 50.9 | 13,533.5 | 716.1 | 0.0 | 1.2 | 0.0 | 14,301.8 | 105 | 1.3 | 28.1 gpm |
| 11 | Bottoms after exchange | 50.9 | 13,533.5 | 716.1 | 0.0 | 1.2 | 0.0 | 14,301.8 | 40 | 20 | 28.1 gpm |
| 12 | Aroma cut (rectifier) | 3.7 | 4.0 | 0.0 | 0.0 | 6.1 | 0.0 | 13.9 | 90 | 15 | 0.0 gpm |
| 13 | Deaerated makeup water | 0.0 | 1,878.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1,878.0 | 35 | 25 | 3.8 gpm |
| 14 | Recarbonation CO2 | 0.0 | 0.0 | 0.0 | 81.4 | 0.0 | 0.0 | 81.4 | 35 | 30 | 5.5 cfm |
| 15 | NA beer to packaging | 54.7 | 15,415.5 | 716.1 | 81.4 | 7.4 | 0.0 | 16,275.0 | 35 | 25 | 32.0 gpm |
| 16 | 190-proof ethanol product | 517.2 | 42.5 | 0.0 | 0.0 | 0.0 | 0.0 | 559.8 | 160 | 15 | 1.4 gpm |
| 17 | Rectifier bottoms to WWT | 12.3 | 1,303.4 | 0.0 | 0.0 | 0.1 | 0.0 | 1,315.8 | 215 | 16 | 2.6 gpm |
| 18 | Rectifier feed | 533.2 | 1,350.0 | 0.0 | 0.0 | 6.3 | 0.0 | 1,889.5 | 90 | 15 | 4.1 gpm |

Net product: stream 15 at 0.43 vol% EtOH (feed stream 1: 4.59 vol%). Overall balance (in - out, lb/hr): +0.0.
Stream 9 includes 2.7 lb/hr air leakage (Gomez-style estimate, assumed).

## 11. Process Description
1. **V-101 surge tank** (2,000 gal, CO2-blanketed) isolates the unit from the bright-beer tank and holds about 1 hr of feed.
2. **E-101 feed/bottoms exchanger** heats feed 35 -> 97 F against the stripper bottoms (about 90% heat recovery), cooling bottoms to about 40 F.
3. **V-102 degasser** removes CO2 at mild vacuum (stream 4) so it does not load the vacuum system; CO2 is recovered/reused for recarbonation.
4. **T-101 vacuum stripper:** 6 theoretical stages in about 9 stainless trays (or structured packing), 3.5 ft ID x 25 ft; 105 F / 1.2 psia; stripping vapor from the **E-102 reboiler** (V/L = 0.116); removes 91.3% of the ethanol and about 85% of the aroma volatiles.
5. **E-103 / E-104 condensers:** CW condenser (95 F) takes most of the water; the chilled glycol condenser captures ethanol and aroma; noncondensables (air) go to **VP-101** (liquid-ring pump with chilled seal water, which also scrubs VOC).
6. **T-102 rectifier:** takes combined condensate (stream 18), produces 190-proof ethanol (16), a small **aroma cut** (12) rich in esters/higher alcohols, and a water bottoms (17) to wastewater treatment.
7. **V-104 blend/carbonator:** dealcoholized bottoms (11) + aroma cut (12) + deaerated water (13, from V-103) + CO2 (14); extract concentration returns to 4.4 wt%, volume equals feed volume. **E-105** trims to 35 F; product (15) goes to packaging.
8. Pumps P-101..105 (feed, bottoms, rectifier feed, product, water) are sealless/mag-drive SS centrifugals, CO2-blanketed suction.

## 12. Safety and Environmental
- **Ethanol:** 190-proof storage is flammable (Class IB): grounded, vented tanks with flame arresters, dike, Class I Div 2 electrical in the rectifier/storage area, foam suppression.
- **Vacuum equipment:** vessels designed for full vacuum + steam; relief on the rectifier; vacuum breaks with nitrogen only.
- **CO2:** asphyxiation hazard in the degasser/tank area - ventilation and monitors.
- **Steam/hot surfaces:** insulation and personnel protection. Glycol: non-toxic propylene glycol.
- **Emissions:** Stream 9 carries about 1.7 lb/hr EtOH + 0.66 lb/hr aroma before the pump; scrubbed in the chilled liquid-ring pump seal water (assumed 90%), leaving about **0.24 lb/hr VOC** (1.0 tpy) - below the 1 lb/hr design target. Seal-water purge goes to the rectifier.
- **Wastewater:** stream 17 (1,316 lb/hr, about 2.6 gpm) contains 12.3 lb/hr EtOH, about 23 lb/hr BOD - negligible against a brewery load; goes to the existing treatment plant.
- **Documentation of emission limits:** no regulatory limit was provided; the achieved value is the calculated value above, to be confirmed against Texas air permit thresholds (a permit-by-rule exemption is likely at this rate).

## 13. Utility Summary (500k BBL/yr)
| User | Quantity | $/yr |
|---|---|---|
| E-102 stripper reboiler | LP steam 1,892 lb/hr | $75,674 |
| T-102 rectifier reboiler | LP steam 1,240 lb/hr | $49,616 |
| E-103 + rectifier condenser | CW 3.03 MMBtu/hr | $3,633 |
| E-104/E-105 chilled glycol | 0.079 MMBtu/hr | $1,889 |
| Pumps + vacuum pump | 151 kW | $60,465 |
| **Total** | | **$191,277** |


## 14. Operating Cost Summary (Peters & Timmerhaus Tables 26/27 categories, $/yr)
| Item | Basis | $/yr |
|---|---|---|
| **Direct production costs** | | |
| Raw materials (beer handling loss) | 1% x $30.0/BBL | 150,000 |
| Operating labor | 4 operators x $15.0/hr x 2,080 | 124,800 |
| Direct supervision & clerical | 17.5% OL | 21,840 |
| Utilities | Section 13 | 191,277 |
| Maintenance & repairs | 3% FCI | 96,178 |
| Operating supplies | 15% maintenance | 14,427 |
| Laboratory charges | 15% OL | 18,720 |
| Patents & royalties | none | 0 |
| **Fixed charges** | | |
| Depreciation | 7-yr MACRS (non-cash; in cash-flow table) | - |
| Local taxes & insurance | 3% FCI | 96,178 |
| Plant overhead | 60% (OL+sup+maint) | 145,691 |
| **General expense** | | |
| Administrative | 15% (OL+sup+maint) | 36,423 |
| Distribution/selling/R&D | same as regular beer (ex-battery limits) | 0 |
| Extraordinary advertising | yrs 1-4: $350k/$250k/$150k/$90k | see Section 17 |
| **Total cash operating cost** | | **895,532** ($1.79/BBL) |

## 15. Equipment Information Summary
| Tag | Service | Conditions | Size |
|---|---|---|---|
| V-101 | Beer surge | 35 F, 25 psia, CO2 blanket | 2,000 gal |
| E-101 | Feed/bottoms exchanger | 35->97 F / 105->40 F, plate or fixed-tube SS | 588 ft2 |
| V-102 | Degasser | 97 F, 3 psia | 300 gal |
| T-101 | Vacuum stripper | 105 F, 1.2 psia, 304L SS | 3.5 ft ID x 25 ft, 9 trays (6 theoretical) |
| E-102 | Reboiler | LP steam, 105 F boil, 2.04 MMBtu/hr | 195 ft2 |
| E-103 | CW condenser | 95 F, 1.97 MMBtu/hr | 656 ft2 |
| E-104 | Chilled condenser | 40 F glycol, 0.079 MMBtu/hr | 52 ft2 |
| T-102 | Rectifier package (col+cond+reb) | ~atm, 564 lb/hr distillate, 1,240 lb/hr steam | about 1.5 ft ID x 35 ft, 20 trays |
| VP-101 | Liquid-ring vacuum pump | 1.0 psia suction, 2.7 lb/hr air + condensables | about 30 hp |
| V-103 | Deaerated water tank | 35 F, N2 blanket | 500 gal |
| V-104 | Blend/carbonator | 35 F, 25 psia | 1,000 gal |
| E-105 | Product chiller | 40->35 F | 150 ft2 |
| P-101..105 | Pumps | SS sealless centrifugal | 32 gpm max |

## 16. Capital Estimate (Method C, Peters & Timmerhaus, fluid processing, brownfield add-on)
Purchased equipment (assumed correlations, escalated 1.077 from 1995 to 1/1/99, plus 5% freight):
| Item | Delivered cost |
|---|---|
| T-101 stripper | $103,179 |
| E-101 feed/bottoms exch | $33,380 |
| E-102 reboiler | $12,348 |
| E-103 CW condenser | $36,830 |
| E-104 chilled condenser | $3,793 |
| T-102 rectifier pkg | $176,988 |
| P-101..105 pumps | $49,699 |
| VP-101 vacuum system | $60,008 |
| V-101/103/104 tanks | $160,375 |
| V-102 degasser/deaerator | $74,248 |
| **Total delivered equipment** | **$710,848** |

Percent-of-delivered-equipment build-up: installation 47%, instrumentation 36%, piping 68%, electrical 11%, buildings 10% (existing building), yard 0%, service facilities 35%, indirect (engineering 33, construction 41, legal 4, contractor 22, contingency 44) 144%.
- Fixed capital investment = $3,205,926
- Working capital (15% of TCI) = $565,752
- **Total capital investment = $3,771,677**
Other capacities are costed component by component (columns, exchangers and rectifier scale with duty; tanks and deaerator with Q^0.6). The resulting overall TCI exponent is about 0.55 (TCI $1.58M at 100k, $3.77M at 500k, $5.66M at 1,000k BBL/yr), close to the managers' 0.6 rule, which would be slightly conservative.

## 17. Economic Analysis
Cash-flow analysis per Peters & Timmerhaus Table 2 (1/1/99 costs, no inflation), base case. Revenue: NA premium over Prairie Premium netback; because the Prairie Premium BTI of $5/BBL is both earned by NA beer at equal netback and lost by displacement, the incremental revenue is only the premium plus ethanol sales. Costs = cash opex (Section 14) + advertising.
| Yr | Capital | Premium rev | EtOH rev | Op. cost (cash) | Advertising | Deprec. | Taxable | Tax @40% | Net cash flow | PV @15% |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | -3,772 | | | | | | | | -3,772 | -3,772 |
| 1 | | 2,000 | 758 | 896 | 350 | 458 | 1,054 | 422 | 1,091 | 948 |
| 2 | | 2,000 | 758 | 896 | 250 | 785 | 827 | 331 | 1,281 | 969 |
| 3 | | 2,000 | 758 | 896 | 150 | 561 | 1,152 | 461 | 1,252 | 823 |
| 4 | | 2,000 | 758 | 896 | 90 | 400 | 1,372 | 549 | 1,224 | 700 |
| 5 | | 2,000 | 758 | 896 | 0 | 286 | 1,576 | 630 | 1,232 | 612 |
| 6 | | 2,000 | 758 | 896 | 0 | 286 | 1,576 | 631 | 1,232 | 533 |
| 7 | | 2,000 | 758 | 896 | 0 | 286 | 1,576 | 630 | 1,232 | 463 |
| 8 | | 2,000 | 758 | 896 | 0 | 143 | 1,719 | 688 | 1,175 | 384 |
| 9 | | 2,000 | 758 | 896 | 0 | 0 | 1,862 | 745 | 1,117 | 318 |
| 10 | | 2,000 | 758 | 896 | 0 | 0 | 1,862 | 745 | 1,683 (incl. WC recovery) | 416 |

NPW @ 15% = **$2.39M** (all $k except NPW; year 10 includes $566k working-capital recovery).

**Results at required IRRs:** NPW $3.19M (12%), $2.39M (15%), $1.35M (20%); IRR 29.8%.

**IRR vs capacity** (optimal stage count at each size) - `fig_irr_vs_capacity.svg`:
| Capacity (BBL/yr) | $3/$1.2 | $4/$1.2 | $5/$1.2 | $3/$0 | $4/$0 | $5/$0 |
|---|---|---|---|---|---|---|
| 100k | -17.3% | -8.9% | -2.3% | -40.2% | -22.9% | -12.9% |
| 200k | 1.6% | 9.1% | 15.7% | -13.2% | -2.7% | 5.4% |
| 300k | 10.3% | 18.3% | 25.6% | -4.3% | 5.8% | 14.3% |
| 400k | 16.2% | 24.7% | 32.7% | 1.1% | 11.5% | 20.4% |
| 500k | 20.7% | 29.8% | 38.4% | 5.0% | 15.7% | 25.2% |
| 600k | 24.4% | 34.0% | 43.1% | 8.0% | 19.2% | 29.1% |
| 800k | 30.3% | 40.8% | 50.9% | 12.7% | 24.6% | 35.4% |
| 1,000k | 34.9% | 46.2% | 57.1% | 16.3% | 28.9% | 40.4% |

![IRR vs capacity](fig_irr_vs_capacity.svg)

**Required plant capacity vs required IRR** (break-even NPW = 0 at each required rate) - `fig_capacity_vs_irr.svg`:
| Required IRR | $3/BBL, EtOH $1.2 | $4/BBL, EtOH $1.2 | $5/BBL, EtOH $1.2 | $3/BBL, EtOH $0 | $4/BBL, EtOH $0 | $5/BBL, EtOH $0 |
|---|---|---|---|---|---|---|
| 12% | 330k | 230k | 180k | 770k | 420k | 270k |
| 13% | 350k | 240k | 180k | 820k | 440k | 290k |
| 14% | 360k | 250k | 190k | 870k | 460k | 300k |
| 15% | 380k | 260k | 200k | 930k | 490k | 320k |
| 16% | 400k | 280k | 210k | 990k | 510k | 330k |
| 17% | 420k | 290k | 220k | 1,050k | 540k | 350k |
| 18% | 440k | 300k | 220k | 1,120k | 570k | 360k |
| 19% | 460k | 310k | 230k | 1,190k | 600k | 380k |
| 20% | 490k | 330k | 240k | 1,270k | 630k | 400k |

![Capacity vs IRR](fig_capacity_vs_irr.svg)

**Sensitivity at 500k BBL/yr**
| Case | IRR | NPW @12% | NPW @20% |
|---|---|---|---|
| Base ($4 premium, $1.20/gal EtOH) | 29.8% | $3.19M | $1.35M |
| $3 premium | 20.7% | $1.50M | $0.10M |
| $5 premium | 38.4% | $4.89M | $2.61M |
| No ethanol credit | 15.7% | $0.62M | $-0.55M |
| EtOH $0.80/gal | 25.3% | $2.34M | $0.72M |
| Equal netback, EtOH $1.20 | -19.0% | $-3.59M | $-3.68M |
| Equal netback, no EtOH credit | -94.9% | $-6.16M | $-5.58M |

Note: with the premium at zero the project cannot pay out; "equal netback" is justified only if management accepts claiming a premium. Even a modest $3 premium succeeds at 500k BBL/yr only with the ethanol credit.

## 18. Innovation and Optimization
- **Stripper stages (distillation NPW optimization):** at 400k BBL/yr, 15%, base prices:
| Theoretical stages | Trays | V/L | D ft | Equip | TCI | Utilities/yr | NPW |
|---|---|---|---|---|---|---|---|
| 2 | 3 | 0.278 | 4.9 | $662k | $3.51M | $244k | $0.917M |
| 3 | 5 | 0.177 | 3.9 | $631k | $3.35M | $189k | $1.241M |
| 4 | 6 | 0.143 | 3.5 | $620k | $3.29M | $170k | $1.355M |
| 5 | 8 | 0.126 | 3.3 | $625k | $3.31M | $160k | $1.361M |
| 6 | 9 | 0.116 | 3.2 | $626k | $3.32M | $155k | $1.369M |
| 7 | 10 | 0.110 | 3.1 | $630k | $3.34M | $152k | $1.360M |
| 8 | 12 | 0.106 | 3.0 | $640k | $3.40M | $149k | $1.314M |
| 9 | 13 | 0.103 | 3.0 | $646k | $3.43M | $148k | $1.290M |
| 10 | 15 | 0.101 | 2.9 | $657k | $3.49M | $147k | $1.236M |

The optimum is 6 stages (NPW $1.369M); the chosen 6 stages gives $1.369M. Penalty at 2 stages: 33%; at 10 stages: 10% - so the design sits on the flat optimum (4-7 stages are within about 1% of each other); only the 2-stage design approaches the client's 25-40% off-optimum limit.
- **Stripping temperature** (quality-capped at 110 F; K-values assumed to rise with T):
| Strip T F | K(EtOH) | Optimal N | Utilities/yr | NPW @15% |
|---|---|---|---|---|
| 95 | 8.5 | 6 | $205k | $2.24M |
| 105 | 10.0 | 6 | $191k | $2.39M |
| 110 | 10.8 | 6 | $185k | $2.46M |
| 120 | 12.0 | 6 | $178k | $2.54M |

Raising the strip temperature from 105 to 110 F gains about 3% NPW and 120 F about 6%, but 110 F is the quality ceiling, so 105 F is chosen with a 5 F margin.
- **Heat integration:** 90% feed/bottoms recovery; two-step condensation (CW first, glycol only on the ethanol/aroma lights) cuts refrigeration to about 0.08 MMBtu/hr.
- **Aroma recovery and return** instead of discarding volatiles; ethanol sold instead of wasted; CO2 recovered from the degasser.
- **Capacity** is optimized as the largest size the brewery can supply (NPW rises monotonically with size at positive margin), so capacity is a business constraint; Section 17 gives the curve.

## 19. Engineering Calculations
- Feed 500,000 BBL/yr x 31 gal x 8.4 lb/gal / 8,000 hr = 16,275 lb/hr (31.5 gpm).
- Ethanol removal = 1 - 0.4/4.6 = 0.9130; ethanol removed = 31 x (4.6-0.4)/100 = 1.30 gal/BBL = 8.6 lb/BBL.
- Kremser stripping: fraction stripped = (S^(N+1) - S)/(S^(N+1) - 1), S = K V/L, K = 10 (dilute, 105 F, 1.2 psia; assumed). N = 6 -> S = 1.162, V/L = 0.1162, V = 1,892 lb/hr.
- Vapor density = P MW/(RT) = 1.2 x 18/(10.73 x 565) = 0.0036 lb/ft3; flow 147 ft3/s... column diameter at 15 ft/s = 3.54 ft; height = 2 ft x (6/0.7) + 8 ft = 25 ft.
- Reboiler duty = V x 1,040 + 0.95 F x 5 = 2.04 MMBtu/hr; area = Q/(U ΔT) with U=300, ΔT=35 -> 195 ft2.
- Condenser: 1.97 MMBtu/hr, U=150, LMTD=20 -> 656 ft2. Feed/bottoms: U=250, LMTD 6 F -> 588 ft2.
- Rectifier: distillate 564 lb/hr at 92.4 wt% (190 proof); steam 2.2 lb/lb distillate.
- Equipment cost, installed-cost factors, MACRS, cash-flow: in `model/na_design.py` (Appendix).

## 20. Computer Programs
`model/na_design.py` (shortcut design, costing, economics, optimization), `model/build_report.py` (this report, balances, charts), `model/na_screen.py` (earlier coarse screening, superseded). Nomenclature: Q capacity (BBL/yr), N theoretical stages, S stripping factor, V/L vapor-to-feed ratio, K ethanol K-value, TCI total capital investment, FCI fixed capital, WC working capital, NPW net present worth. Source and output are in the Appendix.

## 21. Computer Process Simulation
Simulator status: **not a commercial simulator.** The balance in Section 10 is produced by `build_report.py` (sequential component balance: Kremser stripper, fixed split factors for condensers and rectifier). Its stream numbers are identical to the PFD. Split-factor assumptions: stripper removes 91.3% EtOH and 85% aroma; CW condenser condenses 96% of water, 35% of EtOH, 5% of aroma; chilled condenser captures 100% of remaining water, 99.5% EtOH and 90% aroma; rectifier recovers 97% of EtOH as 190 proof and 98% of aroma in a 4-lb/hr-water cut. **Before any construction decision, a rigorous run (ASPEN/HYSIM/PRO-II with NRTL ethanol-water-ester model) should replace these split factors.** Input/output = the Appendix listings.

---
## Appendix A - model output (`model/results.txt`)
```
Ethanol removed: 1.30 gal/BBL, removal 91.3%

== Stage optimisation (Q=400k BBL/yr, $4 premium, $1.20/gal EtOH, i=15%) ==
 N= 2 S=2.78 V/L=0.278 D=4.9ft trays= 3 equip=$   662k TCI=$3.51M util=$  244k NPW=$ 0.917M
 N= 3 S=1.77 V/L=0.177 D=3.9ft trays= 5 equip=$   631k TCI=$3.35M util=$  189k NPW=$ 1.241M
 N= 4 S=1.43 V/L=0.143 D=3.5ft trays= 6 equip=$   620k TCI=$3.29M util=$  170k NPW=$ 1.355M
 N= 5 S=1.26 V/L=0.126 D=3.3ft trays= 8 equip=$   625k TCI=$3.31M util=$  160k NPW=$ 1.361M
 N= 6 S=1.16 V/L=0.116 D=3.2ft trays= 9 equip=$   626k TCI=$3.32M util=$  155k NPW=$ 1.369M
 N= 7 S=1.10 V/L=0.110 D=3.1ft trays=10 equip=$   630k TCI=$3.34M util=$  152k NPW=$ 1.360M
 N= 8 S=1.06 V/L=0.106 D=3.0ft trays=12 equip=$   640k TCI=$3.40M util=$  149k NPW=$ 1.314M
 N= 9 S=1.03 V/L=0.103 D=3.0ft trays=13 equip=$   646k TCI=$3.43M util=$  148k NPW=$ 1.290M
 N=10 S=1.01 V/L=0.101 D=2.9ft trays=15 equip=$   657k TCI=$3.49M util=$  147k NPW=$ 1.236M

== Capacity vs IRR (optimum N at each point) ==
prem/EtOH$          50k      100k      200k      300k      400k      600k      800k     1200k
$0/$0           n/a       n/a       n/a       n/a       n/a     -94.8%      n/a       n/a 
$4/$0         -69.7%    -22.9%     -2.7%      5.8%     11.5%     19.2%     24.6%     32.4%
$5/$0         -51.1%    -12.9%      5.4%     14.3%     20.4%     29.1%     35.4%     44.6%
$4/$1.2       -42.3%     -8.9%      9.1%     18.3%     24.7%     34.0%     40.8%     50.8%
$5/$1.2       -29.5%     -2.3%     15.7%     25.6%     32.7%     43.1%     50.9%     62.5%
$3/$1.2       -60.1%    -17.3%      1.6%     10.3%     16.2%     24.4%     30.3%     38.8%

== Break-even capacity (BBL/yr) for IRR targets ==
 premium $4, EtOH $1.2/gal -> 12%: 230000; 15%: 260000; 20%: 330000
 premium $5, EtOH $1.2/gal -> 12%: 180000; 15%: 200000; 20%: 240000
 premium $5, EtOH $0/gal -> 12%: 270000; 15%: 320000; 20%: 400000
 premium $3, EtOH $1.2/gal -> 12%: 330000; 15%: 380000; 20%: 490000

== Recommended case: Q=500k BBL/yr, $4 premium, $1.20/gal EtOH ==
 N=6 theoretical stages (9 trays), D=3.5 ft, H=25 ft, V/L=0.116
 feed 16275 lb/hr (31.5 gpm), boilup 1892 lb/hr, reboiler 2.04 MMBtu/hr, condenser 1.97 MMBtu/hr
 HX areas ft2: feed/bottoms 588, reboiler 195, condenser 656
 delivered equip $0.71M, FCI+WC=TCI $3.77M, fixed opex $554k/yr, variable $341k/yr (utilities $191k)
 cash flows ($k): [-3772, 1091, 1281, 1252, 1224, 1232, 1232, 1232, 1175, 1117, 1683]
 NPW @ 12% = $3.19M
 NPW @ 15% = $2.39M
 NPW @ 20% = $1.35M
 IRR = 29.8%

== Sensitivity of recommended case IRR ==
 premium $3       IRR   20.7%
 premium $5       IRR   38.4%
 no EtOH credit   IRR   15.7%
 equal netback    IRR  -19.0%
 EtOH $0.80       IRR   25.3%

```
## Appendix B - source (`model/na_design.py`)
```python
"""NA beer add-on: shortcut design, costing and economics. English units, 1/1/99 dollars.
Every unit cost / correlation below is an ASSUMPTION standing in for the unavailable references
(Peters & Timmerhaus Figs 14-40, 14-58, 15-15, 16-28; Ryans & Roper). Replace when available."""
import math

HRS = 8000.0                    # operating hours/yr
LB_BBL = 31.0 * 8.4             # lb beer per BBL (260 lb)
INFL = 1.025 ** 3               # 1995 -> 1999 cost escalation
MACRS = [.1429, .2449, .1749, .1249, .0893, .0892, .0893, .0446]
ADV = [350e3, 250e3, 150e3, 90e3]
TAX = 0.40

# ---- process basis ---------------------------------------------------------
ABV_IN, ABV_OUT = 4.6, 0.40     # vol% (spec < 0.5)
ETOH_LB_GAL = 6.6
K_ETOH = 10.0                   # ethanol K-value, dilute, 105 F, ~1.2 psia (assumed)
T_STRIP, P_STRIP = 105.0, 1.2   # F, psia  (no scorching, below ~110 F)
REMOVAL = 1 - ABV_OUT / ABV_IN  # fraction of ethanol removed
ETOH_GAL_BBL = 31.0 * (ABV_IN - ABV_OUT) / 100.0

# ---- unit costs (assumed, 1999 $) -------------------------------------------
STEAM = 5.0 / 1000              # $/lb
CW = 0.10 / 1000                # $/gal-ish folded into duty below: $/MMBtu
CW_MMBTU = 0.15
CHILL_MMBTU = 3.0
KWH = 0.05
LABOR = 15.0                    # $/hr incl. benefits (Table 23 style)
BEER_COST = 30.0                # $/BBL, for 1.0% handling loss
LOSS = 0.010


def stripper(N):
    """Kremser: stripping factor S = K V/L giving required removal with N theoretical stages."""
    lo, hi = 0.05, 20.0
    for _ in range(100):
        S = 0.5 * (lo + hi)
        f = (S ** (N + 1) - S) / (S ** (N + 1) - 1) if abs(S - 1) > 1e-9 else N / (N + 1)
        lo, hi = (S, hi) if f < REMOVAL else (lo, S)
    return S, S / K_ETOH        # S, V/L


def design(Q, N):
    """Return dict of sizes, equipment cost (delivered, 1999 $), utilities ($/yr)."""
    F = Q * LB_BBL / HRS                       # lb/hr feed
    S, VL = stripper(N)
    V = VL * F                                 # lb/hr vapor
    rho_v = P_STRIP * 18.0 / (10.73 * (T_STRIP + 460))
    cfs = V / rho_v / 3600
    D = max(1.5, math.sqrt(4 * cfs / (math.pi * 15.0)))   # 15 ft/s vapor velocity
    H = 2.0 * N / 0.7 + 8                                  # ~2 ft tray spacing, eff 70%, + disengage
    n_trays = math.ceil(N / 0.7)
    q_reb = V * 1040 + F * 0.95 * 5          # Btu/hr (boilup + trim)
    q_feed = F * 0.95 * 62 * 0.92            # feed/bottoms exchange, 35 F -> ~97 F
    q_chill = V * 0.04 * 1040 + F * 0.95 * 0.0371 * 0  # ethanol/aroma vapor to chilled condenser
    q_cond = V * 1040
    A_feed = q_feed / (250 * 6.0)
    A_reb = q_reb / (300 * 35.0)
    A_cond = q_cond / (150 * 20.0)
    A_chill = max(q_chill, 1) / (100 * 15.0)
    ex_cost = lambda A: 95.0 * A ** 0.9 * 1.0    # SS plate/tube, $ (assumed)
    col = 450.0 * D ** 1.2 * H ** 0.9 + n_trays * 900.0 * D ** 1.5
    rect = 70e3 * (Q / 1e5) ** 0.5                         # ethanol/aroma rectifier incl. condenser+reboiler
    gpm = F / 8.6 / 60
    pumps = 5 * 7e3 * (max(gpm, 5) / 20) ** 0.5
    vac_scfm = 0.026 * (V * 0 + 25.0 * D ** 1.0 + 15)      # air leakage lb/hr (Gomez-style, assumed)
    vac = 45e3 + 3.0e3 * vac_scfm * (P_STRIP / 1.2)
    tanks = 3 * 18e3 * (Q / 1e5) ** 0.6                    # surge, deaerated water, bright beer
    deaer = 25e3 * (Q / 1e5) ** 0.6
    equip = (col + ex_cost(A_feed) + ex_cost(A_reb) + ex_cost(A_cond) + ex_cost(A_chill)
             + rect + pumps + vac + tanks + deaer) * INFL
    deliv = equip * 1.05                                    # freight
    kw = 25 + 0.4 * gpm * 10
    dist = Q * ETOH_GAL_BBL * 0.97 * ETOH_LB_GAL / HRS / 0.924   # lb/hr 190-proof distillate
    rect_steam = 2.2 * dist                                       # lb/hr (R~3, ~1.2 MMBtu/hr per 560 lb/hr)
    q_rect_cond = 4.0 * dist * 470                                # Btu/hr rectifier condenser (CW)
    util_steam = (V + rect_steam) * STEAM * HRS
    util_cw = ((q_cond + q_rect_cond) * HRS / 1e6) * CW_MMBTU
    util_chill = (q_chill * HRS / 1e6) * CHILL_MMBTU
    util_pow = kw * KWH * HRS
    util = util_steam + util_cw + util_chill + util_pow
    items = {"T-101 stripper": col, "E-101 feed/bottoms exch": ex_cost(A_feed),
             "E-102 reboiler": ex_cost(A_reb), "E-103 CW condenser": ex_cost(A_cond),
             "E-104 chilled condenser": ex_cost(A_chill), "T-102 rectifier pkg": rect,
             "P-101..105 pumps": pumps, "VP-101 vacuum system": vac,
             "V-101/103/104 tanks": tanks, "V-102 degasser/deaerator": deaer}
    return dict(F=F, S=S, VL=VL, V=V, D=D, H=H, trays=n_trays, q_reb=q_reb, q_cond=q_cond,
                A_feed=A_feed, A_reb=A_reb, A_cond=A_cond, A_chill=A_chill, equip=deliv, util=util,
                gpm=gpm, col=col * INFL, kw=kw, dist=dist, rect_steam=rect_steam,
                q_rect_cond=q_rect_cond, q_chill=q_chill, util_steam=util_steam, util_cw=util_cw,
                util_chill=util_chill, util_pow=util_pow, items=items, vac_air=vac_scfm)


def tci(E):
    """Method C (fluids), brownfield add-on: install 47, instr 36, pipe 68, elec 11, bldg 10,
    yard 0, service 35, indirect 144 (% of delivered equipment). WC = 15% of TCI."""
    fci = E * (1 + 0.47 + 0.36 + 0.68 + 0.11 + 0.10 + 0.0 + 0.35 + 1.44)
    return fci, fci / 0.85


def cashflow(Q, N, prem, etoh_price, extra=0.0):
    d = design(Q, N)
    fci, T = tci(d["equip"])
    wc = T - fci
    OL = 4 * LABOR * 2080
    sup = .175 * OL
    maint = .03 * fci
    ovh = .6 * (OL + sup + maint)
    adm = .15 * (OL + sup + maint)
    fixed = OL + sup + maint + .15 * maint + .15 * OL + .03 * fci + ovh + adm
    var = d["util"] + Q * LOSS * BEER_COST
    # NA earns PG's $5 BTI (+premium); displaced PG loses $5 -> cancels (sold-out opportunity cost)
    gal_etoh = Q * ETOH_GAL_BBL * 0.97
    rev = Q * (5.0 + prem - 5.0) + gal_etoh * etoh_price
    cf = [-T]
    for y in range(1, 11):
        dep = fci * MACRS[y - 1] if y <= 8 else 0
        ebt = rev - var - fixed - (ADV[y - 1] if y <= 4 else 0) - dep
        cf.append(ebt * (1 - TAX) + dep + (wc if y == 10 else 0))
    return cf, d, T, fixed, var


def npw(cf, i):
    return sum(c / (1 + i) ** k for k, c in enumerate(cf))


def irr(cf):
    lo, hi = -.95, 5
    if npw(cf, lo) * npw(cf, hi) > 0:
        return float("nan")
    for _ in range(100):
        m = .5 * (lo + hi)
        lo, hi = (m, hi) if npw(cf, lo) * npw(cf, m) > 0 else (lo, m)
    return m


def best_N(Q, prem, ep, i=0.15):
    return max(range(2, 13), key=lambda N: npw(cashflow(Q, N, prem, ep)[0], i))


if __name__ == "__main__":
    print(f"Ethanol removed: {ETOH_GAL_BBL:.2f} gal/BBL, removal {REMOVAL*100:.1f}%")
    print("\n== Stage optimisation (Q=400k BBL/yr, $4 premium, $1.20/gal EtOH, i=15%) ==")
    for N in range(2, 11):
        cf, d, T, fx, vr = cashflow(4e5, N, 4.0, 1.20)
        print(f" N={N:2d} S={d['S']:.2f} V/L={d['VL']:.3f} D={d['D']:.1f}ft trays={d['trays']:2d} "
              f"equip=${d['equip']/1e3:6.0f}k TCI=${T/1e6:.2f}M util=${d['util']/1e3:5.0f}k NPW=${npw(cf,.15)/1e6:6.3f}M")
    print("\n== Capacity vs IRR (optimum N at each point) ==")
    cases = [(0, 0), (4, 0), (5, 0), (4, 1.20), (5, 1.20), (3, 1.20)]
    caps = [50e3, 100e3, 200e3, 300e3, 400e3, 600e3, 800e3, 1.2e6]
    print("prem/EtOH$   " + "".join(f"{c/1e3:>9.0f}k" for c in caps))
    for prem, ep in cases:
        row = []
        for Q in caps:
            N = best_N(Q, prem, ep)
            r = irr(cashflow(Q, N, prem, ep)[0])
            row.append(f"{r*100:9.1f}%" if r == r else "      n/a ")
        print(f"${prem}/${ep:<5} " + "".join(row))
    print("\n== Break-even capacity (BBL/yr) for IRR targets ==")
    for prem, ep in [(4, 1.20), (5, 1.20), (5, 0), (3, 1.20)]:
        out = []
        for tgt in (.12, .15, .20):
            found = None
            for Q in range(20000, 3000001, 10000):
                if npw(cashflow(Q, best_N(Q, prem, ep, tgt), prem, ep)[0], tgt) > 0:
                    found = Q
                    break
            out.append(f"{tgt*100:.0f}%: {found if found else '>3,000,000'}")
        print(f" premium ${prem}, EtOH ${ep}/gal ->", "; ".join(out))
    print("\n== Recommended case: Q=500k BBL/yr, $4 premium, $1.20/gal EtOH ==")
    Q, prem, ep = 5e5, 4.0, 1.20
    N = best_N(Q, prem, ep)
    cf, d, T, fx, vr = cashflow(Q, N, prem, ep)
    print(f" N={N} theoretical stages ({d['trays']} trays), D={d['D']:.1f} ft, H={d['H']:.0f} ft, V/L={d['VL']:.3f}")
    print(f" feed {d['F']:.0f} lb/hr ({d['gpm']:.1f} gpm), boilup {d['V']:.0f} lb/hr, reboiler {d['q_reb']/1e6:.2f} MMBtu/hr, condenser {d['q_cond']/1e6:.2f} MMBtu/hr")
    print(f" HX areas ft2: feed/bottoms {d['A_feed']:.0f}, reboiler {d['A_reb']:.0f}, condenser {d['A_cond']:.0f}")
    print(f" delivered equip ${d['equip']/1e6:.2f}M, FCI+WC=TCI ${T/1e6:.2f}M, fixed opex ${fx/1e3:.0f}k/yr, variable ${vr/1e3:.0f}k/yr (utilities ${d['util']/1e3:.0f}k)")
    print(" cash flows ($k):", [round(c / 1e3) for c in cf])
    for i in (.12, .15, .20):
        print(f" NPW @ {i*100:.0f}% = ${npw(cf,i)/1e6:.2f}M")
    print(f" IRR = {irr(cf)*100:.1f}%")
    print("\n== Sensitivity of recommended case IRR ==")
    for lab, kw in [("premium $3", (3.0, 1.2)), ("premium $5", (5.0, 1.2)), ("no EtOH credit", (4.0, 0.0)),
                    ("equal netback", (0.0, 1.2)), ("EtOH $0.80", (4.0, 0.8))]:
        r = irr(cashflow(Q, best_N(Q, *kw), *kw)[0])
        print(f" {lab:16s} IRR {r*100 if r==r else float('nan'):6.1f}%")

```
