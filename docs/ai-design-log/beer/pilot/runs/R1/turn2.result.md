I ran a preliminary model, and its main result is that NA beer only pays if it sells above the Prairie Premium (PG) netback. The numbers rest on my own placeholder inputs, and I didn't save the script because writing files needs your approval. The model ran inline, so it exists only in this session.

## Key assumptions
- **Margin logic:** NA earns PG's $5/bbl plus any premium. The $5/bbl opportunity cost then cancels the $5, so each NA bbl adds only the premium, less processing costs.
- **Feed and product:** Feed is 4.6 vol% beer. A 99% yield after water add-back is assumed. Ethanol is credited at $0.60/gal.
- **Operations:** One added operator position (4 operators at $20/h). Steam is $4/MMBtu, power $0.05/kWh and refrigeration $2/MMBtu.
- **Capital:** Equipment is sized at 100,000 bbl/yr and scaled with the 0.6 rule. It uses a Method C factor of 3.2, 5% freight, 2.5%/yr escalation for 4 years, and working capital at 15% of fixed capital.
- **Cash flow:** 7-year MACRS depreciation, a 10-year life, a 40% tax rate, and the extraordinary advertising in years 1–4.

## Results
- **Design:**
  - The vacuum column has about 12 stages, a reflux ratio of about 0.9, and a cross-exchanger approach of 5–10 °F.
  - Utilities are about $0.34/bbl.
  - Delivered equipment is about $285k at 100k bbl/yr.
- **Fixed capital:**

| Capacity (bbl/yr) | Fixed capital |
|---|---|
| 100k | $1.1MM |
| 400k | $2.4MM |
| 800k | $3.7MM |

- **Margin before capital at 400k bbl/yr:** −$1.63/bbl at equal netback, +$1.37 at a $3 premium, and +$3.37 at a $5 premium.
- **Equal netback loses money at any capacity.** The advertising costs and fixed operating costs are never covered.

**Capacity (bbl/yr) needed for NPW = 0:**

| Required IRR | $3 premium | $4 premium | $5 premium |
|---|---|---|---|
| 12% | 500k | 308k | 217k |
| 14% | 551k | 335k | 234k |
| 16% | 607k | 364k | 252k |
| 18% | 669k | 396k | 271k |
| 20% | 738k | 431k | 293k |

## Conclusions
1. The premium is the main lever. At $5/bbl the project works at about 220–290k bbl/yr across the 12–20% IRR range. At $3/bbl it needs 500–740k bbl/yr, which may exceed what the market or the brewery can support.
2. Capital is small, at about $1–4MM. The economics are driven by the premium and by the fixed advertising and labor costs, not by equipment cost.
3. The design optimum is flat. NPW changes by 1% or less across reasonable approach temperatures and reflux ratios. My optimizer used a rough annualized-cost proxy and hit the lower bound on approach temperature. One off-optimum case actually scored better, at +1.2%. So I can't yet claim a rigorous optimum or show that designs 25–40% off the NPW optimum are worse. That needs a real simulator (ASPEN, HYSIM or PRO-II) and the actual Peters & Timmerhaus cost charts.

## Next steps
- Check the actual PG netback and the distributor's NA vs. regular prices, since the premium decides the project.
- Replace my labor, utility and capital factors with the real Table 23, 26 and 27 values.
- Check market size and brewery volume against the required capacity.

I can save the model as a script if you approve file writes in the working directory. I can also draft the report sections from these results.