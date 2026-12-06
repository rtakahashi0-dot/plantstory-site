# Generates all deliverables into ../deliverables. Run: python3 -I report.py
import os
import sys
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import design as D
from na_econ import irr

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "deliverables")
os.makedirs(OUT, exist_ok=True)

mb = D.mass_balance()
Q = D.BASE_Q
st = mb["st"]
du = D.duties(mb)
cs = D.column_sizes(mb)
eq = D.equipment(mb)
pe, fci, wc = D.capital(mb)
ox, items, parts, bod = D.opex(mb, Q, fci)
MC, MD = 13.0, 17.0          # net $/BBL: excise avoided - opp. cost (+ $4 premium)


def f0(x):
    return f"{x:,.0f}"


def f1(x):
    return f"{x:,.1f}"


def money(x):
    return f"${x:,.0f}"


# ---------------------------------------------------------------- stream table
hdr = ["Stream", "Description"] + D.COMPS + ["Total lb/h", "T F", "P psia", "Flow"]
desc = {1: "Beer feed from brewery", 2: "Preheated beer to C-101", 3: "C-101 overhead vapor (net)",
        4: "Aroma cut condensate", 5: "Vent: CO2 + trace to VP-101",
        6: "C-101 bottoms / C-102 feed", 7: "C-102 overhead vapor", 8: "Ethanol-water byproduct",
        9: "C-102 bottoms (stripped beer)", 10: "Stripped beer, cooled", 11: "Raw dilution water",
        12: "Deaerated dilution water", 13: "Aroma cut to blend", 14: "Blended NA beer",
        15: "NA beer product to packaging"}
vapor = {3, 5, 7}
rows = []
for n in range(1, 16):
    c, T, P = st[n]
    flow = (f"{D.cfm(c, T, P):,.0f} CFM" if n in vapor else f"{D.gpm(c):,.2f} GPM")
    rows.append([n, desc[n]] + [f1(x) for x in c] + [f1(D.tot(c)), T, P, flow])
dv = D.duties(mb)
util_rows = [
    (16, "Vacuum system exhaust (CO2 + trace)", f1(D.tot(st[5][0])) + " lb/h"),
    (17, "Steam, 5 psig (E-102 + E-101 trim)", f1(dv["steam_lb_h"]) + " lb/h"),
    (18, "Steam condensate", f1(dv["steam_lb_h"]) + " lb/h"),
    (19, "Cooling water supply 85 F", f"{dv['cw_gpm']:,.0f} GPM"),
    (20, "Cooling water return 100 F", f"{dv['cw_gpm']:,.0f} GPM"),
    (21, "Glycol supply 25 F", f"{dv['glycol']/ (15*0.9*8.6)/60:,.1f} GPM (15 F rise, {dv['glycol_tons']:.0f} tons)"),
    (22, "Glycol return 40 F", "same"),
]


def md_table(h, r):
    s = "| " + " | ".join(str(x) for x in h) + " |\n|" + "---|" * len(h) + "\n"
    for row in r:
        s += "| " + " | ".join(str(x) for x in row) + " |\n"
    return s


stream_md = md_table(hdr, rows)
util_md = md_table(["Stream", "Description", "Rate"], util_rows)
with open(os.path.join(OUT, "stream_table.csv"), "w") as fh:
    fh.write(",".join(hdr) + "\n")
    for r in rows:
        fh.write(",".join('"%s"' % x if "," in str(x) else str(x) for x in r) + "\n")

# ---------------------------------------------------------------- economics
cf, crow, fci_, wc_, ox_ = D.cashflow(mb, Q, MC, detail=True)
cfD = D.cashflow(mb, Q, MD)
rates = (.12, .15, .20)
qs = [25e3, 50e3, 75e3, 100e3, 150e3, 200e3, 300e3, 400e3]


def irr_s(c):
    r = irr(c)
    return "n/a" if r is None or r < -0.5 else f"{r*100:.1f}%"


cap_rows = []
for lab, m in [("A. Equal netback (margin -$5.00)", -5.0),
               ("B. Equal netback + $4 premium (-$1.00)", -1.0),
               ("C. Excise avoided, no premium (+$13.00)", MC),
               ("D. Excise avoided + $4 premium (+$17.00)", MD)]:
    cap_rows.append([lab] + [irr_s(D.cashflow(mb, q, m)) for q in qs])
cap_md = md_table(["Case"] + [f"{q/1e3:.0f}k" for q in qs], cap_rows)

req_rows = []
for t in (.12, .14, .16, .18, .20):
    req_rows.append([f"{t*100:.0f}%", f0(D.req_capacity(mb, MC, t)), f0(D.req_capacity(mb, MD, t))])
req_md = md_table(["Required IRR", "Min capacity, case C (BBL/yr)", "Min capacity, case D (BBL/yr)"], req_rows)

npw_rows = []
for q in (100e3, 200e3, 300e3, 400e3):
    for lab, m in (("C", MC), ("D", MD)):
        c = D.cashflow(mb, q, m)
        npw_rows.append([f"{q/1e3:.0f}k", lab, irr_s(c)] + [f"{D.npw(c, r)/1e6:.2f}" for r in rates])
npw_md = md_table(["Capacity (BBL/yr)", "Case", "IRR", "NPW $MM @12%", "@15%", "@20%"], npw_rows)

cf_rows = [["0 (1/1/99)", "", "", "", "", "", "", f0(cf[0]), f0(cf[0])]]
cum = cf[0]
for r in crow:
    cum += r["ncf"]
    cf_rows.append([r["y"], f0(r["gross"]), f0(r["opex"]), f0(r["adv"]), f0(r["dep"]),
                    f0(r["ebt"]), f0(r["tax"]), f0(r["ncf"]), f0(cum)])
cf_md = md_table(["Year", "Net margin*", "Operating cost", "Extraord. advertising", "Depreciation",
                  "Taxable income", "Tax @40%", "Net cash flow (incl. WC recovery yr 10)", "Cumulative"], cf_rows)

# breakeven margin at 200k
def be_margin(t):
    lo, hi = -5.0, 60.0
    for _ in range(60):
        mid = (lo + hi) / 2
        r = irr(D.cashflow(mb, Q, mid))
        lo, hi = (mid, hi) if (r is None or r < t) else (lo, mid)
    return hi


be12, be20 = be_margin(.12), be_margin(.20)

def cap_mult(t):
    lo, hi = 0.5, 6.0
    for _ in range(60):
        mid = (lo + hi) / 2
        r = irr(D.cashflow(mb, Q, MC, scale=mid))
        lo, hi = (mid, hi) if (r is not None and r > t) else (lo, mid)
    return lo


# sensitivity (case C, 200k)
sens = []
base_irr = irr(D.cashflow(mb, Q, MC))
for lab, kw in [("Base case C", {}), ("Capital x1.5", dict(scale=1.5)), ("Capital x2", dict(scale=2.0)),
                ("Capital x3", dict(scale=3.0)), ("Utilities x2", dict(util_scale=2.0))]:
    c = D.cashflow(mb, Q, MC, **kw)
    sens.append([lab, irr_s(c), f"{D.npw(c, .15)/1e6:.2f}"])
for lab, m in [("Net margin -$3/BBL (e.g. $15 excise)", MC - 3), ("Net margin -$6/BBL (e.g. $12 tax)", MC - 6),
               ("Opportunity cost doubled ($10/BBL)", MC - 5)]:
    c = D.cashflow(mb, Q, m)
    sens.append([lab, irr_s(c), f"{D.npw(c, .15)/1e6:.2f}"])
sens_md = md_table(["Sensitivity (200k BBL/yr, case C)", "IRR", "NPW $MM @15%"], sens)

# stage optimization NPW table
st_rows = []
npw_by_N = {}
for r in mb["rows"]:
    m2 = D.mass_balance(N=r["N"])
    c = D.cashflow(m2, Q, MC)
    npw_by_N[r["N"]] = D.npw(c, .15)
for r in mb["rows"]:
    st_rows.append([r["N"], f"{r['VF']:.3f}", f0(r["V"]), f"{r['H']:.1f}", f0(r["ann"]),
                    f"{r['pct']:.1f}%", f"{npw_by_N[r['N']]/1e6:.3f}"])
st_md = md_table(["Theor. stages N", "Boilup/feed", "Boilup lb/h", "Column ht ft",
                  "Annualized cost $/yr", "Above optimum", "NPW $MM @15% (case C)"], st_rows)
npw_opt = npw_by_N[mb["N"]]
npw_worst = min(npw_by_N.values())

# ---------------------------------------------------------------- equipment sizes
V = mb["V"]
Dcol = 2.5
A101 = du["product_cool"] / (250 * ((115 - 98) - (45 - 38)) * 1.0 * (1 / math.log((115 - 98) / (45 - 38))))
A102 = du["reboiler"] / (250 * (227 - 115))
lm3 = ((108 - 85) - (108 - 100)) / math.log((108 - 85) / (108 - 100))
A103 = du["condenser_cw"] / (150 * lm3)
F = mb["F"]
vac_moles = D.tot(st[5][0]) / 40.0 + 5.0 / 29.0
vac_acfm = vac_moles * 379.5 * (495 / 520) * 14.7 / 1.0 / 60
equip_rows = [
    ["P-101", "Feed pump", f"{D.gpm(st[1][0]):.1f} GPM, 40 psi", "38 F, 30 psia", "SS sanitary centrifugal, 3 hp"],
    ["E-101", "Feed/product exchanger", f"{A101:.0f} ft2 plate, {du['product_cool']/1e6:.2f} MMBtu/h", "115->45 F hot, 38->98 F cold", "316 SS plate-and-frame; steam trim 0.03 MMBtu/h"],
    ["C-101", "Aroma recovery column", "1.5 ft ID x 18 ft, 4 stages + rectifier", "100-105 F, 1.0 psia", "Structured SS packing; cut 16 lb/h"],
    ["E-104", "Aroma/vent condenser", "35 ft2, 0.10 MMBtu/h", "35-45 F, 1.0 psia", "Glycol"],
    ["P-102", "C-101 bottoms pump", f"{D.gpm(st[6][0]):.1f} GPM", "105 F", "SS sanitary centrifugal"],
    ["C-102", "Dealcoholization stripper", f"{Dcol} ft ID x {cs['H']+6:.0f} ft overall, {mb['N']} theor. stages ({1.5*mb['N']:.0f} ft packing)",
     "112-115 F, 1.55-1.65 psia", "304/316 SS, structured packing; ~9.5 ft/s superficial velocity"],
    ["E-102", "Reboiler", f"{A102:.0f} ft2 falling film, {du['reboiler']/1e6:.2f} MMBtu/h", "227 F steam / 115 F", "Low residence time, SS"],
    ["E-103", "Main condenser", f"{A103:.0f} ft2, {du['condenser_cw']/1e6:.2f} MMBtu/h", "108 F; CW 85->100 F", "SS shell and tube, {:.0f} GPM CW".format(du['cw_gpm'])],
    ["P-103", "Stripped-beer pump", f"{D.gpm(st[9][0]):.1f} GPM", "115 F", "SS sanitary centrifugal"],
    ["P-104", "Byproduct pump", f"{D.gpm(st[8][0]):.1f} GPM", "100 F", "SS"],
    ["D-101", "Dilution water deaerator", f"{D.gpm(st[11][0]):.1f} GPM, <0.05 ppm O2", "60->40 F", "Vacuum/N2 stripped, SS"],
    ["T-101", "Blend tank", "300 gal (30 min residence)", "47 F", "SS, CO2 blanket"],
    ["T-102", "Aroma cut tank", "100 gal", "45 F", "SS, N2 blanket"],
    ["T-103", "Beer surge tank", "300 gal", "38 F", "SS, CO2 blanket"],
    ["T-104", "Byproduct tank", "6,000 gal (8 h)", "100 F", "SS or CS, vented to flame arrestor"],
    ["E-105", "Product trim chiller", "25 ft2, 0.07 MMBtu/h", "47->36 F", "Glycol"],
    ["R-101", "Glycol refrigeration package", f"{du['glycol_tons']:.0f} tons, {du['kw_refrig']:.0f} kW", "25 F supply", "Packaged unit"],
    ["VP-101", "Vacuum system", f"{vac_acfm:.0f} ACFM at 1.0 psia, 10 hp", "35 F inlet", "Liquid ring, seal-water cooler"],
    ["A-101", "On-line ethanol analyzer + O2 meter", "Stream 15", "36 F", "Alarm > 0.4 vol%"],
]
equip_md = md_table(["Tag", "Service", "Size / duty", "Conditions", "Notes"], equip_rows)

# capital table
cap_items = [(k, v * 1.05 * D.INFL) for k, v in eq.items()]
cap_md_eq = md_table(["Equipment (1/1/99 $, incl. 5% freight)", "Delivered cost"],
                     [[k, money(v)] for k, v in cap_items] + [["**Total delivered equipment**", f"**{money(pe)}**"]])
fnames = dict(install="Installation", instr="Instrumentation & controls", pipe="Piping", elec="Electrical",
              bldg="Buildings (brownfield add-on)", yard="Yard improvements", serv="Service facilities",
              eng="Engineering & supervision", constr="Construction expense", fee="Contractor's fee",
              cont="Contingency")
cap_fac = md_table(["Method C item (fluids processing)", "% of delivered equip.", "$"],
                   [["Delivered equipment", "100", money(pe)]] +
                   [[fnames[k], f"{v*100:.0f}", money(pe * v)] for k, v in D.FACT.items()] +
                   [["**Fixed capital investment**", f"{D.FCI_F*100:.0f}", f"**{money(fci)}**"],
                    ["Working capital (15% of TCI)", "", money(wc)],
                    ["**Total capital investment**", "", f"**{money(fci + wc)}**"]])

# operating cost
names = [("Operating labor (4 operators, 1 position)", items["OL"]), ("Direct supervision & clerical (17.5% OL)", items["sup"]),
         ("Utilities (see Section 13)", sum(parts.values())), ("Maintenance & repairs (3% FCI)", items["mnt"]),
         ("Operating supplies (15% of maint.)", items["supplies"]), ("Laboratory charges (15% OL)", items["lab"]),
         ("Patents & royalties", 0.0), ("Wastewater (byproduct BOD to brewery WWT)", bod),
         ("Local taxes & insurance (3% FCI)", items["taxins"]),
         ("Plant overhead (60% of OL+sup+maint.)", items["overhead"]),
         ("Administrative (15% of OL+sup+maint.)", items["admin"])]
opx_md = md_table(["Cost item", "$/yr", "$/BBL"],
                  [[n, money(v), f"{v/Q:.2f}"] for n, v in names] +
                  [["**Total (excl. depreciation, advertising)**", f"**{money(ox)}**", f"**{ox/Q:.2f}**"]])

steam_rb = du["reboiler"] / D.LAT_STM * D.HRS * D.STEAM
steam_tr = du["trim_heater"] / D.LAT_STM * D.HRS * D.STEAM
util_use = [
    ["E-102 reboiler", f"Steam {du['reboiler']/D.LAT_STM:,.0f} lb/h", money(steam_rb)],
    ["E-101 trim heating", f"Steam {du['trim_heater']/D.LAT_STM:,.0f} lb/h", money(steam_tr)],
    ["E-103 condenser", f"Cooling water {du['cw_gpm']:,.0f} GPM", money(parts["cw"])],
    ["R-101 (E-104, E-105)", f"{du['kw_refrig']:.0f} kW", money(du["kw_refrig"] * D.HRS * D.ELEC)],
    ["VP-101", f"{du['kw_vac']:.1f} kW", money(du["kw_vac"] * D.HRS * D.ELEC)],
    ["Pumps P-101..P-108", f"{du['kw_pumps']:.0f} kW", money(du["kw_pumps"] * D.HRS * D.ELEC)],
    ["CIP, sanitizer, misc.", "allowance $0.10/BBL", money(parts["cip"])],
    ["**Total utilities**", "", f"**{money(sum(parts.values()))}**"],
    ["Wastewater BOD (byproduct stream 8)", f"{du['bod_lb_h']:.0f} lb BOD5/h", money(bod)],
]
util_use_md = md_table(["User", "Quantity", "$/yr"], util_use)

# ---------------------------------------------------------------- SVG: PFD
svg = []


def box(x, y, w, h, tag, sub="", r=0):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#f4f8ff" stroke="#123" stroke-width="2"/>')
    svg.append(f'<text x="{x+w/2}" y="{y-6}" text-anchor="middle" font-size="13" font-weight="bold">{tag}</text>')
    if sub:
        svg.append(f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" font-size="10">{sub}</text>')


def pump(x, y, tag):
    svg.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="#123" stroke-width="2"/>')
    svg.append(f'<polygon points="{x-6},{y-8} {x+9},{y} {x-6},{y+8}" fill="#123"/>')
    svg.append(f'<text x="{x}" y="{y+28}" text-anchor="middle" font-size="11" font-weight="bold">{tag}</text>')


def line(pts, color="#123", dash=""):
    p = " ".join(f"{a},{b}" for a, b in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    svg.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2"{d} marker-end="url(#a)"/>')


def tag(x, y, n):
    svg.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#c20" stroke-width="1.5"/>')
    svg.append(f'<text x="{x}" y="{y+4}" text-anchor="middle" font-size="11" fill="#c20" font-weight="bold">{n}</text>')


def txt(x, y, s, size=11, anchor="start", weight="normal", fill="#000"):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}">{s}</text>')


svg.append('<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="800" font-family="Helvetica,Arial,sans-serif">')
svg.append('<defs><marker id="a" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#123"/></marker></defs>')
svg.append('<rect width="1500" height="800" fill="#fff"/>')
txt(20, 28, "PRO-D-ZINE, INC. - Non-Alcoholic Beer Plant for Gulf Brewing - Process Flow Diagram (200,000 BBL/yr)", 16, weight="bold")
txt(20, 46, "Two-column vacuum distillation with aroma recovery and recombination. Red circles = stream numbers (see stream table).", 11)
# main
line([(20, 330), (136, 330)]); tag(70, 318, 1)
pump(150, 330, "P-101")
line([(164, 330), (250, 330)])
box(250, 290, 100, 90, "E-101", "Feed / product<br/>")
svg[-1] = svg[-1]  # keep
txt(300, 345, "feed/product", 10, "middle"); txt(300, 358, "exchanger", 10, "middle")
line([(350, 330), (400, 330)]); tag(375, 318, 2)
box(400, 140, 60, 330, "C-101", "")
txt(430, 300, "AROMA", 10, "middle"); txt(430, 313, "COLUMN", 10, "middle")
# aroma overhead
line([(430, 140), (430, 90), (520, 90)]); tag(470, 78, 3)
box(520, 70, 70, 40, "E-104", "")
txt(555, 94, "condenser", 10, "middle")
line([(555, 110), (555, 190)]); tag(570, 150, 4)
box(520, 190, 70, 70, "T-102", "Aroma tank")
line([(590, 90), (1190, 90)], dash="5,3"); tag(760, 78, 5); txt(780, 70, "vent / CO2 to vacuum", 10)
# aroma return
line([(555, 260), (555, 540)]); tag(570, 400, 13)
# bottoms 6
line([(430, 470), (430, 520)]); pump(445, 535, "P-102")
line([(459, 535), (870, 535), (870, 300), (900, 300)]); tag(680, 523, 6)
# stripper
box(900, 130, 70, 340, "C-102", "")
txt(935, 290, "STRIPPER", 10, "middle")
line([(935, 130), (935, 90)])
line([(935, 130), (935, 100), (1040, 100)]); tag(990, 88, 7)
box(1040, 80, 80, 40, "E-103", "")
txt(1080, 104, "condenser", 10, "middle")
line([(1080, 120), (1080, 200)]); tag(1095, 160, 8)
box(1040, 200, 100, 70, "T-104", "Byproduct")
line([(1140, 235), (1230, 235)]); txt(1235, 232, "to disposal /", 10); txt(1235, 245, "wastewater (BOD)", 10)
# reboiler
box(1020, 400, 80, 50, "E-102", "")
txt(1060, 430, "reboiler", 10, "middle")
line([(970, 430), (1020, 430)]); line([(1020, 445), (970, 445)])
line([(1130, 405), (1060, 405), (1060, 400)]); tag(1130, 392, 17)
txt(1105, 470, "steam in 17 / cond. 18", 10)
# bottoms 9
line([(935, 470), (935, 520), (935, 700), (260, 700), (260, 380)]); tag(600, 688, 9)
pump(935, 580, "P-103")
line([(340, 380), (340, 575), (520, 575)]); tag(430, 563, 10)
# dilution water
line([(300, 630), (420, 630)]); tag(335, 618, 11)
box(420, 600, 90, 60, "D-101", "Deaerator")
line([(510, 630), (520, 630)]); tag(515, 650, 12)
box(520, 540, 110, 100, "T-101", "Blend tank")
line([(630, 590), (700, 590)]); tag(665, 578, 14)
box(700, 565, 80, 50, "E-105", "")
txt(740, 595, "chiller", 10, "middle")
line([(780, 590), (860, 590)]); tag(820, 578, 15)
txt(800, 625, "NA BEER to packaging", 12, weight="bold")
txt(800, 640, "(recarbonate downstream)", 10)
# vacuum
box(1190, 60, 90, 60, "VP-101", "Vacuum")
txt(1235, 105, "system", 10, "middle")
line([(1235, 60), (1235, 30), (1330, 30)]); txt(1335, 34, "exhaust 16", 11)
line([(1080, 80), (1080, 90)])
# utilities legend
txt(1010, 520, "UTILITIES BY EQUIPMENT", 12, weight="bold")
for i, s in enumerate(["E-101: steam trim (17/18)", "E-102: steam 5 psig (17/18)", "E-103: cooling water 85-100 F (19/20)",
                       "E-104, E-105: glycol 25-40 F (21/22)", "R-101: electric 18 kW", "VP-101: electric 7.5 kW; seal water",
                       "P-101..P-108: electric 10 kW total", "T-101..T-103, D-101: CO2/N2 blanket"]):
    txt(1010, 540 + 16 * i, s, 11)
txt(20, 770, "All vessels 304/316 stainless steel, sanitary design; all beer-wet lines CO2/N2 blanketed, no O2 contact. English units.", 11)
svg.append("</svg>")
with open(os.path.join(OUT, "pfd.svg"), "w") as fh:
    fh.write("\n".join(svg))

# ---------------------------------------------------------------- SVG: capacity vs IRR
def plot():
    W, H, L, B, T, R = 800, 520, 70, 60, 40, 30
    qsx = [25e3 * 1.15 ** i for i in range(0, 20) if 25e3 * 1.15 ** i <= 400e3]
    series = [("C: excise avoided, no premium", MC, "#1565c0"), ("D: excise avoided + $4 premium", MD, "#2e7d32"),
              ("B: equal netback + $4 premium", -1.0, "#c62828")]
    ymin, ymax = -20, 70
    xs = lambda q: L + (q - 25e3) / (400e3 - 25e3) * (W - L - R)
    ys = lambda v: H - B - (v - ymin) / (ymax - ymin) * (H - B - T)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="{W/2}" y="24" text-anchor="middle" font-size="15" font-weight="bold">Required plant capacity vs IRR (NA beer)</text>']
    for v in range(-20, 71, 10):
        s.append(f'<line x1="{L}" x2="{W-R}" y1="{ys(v)}" y2="{ys(v)}" stroke="#ddd"/>')
        s.append(f'<text x="{L-8}" y="{ys(v)+4}" text-anchor="end" font-size="11">{v}%</text>')
    for q in range(50000, 400001, 50000):
        s.append(f'<line y1="{T}" y2="{H-B}" x1="{xs(q)}" x2="{xs(q)}" stroke="#eee"/>')
        s.append(f'<text x="{xs(q)}" y="{H-B+18}" text-anchor="middle" font-size="11">{q//1000}k</text>')
    for hv, lab in ((12, "12% hurdle"), (20, "20% hurdle")):
        s.append(f'<line x1="{L}" x2="{W-R}" y1="{ys(hv)}" y2="{ys(hv)}" stroke="#555" stroke-dasharray="6,4"/>')
        s.append(f'<text x="{W-R-4}" y="{ys(hv)-4}" text-anchor="end" font-size="11">{lab}</text>')
    for i, (lab, m, col) in enumerate(series):
        pts = []
        for q in qsx:
            r = irr(D.cashflow(mb, q, m))
            v = -20 if (r is None or r < -0.2) else r * 100
            pts.append(f"{xs(q):.1f},{ys(min(v, ymax)):.1f}")
        s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.5"/>')
        s.append(f'<rect x="{L+15}" y="{T+8+i*20}" width="14" height="4" fill="{col}"/>')
        s.append(f'<text x="{L+36}" y="{T+14+i*20}" font-size="12">{lab}</text>')
    s.append(f'<text x="{W/2}" y="{H-14}" text-anchor="middle" font-size="12">NA beer capacity, BBL/yr</text>')
    s.append(f'<text transform="translate(16,{H/2}) rotate(-90)" text-anchor="middle" font-size="12">IRR, %  (values below -20% plotted at -20%)</text>')
    s.append("</svg>")
    return "\n".join(s)


with open(os.path.join(OUT, "capacity_vs_irr.svg"), "w") as fh:
    fh.write(plot())

# ---------------------------------------------------------------- simulation files
with open(os.path.join(OUT, "sim_input.txt"), "w") as fh:
    fh.write("# Shortcut balance input (model/design.py). English units.\n")
    for k in ["HRS", "LB_BBL", "RHO", "BASE_Q", "STEAM", "CWATER", "ELEC", "BOD_COST", "EXCISE", "OPP",
              "LABOR", "K_ETOH", "RESID", "LAT", "LAT_STM"]:
        fh.write(f"{k} = {getattr(D, k)}\n")
    fh.write("Feed composition wt%: ethanol 3.6, extract 4.2, volatiles 0.03, CO2 0.4, water balance\n")
    fh.write("Aroma cut: 0.25% of feed, 85% of volatiles, 2.7 lb/h ethanol (at 6575 lb/h)\n")
    fh.write("Stripper: Kremser stripping, N stages by min annualized cost, product < 0.5 vol% ethanol\n")
with open(os.path.join(OUT, "sim_output.txt"), "w") as fh:
    fh.write("STREAM TABLE (lb/h)\n" + stream_md + "\nUTILITY STREAMS\n" + util_md)
    fh.write("\nSTAGE OPTIMIZATION\n" + st_md)
    fh.write(f"\nDuties: {du}\n")
    p = st[15][0]
    fh.write(f"Product ethanol: {p[1]/D.tot(p)*100:.3f} wt% = {p[1]/D.tot(p)*100*1.27:.2f} vol%\n")

prod = st[15][0]
prod_wt = prod[1] / D.tot(prod) * 100
prod_vol = prod_wt * 1.27
vol_ret = (st[4][0][3] + st[9][0][3]) / st[1][0][3] * 100
S_ = D.stripping_factor(mb["N"])
npw200 = {r: D.npw(cf, r) for r in rates}
npw200D = {r: D.npw(cfD, r) for r in rates}
payback_row = next((r["y"] for r, c in zip(crow, [sum(x["ncf"] for x in crow[:i + 1]) + cf[0] for i in range(10)]) if c > 0), None)

R = {k: v for k, v in globals().items() if isinstance(v, (int, float, str))}

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "report_template.md")) as fh:
    tpl = fh.read()
ctx = dict(
    stream_md=stream_md, util_md=util_md, cap_md=cap_md, req_md=req_md, npw_md=npw_md, cf_md=cf_md,
    sens_md=sens_md, st_md=st_md, equip_md=equip_md, cap_md_eq=cap_md_eq, cap_fac=cap_fac, opx_md=opx_md,
    util_use_md=util_use_md, N=mb["N"], V=f0(V), VF=f"{mb['best']['VF']:.3f}", F=f0(F), F6=f0(mb["F6"]),
    be12=f"{be12:.2f}", be20=f"{be20:.2f}", be12g=f"{be12+5:.2f}", be20g=f"{be20+5:.2f}",
    pe=money(pe), fci=money(fci), wc=money(wc), tci=money(fci + wc), ox=money(ox), oxb=f"{ox/Q:.2f}",
    irrC=irr_s(cf), irrD=irr_s(cfD),
    npwC12=f"{npw200[.12]/1e6:.2f}", npwC15=f"{npw200[.15]/1e6:.2f}", npwC20=f"{npw200[.20]/1e6:.2f}",
    npwD12=f"{npw200D[.12]/1e6:.2f}", npwD15=f"{npw200D[.15]/1e6:.2f}", npwD20=f"{npw200D[.20]/1e6:.2f}",
    prod_wt=f"{prod_wt:.2f}", prod_vol=f"{prod_vol:.2f}", vol_ret=f"{vol_ret:.0f}",
    S=f"{S_:.2f}", acfs=f"{cs['acfs']:.0f}", rho_v=f"{cs['rho_v']:.4f}", Dmin=f"{cs['D']:.1f}",
    steam=f0(du["steam_lb_h"]), cwgpm=f0(du["cw_gpm"]), reb=f"{du['reboiler']/1e6:.2f}",
    prehe=f"{du['feed_preheat_total']/1e6:.2f}", pcool=f"{du['product_cool']/1e6:.2f}",
    trim=f"{du['trim_heater']/1e6:.3f}", gly=f"{du['glycol']/1e3:.0f}", tons=f"{du['glycol_tons']:.0f}",
    kwr=f"{du['kw_refrig']:.0f}", bodh=f0(du["bod_lb_h"]), bodcost=money(bod),
    vac_acfm=f"{vac_acfm:.0f}", A101=f"{A101:.0f}", A102=f"{A102:.0f}", A103=f"{A103:.0f}",
    util_total=money(sum(parts.values())), sp=f"{(npw_opt-npw_worst)/npw_opt*100:.1f}",
    npwopt=f"{npw_opt/1e6:.2f}", npwworst=f"{npw_worst/1e6:.2f}", payback=payback_row,
    F_bbl=f"{Q/D.HRS:.0f}", e_in=f"{st[1][0][1]:.1f}", e_out=f"{prod[1]:.1f}", e_byp=f"{st[8][0][1]:.1f}",
    rec_irrC100=irr_s(D.cashflow(mb, 100e3, MC)), rec_irrC=irr_s(cf),
    reqC12=f"{round(D.req_capacity(mb, MC, .12), -3):,.0f}", reqC20=f"{round(D.req_capacity(mb, MC, .20), -3):,.0f}",
    reqD12=f"{round(D.req_capacity(mb, MD, .12), -3):,.0f}", reqD20=f"{round(D.req_capacity(mb, MD, .20), -3):,.0f}",
    cap12=f"{cap_mult(.12):.1f}", cap20=f"{cap_mult(.20):.1f}", utilbbl=f"{sum(parts.values())/Q:.2f}",
)
with open(os.path.join(OUT, "NA_beer_project_definition_report.md"), "w") as fh:
    fh.write(tpl.format(**ctx))
print("done", os.listdir(OUT))
