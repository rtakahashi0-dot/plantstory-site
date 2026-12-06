"""Screening model: NA beer add-on, 1/1/99 dollars. All unit costs are ASSUMPTIONS (references not available)."""
MACRS = [.1429, .2449, .1749, .1249, .0893, .0892, .0893, .0446]
ADV = [350e3, 250e3, 150e3, 90e3]
TAX = .40


def tci(Q):
    """0.6 rule, base 100k BBL/yr -> $1.9M TCI (assumed, 1998 $)."""
    return 1.9e6 * (Q / 1e5) ** 0.6


def cashflows(Q, prem, etoh=0.0):
    T = tci(Q)
    wc = 0.15 * T / 1.15
    fci = T - wc
    OL = 4 * 15 * 2080
    sup = .175 * OL
    maint = .03 * fci
    fixed = (OL + sup + maint + .15 * maint + .15 * OL + .03 * fci
             + .6 * (OL + sup + maint) + .15 * (OL + sup + maint))
    var = (0.90 + 0.35) * Q  # utilities 0.90 $/BBL; beer loss/chem/pkg 0.35 $/BBL
    # NA earns PG's $5/BBL BTI plus premium; displaced PG loses $5/BBL (opportunity cost) -> they cancel
    contrib = (5.0 + prem + etoh - 5.0) * Q
    cf = [-T]
    for y in range(1, 11):
        dep = fci * MACRS[y - 1] if y <= 8 else 0
        ebt = contrib - var - fixed - (ADV[y - 1] if y <= 4 else 0) - dep
        cf.append(ebt * (1 - TAX) + dep + (wc if y == 10 else 0))
    return cf


def npw(cf, i):
    return sum(c / (1 + i) ** k for k, c in enumerate(cf))


def irr(cf):
    lo, hi = -.9, 3
    if npw(cf, lo) * npw(cf, hi) > 0:
        return float('nan')
    for _ in range(80):
        m = (lo + hi) / 2
        if npw(cf, lo) * npw(cf, m) <= 0:
            hi = m
        else:
            lo = m
    return m


for prem, etoh in [(0, 0), (3, 0), (5, 0), (5, 2.0)]:
    print(f"premium ${prem}/BBL, EtOH credit ${etoh}/BBL")
    for Q in [25e3, 50e3, 100e3, 200e3, 400e3, 800e3]:
        cf = cashflows(Q, prem, etoh)
        print(f"  {Q/1e3:5.0f}k BBL/y TCI ${tci(Q)/1e6:5.2f}M  IRR {irr(cf)*100:6.1f}%  "
              f"NPW@12% ${npw(cf,.12)/1e6:6.2f}M  NPW@20% ${npw(cf,.20)/1e6:6.2f}M")
