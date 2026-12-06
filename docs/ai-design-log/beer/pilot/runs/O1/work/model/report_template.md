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

Gulf Brewing asked whether it can make and sell non-alcoholic (NA) beer at a profit. We defined a plant that takes finished beer from the brewery, removes the alcohol by two-stage **vacuum distillation** at 100-115 F (no heat damage, no oxygen contact), puts the volatile aroma compounds back, restores volume with deaerated water, and returns NA beer at **{prod_vol} vol% ethanol** (spec < 0.5%). About **{vol_ret}%** of the aroma volatiles stay in the product.

**Design:** 200,000 BBL/yr (25 BBL/h, 8,000 h/yr). Total capital investment is **{tci}** (fixed capital {fci}, working capital {wc}). Operating cost is **{ox}/yr (${oxb}/BBL)**, excluding depreciation and the four years of extraordinary advertising.

**Economics.** The brewery is sold out, so every NA barrel displaces a Prairie Premium barrel and costs $5.00/BBL of lost profit. That fact decides the project:

- **At equal netback the project loses money at any capacity.** A $3-5/BBL NA premium does not rescue it, because the $5 opportunity cost cancels it.
- **The project works because NA beer under 0.5% alcohol is, as we understand it, not subject to the $18/BBL federal beer excise tax (to be confirmed with the regulator).** If NA beer sells at the same shelf price as Prairie Premium, the brewery keeps that tax. With that saving and no premium, the 200,000 BBL/yr plant earns an **IRR of {irrC}** and NPW of {npwC12} / {npwC15} / {npwC20} $MM at 12% / 15% / 20%. With a $4/BBL premium on top, IRR is **{irrD}**.
- **Minimum capacity** for a 12% to 20% IRR is about {reqC12} to {reqC20} BBL/yr (excise saved, no premium) or {reqD12} to {reqD20} BBL/yr (with a $4 premium); see Section 17.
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

- Fixed capital {fci}; working capital {wc}; total capital {tci}.
- Operating cost {ox}/yr (${oxb}/BBL). Utilities {util_total}/yr.
- IRR {irrC} with excise saved, no premium (case C); {irrD} with a $4/BBL premium (case D).
- At equal netback, with or without the premium, no capacity earns a positive return.

---

## 6. Conclusions (in decreasing order of significance)

1. **The project is only viable if NA beer avoids the $18/BBL federal excise tax and is sold at the same shelf price as Prairie Premium.** At equal after-tax netback, the $5/BBL opportunity cost, processing cost and advertising make every capacity unprofitable. A $3-5 premium alone also fails.
2. **With the tax saving, a two-column vacuum plant at 200,000 BBL/yr earns {irrC} IRR (no premium) or {irrD} (with $4/BBL premium)**, well above the 12-20% range. IRR stays above 20% unless capital rises by about {cap20}x, and above 12% unless it rises by about {cap12}x (Section 17).
3. **The project is scale sensitive.** Fixed costs (labor, advertising) dominate below 75,000 BBL/yr. Break-even for 12% IRR is about {reqC12} BBL/yr ({reqD12} with a $4 premium).
4. **Process economics are not sensitive to the distillation design.** Stage count within 7 to 10 stages is within about 1% of the optimum annualized cost. Utilities are only about {util_total}/yr.
5. **Product quality is protected** by operating at 100-115 F and 1-1.65 psia, with no O2 contact and aroma recombination.
6. **The ethanol byproduct (stream 8, about 21 wt% ethanol) is a disposal item**, costing about {bodcost}/yr in wastewater charges at an assumed $0.05/lb BOD5.

---

## 7. Recommendations

1. **Business:** proceed to the next phase at 200,000 BBL/yr, but first obtain written confirmation from Gulf management (a) that the excise tax saving accrues to the brewery and (b) the annual NA volume Sales can place. If only equal after-tax netback is available, **do not proceed**.
2. **Product quality:** run a bench or pilot dealcoholization with a sensory panel before capital release. Specify dissolved O2 below 0.05 ppm on stream 12, a CO2/N2 blanket on every beer-wet vessel, an on-line ethanol analyzer alarm at 0.4 vol% and recarbonation downstream in packaging.
3. **Cost verification:** replace the assumed equipment prices with quotes or the Peters & Timmerhaus charts (Figs. 15-15, 16-28, 14-40), and rerun the balance in HYSIM/ASPEN with an ethanol-water-ester activity model.
4. **Potential improvements:** sell or blend the 21% ethanol stream instead of treating it (up to {bodcost}/yr); consider raising capacity if Sales supports it; confirm regulatory classification of NA product with the federal alcohol authority before design freeze.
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

{stream_md}

Utility streams:

{util_md}

Check: ethanol in stream 1 = {e_in} lb/h; out in stream 15 = {e_out} lb/h and in stream 8 = {e_byp} lb/h (the rest leaves with the aroma cut and vent). Product stream 15 is {prod_wt} wt% = {prod_vol} vol% ethanol.

---

## 11. Process Description

**Feed and heat recovery.** Bright beer (stream 1, 6,575 lb/h) is pumped by P-101 from surge tank T-103 through plate exchanger E-101, which uses the hot stripped beer (stream 9) to heat it from 38 F to about 98 F; a small steam trim ({trim} MMBtu/h) brings it to 105 F (stream 2). The exchanger is the main energy saver in the plant: it recovers {pcool} MMBtu/h.

**Aroma recovery (C-101).** The beer flashes into a packed column at 1.0 psia. Dissolved CO2 and the very volatile esters and higher alcohols go overhead. Partial condensation in E-104 (glycol) returns the aroma compounds as a small liquid cut (stream 4, about 16 lb/h, containing 85% of the volatiles and little ethanol). The CO2 leaves as a vent (stream 5) to the vacuum system. The beer leaves at the bottom (stream 6) with the aroma compounds mostly gone and nearly all of its ethanol.

**Dealcoholization (C-102).** P-102 pumps stream 6 to the stripper (1.55-1.65 psia, 112-115 F, {N} theoretical stages, about {V} lb/h boilup). Reboiler E-102 is a falling-film unit with short residence time to avoid heat damage. Ethanol and water vapor go overhead (stream 7) and are condensed in E-103 with cooling water (stream 8, about 21 wt% ethanol) to tank T-104. The stripped beer (stream 9) holds about 0.24 wt% ethanol.

**Recombination.** Stripped beer is cooled in E-101 (stream 10), blended in T-101 with deaerated dilution water from D-101 (stream 12) and the aroma cut (stream 13). Dilution water restores the volume and extract concentration of the original beer. E-105 chills the blend to 36 F (stream 15) for carbonation and packaging.

**Purpose of each unit:** P-101..P-108 move beer; E-101 recovers heat; C-101 recovers aroma; C-102 removes ethanol; E-102 provides heat; E-103 condenses overhead; E-104 captures aroma/vent condensables; D-101 removes O2 from dilution water; T-101..T-104 provide surge, blending and aroma/byproduct storage; E-105 chills product; R-101 supplies glycol; VP-101 holds vacuum; A-101 checks ethanol and O2.

---

## 12. Safety and Environmental

- **Fire:** ethanol vapor is flammable. Stream 8 (21 wt% ethanol) has a flash point near 95 F (to be verified). Equipment is grounded; the byproduct tank and VP-101 exhaust vent through flame arrestors; the equipment area is classified Class I Div 2 electrical. Under vacuum there is no air in the vapor space, but air leakage is possible during upsets; an N2 purge is provided for startup and shutdown.
- **Vacuum and CO2:** CO2 (about 26 lb/h) is vented to a safe location. CO2 is an asphyxiant in enclosed spaces, so ventilate the equipment room and monitor it.
- **Pressure/vacuum:** all columns are rated for full vacuum; vacuum breaks use N2 or CO2, not air.
- **Steam, glycol:** standard insulation and relief protection; glycol is propylene glycol (food grade).
- **Air emissions:** the only continuous vent is stream 16 (CO2 plus trace ethanol from the vent condenser at 35 F). Estimated ethanol loss is under 0.2 lb/h (assumed, based on saturation at 35 F over the byproduct); confirm with the state air agency.
- **Wastewater:** stream 8 carries about {bodh} lb/h of ethanol (about {bodh} lb BOD5/h). The brewery's wastewater plant must be checked for this extra load. Alternative: sell the stream to an alcohol recoverer.
- **Regulatory:** the plant processes alcohol under federal bond; the in-bond status of the NA product and the 0.5% alcohol limit should be confirmed with the regulatory agency.
- **Food safety:** sanitary design, CIP, 316 SS, no dead legs.

---

## 13. Utility Summary

{util_use_md}

Total utilities {util_total}/yr, about ${utilbbl}/BBL. The condenser E-103 uses cooling water rather than glycol, since the 108 F condensing temperature allows it; glycol is only for the small aroma/vent and product chilling loads.

---

## 14. Operating Cost Summary

Categories follow Peters & Timmerhaus (4th ed.) Tables 26-27 as specified in the problem statement. Raw material (feed beer) is the existing brewery product and is not charged. Depreciation and the extraordinary advertising appear in the cash flow.

{opx_md}

**Note:** Distribution and selling costs are assumed equal to those of regular beer (premise 3 of the client memo). Patents and royalties are zero, since the process is conventional and no vendor technology is used.

---

## 15. Equipment Information Summary

{equip_md}

---

## 16. Capital Estimate

Method C (percentage of delivered equipment) for a fluids-processing plant. Because the plant is an addition at an existing brewery, buildings, yard improvements and service facilities are reduced and land is omitted. Equipment prices are assumed, scaled with the 0.6 rule for other capacities, plus 5% freight, inflated 2.5%/yr to 1/1/99.

{cap_md_eq}

{cap_fac}

---

## 17. Economic Analysis

**Method.** Cash flow follows the form of Peters & Timmerhaus Table 2: capital at t = 0, 10 operating years, 7-year MACRS, 40% tax, working capital recovered in year 10, costs not inflated after 1/1/99. The *net margin* per BBL is the sum of: NA premium over Prairie Premium (if any) + federal excise tax avoided ($18) - Prairie Premium income given up ($5). Operating cost, extraordinary advertising and depreciation are then deducted.

**Cases.**
- A. Equal netback, no premium: net margin -$5.00/BBL.
- B. Equal netback plus $4 premium: -$1.00/BBL.
- C. Excise avoided, no premium: +$13.00/BBL.
- D. Excise avoided plus $4 premium: +$17.00/BBL.

**IRR versus capacity**

{cap_md}

Cases A and B never earn a positive return (n/a = no positive return).

**Required capacity versus IRR** (see also `capacity_vs_irr.svg`)

{req_md}

**NPW** (discounted from 1/1/99)

{npw_md}

**Cash flow, case C, 200,000 BBL/yr** (\* net margin = excise avoided minus opportunity cost, $13.00 x 200,000 BBL)

{cf_md}

**Break-even margin.** At 200,000 BBL/yr, a 12% IRR needs a net margin of ${be12}/BBL (gross uplift ${be12g}/BBL over the $5 opportunity cost); 20% needs ${be20}/BBL (gross ${be20g}). The $18 excise saving covers this; a $3-5 premium alone does not.

**Sensitivity**

{sens_md}

**Payback** (case C, 200,000 BBL/yr) occurs in year {payback}.

**Choice of capacity.** With the 0.6 rule for capital, NPW rises monotonically with capacity, so the economic optimum is the largest volume the market absorbs. We recommend 200,000 BBL/yr, which clears the 20% hurdle with a margin, but note that a $3/BBL drop in net margin brings IRR to about 20%. At 100,000 BBL/yr the IRR is {rec_irrC100}: it clears 12% but not 20%, and is less robust to cost overruns.

---

## 18. Innovation and Optimization

- **Aroma-recovery column** keeps the volatiles in the beer, as required, for a small capital cost (about $60k delivered before installation factors).
- **Feed/product heat recovery (E-101)** recovers {pcool} MMBtu/h, so only {trim} MMBtu/h of steam trim is needed on the feed side.
- **Cooling water for the main condenser:** stripper overhead condenses at about 108 F, so glycol is needed only for a 15-ton load.
- **Stage optimization.** Annualized cost (25% capital charge on installed cost plus utilities) against theoretical stages:

{st_md}

The optimum is {N} stages. NPW at the worst design tried (3 stages) is {sp}% below the optimum, and designs from 6 to 12 stages are within 1.5%. The optimum is flat, so the economics are not sensitive to the distillation design, and no design near the optimum comes close to the 25-40% NPW penalty the client calls unacceptable.
- **Capacity optimization:** NPW against capacity (Section 17) is market limited, not process limited.
- **Alternatives rejected:** vapor recompression (about $35k/yr of steam to save), atmospheric distillation (heat damage), and no aroma recovery (flavor loss).

---

## 19. Engineering Calculations

1. **Feed basis.** 200,000 BBL/yr / 8,000 h = 25 BBL/h x 263 lb/BBL = 6,575 lb/h (F). Ethanol = 4.5 vol% = 3.6 wt% -> {e_in} lb/h.
2. **K-value of ethanol in dilute aqueous solution at 115 F.** Antoine: log10 P(mmHg) = 8.2133 - 1652.05/(231.48 + T C); at 46 C Psat = 182 mmHg. At 1.65 psia (85 mmHg) and an assumed infinite-dilution activity coefficient of 4.5 (conservative), K = 4.5 x 182/85 = 9.6.
3. **Stripping (Kremser).** Fraction of ethanol remaining = (S-1)/(S^(N+1) - 1), with S = K x V/L. For the design target of 5.8% remaining in the stripper bottoms (so that the product, after the aroma cut returns 2.7 lb/h of ethanol, is below 0.5 vol%), N = {N} gives S = {S}, so V/L = {VF}. Stripper feed (stream 6) is {F6} lb/h, so boilup V = {V} lb/h.
4. **Product ethanol.** 13.6 lb/h in stream 9 + 2.7 lb/h in the aroma cut = about 16.3 lb/h in 6,575 lb/h = {prod_wt} wt% = {prod_vol} vol% (vol% = 1.27 x wt%).
5. **Column diameter.** Vapor density at 1.55 psia and 112 F = PM/RT = 1.55 x 18.5 / (10.73 x 572) = {rho_v} lb/ft3. Vapor flow = {V} lb/h / {rho_v} / 3600 = {acfs} ft3/s. At 12 ft/s superficial velocity, the minimum diameter is {Dmin} ft; use 2.5 ft ID (about 9.5 ft/s).
6. **Heat duties.** Reboiler = {V} lb/h x 1,030 Btu/lb = {reb} MMBtu/h, i.e. {steam} lb/h of 5 psig steam including feed trim. Feed heating 38 -> 105 F = {prehe} MMBtu/h; recovered from product = {pcool} MMBtu/h; steam trim = {trim} MMBtu/h.
7. **Exchanger areas.** E-101: {A101} ft2 (U = 250). E-102: {A102} ft2 (U = 250, steam 227 F). E-103: {A103} ft2 (U = 150, cooling water 85 -> 100 F, condensing at 108 F).
8. **Cooling water.** {reb} MMBtu/h / (15 F x 8.34) = {cwgpm} GPM.
9. **Refrigeration.** Aroma condenser and reflux 0.11 MMBtu/h + product chilling 0.07 MMBtu/h = {gly}k Btu/h = {tons} tons -> {kwr} kW at 1.2 kW/ton.
10. **Vacuum.** CO2 26 lb/h + 5 lb/h assumed air in-leakage (Gomez-type allowance, not verified) = {vac_acfm} ACFM at 1.0 psia, 35 F; use a 10 hp liquid-ring pump.
11. **Byproduct BOD.** {bodh} lb/h ethanol x 1.0 lb BOD5/lb = {bodh} lb BOD5/h; at $0.05/lb and 8,000 h = {bodcost}/yr.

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
