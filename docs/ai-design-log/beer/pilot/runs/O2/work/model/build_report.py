"""Builds REPORT.md, pfd.svg, irr_capacity.svg from na_design.py. Run: python3 -I model/build_report.py"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import na_design as m  # noqa: E402

OUT = os.path.dirname(HERE)
Q, PREM, EP = 5e5, 4.0, 1.20
N = m.best_N(Q, PREM, EP)
cf, d, TCI, FIXED, VAR = m.cashflow(Q, N, PREM, EP)

# ------------------------------------------------------------------ streams
MW = {"EtOH": 46.07, "H2O": 18.02, "CO2": 44.01, "Aroma": 130.0, "Air": 28.97, "Extract": 0}
RHO = {"EtOH": 6.6, "H2O": 8.33, "CO2": 10.0, "Aroma": 7.3, "Extract": 13.3, "Air": 8.3}
COMPS = ["EtOH", "H2O", "Extract", "CO2", "Aroma", "Air"]
F = d["F"]
feed = {"EtOH": F * .0360, "CO2": F * .005, "Extract": F * .044, "Aroma": F * .0005, "Air": 0}
feed["H2O"] = F - sum(feed.values())


def add(*ss):
    return {c: sum(s.get(c, 0) for s in ss) for c in COMPS}


def sub(a, b):
    return {c: a.get(c, 0) - b.get(c, 0) for c in COMPS}


def scale(s, k):
    return {c: s.get(c, 0) * k for c in COMPS}


S = {}
S[1] = dict(feed)
S[2] = dict(feed)
S[4] = {"CO2": feed["CO2"]}
S[3] = sub(S[2], S[4])
rem = 1 - m.ABV_OUT / m.ABV_IN
S[5] = {"EtOH": feed["EtOH"] * rem, "Aroma": feed["Aroma"] * .85}
S[5]["H2O"] = d["V"] - S[5]["EtOH"] - S[5]["Aroma"]
S[10] = sub(S[3], S[5])
S[6] = {"H2O": S[5]["H2O"] * .96, "EtOH": S[5]["EtOH"] * .35, "Aroma": S[5]["Aroma"] * .05}
S[7] = sub(S[5], S[6])
S[8] = {"H2O": S[7]["H2O"], "EtOH": S[7]["EtOH"] * .995, "Aroma": S[7]["Aroma"] * .90}
S[9] = add(sub(S[7], S[8]), {"Air": d["vac_air"]})
S[18] = add(S[6], S[8])
S[16] = {"EtOH": S[18]["EtOH"] * .97}
S[16]["H2O"] = S[16]["EtOH"] * (1 / .924 - 1)
S[12] = {"Aroma": S[18]["Aroma"] * .98, "EtOH": S[18]["EtOH"] * .007, "H2O": 4.0}
S[17] = sub(sub(S[18], S[16]), S[12])
S[11] = dict(S[10])
S[14] = {"CO2": feed["CO2"]}
P_total = feed["Extract"] / .044
S[13] = {"H2O": P_total - sum(S[11].values()) - sum(S[12].values()) - S[14]["CO2"]}
S[15] = add(S[11], S[12], S[13], S[14])
assert S[13]["H2O"] > 0 and min(min(v.values()) for v in S.values()) > -1e-6
# closure: in = out
mb_in = sum(sum(S[k].values()) for k in (1, 13, 14)) + d["vac_air"] * 0
mb_out = sum(sum(S[k].values()) for k in (15, 16, 17)) + sum(S[4].values()) + sum(S[9].values()) - d["vac_air"]
cond = {  # T (F), P (psia), phase
    1: (35, 25, "L"), 2: (97, 22, "L"), 3: (97, 1.3, "L"), 4: (97, 3.0, "V"), 5: (105, 1.2, "V"),
    6: (95, 1.1, "L"), 7: (95, 1.1, "V"), 8: (40, 1.0, "L"), 9: (40, 1.0, "V"), 10: (105, 1.3, "L"),
    11: (40, 20, "L"), 12: (90, 15, "L"), 13: (35, 25, "L"), 14: (35, 30, "V"), 15: (35, 25, "L"),
    16: (160, 15, "L"), 17: (215, 16, "L"), 18: (90, 15, "L")}


def flow(k):
    s = S[k]
    tot = sum(s.values())
    T, P, ph = cond[k]
    if ph == "L":
        vol = sum(s[c] / RHO[c] for c in s if s[c] > 0)
        return tot, vol / 60.0, "gpm"
    mol = sum(s[c] / MW[c] for c in s if MW.get(c))
    return tot, mol * 10.73 * (T + 460) / P / 60.0, "cfm"


def vol_pct(k):
    s = S[k]
    return 100 * (s["EtOH"] / 6.59) / (sum(s.values()) / 8.4)


STREAM_NAMES = {
    1: "Bright beer feed", 2: "Preheated beer", 3: "Degassed beer to stripper", 4: "CO2 degas vent",
    5: "Stripper overhead vapor", 6: "CW condensate", 7: "Vapor to chilled condenser",
    8: "Chilled condensate", 9: "Vacuum pump suction", 10: "Stripper bottoms (dealcoholized)",
    11: "Bottoms after exchange", 12: "Aroma cut (rectifier)", 13: "Deaerated makeup water",
    14: "Recarbonation CO2", 15: "NA beer to packaging", 16: "190-proof ethanol product",
    17: "Rectifier bottoms to WWT", 18: "Rectifier feed"}


def stream_table():
    hdr = "| Stream | Name | EtOH | H2O | Extract | CO2 | Aroma | Air | Total lb/hr | T F | P psia | Flow |\n"
    hdr += "|---|---|---|---|---|---|---|---|---|---|---|---|\n"
    rows = ""
    for k in sorted(S):
        tot, v, u = flow(k)
        T, P, ph = cond[k]
        c = S[k]
        rows += (f"| {k} | {STREAM_NAMES[k]} | " + " | ".join(f"{c.get(x,0):,.1f}" for x in COMPS)
                 + f" | {tot:,.1f} | {T} | {P} | {v:,.1f} {u} |\n")
    return hdr + rows


# ------------------------------------------------------------------ economics detail
fci = TCI * .85 / 1.0 * (1 / .85) * 0 + (TCI * 0.85)   # FCI = TCI/1.15*... recomputed below
fci, TCI2 = m.tci(d["equip"])
WC = TCI2 - fci
OL = 4 * m.LABOR * 2080
SUP = .175 * OL
MAINT = .03 * fci
SUPPL = .15 * MAINT
LAB = .15 * OL
TAXINS = .03 * fci
OVH = .6 * (OL + SUP + MAINT)
ADM = .15 * (OL + SUP + MAINT)
LOSSC = Q * m.LOSS * m.BEER_COST
gal = Q * m.ETOH_GAL_BBL * .97
REV_PREM = Q * PREM
REV_ETOH = gal * EP


def cash_table(i):
    rows = ("| Yr | Capital | Premium rev | EtOH rev | Op. cost (cash) | Advertising | Deprec. | Taxable | Tax @40% | "
            f"Net cash flow | PV @{round(i * 100)}% |\n|---|---|---|---|---|---|---|---|---|---|---|\n")
    pv_tot = 0
    for y in range(0, 11):
        if y == 0:
            rows += f"| 0 | {-TCI2/1e3:,.0f} | | | | | | | | {-TCI2/1e3:,.0f} | {-TCI2/1e3:,.0f} |\n"
            pv_tot += -TCI2
            continue
        dep = fci * m.MACRS[y - 1] if y <= 8 else 0
        adv = m.ADV[y - 1] if y <= 4 else 0
        opc = VAR + FIXED
        ti = REV_PREM + REV_ETOH - opc - adv - dep
        tax = ti * m.TAX
        net = ti - tax + dep + (WC if y == 10 else 0)
        assert abs(net - cf[y]) < 1, (net, cf[y])
        pv = net / (1 + i) ** y
        pv_tot += pv
        rows += (f"| {y} | | {REV_PREM/1e3:,.0f} | {REV_ETOH/1e3:,.0f} | {opc/1e3:,.0f} | {adv/1e3:,.0f} | {dep/1e3:,.0f} | "
                 f"{ti/1e3:,.0f} | {tax/1e3:,.0f} | {net/1e3:,.0f}{' (incl. WC recovery)' if y==10 else ''} | {pv/1e3:,.0f} |\n")
    rows += f"\nNPW @ {i*100:.0f}% = **${pv_tot/1e6:,.2f}M** (all $k except NPW; year 10 includes ${WC/1e3:,.0f}k working-capital recovery).\n"
    return rows


# ------------------------------------------------------------------ sweeps
def be_cap(prem, ep, i):
    for q in range(20000, 3000001, 10000):
        if m.npw(m.cashflow(q, m.best_N(q, prem, ep, i), prem, ep)[0], i) > 0:
            return q
    return None


RATES = [x / 100 for x in range(12, 21)]
SCEN = [(3, 1.2), (4, 1.2), (5, 1.2), (3, 0), (4, 0), (5, 0)]
BE = {s: [be_cap(s[0], s[1], i) for i in RATES] for s in SCEN}

CAPS = [100e3, 200e3, 300e3, 400e3, 500e3, 600e3, 800e3, 1000e3]
IRRT = {}
for s in SCEN:
    IRRT[s] = [m.irr(m.cashflow(q, m.best_N(q, *s), *s)[0]) for q in CAPS]


def svg_lines(path, title, xs, series, xlabel, ylabel, w=760, h=460, xfmt=str, ymax=None):
    L, R, T, B = 80, 200, 40, 70
    ys = [v for _, vals in series for v in vals if v is not None and v == v]
    y0, y1 = 0, ymax or max(ys) * 1.1
    px = lambda x: L + (x - xs[0]) / (xs[-1] - xs[0]) * (w - L - R)
    py = lambda y: h - B - (y - y0) / (y1 - y0) * (h - T - B)
    cols = ["#1f77b4", "#d62728", "#2ca02c", "#17becf", "#ff7f0e", "#9467bd"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="sans-serif" font-size="12">',
         f'<rect width="{w}" height="{h}" fill="white"/>',
         f'<text x="{w/2}" y="22" text-anchor="middle" font-size="15">{title}</text>',
         f'<line x1="{L}" y1="{h-B}" x2="{w-R}" y2="{h-B}" stroke="black"/><line x1="{L}" y1="{T}" x2="{L}" y2="{h-B}" stroke="black"/>']
    for k in range(6):
        yv = y0 + (y1 - y0) * k / 5
        o.append(f'<line x1="{L}" y1="{py(yv)}" x2="{w-R}" y2="{py(yv)}" stroke="#ddd"/>'
                 f'<text x="{L-6}" y="{py(yv)+4}" text-anchor="end">{yv:,.0f}</text>')
    for x in xs:
        o.append(f'<text x="{px(x)}" y="{h-B+16}" text-anchor="middle">{xfmt(x)}</text>')
    o.append(f'<text x="{(L+w-R)/2}" y="{h-12}" text-anchor="middle">{xlabel}</text>')
    o.append(f'<text transform="translate(16,{(T+h-B)/2}) rotate(-90)" text-anchor="middle">{ylabel}</text>')
    for k, (name, vals) in enumerate(series):
        pts = [(px(x), py(v)) for x, v in zip(xs, vals) if v is not None and v == v and y0 <= v <= y1]
        o.append(f'<polyline fill="none" stroke="{cols[k]}" stroke-width="2" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')
        o.append(f'<rect x="{w-R+10}" y="{T+10+k*20}" width="14" height="4" fill="{cols[k]}"/>'
                 f'<text x="{w-R+30}" y="{T+16+k*20}">{name}</text>')
    o.append("</svg>")
    open(path, "w").write("\n".join(o))


svg_lines(os.path.join(OUT, "fig_capacity_vs_irr.svg"), "Required plant capacity vs required IRR",
          [r * 100 for r in RATES],
          [(f"${p} prem, EtOH ${e}", [None if v is None else v / 1e3 for v in BE[(p, e)]]) for p, e in SCEN],
          "Required IRR (%/yr)", "Break-even capacity (k BBL/yr)", xfmt=lambda x: f"{x:.0f}")
svg_lines(os.path.join(OUT, "fig_irr_vs_capacity.svg"), "Project IRR vs plant capacity",
          [c / 1e3 for c in CAPS],
          [(f"${p} prem, EtOH ${e}", [None if v != v else v * 100 for v in IRRT[(p, e)]]) for p, e in SCEN],
          "Capacity (k BBL/yr)", "IRR (%)", xfmt=lambda x: f"{x:.0f}", ymax=60)


# ------------------------------------------------------------------ PFD
def pfd(path):
    w, h = 1500, 760
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="sans-serif" font-size="12">',
         f'<rect width="{w}" height="{h}" fill="white"/>',
         '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z"/></marker></defs>',
         '<text x="750" y="24" text-anchor="middle" font-size="16">PFD - NA Beer Dealcoholization Unit (500,000 BBL/yr)</text>']

    def box(x, y, wd, ht, tag, sub="", fill="#eef"):
        o.append(f'<rect x="{x}" y="{y}" width="{wd}" height="{ht}" fill="{fill}" stroke="black"/>'
                 f'<text x="{x+wd/2}" y="{y+ht/2-2}" text-anchor="middle" font-weight="bold">{tag}</text>'
                 f'<text x="{x+wd/2}" y="{y+ht/2+14}" text-anchor="middle" font-size="10">{sub}</text>')

    def line(pts, n=None, arrow=True, dash=False):
        p = " ".join(f"{a},{b}" for a, b in pts)
        o.append(f'<polyline points="{p}" fill="none" stroke="black"{" stroke-dasharray=\"5,3\"" if dash else ""}'
                 f'{" marker-end=\"url(#a)\"" if arrow else ""}/>')
        if n is not None:
            a, b = pts[len(pts) // 2 - 1], pts[len(pts) // 2]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            o.append(f'<circle cx="{mx}" cy="{my}" r="11" fill="white" stroke="black"/>'
                     f'<text x="{mx}" y="{my+4}" text-anchor="middle" font-size="11">{n}</text>')

    box(30, 150, 110, 70, "V-101", "Beer surge tank")
    box(200, 150, 120, 70, "E-101", "Feed/bottoms exch.")
    box(380, 150, 110, 70, "V-102", "Degasser")
    box(560, 90, 100, 330, "T-101", "Vacuum stripper 105F 1.2psia")
    box(560, 470, 100, 50, "E-102", "Reboiler (steam)", "#fee")
    box(740, 60, 110, 60, "E-103", "CW condenser", "#efe")
    box(900, 60, 110, 60, "E-104", "Chilled condenser", "#efe")
    box(1060, 60, 120, 60, "VP-101", "Liquid-ring vacuum")
    box(860, 300, 120, 200, "T-102", "Rectifier (190 proof)")
    box(1200, 560, 110, 60, "V-104", "Blend/carbonator")
    box(1360, 560, 110, 60, "E-105", "Product chiller", "#efe")
    box(1040, 640, 110, 50, "V-103", "Deaerated water")
    # main feed path
    line([(0, 185), (30, 185)], 1)
    line([(140, 185), (200, 185)])
    line([(320, 185), (380, 185)], 2)
    line([(490, 185), (560, 185)], 3)
    line([(435, 150), (435, 110), (300, 110)], 4)
    o.append('<text x="190" y="106" font-size="11">CO2 to recovery</text>')
    # overhead
    line([(660, 100), (700, 100), (700, 90), (740, 90)], 5)
    line([(850, 90), (900, 90)], 7)
    line([(1010, 90), (1060, 90)], 9)
    line([(1180, 90), (1260, 90)], None)
    o.append('<text x="1190" y="82" font-size="11">vent</text>')
    line([(795, 120), (795, 250), (920, 250), (920, 300)], 6)
    line([(955, 120), (955, 210), (940, 210), (940, 300)], 8)
    o.append('<text x="1000" y="215" font-size="11">(6+8 = 18 rectifier feed)</text>')
    # bottoms
    line([(610, 420), (610, 470)])
    line([(660, 495), (760, 495), (760, 600), (260, 600), (260, 220)], 10)
    o.append('<text x="300" y="590" font-size="11">to E-101 shell side; cooled</text>')
    line([(260, 640), (1200, 640)], None, arrow=False)
    line([(260, 600), (260, 640)], None, arrow=False)
    line([(1200, 640), (1250, 640), (1250, 620)], 11)
    # products
    line([(980, 330), (1100, 330)], 16)
    o.append('<text x="1105" y="334" font-size="11">190-proof EtOH to storage</text>')
    line([(980, 400), (1150, 400), (1150, 420), (1160, 420), (1160, 600), (1200, 600)], 12)
    line([(980, 470), (1100, 470)], 17)
    o.append('<text x="1105" y="474" font-size="11">to WWT</text>')
    line([(1095, 690), (1095, 700), (1230, 700), (1230, 620)], 13)
    line([(1310, 590), (1360, 590)])
    line([(1470, 590), (1490, 590)], 15)
    o.append('<text x="1270" y="540" font-size="11">14 CO2 recarbonation</text>')
    line([(1290, 520), (1290, 560)], 14)
    # utilities legend
    o.append('<text x="30" y="700" font-size="12" font-weight="bold">Utilities:</text>')
    util = ["E-102 reboiler: LP steam", "E-103, rectifier condenser: cooling water", "E-104, E-105: chilled glycol",
            "T-102 reboiler: LP steam (via T-102 package)", "VP-101: power + chilled seal water", "Pumps P-101..105: power"]
    for k, u in enumerate(util):
        o.append(f'<text x="30" y="{718+k*0}" font-size="0"></text>')
    o.append('<text x="30" y="720" font-size="11">' + "; ".join(util) + "</text>")
    o.append('<text x="30" y="740" font-size="11">All beer-wetted equipment 304/316 SS, CO2/N2 blanketed; stream numbers match Section 10 table.</text>')
    o.append("</svg>")
    open(path, "w").write("\n".join(o))


pfd(os.path.join(OUT, "fig_pfd.svg"))

# ------------------------------------------------------------------ report text
eq = d["items"]
INFL = m.INFL
eq_rows = "".join(f"| {k} | ${v*INFL*1.05:,.0f} |\n" for k, v in eq.items())
eq_total = d["equip"]
rect_dist = d["dist"]
v_surge = math.ceil(d["gpm"] * 60 / 500) * 500
tot_S15, v15, _ = flow(15)
vent_voc = (S[9]["EtOH"] + S[9]["Aroma"]) * 0.10    # after chilled-seal-water liquid ring pump scrub (assumed 90%)
BOD = S[17]["EtOH"] * 1.82 + S[17]["Aroma"] * 1.5

N_rows = ""
for n in range(2, 11):
    c2, d2, T2, fx2, vr2 = m.cashflow(400e3, n, PREM, EP)
    N_rows += (f"| {n} | {d2['trays']} | {d2['VL']:.3f} | {d2['D']:.1f} | ${d2['equip']/1e3:,.0f}k | ${T2/1e6:.2f}M | "
               f"${d2['util']/1e3:,.0f}k | ${m.npw(c2,.15)/1e6:.3f}M |\n")
best400 = max(range(2, 11), key=lambda n: m.npw(m.cashflow(400e3, n, PREM, EP)[0], .15))
npw_best = m.npw(m.cashflow(400e3, best400, PREM, EP)[0], .15)
npw_n6 = m.npw(m.cashflow(400e3, 6, PREM, EP)[0], .15)

K_ROWS = ""
k0 = m.K_ETOH
for T_, K_ in [(95, 8.5), (105, 10.0), (110, 10.8), (120, 12.0)]:
    m.K_ETOH = K_
    c3, d3, T3, _, _ = m.cashflow(Q, m.best_N(Q, PREM, EP), PREM, EP)
    K_ROWS += f"| {T_} | {K_} | {m.best_N(Q, PREM, EP)} | ${d3['util']/1e3:,.0f}k | ${m.npw(c3,.15)/1e6:.2f}M |\n"
m.K_ETOH = k0

sens = []
for lab, kw in [("Base ($4 premium, $1.20/gal EtOH)", (4.0, 1.2)), ("$3 premium", (3.0, 1.2)), ("$5 premium", (5.0, 1.2)),
                ("No ethanol credit", (4.0, 0.0)), ("EtOH $0.80/gal", (4.0, 0.8)), ("Equal netback, EtOH $1.20", (0.0, 1.2)),
                ("Equal netback, no EtOH credit", (0.0, 0.0))]:
    c4 = m.cashflow(Q, m.best_N(Q, *kw), *kw)[0]
    r = m.irr(c4)
    sens.append(f"| {lab} | {('%.1f%%' % (r*100)) if r==r else 'negative / n.a.'} | ${m.npw(c4,.12)/1e6:.2f}M | ${m.npw(c4,.20)/1e6:.2f}M |\n")

be_tab = "| Required IRR | " + " | ".join(f"${p}/BBL, EtOH ${e}" for p, e in SCEN) + " |\n|---|" + "---|" * len(SCEN) + "\n"
for k, i in enumerate(RATES):
    be_tab += f"| {i*100:.0f}% | " + " | ".join((f"{BE[s][k]/1e3:,.0f}k" if BE[s][k] else ">3,000k") for s in SCEN) + " |\n"

cap_tab = "| Capacity (BBL/yr) | " + " | ".join(f"${p}/${e}" for p, e in SCEN) + " |\n|---|" + "---|" * len(SCEN) + "\n"
for k, c in enumerate(CAPS):
    cap_tab += f"| {c/1e3:,.0f}k | " + " | ".join((f"{IRRT[s][k]*100:.1f}%" if IRRT[s][k] == IRRT[s][k] else "n.a.") for s in SCEN) + " |\n"

irr_base = m.irr(cf)
util_rows = [
    ("E-102 stripper reboiler", f"LP steam {d['V']:,.0f} lb/hr", d["V"] * m.STEAM * m.HRS),
    ("T-102 rectifier reboiler", f"LP steam {d['rect_steam']:,.0f} lb/hr", d["rect_steam"] * m.STEAM * m.HRS),
    ("E-103 + rectifier condenser", f"CW {(d['q_cond']+d['q_rect_cond'])/1e6:.2f} MMBtu/hr", d["util_cw"]),
    ("E-104/E-105 chilled glycol", f"{d['q_chill']/1e6:.3f} MMBtu/hr", d["util_chill"]),
    ("Pumps + vacuum pump", f"{d['kw']:.0f} kW", d["util_pow"])]
util_tab = "| User | Quantity | $/yr |\n|---|---|---|\n" + "".join(f"| {a} | {b} | ${c:,.0f} |\n" for a, b, c in util_rows)
util_tab += f"| **Total** | | **${d['util']:,.0f}** |\n"

src = open(os.path.join(HERE, "na_design.py")).read()
res = open(os.path.join(HERE, "results.txt")).read()

R = f"""# Production of Non-Alcoholic Beer for Gulf Brewing Company
## Project Definition Report
**Prepared by:** B. A. Designer, C. H. Engineer, W. E. Optimize - PRO-D-ZINE, Inc. - AIChE 1996 Student Design Competition problem
**Units:** English throughout. **Dollars:** 1/1/99.

> **Status and limits of this report (read first).** The reference pack R-1..R-64 and the Peters & Timmerhaus charts (Figs 14-40, 14-58, 15-15, 16-28) were not available. All unit costs, equipment-cost correlations, ethanol-water K-values and the Table 23 labor/utility prices are **engineering assumptions** and are flagged as such. No commercial simulator (ASPEN/HYSIM/PRO-II) was available; Section 21 is an in-house sequential material/energy balance (Python, listed in the Appendix) with a one-to-one stream numbering to the PFD, not a rigorous VLE simulation. The base-case premium ($4/BBL) and the ethanol sale credit ($1.20/gal) are assumptions that the client has not confirmed; the economics depend strongly on them.

---
## 1. Title page / 2. Table of contents
3 Executive Summary - 4 Introduction - 5 Summary - 6 Conclusions - 7 Recommendations - 8 Project Premises - 9 PFD - 10 Stream Attributes - 11 Process Description - 12 Safety & Environmental - 13 Utility Summary - 14 Operating Cost Summary - 15 Equipment Summary - 16 Capital Estimate - 17 Economic Analysis - 18 Innovation & Optimization - 19 Engineering Calculations - 20 Computer Programs - 21 Process Simulation - Appendix.

## 3. Executive Summary
Gulf Brewing can make non-alcoholic beer by dealcoholizing finished Prairie Premium in a **closed, oxygen-free, cold vacuum-stripping unit** (105 F, 1.2 psia, seconds of residence), recovering and returning the aroma fraction, selling the ethanol, and restoring volume with deaerated water. Brewing is untouched; the unit sits between the bright-beer tank and packaging.

**Recommended project:** {Q:,.0f} BBL/yr ({d['gpm']:.1f} gpm feed), {N} theoretical stages (~{d['trays']} trays, {d['D']:.1f} ft ID x {d['H']:.0f} ft), delivered equipment ${d['equip']/1e6:.2f}M, **total capital investment ${TCI2/1e6:.2f}M** (fixed ${fci/1e6:.2f}M + working capital ${WC/1e6:.2f}M), one added operator position, 10-year life, startup 1/1/99.

**Economics (base case: $4/BBL premium over Prairie Premium netback, $1.20/gal ethanol):** IRR **{irr_base*100:.1f}%**, NPW ${m.npw(cf,.12)/1e6:.2f}M at 12%, ${m.npw(cf,.15)/1e6:.2f}M at 15%, ${m.npw(cf,.20)/1e6:.2f}M at 20%. After the $5/BBL opportunity cost of displaced Prairie Premium and the $840k of extraordinary advertising, the project clears the whole 12-20% hurdle range.

**Key findings:**
1. At **equal netback the project loses money at every capacity** (IRR about {m.irr(m.cashflow(Q,N,0,EP)[0])*100:.0f}% even with ethanol sales). Management must therefore claim a NA premium, as Big Boss anticipated.
2. With a $3-5/BBL premium and ethanol sales, break-even capacity for a 20% return is {be_cap(5,1.2,.20)/1e3:,.0f}k-{be_cap(3,1.2,.20)/1e3:,.0f}k BBL/yr; 12% needs {be_cap(5,1.2,.12)/1e3:,.0f}k-{be_cap(3,1.2,.12)/1e3:,.0f}k. Without ethanol sales the break-even capacities rise by roughly 50-70%.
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

Stripper design results: removal {rem*100:.1f}% (4.6 -> 0.4 vol%, spec < 0.5), V/L = {d['VL']:.3f}, N = {N}. Results in Sections 13-17.

## 6. Conclusions (decreasing significance)
1. Equal-netback NA beer is not economic; a premium of at least about $3/BBL plus ethanol sales (or about $4-5/BBL without ethanol sales) is needed to reach the 12-20% required returns at plant sizes of 300-500k BBL/yr.
2. At 500k BBL/yr with a $4 premium and ethanol sales the IRR is {irr_base*100:.0f}%, NPW positive at all required IRRs 12-20%.
3. Economy of scale is strong (0.6 rule): IRR rises from {IRRT[(4,1.2)][1]*100:.0f}% at 200k to {IRRT[(4,1.2)][4]*100:.0f}% at 500k and {IRRT[(4,1.2)][7]*100:.0f}% at 1,000k BBL/yr (base prices). Capacity is limited by what Gulf can convert, not by process economics, above about 400k.
4. Ethanol sales are worth about {(irr_base-m.irr(m.cashflow(Q,N,PREM,0)[0]))*100:.0f} IRR points at 500k BBL/yr.
5. Utilities are about ${d['util']/1e3:,.0f}k/yr ({d['util']/Q:.2f} $/BBL); the project is dominated by fixed charges, advertising (years 1-4) and the premium, not by energy.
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
3. **Costs (assumed, 1/1/99):** LP steam $5.00/1000 lb; cooling water ${m.CW_MMBTU}/MMBtu; chilled glycol ${m.CHILL_MMBTU}/MMBtu; power ${m.KWH}/kWh; labor ${m.LABOR}/hr; beer handling loss {m.LOSS*100:.0f}% at ${m.BEER_COST}/BBL.
4. **Selling prices:** Initial case equal netback with Prairie Premium; claimed premium $3-5/BBL (base $4); ethanol $1.20/gal (190 proof, bulk, assumed).
5. **Economics:** 10-yr life, 7-yr MACRS, 34% federal + 6% state = 40% tax, startup 1/1/99, no year-by-year inflation, 2.5%/yr escalation 1995-1999 for capital (factor {m.INFL:.3f}), required IRR 12-20%, working capital 15% of TCI (recovered year 10), no salvage, capital spent at t=0.
6. **Environmental:** No numeric limit supplied; design target VOC < 1 lb/hr, wastewater to the brewery treatment plant.
7. **Processing limits:** Beer temperature <= 110 F; no oxygen contact; keep volatiles; no changes to brewing.
8. **Existing brewery:** Sold out; Prairie Premium BTI $5.00/BBL is an opportunity cost on every barrel of NA produced; same ex-battery-limits costs as regular beer.
9. **Extraordinary costs:** Advertising $350k, $250k, $150k, $90k in years 1-4.
10. **Labor:** One added operator position = 4 operators at ${m.LABOR}/hr x 2,080 hr = ${OL:,.0f}/yr.
11. **Quality:** Cold, short residence, closed system; aroma recovered and returned; carbonation restored; conservative design.

## 9. Process Flow Diagram
See `fig_pfd.svg` (stream numbers 1-18 match Section 10).

![PFD](fig_pfd.svg)

## 10. Stream Attributes (lb/hr)
{stream_table()}
Net product: stream 15 at {vol_pct(15):.2f} vol% EtOH (feed stream 1: {vol_pct(1):.2f} vol%). Overall balance (in - out, lb/hr): {mb_in - mb_out:+.1f}.
Stream 9 includes {d['vac_air']:.1f} lb/hr air leakage (Gomez-style estimate, assumed).

## 11. Process Description
1. **V-101 surge tank** ({v_surge:,} gal, CO2-blanketed) isolates the unit from the bright-beer tank and holds about 1 hr of feed.
2. **E-101 feed/bottoms exchanger** heats feed 35 -> 97 F against the stripper bottoms (about 90% heat recovery), cooling bottoms to about 40 F.
3. **V-102 degasser** removes CO2 at mild vacuum (stream 4) so it does not load the vacuum system; CO2 is recovered/reused for recarbonation.
4. **T-101 vacuum stripper:** {N} theoretical stages in about {d['trays']} stainless trays (or structured packing), {d['D']:.1f} ft ID x {d['H']:.0f} ft; 105 F / 1.2 psia; stripping vapor from the **E-102 reboiler** (V/L = {d['VL']:.3f}); removes {rem*100:.1f}% of the ethanol and about 85% of the aroma volatiles.
5. **E-103 / E-104 condensers:** CW condenser (95 F) takes most of the water; the chilled glycol condenser captures ethanol and aroma; noncondensables (air) go to **VP-101** (liquid-ring pump with chilled seal water, which also scrubs VOC).
6. **T-102 rectifier:** takes combined condensate (stream 18), produces 190-proof ethanol (16), a small **aroma cut** (12) rich in esters/higher alcohols, and a water bottoms (17) to wastewater treatment.
7. **V-104 blend/carbonator:** dealcoholized bottoms (11) + aroma cut (12) + deaerated water (13, from V-103) + CO2 (14); extract concentration returns to 4.4 wt%, volume equals feed volume. **E-105** trims to 35 F; product (15) goes to packaging.
8. Pumps P-101..105 (feed, bottoms, rectifier feed, product, water) are sealless/mag-drive SS centrifugals, CO2-blanketed suction.

## 12. Safety and Environmental
- **Ethanol:** 190-proof storage is flammable (Class IB): grounded, vented tanks with flame arresters, dike, Class I Div 2 electrical in the rectifier/storage area, foam suppression.
- **Vacuum equipment:** vessels designed for full vacuum + steam; relief on the rectifier; vacuum breaks with nitrogen only.
- **CO2:** asphyxiation hazard in the degasser/tank area - ventilation and monitors.
- **Steam/hot surfaces:** insulation and personnel protection. Glycol: non-toxic propylene glycol.
- **Emissions:** Stream 9 carries about {S[9]['EtOH']:.1f} lb/hr EtOH + {S[9]['Aroma']:.2f} lb/hr aroma before the pump; scrubbed in the chilled liquid-ring pump seal water (assumed 90%), leaving about **{vent_voc:.2f} lb/hr VOC** ({vent_voc*8000/2000:.1f} tpy) - below the 1 lb/hr design target. Seal-water purge goes to the rectifier.
- **Wastewater:** stream 17 ({sum(S[17].values()):,.0f} lb/hr, about {sum(S[17].values())/8.33/60:.1f} gpm) contains {S[17]['EtOH']:.1f} lb/hr EtOH, about {BOD:.0f} lb/hr BOD - negligible against a brewery load; goes to the existing treatment plant.
- **Documentation of emission limits:** no regulatory limit was provided; the achieved value is the calculated value above, to be confirmed against Texas air permit thresholds (a permit-by-rule exemption is likely at this rate).

## 13. Utility Summary (500k BBL/yr)
{util_tab}

## 14. Operating Cost Summary (Peters & Timmerhaus Tables 26/27 categories, $/yr)
| Item | Basis | $/yr |
|---|---|---|
| **Direct production costs** | | |
| Raw materials (beer handling loss) | {m.LOSS*100:.0f}% x ${m.BEER_COST}/BBL | {LOSSC:,.0f} |
| Operating labor | 4 operators x ${m.LABOR}/hr x 2,080 | {OL:,.0f} |
| Direct supervision & clerical | 17.5% OL | {SUP:,.0f} |
| Utilities | Section 13 | {d['util']:,.0f} |
| Maintenance & repairs | 3% FCI | {MAINT:,.0f} |
| Operating supplies | 15% maintenance | {SUPPL:,.0f} |
| Laboratory charges | 15% OL | {LAB:,.0f} |
| Patents & royalties | none | 0 |
| **Fixed charges** | | |
| Depreciation | 7-yr MACRS (non-cash; in cash-flow table) | - |
| Local taxes & insurance | 3% FCI | {TAXINS:,.0f} |
| Plant overhead | 60% (OL+sup+maint) | {OVH:,.0f} |
| **General expense** | | |
| Administrative | 15% (OL+sup+maint) | {ADM:,.0f} |
| Distribution/selling/R&D | same as regular beer (ex-battery limits) | 0 |
| Extraordinary advertising | yrs 1-4: $350k/$250k/$150k/$90k | see Section 17 |
| **Total cash operating cost** | | **{VAR+FIXED:,.0f}** (${(VAR+FIXED)/Q:.2f}/BBL) |

## 15. Equipment Information Summary
| Tag | Service | Conditions | Size |
|---|---|---|---|
| V-101 | Beer surge | 35 F, 25 psia, CO2 blanket | {v_surge:,} gal |
| E-101 | Feed/bottoms exchanger | 35->97 F / 105->40 F, plate or fixed-tube SS | {d['A_feed']:,.0f} ft2 |
| V-102 | Degasser | 97 F, 3 psia | 300 gal |
| T-101 | Vacuum stripper | 105 F, 1.2 psia, 304L SS | {d['D']:.1f} ft ID x {d['H']:.0f} ft, {d['trays']} trays ({N} theoretical) |
| E-102 | Reboiler | LP steam, 105 F boil, {d['q_reb']/1e6:.2f} MMBtu/hr | {d['A_reb']:,.0f} ft2 |
| E-103 | CW condenser | 95 F, {d['q_cond']/1e6:.2f} MMBtu/hr | {d['A_cond']:,.0f} ft2 |
| E-104 | Chilled condenser | 40 F glycol, {d['q_chill']/1e6:.3f} MMBtu/hr | {d['A_chill']:,.0f} ft2 |
| T-102 | Rectifier package (col+cond+reb) | ~atm, {rect_dist:,.0f} lb/hr distillate, {d['rect_steam']:,.0f} lb/hr steam | about 1.5 ft ID x 35 ft, 20 trays |
| VP-101 | Liquid-ring vacuum pump | 1.0 psia suction, {d['vac_air']:.1f} lb/hr air + condensables | about 30 hp |
| V-103 | Deaerated water tank | 35 F, N2 blanket | 500 gal |
| V-104 | Blend/carbonator | 35 F, 25 psia | 1,000 gal |
| E-105 | Product chiller | 40->35 F | 150 ft2 |
| P-101..105 | Pumps | SS sealless centrifugal | {d['gpm']:.0f} gpm max |

## 16. Capital Estimate (Method C, Peters & Timmerhaus, fluid processing, brownfield add-on)
Purchased equipment (assumed correlations, escalated {m.INFL:.3f} from 1995 to 1/1/99, plus 5% freight):
| Item | Delivered cost |
|---|---|
{eq_rows}| **Total delivered equipment** | **${eq_total:,.0f}** |

Percent-of-delivered-equipment build-up: installation 47%, instrumentation 36%, piping 68%, electrical 11%, buildings 10% (existing building), yard 0%, service facilities 35%, indirect (engineering 33, construction 41, legal 4, contractor 22, contingency 44) 144%.
- Fixed capital investment = ${fci:,.0f}
- Working capital (15% of TCI) = ${WC:,.0f}
- **Total capital investment = ${TCI2:,.0f}**
Other capacities are costed component by component (columns, exchangers and rectifier scale with duty; tanks and deaerator with Q^0.6). The resulting overall TCI exponent is about 0.55 (TCI $1.58M at 100k, $3.77M at 500k, $5.66M at 1,000k BBL/yr), close to the managers' 0.6 rule, which would be slightly conservative.

## 17. Economic Analysis
Cash-flow analysis per Peters & Timmerhaus Table 2 (1/1/99 costs, no inflation), base case. Revenue: NA premium over Prairie Premium netback; because the Prairie Premium BTI of $5/BBL is both earned by NA beer at equal netback and lost by displacement, the incremental revenue is only the premium plus ethanol sales. Costs = cash opex (Section 14) + advertising.
{cash_table(.15)}
**Results at required IRRs:** NPW ${m.npw(cf,.12)/1e6:.2f}M (12%), ${m.npw(cf,.15)/1e6:.2f}M (15%), ${m.npw(cf,.20)/1e6:.2f}M (20%); IRR {irr_base*100:.1f}%.

**IRR vs capacity** (optimal stage count at each size) - `fig_irr_vs_capacity.svg`:
{cap_tab}
![IRR vs capacity](fig_irr_vs_capacity.svg)

**Required plant capacity vs required IRR** (break-even NPW = 0 at each required rate) - `fig_capacity_vs_irr.svg`:
{be_tab}
![Capacity vs IRR](fig_capacity_vs_irr.svg)

**Sensitivity at 500k BBL/yr**
| Case | IRR | NPW @12% | NPW @20% |
|---|---|---|---|
{"".join(sens)}
Note: with the premium at zero the project cannot pay out; "equal netback" is justified only if management accepts claiming a premium. Even a modest $3 premium succeeds at 500k BBL/yr only with the ethanol credit.

## 18. Innovation and Optimization
- **Stripper stages (distillation NPW optimization):** at 400k BBL/yr, 15%, base prices:
| Theoretical stages | Trays | V/L | D ft | Equip | TCI | Utilities/yr | NPW |
|---|---|---|---|---|---|---|---|
{N_rows}
The optimum is {best400} stages (NPW ${npw_best/1e6:.3f}M); the chosen {N} stages gives ${npw_n6/1e6:.3f}M. Penalty at 2 stages: {(1-m.npw(m.cashflow(400e3,2,PREM,EP)[0],.15)/npw_best)*100:.0f}%; at 10 stages: {(1-m.npw(m.cashflow(400e3,10,PREM,EP)[0],.15)/npw_best)*100:.0f}% - so the design sits on the flat optimum (4-7 stages are within about 1% of each other); only the 2-stage design approaches the client's 25-40% off-optimum limit.
- **Stripping temperature** (quality-capped at 110 F; K-values assumed to rise with T):
| Strip T F | K(EtOH) | Optimal N | Utilities/yr | NPW @15% |
|---|---|---|---|---|
{K_ROWS}
Raising the strip temperature from 105 to 110 F gains about 3% NPW and 120 F about 6%, but 110 F is the quality ceiling, so 105 F is chosen with a 5 F margin.
- **Heat integration:** 90% feed/bottoms recovery; two-step condensation (CW first, glycol only on the ethanol/aroma lights) cuts refrigeration to about {d['q_chill']/1e6:.2f} MMBtu/hr.
- **Aroma recovery and return** instead of discarding volatiles; ethanol sold instead of wasted; CO2 recovered from the degasser.
- **Capacity** is optimized as the largest size the brewery can supply (NPW rises monotonically with size at positive margin), so capacity is a business constraint; Section 17 gives the curve.

## 19. Engineering Calculations
- Feed 500,000 BBL/yr x 31 gal x 8.4 lb/gal / 8,000 hr = {F:,.0f} lb/hr ({d['gpm']:.1f} gpm).
- Ethanol removal = 1 - 0.4/4.6 = {rem:.4f}; ethanol removed = 31 x (4.6-0.4)/100 = {m.ETOH_GAL_BBL:.2f} gal/BBL = {m.ETOH_GAL_BBL*6.6:.1f} lb/BBL.
- Kremser stripping: fraction stripped = (S^(N+1) - S)/(S^(N+1) - 1), S = K V/L, K = 10 (dilute, 105 F, 1.2 psia; assumed). N = {N} -> S = {d['S']:.3f}, V/L = {d['VL']:.4f}, V = {d['V']:,.0f} lb/hr.
- Vapor density = P MW/(RT) = 1.2 x 18/(10.73 x 565) = {1.2*18/(10.73*565):.4f} lb/ft3; flow {d['V']/(1.2*18/(10.73*565))/3600:.0f} ft3/s... column diameter at 15 ft/s = {d['D']:.2f} ft; height = 2 ft x ({N}/0.7) + 8 ft = {d['H']:.0f} ft.
- Reboiler duty = V x 1,040 + 0.95 F x 5 = {d['q_reb']/1e6:.2f} MMBtu/hr; area = Q/(U ΔT) with U=300, ΔT=35 -> {d['A_reb']:.0f} ft2.
- Condenser: {d['q_cond']/1e6:.2f} MMBtu/hr, U=150, LMTD=20 -> {d['A_cond']:.0f} ft2. Feed/bottoms: U=250, LMTD 6 F -> {d['A_feed']:.0f} ft2.
- Rectifier: distillate {rect_dist:,.0f} lb/hr at 92.4 wt% (190 proof); steam 2.2 lb/lb distillate.
- Equipment cost, installed-cost factors, MACRS, cash-flow: in `model/na_design.py` (Appendix).

## 20. Computer Programs
`model/na_design.py` (shortcut design, costing, economics, optimization), `model/build_report.py` (this report, balances, charts), `model/na_screen.py` (earlier coarse screening, superseded). Nomenclature: Q capacity (BBL/yr), N theoretical stages, S stripping factor, V/L vapor-to-feed ratio, K ethanol K-value, TCI total capital investment, FCI fixed capital, WC working capital, NPW net present worth. Source and output are in the Appendix.

## 21. Computer Process Simulation
Simulator status: **not a commercial simulator.** The balance in Section 10 is produced by `build_report.py` (sequential component balance: Kremser stripper, fixed split factors for condensers and rectifier). Its stream numbers are identical to the PFD. Split-factor assumptions: stripper removes {rem*100:.1f}% EtOH and 85% aroma; CW condenser condenses 96% of water, 35% of EtOH, 5% of aroma; chilled condenser captures 100% of remaining water, 99.5% EtOH and 90% aroma; rectifier recovers 97% of EtOH as 190 proof and 98% of aroma in a 4-lb/hr-water cut. **Before any construction decision, a rigorous run (ASPEN/HYSIM/PRO-II with NRTL ethanol-water-ester model) should replace these split factors.** Input/output = the Appendix listings.

---
## Appendix A - model output (`model/results.txt`)
```
{res}
```
## Appendix B - source (`model/na_design.py`)
```python
{src}
```
"""
open(os.path.join(OUT, "REPORT.md"), "w").write(R)
print("report written; IRR", irr_base, "TCI", TCI2, "N", N, "mass balance diff", mb_in - mb_out)
print("product vol%", vol_pct(15), "feed vol%", vol_pct(1), "W", S[13]["H2O"], "vent VOC", vent_voc)
