# Screening economics for NA beer plant (English units). All inputs are ASSUMPTIONS.
MACRS = [.1429, .2449, .1749, .1249, .0893, .0892, .0893, .0446]
ADV = [350e3, 250e3, 150e3, 90e3] + [0] * 6
TAX = 0.40


def irr(cf):
    lo, hi = -0.9, 5

    def f(r):
        return sum(c / (1 + r) ** i for i, c in enumerate(cf))

    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return m


def run(Q, margin, fci0=2.4e6, q0=1e5, util=0.35, infl=1.025 ** 3):
    fci = fci0 * (Q / q0) ** 0.6 * infl
    wc = fci * 0.15 / 0.85
    OL = 4 * 2080 * 14.0
    sup = .175 * OL
    mnt = .03 * fci
    base = OL + sup + mnt
    opex = (base + .15 * mnt + .15 * OL + .03 * fci + .6 * base + .15 * base
            + util * Q)
    cf = [-(fci + wc)]
    for y in range(10):
        dep = fci * MACRS[y] if y < 8 else 0
        ebt = margin * Q - opex - ADV[y] - dep
        cf.append(ebt * (1 - TAX) + dep + (wc if y == 9 else 0))
    return irr(cf), fci + wc, opex


if __name__ == "__main__":
    cases = [("equal netback, no premium", -5), ("premium $4 only", -1),
             ("excise saved $18, no premium", 13), ("excise saved + $4", 17)]
    for lab, m in cases:
        print(lab)
        for Q in (2.5e4, 5e4, 1e5, 2e5, 4e5):
            r, tci, ox = run(Q, m)
            s = 'n/a' if r is None else f'{r * 100:6.1f}%'
            print(f"  Q={Q:8.0f} bbl/y TCI=${tci / 1e6:5.2f}M "
                  f"opex=${ox / Q:5.2f}/bbl IRR={s}")
