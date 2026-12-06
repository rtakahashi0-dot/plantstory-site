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
