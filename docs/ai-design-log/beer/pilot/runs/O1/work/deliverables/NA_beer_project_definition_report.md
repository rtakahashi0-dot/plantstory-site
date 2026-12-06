# PRODUCTION OF NON-ALCOHOLIC (NA) BEER
## Project Definition Report for Gulf Brewing Company

**Prepared by:** B. A. Designer, C. H. Engineer, W. E. Optimize, PRO-D-ZINE, Inc.
**For:** C. O. Owner / "Big Boss", Gulf Brewing Company
**All units English.** Costs at 1/1/99 dollars.

> **Basis of this report.** Reference pages R-1 to R-64 and the Peters & Timmerhaus figures were not available to the team. All unit costs, equipment prices, K-values and cost factors below are engineering assumptions, flagged as such, and should be checked before capital is committed. No commercial process simulator (ASPEN, HYSIM, PRO-II) was available; Section 21 documents a custom shortcut model (Python) whose stream numbers match the PFD one-to-one. Both gaps are listed again under Recommendations.

---

## 2. Table of Contents
1. Title page
2. Table of contents
3. Executive summary
4. Introduction
5. Summary
6. Conclusions
7. Recommendations
8. Project premises
9. Process flow diagram (`pfd.svg`)
10. Stream attributes
11. Process description
12. Safety and environmental
13. Utility summary
14. Operating cost summary
15. Equipment information summary
16. Capital estimate
17. Economic analysis (`capacity_vs_irr.svg`)
18. Innovation and optimization
19. Engineering calculations
20. Computer programs
21. Computer process simulation

---

## 3. Executive Summary

Gulf Brewing asked whether it can make and sell non-alcoholic (NA) beer at a profit. We defined a plant that takes finished beer from the brewery, removes the alcohol by two-stage **vacuum distillation** at 100-115 F (no heat damage, no oxygen contact), puts the volatile aroma compounds back, restores volume with deaerated water, and returns NA beer at **0.31 vol% ethanol** (spec < 0.5%). About **90%** of the aroma volatiles stay in the product.

**Design:** 200,000 BBL/yr (25 BBL/h, 8,000 h/yr). Total capital investment is **$3,699,710** (fixed capital $3,144,754, working capital $554,957). Operating cost is **$698,228/yr ($3.49/BBL)**, excluding depreciation and the four years of extraordinary advertising.

**Economics.** The brewery is sold out, so every NA barrel displaces a Prairie Premium barrel and costs $5.00/BBL of lost profit. That fact decides the project:

- **At equal netback the project loses money at any capacity.** A $3-5/BBL NA premium does not rescue it, because the $5 opportunity cost cancels it.
- **The project works because NA beer under 0.5% alcohol is, as we understand it, not subject to the $18/BBL federal beer excise tax (to be confirmed with the regulator).** If NA beer sells at the same shelf price as Prairie Premium, the brewery keeps that tax. With that saving and no premium, the 200,000 BBL/yr plant earns an **IRR of 31.1%** and NPW of 3.38 / 2.57 / 1.51 $MM at 12% / 15% / 20%. With a $4/BBL premium on top, IRR is **44.9%**.
- **Minimum capacity** for a 12% to 20% IRR is about 82,000 to 119,000 BBL/yr (excise saved, no premium) or 53,000 to 73,000 BBL/yr (with a $4 premium); see Section 17.
- **The optimum capacity is market-limited.** Under the 0.6 scale rule NPW keeps rising with capacity. We recommend 200,000 BBL/yr as the size that clears the 20% hurdle, pending a market-volume premise from Sales.

**Key risk:** the project depends on the brewery keeping the excise saving. Gulf management must confirm how "equal netback" is defined. We also recommend a sensory trial before capital release.

---

## 4. Introduction

Big Boss asked PRO-D-ZINE to define an economical project for Gulf Brewing to produce and sell NA beer, and to determine the economic potential of entering that market. The project must be economically optimum (maximum NPW), preserve taste (no heat damage, no oxygen pickup, volatiles retained), use no outside vendor input, and be evaluated at 12-20% IRR with the Prairie Premium opportunity cost and extraordinary advertising costs included. This report covers the process definition, capital and operating costs, and a capacity-versus-IRR analysis.

---

## 5. Summary

**Options considered**

| Option | Advantage | Disadvantage | Decision |
|---|---|---|---|
| Single vacuum column, no aroma recovery | Cheapest | Strips esters and higher alcohols; flat taste | Rejected |
| Atmospheric distillation | Simple | 200+ F heat; cooked flavor; "scorched" | Rejected |
| **Two columns: aroma recovery + vacuum stripper, aroma recombined** | Low temperature, volatiles kept, small added cost | Two columns, more control | **Selected** |
| Proprietary spinning-cone or membrane units | Compact | Requires vendor contact (forbidden) and was not costed | Not evaluated |
| Vapor recompression on the stripper | Saves steam | Saves only about $35k/yr of steam; cannot repay its capital | Rejected |

**Results (200,000 BBL/yr, 1/1/99 dollars)**

- Fixed capital $3,144,754; working capital $554,957; total capital $3,699,710.
- Operating cost $698,228/yr ($3.49/BBL). Utilities $79,517/yr.
- IRR 31.1% with excise saved, no premium (case C); 44.9% with a $4/BBL premium (case D).
- At equal netback, with or without the premium, no capacity earns a positive return.

---

## 6. Conclusions (in decreasing order of significance)

1. **The project is only viable if NA beer avoids the $18/BBL federal excise tax and is sold at the same shelf price as Prairie Premium.** At equal after-tax netback, the $5/BBL opportunity cost, processing cost and advertising make every capacity unprofitable. A $3-5 premium alone also fails.
2. **With the tax saving, a two-column vacuum plant at 200,000 BBL/yr earns 31.1% IRR (no premium) or 44.9% (with $4/BBL premium)**, well above the 12-20% range. IRR stays above 20% unless capital rises by about 1.4x, and above 12% unless it rises by about 1.9x (Section 17).
3. **The project is scale sensitive.** Fixed costs (labor, advertising) dominate below 75,000 BBL/yr. Break-even for 12% IRR is about 82,000 BBL/yr (53,000 with a $4 premium).
4. **Process economics are not sensitive to the distillation design.** Stage count within 7 to 10 stages is within about 1% of the optimum annualized cost. Utilities are only about $79,517/yr.
5. **Product quality is protected** by operating at 100-115 F and 1-1.65 psia, with no O2 contact and aroma recombination.
6. **The ethanol byproduct (stream 8, about 21 wt% ethanol) is a disposal item**, costing about $88,134/yr in wastewater charges at an assumed $0.05/lb BOD5.

---

## 7. Recommendations

1. **Business:** proceed to the next phase at 200,000 BBL/yr, but first obtain written confirmation from Gulf management (a) that the excise tax saving accrues to the brewery and (b) the annual NA volume Sales can place. If only equal after-tax netback is available, **do not proceed**.
2. **Product quality:** run a bench or pilot dealcoholization with a sensory panel before capital release. Specify dissolved O2 below 0.05 ppm on stream 12, a CO2/N2 blanket on every beer-wet vessel, an on-line ethanol analyzer alarm at 0.4 vol% and recarbonation downstream in packaging.
3. **Cost verification:** replace the assumed equipment prices with quotes or the Peters & Timmerhaus charts (Figs. 15-15, 16-28, 14-40), and rerun the balance in HYSIM/ASPEN with an ethanol-water-ester activity model.
4. **Potential improvements:** sell or blend the 21% ethanol stream instead of treating it (up to $88,134/yr); consider raising capacity if Sales supports it; confirm regulatory classification of NA product with the federal alcohol authority before design freeze.
5. **Keep the work confidential:** the design uses only conventional equipment, so no vendor contact is needed until quotes are required.

---

## 8. Project Premises

1. **Schedule / battery limits:** startup at full capacity 1/1/99; costs at 1/1/99 with 2.5%/yr inflation applied from 1995 (factor 1.077); no year-by-year inflation after startup. Battery limits: finished (bright) beer in; NA beer to packaging out; byproduct stream to the brewery wastewater system. Brewery brewing and packaging are unchanged.
2. **Feed and product:** feed 4.5 vol% (3.6 wt%) ethanol, 4.2 wt% extract, 0.03 wt% aroma volatiles, 0.4 wt% CO2, at 38 F. Product < 0.5 vol% ethanol (design 0.3), full extract and aroma restored, CO2 restored in packaging.
3. **Raw materials, utilities (assumed):** feed beer at regular brewing cost (no incremental charge); steam 5 psig $5.00/1000 lb; cooling water $0.20/1000 gal; electricity $0.05/kWh; wastewater $0.05/lb BOD5; operating labor $14/h.
4. **Selling price:** equal netback to Prairie Premium (case A); alternates: $4/BBL premium (B, D) and excise avoided (C, D).
5. **Economic:** 10-year life, 7-year MACRS, 40% income tax (34% federal + 6% state), working capital 15% of TCI recovered in year 10, IRR range 12-20%, 1 BBL = 31 gal.
6. **Environmental:** see Section 12.
7. **Processing limits:** no beer above 120 F; no O2 contact; volatiles retained; ethanol in product < 0.5 vol%.
8. **Existing brewery:** sold-out; one added operator position (4 operators); other ex-battery-limits costs equal regular beer.
9. **Extraordinary costs:** advertising $350k, $250k, $150k, $90k in years 1-4.
10. **Opportunity cost:** $5.00/BBL (Prairie Premium before-tax income) charged on every NA barrel.
11. **Excise tax:** federal $18/BBL assumed (1995 rate for large brewers); state excise ignored (conservative).
12. **Capital:** Method C percentages of delivered equipment, with brownfield reductions; 5% freight.
13. **Hours:** 8,000 h/yr; 1 BBL beer = 263 lb.

---

## 9. Process Flow Diagram

See **`pfd.svg`** (all equipment, stream numbers 1-15 on the process, utility streams 16-22, and utilities per equipment).

---

## 10. Stream Attributes

Basis 200,000 BBL/yr. Mass flows lb/h; liquid flows GPM, vapor flows CFM at actual conditions.

| Stream | Description | Water | Ethanol | Extract | Volatiles | CO2 | Total lb/h | T F | P psia | Flow |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Beer feed from brewery | 6,033.9 | 236.7 | 276.2 | 2.0 | 26.3 | 6,575.0 | 38 | 30 | 12.89 GPM |
| 2 | Preheated beer to C-101 | 6,033.9 | 236.7 | 276.2 | 2.0 | 26.3 | 6,575.0 | 105 | 25 | 12.89 GPM |
| 3 | C-101 overhead vapor (net) | 12.6 | 2.8 | 0.0 | 1.7 | 26.3 | 43.3 | 100 | 1.0 | 138 CFM |
| 4 | Aroma cut condensate | 12.1 | 2.7 | 0.0 | 1.7 | 0.0 | 16.4 | 45 | 1.0 | 0.03 GPM |
| 5 | Vent: CO2 + trace to VP-101 | 0.5 | 0.1 | 0.0 | 0.0 | 26.3 | 26.9 | 35 | 1.0 | 56 CFM |
| 6 | C-101 bottoms / C-102 feed | 6,021.3 | 233.9 | 276.2 | 0.3 | 0.0 | 6,531.7 | 105 | 15 | 12.81 GPM |
| 7 | C-102 overhead vapor | 566.2 | 220.3 | 0.0 | 0.2 | 0.0 | 786.7 | 112 | 1.55 | 2,391 CFM |
| 8 | Ethanol-water byproduct | 566.2 | 220.3 | 0.0 | 0.2 | 0.0 | 786.7 | 100 | 1.5 | 1.54 GPM |
| 9 | C-102 bottoms (stripped beer) | 5,455.1 | 13.6 | 276.2 | 0.1 | 0.0 | 5,745.0 | 115 | 1.65 | 11.26 GPM |
| 10 | Stripped beer, cooled | 5,455.1 | 13.6 | 276.2 | 0.1 | 0.0 | 5,745.0 | 45 | 30 | 11.26 GPM |
| 11 | Raw dilution water | 813.6 | 0.0 | 0.0 | 0.0 | 0.0 | 813.6 | 60 | 40 | 1.60 GPM |
| 12 | Deaerated dilution water | 813.6 | 0.0 | 0.0 | 0.0 | 0.0 | 813.6 | 40 | 30 | 1.60 GPM |
| 13 | Aroma cut to blend | 12.1 | 2.7 | 0.0 | 1.7 | 0.0 | 16.4 | 45 | 30 | 0.03 GPM |
| 14 | Blended NA beer | 6,280.8 | 16.3 | 276.2 | 1.8 | 0.0 | 6,575.0 | 47 | 28 | 12.89 GPM |
| 15 | NA beer product to packaging | 6,280.8 | 16.3 | 276.2 | 1.8 | 0.0 | 6,575.0 | 36 | 25 | 12.89 GPM |


Utility streams:

| Stream | Description | Rate |
|---|---|---|
| 16 | Vacuum system exhaust (CO2 + trace) | 26.9 lb/h |
| 17 | Steam, 5 psig (E-102 + E-101 trim) | 873.7 lb/h |
| 18 | Steam condensate | 873.7 lb/h |
| 19 | Cooling water supply 85 F | 108 GPM |
| 20 | Cooling water return 100 F | 108 GPM |
| 21 | Glycol supply 25 F | 25.9 GPM (15 F rise, 15 tons) |
| 22 | Glycol return 40 F | same |


Check: ethanol in stream 1 = 236.7 lb/h; out in stream 15 = 16.3 lb/h and in stream 8 = 220.3 lb/h (the rest leaves with the aroma cut and vent). Product stream 15 is 0.25 wt% = 0.31 vol% ethanol.

---

## 11. Process Description

**Feed and heat recovery.** Bright beer (stream 1, 6,575 lb/h) is pumped by P-101 from surge tank T-103 through plate exchanger E-101, which uses the hot stripped beer (stream 9) to heat it from 38 F to about 98 F; a small steam trim (0.028 MMBtu/h) brings it to 105 F (stream 2). The exchanger is the main energy saver in the plant: it recovers 0.39 MMBtu/h.

**Aroma recovery (C-101).** The beer flashes into a packed column at 1.0 psia. Dissolved CO2 and the very volatile esters and higher alcohols go overhead. Partial condensation in E-104 (glycol) returns the aroma compounds as a small liquid cut (stream 4, about 16 lb/h, containing 85% of the volatiles and little ethanol). The CO2 leaves as a vent (stream 5) to the vacuum system. The beer leaves at the bottom (stream 6) with the aroma compounds mostly gone and nearly all of its ethanol.

**Dealcoholization (C-102).** P-102 pumps stream 6 to the stripper (1.55-1.65 psia, 112-115 F, 8 theoretical stages, about 787 lb/h boilup). Reboiler E-102 is a falling-film unit with short residence time to avoid heat damage. Ethanol and water vapor go overhead (stream 7) and are condensed in E-103 with cooling water (stream 8, about 21 wt% ethanol) to tank T-104. The stripped beer (stream 9) holds about 0.24 wt% ethanol.

**Recombination.** Stripped beer is cooled in E-101 (stream 10), blended in T-101 with deaerated dilution water from D-101 (stream 12) and the aroma cut (stream 13). Dilution water restores the volume and extract concentration of the original beer. E-105 chills the blend to 36 F (stream 15) for carbonation and packaging.

**Purpose of each unit:** P-101..P-108 move beer; E-101 recovers heat; C-101 recovers aroma; C-102 removes ethanol; E-102 provides heat; E-103 condenses overhead; E-104 captures aroma/vent condensables; D-101 removes O2 from dilution water; T-101..T-104 provide surge, blending and aroma/byproduct storage; E-105 chills product; R-101 supplies glycol; VP-101 holds vacuum; A-101 checks ethanol and O2.

---

## 12. Safety and Environmental

- **Fire:** ethanol vapor is flammable. Stream 8 (21 wt% ethanol) has a flash point near 95 F (to be verified). Equipment is grounded; the byproduct tank and VP-101 exhaust vent through flame arrestors; the equipment area is classified Class I Div 2 electrical. Under vacuum there is no air in the vapor space, but air leakage is possible during upsets; an N2 purge is provided for startup and shutdown.
- **Vacuum and CO2:** CO2 (about 26 lb/h) is vented to a safe location. CO2 is an asphyxiant in enclosed spaces, so ventilate the equipment room and monitor it.
- **Pressure/vacuum:** all columns are rated for full vacuum; vacuum breaks use N2 or CO2, not air.
- **Steam, glycol:** standard insulation and relief protection; glycol is propylene glycol (food grade).
- **Air emissions:** the only continuous vent is stream 16 (CO2 plus trace ethanol from the vent condenser at 35 F). Estimated ethanol loss is under 0.2 lb/h (assumed, based on saturation at 35 F over the byproduct); confirm with the state air agency.
- **Wastewater:** stream 8 carries about 220 lb/h of ethanol (about 220 lb BOD5/h). The brewery's wastewater plant must be checked for this extra load. Alternative: sell the stream to an alcohol recoverer.
- **Regulatory:** the plant processes alcohol under federal bond; the in-bond status of the NA product and the 0.5% alcohol limit should be confirmed with the regulatory agency.
- **Food safety:** sanitary design, CIP, 316 SS, no dead legs.

---

## 13. Utility Summary

| User | Quantity | $/yr |
|---|---|---|
| E-102 reboiler | Steam 844 lb/h | $33,763 |
| E-101 trim heating | Steam 30 lb/h | $1,184 |
| E-103 condenser | Cooling water 108 GPM | $10,364 |
| R-101 (E-104, E-105) | 18 kW | $7,206 |
| VP-101 | 7.5 kW | $3,000 |
| Pumps P-101..P-108 | 10 kW | $4,000 |
| CIP, sanitizer, misc. | allowance $0.10/BBL | $20,000 |
| **Total utilities** |  | **$79,517** |
| Wastewater BOD (byproduct stream 8) | 220 lb BOD5/h | $88,134 |


Total utilities $79,517/yr, about $0.40/BBL. The condenser E-103 uses cooling water rather than glycol, since the 108 F condensing temperature allows it; glycol is only for the small aroma/vent and product chilling loads.

---

## 14. Operating Cost Summary

Categories follow Peters & Timmerhaus (4th ed.) Tables 26-27 as specified in the problem statement. Raw material (feed beer) is the existing brewery product and is not charged. Depreciation and the extraordinary advertising appear in the cash flow.

| Cost item | $/yr | $/BBL |
|---|---|---|
| Operating labor (4 operators, 1 position) | $116,480 | 0.58 |
| Direct supervision & clerical (17.5% OL) | $20,384 | 0.10 |
| Utilities (see Section 13) | $79,517 | 0.40 |
| Maintenance & repairs (3% FCI) | $94,343 | 0.47 |
| Operating supplies (15% of maint.) | $14,151 | 0.07 |
| Laboratory charges (15% OL) | $17,472 | 0.09 |
| Patents & royalties | $0 | 0.00 |
| Wastewater (byproduct BOD to brewery WWT) | $88,134 | 0.44 |
| Local taxes & insurance (3% FCI) | $94,343 | 0.47 |
| Plant overhead (60% of OL+sup+maint.) | $138,724 | 0.69 |
| Administrative (15% of OL+sup+maint.) | $34,681 | 0.17 |
| **Total (excl. depreciation, advertising)** | **$698,228** | **3.49** |


**Note:** Distribution and selling costs are assumed equal to those of regular beer (premise 3 of the client memo). Patents and royalties are zero, since the process is conventional and no vendor technology is used.

---

## 15. Equipment Information Summary

| Tag | Service | Size / duty | Conditions | Notes |
|---|---|---|---|---|
| P-101 | Feed pump | 12.9 GPM, 40 psi | 38 F, 30 psia | SS sanitary centrifugal, 3 hp |
| E-101 | Feed/product exchanger | 138 ft2 plate, 0.39 MMBtu/h | 115->45 F hot, 38->98 F cold | 316 SS plate-and-frame; steam trim 0.03 MMBtu/h |
| C-101 | Aroma recovery column | 1.5 ft ID x 18 ft, 4 stages + rectifier | 100-105 F, 1.0 psia | Structured SS packing; cut 16 lb/h |
| E-104 | Aroma/vent condenser | 35 ft2, 0.10 MMBtu/h | 35-45 F, 1.0 psia | Glycol |
| P-102 | C-101 bottoms pump | 12.8 GPM | 105 F | SS sanitary centrifugal |
| C-102 | Dealcoholization stripper | 2.5 ft ID x 26 ft overall, 8 theor. stages (12 ft packing) | 112-115 F, 1.55-1.65 psia | 304/316 SS, structured packing; ~9.5 ft/s superficial velocity |
| E-102 | Reboiler | 29 ft2 falling film, 0.81 MMBtu/h | 227 F steam / 115 F | Low residence time, SS |
| E-103 | Main condenser | 380 ft2, 0.81 MMBtu/h | 108 F; CW 85->100 F | SS shell and tube, 108 GPM CW |
| P-103 | Stripped-beer pump | 11.3 GPM | 115 F | SS sanitary centrifugal |
| P-104 | Byproduct pump | 1.5 GPM | 100 F | SS |
| D-101 | Dilution water deaerator | 1.6 GPM, <0.05 ppm O2 | 60->40 F | Vacuum/N2 stripped, SS |
| T-101 | Blend tank | 300 gal (30 min residence) | 47 F | SS, CO2 blanket |
| T-102 | Aroma cut tank | 100 gal | 45 F | SS, N2 blanket |
| T-103 | Beer surge tank | 300 gal | 38 F | SS, CO2 blanket |
| T-104 | Byproduct tank | 6,000 gal (8 h) | 100 F | SS or CS, vented to flame arrestor |
| E-105 | Product trim chiller | 25 ft2, 0.07 MMBtu/h | 47->36 F | Glycol |
| R-101 | Glycol refrigeration package | 15 tons, 18 kW | 25 F supply | Packaged unit |
| VP-101 | Vacuum system | 75 ACFM at 1.0 psia, 10 hp | 35 F inlet | Liquid ring, seal-water cooler |
| A-101 | On-line ethanol analyzer + O2 meter | Stream 15 | 36 F | Alarm > 0.4 vol% |


---

## 16. Capital Estimate

Method C (percentage of delivered equipment) for a fluids-processing plant. Because the plant is an addition at an existing brewery, buildings, yard improvements and service facilities are reduced and land is omitted. Equipment prices are assumed, scaled with the 0.6 rule for other capacities, plus 5% freight, inflated 2.5%/yr to 1/1/99.

| Equipment (1/1/99 $, incl. 5% freight) | Delivered cost |
|---|---|
| E-101 Feed/product plate exchanger | $45,229 |
| C-101 Aroma recovery column (1.5 ft SS, packed) | $67,844 |
| C-102 Dealcoholization stripper (SS, packed) | $106,289 |
| E-102 Reboiler, falling film (steam) | $32,024 |
| E-103 Main condenser (cooling water) | $48,036 |
| E-104 Aroma/vent condenser (glycol) | $39,576 |
| E-105 Product trim chiller (glycol) | $28,268 |
| R-101 Glycol refrigeration package | $67,844 |
| VP-101 Vacuum system (liquid ring + seal cooler) | $67,844 |
| D-101 Dilution water deaerator | $50,883 |
| T-101..T-104 SS tanks (surge, aroma, blend, byproduct) | $79,151 |
| P-101..P-108 Sanitary centrifugal pumps | $56,537 |
| A-101 Instruments & ethanol analyzer | $45,229 |
| **Total delivered equipment** | **$734,756** |


| Method C item (fluids processing) | % of delivered equip. | $ |
|---|---|---|
| Delivered equipment | 100 | $734,756 |
| Installation | 47 | $345,335 |
| Instrumentation & controls | 18 | $132,256 |
| Piping | 66 | $484,939 |
| Electrical | 11 | $80,823 |
| Buildings (brownfield add-on) | 9 | $66,128 |
| Yard improvements | 5 | $36,738 |
| Service facilities | 35 | $257,164 |
| Engineering & supervision | 33 | $242,469 |
| Construction expense | 41 | $301,250 |
| Contractor's fee | 21 | $154,299 |
| Contingency | 42 | $308,597 |
| **Fixed capital investment** | 428 | **$3,144,754** |
| Working capital (15% of TCI) |  | $554,957 |
| **Total capital investment** |  | **$3,699,710** |


---

## 17. Economic Analysis

**Method.** Cash flow follows the form of Peters & Timmerhaus Table 2: capital at t = 0, 10 operating years, 7-year MACRS, 40% tax, working capital recovered in year 10, costs not inflated after 1/1/99. The *net margin* per BBL is the sum of: NA premium over Prairie Premium (if any) + federal excise tax avoided ($18) - Prairie Premium income given up ($5). Operating cost, extraordinary advertising and depreciation are then deducted.

**Cases.**
- A. Equal netback, no premium: net margin -$5.00/BBL.
- B. Equal netback plus $4 premium: -$1.00/BBL.
- C. Excise avoided, no premium: +$13.00/BBL.
- D. Excise avoided plus $4 premium: +$17.00/BBL.

**IRR versus capacity**

| Case | 25k | 50k | 75k | 100k | 150k | 200k | 300k | 400k |
|---|---|---|---|---|---|---|---|---|
| A. Equal netback (margin -$5.00) | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| B. Equal netback + $4 premium (-$1.00) | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| C. Excise avoided, no premium (+$13.00) | -21.6% | 0.6% | 10.0% | 16.3% | 24.9% | 31.1% | 40.2% | 47.1% |
| D. Excise avoided + $4 premium (+$17.00) | -9.3% | 10.6% | 20.6% | 27.5% | 37.5% | 44.9% | 56.0% | 64.7% |


Cases A and B never earn a positive return (n/a = no positive return).

**Required capacity versus IRR** (see also `capacity_vs_irr.svg`)

| Required IRR | Min capacity, case C (BBL/yr) | Min capacity, case D (BBL/yr) |
|---|---|---|
| 12% | 81,985 | 52,778 |
| 14% | 89,921 | 57,207 |
| 16% | 98,716 | 62,065 |
| 18% | 108,439 | 67,384 |
| 20% | 119,163 | 73,194 |


**NPW** (discounted from 1/1/99)

| Capacity (BBL/yr) | Case | IRR | NPW $MM @12% | @15% | @20% |
|---|---|---|---|---|---|
| 100k | C | 16.3% | 0.48 | 0.13 | -0.32 |
| 100k | D | 27.5% | 1.83 | 1.33 | 0.68 |
| 200k | C | 31.1% | 3.38 | 2.57 | 1.51 |
| 200k | D | 44.9% | 6.09 | 4.98 | 3.52 |
| 300k | C | 40.2% | 6.51 | 5.24 | 3.58 |
| 300k | D | 56.0% | 10.58 | 8.85 | 6.60 |
| 400k | C | 47.1% | 9.77 | 8.04 | 5.77 |
| 400k | D | 64.7% | 15.20 | 12.85 | 9.79 |


**Cash flow, case C, 200,000 BBL/yr** (\* net margin = excise avoided minus opportunity cost, $13.00 x 200,000 BBL)

| Year | Net margin* | Operating cost | Extraord. advertising | Depreciation | Taxable income | Tax @40% | Net cash flow (incl. WC recovery yr 10) | Cumulative |
|---|---|---|---|---|---|---|---|---|
| 0 (1/1/99) |  |  |  |  |  |  | -3,699,710 | -3,699,710 |
| 1 | 2,600,000 | 698,228 | 350,000 | 449,385 | 1,102,387 | 440,955 | 1,110,818 | -2,588,893 |
| 2 | 2,600,000 | 698,228 | 250,000 | 770,150 | 881,622 | 352,649 | 1,299,123 | -1,289,769 |
| 3 | 2,600,000 | 698,228 | 150,000 | 550,017 | 1,201,755 | 480,702 | 1,271,070 | -18,699 |
| 4 | 2,600,000 | 698,228 | 90,000 | 392,780 | 1,418,993 | 567,597 | 1,244,175 | 1,225,476 |
| 5 | 2,600,000 | 698,228 | 0 | 280,827 | 1,620,946 | 648,378 | 1,253,394 | 2,478,870 |
| 6 | 2,600,000 | 698,228 | 0 | 280,512 | 1,621,260 | 648,504 | 1,253,268 | 3,732,138 |
| 7 | 2,600,000 | 698,228 | 0 | 280,827 | 1,620,946 | 648,378 | 1,253,394 | 4,985,532 |
| 8 | 2,600,000 | 698,228 | 0 | 140,256 | 1,761,516 | 704,607 | 1,197,166 | 6,182,698 |
| 9 | 2,600,000 | 698,228 | 0 | 0 | 1,901,772 | 760,709 | 1,141,063 | 7,323,762 |
| 10 | 2,600,000 | 698,228 | 0 | 0 | 1,901,772 | 760,709 | 1,696,020 | 9,019,782 |


**Break-even margin.** At 200,000 BBL/yr, a 12% IRR needs a net margin of $8.02/BBL (gross uplift $13.02/BBL over the $5 opportunity cost); 20% needs $10.00/BBL (gross $15.00). The $18 excise saving covers this; a $3-5 premium alone does not.

**Sensitivity**

| Sensitivity (200k BBL/yr, case C) | IRR | NPW $MM @15% |
|---|---|---|
| Base case C | 31.1% | 2.57 |
| Capital x1.5 | 18.5% | 0.77 |
| Capital x2 | 11.3% | -1.03 |
| Capital x3 | 3.0% | -4.63 |
| Utilities x2 | 29.7% | 2.33 |
| Net margin -$3/BBL (e.g. $15 excise) | 20.0% | 0.76 |
| Net margin -$6/BBL (e.g. $12 tax) | 7.5% | -1.05 |
| Opportunity cost doubled ($10/BBL) | 11.9% | -0.44 |


**Payback** (case C, 200,000 BBL/yr) occurs in year 4.

**Choice of capacity.** With the 0.6 rule for capital, NPW rises monotonically with capacity, so the economic optimum is the largest volume the market absorbs. We recommend 200,000 BBL/yr, which clears the 20% hurdle with a margin, but note that a $3/BBL drop in net margin brings IRR to about 20%. At 100,000 BBL/yr the IRR is 16.3%: it clears 12% but not 20%, and is less robust to cost overruns.

---

## 18. Innovation and Optimization

- **Aroma-recovery column** keeps the volatiles in the beer, as required, for a small capital cost (about $60k delivered before installation factors).
- **Feed/product heat recovery (E-101)** recovers 0.39 MMBtu/h, so only 0.028 MMBtu/h of steam trim is needed on the feed side.
- **Cooling water for the main condenser:** stripper overhead condenses at about 108 F, so glycol is needed only for a 15-ton load.
- **Stage optimization.** Annualized cost (25% capital charge on installed cost plus utilities) against theoretical stages:

| Theor. stages N | Boilup/feed | Boilup lb/h | Column ht ft | Annualized cost $/yr | Above optimum | NPW $MM @15% (case C) |
|---|---|---|---|---|---|---|
| 3 | 0.221 | 1,446 | 12.5 | 327,789 | 34.6% | 2.233 |
| 4 | 0.172 | 1,122 | 14.0 | 279,210 | 14.7% | 2.430 |
| 5 | 0.148 | 968 | 15.5 | 258,698 | 6.2% | 2.512 |
| 6 | 0.135 | 880 | 17.0 | 249,137 | 2.3% | 2.548 |
| 7 | 0.126 | 825 | 18.5 | 244,868 | 0.6% | 2.564 |
| 8 | 0.120 | 787 | 20.0 | 243,520 | 0.0% | 2.567 |
| 9 | 0.116 | 760 | 21.5 | 243,938 | 0.2% | 2.563 |
| 10 | 0.113 | 739 | 23.0 | 245,497 | 0.8% | 2.554 |
| 11 | 0.111 | 724 | 24.5 | 247,832 | 1.8% | 2.542 |
| 12 | 0.109 | 712 | 26.0 | 250,714 | 3.0% | 2.528 |
| 13 | 0.107 | 702 | 27.5 | 253,996 | 4.3% | 2.512 |
| 14 | 0.106 | 694 | 29.0 | 257,577 | 5.8% | 2.495 |
| 15 | 0.105 | 687 | 30.5 | 261,387 | 7.3% | 2.477 |


The optimum is 8 stages. NPW at the worst design tried (3 stages) is 13.0% below the optimum, and designs from 6 to 12 stages are within 1.5%. The optimum is flat, so the economics are not sensitive to the distillation design, and no design near the optimum comes close to the 25-40% NPW penalty the client calls unacceptable.
- **Capacity optimization:** NPW against capacity (Section 17) is market limited, not process limited.
- **Alternatives rejected:** vapor recompression (about $35k/yr of steam to save), atmospheric distillation (heat damage), and no aroma recovery (flavor loss).

---

## 19. Engineering Calculations

1. **Feed basis.** 200,000 BBL/yr / 8,000 h = 25 BBL/h x 263 lb/BBL = 6,575 lb/h (F). Ethanol = 4.5 vol% = 3.6 wt% -> 236.7 lb/h.
2. **K-value of ethanol in dilute aqueous solution at 115 F.** Antoine: log10 P(mmHg) = 8.2133 - 1652.05/(231.48 + T C); at 46 C Psat = 182 mmHg. At 1.65 psia (85 mmHg) and an assumed infinite-dilution activity coefficient of 4.5 (conservative), K = 4.5 x 182/85 = 9.6.
3. **Stripping (Kremser).** Fraction of ethanol remaining = (S-1)/(S^(N+1) - 1), with S = K x V/L. For the design target of 5.8% remaining in the stripper bottoms (so that the product, after the aroma cut returns 2.7 lb/h of ethanol, is below 0.5 vol%), N = 8 gives S = 1.16, so V/L = 0.120. Stripper feed (stream 6) is 6,532 lb/h, so boilup V = 787 lb/h.
4. **Product ethanol.** 13.6 lb/h in stream 9 + 2.7 lb/h in the aroma cut = about 16.3 lb/h in 6,575 lb/h = 0.25 wt% = 0.31 vol% (vol% = 1.27 x wt%).
5. **Column diameter.** Vapor density at 1.55 psia and 112 F = PM/RT = 1.55 x 18.5 / (10.73 x 572) = 0.0047 lb/ft3. Vapor flow = 787 lb/h / 0.0047 / 3600 = 47 ft3/s. At 12 ft/s superficial velocity, the minimum diameter is 2.2 ft; use 2.5 ft ID (about 9.5 ft/s).
6. **Heat duties.** Reboiler = 787 lb/h x 1,030 Btu/lb = 0.81 MMBtu/h, i.e. 874 lb/h of 5 psig steam including feed trim. Feed heating 38 -> 105 F = 0.42 MMBtu/h; recovered from product = 0.39 MMBtu/h; steam trim = 0.028 MMBtu/h.
7. **Exchanger areas.** E-101: 138 ft2 (U = 250). E-102: 29 ft2 (U = 250, steam 227 F). E-103: 380 ft2 (U = 150, cooling water 85 -> 100 F, condensing at 108 F).
8. **Cooling water.** 0.81 MMBtu/h / (15 F x 8.34) = 108 GPM.
9. **Refrigeration.** Aroma condenser and reflux 0.11 MMBtu/h + product chilling 0.07 MMBtu/h = 180k Btu/h = 15 tons -> 18 kW at 1.2 kW/ton.
10. **Vacuum.** CO2 26 lb/h + 5 lb/h assumed air in-leakage (Gomez-type allowance, not verified) = 75 ACFM at 1.0 psia, 35 F; use a 10 hp liquid-ring pump.
11. **Byproduct BOD.** 220 lb/h ethanol x 1.0 lb BOD5/lb = 220 lb BOD5/h; at $0.05/lb and 8,000 h = $88,134/yr.

---

## 20. Computer Programs

Files in `model/` (Python 3, standard library only):

- `na_econ.py`: IRR solver, 7-year MACRS table, advertising schedule, tax rate (first-cut model, kept for reference).
- `design.py`: shortcut material and energy balance, stage optimization, equipment list, Method C capital, Table 27 operating cost, cash flow and required-capacity solver.
- `report.py` + `report_template.md`: generate every table, the PFD and the plot in this report.

**Model.** Stream compositions are set by specified splits (aroma cut = 0.25% of feed, 85% of volatiles, 2.7 lb/h ethanol; stripper bottoms = 5.8% of the ethanol fed). Stripper boilup comes from the Kremser equation for the chosen number of stages. Duties use latent heat 1,030 Btu/lb. Equipment costs are lump-sum assumptions scaled with the 0.6 rule. Capital = delivered equipment x 1.05 freight x inflation x Method C factors. IRR uses bisection on the year-0 to year-10 net cash flow.

**Nomenclature.** F feed, lb/h; V boilup, lb/h; K ethanol K-value; S = K V/L stripping factor; N theoretical stages; Q capacity, BBL/yr; FCI fixed capital; WC working capital; TCI = FCI + WC; NPW net present worth; IRR internal rate of return; OL operating labor.

---

## 21. Computer Process Simulation

A commercial simulator was not available, so there is no ASPEN/HYSIM/PRO-II run. The "simulation" is the shortcut model above. Input is in `sim_input.txt`; output (stream table, utility streams, stage optimization, duties) is in `sim_output.txt` and in Sections 10 and 18. The stream numbers in the stream table equal those on the PFD (`pfd.svg`); the model flowsheet is the PFD itself.

**Limits of the shortcut model:** no rigorous VLE for the ethanol-water-ester system; no tray hydraulics; ethanol K-value and splits are assumed; pump and exchanger pressure drops are not modeled. A rigorous simulation should replace it before final design, and the equipment sizes above would then be updated. The economics are not sensitive to the distillation design (Section 18), so we expect conclusions to hold.
