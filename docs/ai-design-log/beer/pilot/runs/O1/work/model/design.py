# Design model for the NA beer plant: shortcut material/energy balance, equipment, capital,
# operating cost and cash flow. English units. Stream numbers match the PFD (pfd.svg).
# All unit costs and factors are ASSUMPTIONS (reference pages R-1..R-64 were not available).
from na_econ import irr, MACRS, ADV, TAX

HRS = 8000.0                 # operating hours/yr
LB_BBL = 263.0               # lb beer per BBL (8.5 lb/gal x 31 gal)
RHO = 8.5                    # lb/gal
INFL = 1.025 ** 3            # 2.5%/yr to 1/1/99
BASE_Q = 200e3               # design capacity, BBL/yr of NA beer
STEAM = 5.0e-3               # $/lb, 5 psig steam
CWATER = 0.20                # $/1000 gal cooling water
ELEC = 0.05                  # $/kWh
BOD_COST = 0.05              # $/lb BOD5 to brewery wastewater plant
EXCISE = 18.0                # $/BBL federal excise avoided on <0.5 vol% product
OPP = 5.0                    # $/BBL Prairie Premium income given up
LABOR = 14.0                 # $/h operator, assumed Table 23 value
K_ETOH = 9.6                 # gamma_inf 4.5 * Psat(115F)=182 mmHg / 85 mmHg (1.65 psia)
RESID = 0.058                # ethanol fraction left in stripper bottoms
COMPS = ["Water", "Ethanol", "Extract", "Volatiles", "CO2"]
FACT = dict(install=.47, instr=.18, pipe=.66, elec=.11, bldg=.09, yard=.05, serv=.35,
            eng=.33, constr=.41, fee=.21, cont=.42)     # Method C, fluids, brownfield-reduced
FCI_F = 1 + sum(FACT.values())
LAT = 1030.0                 # Btu/lb latent heat of beer vapor at ~115F
LAT_STM = 960.0              # Btu/lb 5 psig steam


def stripping_factor(N, resid=RESID):
    lo, hi = 0.05, 30.0
    for _ in range(200):
        S = (lo + hi) / 2
        rem = (S - 1) / (S ** (N + 1) - 1) if abs(S - 1) > 1e-9 else 1 / (N + 1)
        lo, hi = (S, hi) if rem > resid else (lo, S)
    return S


def vf(N):
    return stripping_factor(N) / K_ETOH


def util_cost_strip(V):
    steam = V * LAT / LAT_STM * HRS * STEAM
    cw = V * LAT / (15 * 8.34) * HRS / 1000 * CWATER
    return steam + cw


def strip_cost(N, V):
    H = 1.5 * N + 8
    col = 40e3 + 2.7e3 * H
    ex = 90.0 * V
    return col, ex, H


def optimize_stages(F6):
    rows = []
    for N in range(3, 16):
        V = vf(N) * F6
        col, ex, H = strip_cost(N, V)
        cap = (col + ex) * 1.05 * INFL * FCI_F
        ann = 0.25 * cap + util_cost_strip(V)
        rows.append(dict(N=N, VF=vf(N), V=V, H=H, ann=ann))
    best = min(rows, key=lambda r: r["ann"])
    for r in rows:
        r["pct"] = 100 * (r["ann"] / best["ann"] - 1)
    return best, rows


def mass_balance(Q=BASE_Q, N=None):
    F = Q / HRS * LB_BBL
    w0, e0, x0, v0, c0 = F * .9177, F * .036, F * .042, F * .0003, F * .004
    w0 = F - e0 - x0 - v0 - c0
    cut = 0.0025 * F
    cut_e, cut_v = 2.7 * F / 6575, 0.85 * v0
    s4 = [cut - cut_e - cut_v, cut_e, 0, cut_v, 0]
    s5 = [0.5 * F / 6575, 0.1 * F / 6575, 0, 0, c0]
    s3 = [a + b for a, b in zip(s4, s5)]
    s1 = [w0, e0, x0, v0, c0]
    s6 = [a - b for a, b in zip(s1, s3)]
    F6 = sum(s6)
    best, rows = optimize_stages(F6)
    N = N or best["N"]
    V = vf(N) * F6
    e9 = RESID * s6[1]
    v9 = 0.33 * s6[3]
    e8, v8 = s6[1] - e9, s6[3] - v9
    w8 = V - e8 - v8
    s8 = [w8, e8, 0, v8, 0]
    s9 = [s6[0] - w8, e9, s6[2], v9, 0]
    prod = F
    w12 = prod - sum(s9) - sum(s4)
    s12 = [w12, 0, 0, 0, 0]
    s14 = [a + b + c for a, b, c in zip(s9, s12, s4)]
    st = {1: (s1, 38, 30), 2: (s1, 105, 25), 3: (s3, 100, 1.0), 4: (s4, 45, 1.0),
          5: (s5, 35, 1.0), 6: (s6, 105, 15), 7: (s8, 112, 1.55), 8: (s8, 100, 1.5),
          9: (s9, 115, 1.65), 10: (s9, 45, 30), 11: (s12, 60, 40), 12: (s12, 40, 30),
          13: (s4, 45, 30), 14: (s14, 47, 28), 15: (s14, 36, 25)}
    return dict(F=F, F6=F6, V=V, N=N, best=best, rows=rows, st=st, Q=Q)


def tot(c):
    return sum(c)


def gpm(c):
    return tot(c) / RHO / 60


MW = [18.0, 46.07, 180.0, 88.0, 44.0]


def cfm(c, T, P):
    n = sum(m / w for m, w in zip(c, MW))
    return n * 379.5 * (T + 460) / 520 * 14.7 / P / 60


def duties(mb):
    V, F, F6 = mb["V"], mb["F"], mb["F6"]
    d = {}
    d["reboiler"] = V * LAT
    d["condenser_cw"] = V * LAT
    d["feed_preheat_total"] = F * 0.95 * (105 - 38)
    d["product_cool"] = tot(mb["st"][9][0]) * 0.97 * (115 - 45)
    d["trim_heater"] = d["feed_preheat_total"] - d["product_cool"]
    d["glycol"] = 100e3 * F / 6575 + 10e3 + F * 0.97 * (47 - 36)
    d["steam_lb_h"] = (d["reboiler"] + d["trim_heater"]) / LAT_STM
    d["cw_gpm"] = d["condenser_cw"] / (15 * 8.34) / 60 * 1.0 / 1.0
    d["glycol_tons"] = d["glycol"] / 12000
    d["kw_refrig"] = d["glycol_tons"] * 1.2
    d["kw_vac"] = 7.5 * F / 6575
    d["kw_pumps"] = 10.0 * F / 6575
    d["kw"] = d["kw_refrig"] + d["kw_vac"] + d["kw_pumps"]
    d["bod_lb_h"] = mb["st"][8][0][1] * 1.0
    return d


def column_sizes(mb):
    V = mb["V"]
    s7 = mb["st"][7][0]
    rho_v = 1.55 * 18.5 / (10.73 * 572)         # lb/ft3
    acfs = V / rho_v / 3600
    area = acfs / 12.0
    D = (4 * area / 3.14159) ** .5
    return dict(rho_v=rho_v, acfs=acfs, D=D, H=1.5 * mb["N"] + 8)


def equipment(mb, Q=None):
    Q = Q or mb["Q"]
    N, V = mb["N"], mb["V"]
    col, ex, H = strip_cost(N, V)
    base = {
        "E-101 Feed/product plate exchanger": 40e3,
        "C-101 Aroma recovery column (1.5 ft SS, packed)": 60e3,
        "C-102 Dealcoholization stripper (SS, packed)": col,
        "E-102 Reboiler, falling film (steam)": 0.4 * ex,
        "E-103 Main condenser (cooling water)": 0.6 * ex,
        "E-104 Aroma/vent condenser (glycol)": 35e3,
        "E-105 Product trim chiller (glycol)": 25e3,
        "R-101 Glycol refrigeration package": 60e3,
        "VP-101 Vacuum system (liquid ring + seal cooler)": 60e3,
        "D-101 Dilution water deaerator": 45e3,
        "T-101..T-104 SS tanks (surge, aroma, blend, byproduct)": 70e3,
        "P-101..P-108 Sanitary centrifugal pumps": 50e3,
        "A-101 Instruments & ethanol analyzer": 40e3,
    }
    s = (Q / BASE_Q) ** 0.6
    return {k: v * s for k, v in base.items()}


def capital(mb, Q=None, scale=1.0):
    Q = Q or mb["Q"]
    pe0 = sum(equipment(mb, Q).values())
    pe = pe0 * 1.05 * INFL * scale
    fci = pe * FCI_F
    return pe, fci, fci * 0.15 / 0.85


def opex(mb, Q, fci, util_scale=1.0):
    d = duties(mb)
    k = Q / mb["Q"]
    steam = d["steam_lb_h"] * k * HRS * STEAM
    cw = d["condenser_cw"] * k / (15 * 8.34) * HRS / 1000 * CWATER
    el = d["kw"] * k * HRS * ELEC
    cip = 0.10 * Q
    bod = d["bod_lb_h"] * k * HRS * BOD_COST
    util = (steam + cw + el + cip) * util_scale
    OL = 4 * 2080 * LABOR
    sup = .175 * OL
    mnt = .03 * fci
    base = OL + sup + mnt
    items = dict(OL=OL, sup=sup, mnt=mnt, supplies=.15 * mnt, lab=.15 * OL,
                 roy=0.0, taxins=.03 * fci, overhead=.6 * base, admin=.15 * base)
    parts = dict(steam=steam, cw=cw, elec=el, cip=cip)
    total = sum(items.values()) + util + bod
    return total, items, parts, bod


def cashflow(mb, Q, margin, scale=1.0, util_scale=1.0, detail=False):
    pe, fci, wc = capital(mb, Q, scale)
    ox, items, parts, bod = opex(mb, Q, fci, util_scale)
    cf = [-(fci + wc)]
    rows = []
    for y in range(10):
        dep = fci * MACRS[y] if y < 8 else 0
        gross = margin * Q
        ebt = gross - ox - ADV[y] - dep
        tax = ebt * TAX
        ncf = ebt - tax + dep + (wc if y == 9 else 0)
        cf.append(ncf)
        rows.append(dict(y=y + 1, gross=gross, opex=ox, adv=ADV[y], dep=dep, ebt=ebt,
                         tax=tax, ncf=ncf))
    return (cf, rows, fci, wc, ox) if detail else cf


def npw(cf, r):
    return sum(c / (1 + r) ** i for i, c in enumerate(cf))


def req_capacity(mb, margin, tgt):
    lo, hi = 5e3, 3e6
    for _ in range(60):
        mid = (lo + hi) / 2
        r = irr(cashflow(mb, mid, margin))
        lo, hi = (mid, hi) if (r is None or r < tgt) else (lo, mid)
    return hi
