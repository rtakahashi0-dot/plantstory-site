# ラウンド3でエージェントが書いて実行したコード（記録用）
import csv, math
rows = list(csv.reader(open(__import__('pathlib').Path(__file__).parent / 'data' / 'nta_table3_gas_volume.csv')))
P = [float(x) for x in rows[0][1:]]
T = {int(r[0]): [float(x) for x in r[1:]] for r in rows[1:]}
ATM = 0.101325; KGF = 0.0980665; VM = 22.414; R = 0.082057

def alpha(t):
    """0〜25℃は国税庁の表（0 MPa列）。それ以外はNIST掲載のWeiss式（純水）をブンゼン係数に直して使う。"""
    if 0 <= t <= 25:
        lo = math.floor(t); hi = min(lo + 1, 25)
        return T[lo][0] + (T[hi][0] - T[lo][0]) * (t - lo)
    Tk = t + 273.15
    k0 = math.exp(-58.0931 + 90.5069 * (100 / Tk) + 22.2940 * math.log(Tk / 100))  # mol/(L atm)
    return k0 * VM

def gv(t, pg):  return alpha(t) * (1 + pg / ATM)
def pg(t, g):   return (g / alpha(t) - 1) * ATM

# Q6: 国税庁の補正表の使い方。液温10℃・びん内圧0.30 MPa（ゲージ）
g6 = gv(10, 0.30)
print(f"Q6 10℃・0.30 MPa(G) のGV = {g6:.3f}")
print(f"Q6 20℃に直したときの内圧 = {pg(20, g6):.4f} MPa(G)")
# Q7: 4℃で3.8GVに調整、500 mL（液480 mL）で密閉、40℃の倉庫に置く
Vh = 0.020; Vl = 0.480
n = (3.8 / alpha(4)) * Vh / (R * 277.15) + 3.8 * Vl / VM
p40 = n / (Vh / (R * 313.15) + alpha(40) * Vl / VM)
print(f"Q7 alpha(40℃)={alpha(40):.3f}  40℃の内圧 = {(p40-1)*ATM*1000:.1f} kPa(G) = {(p40-1)*ATM/KGF:.2f} kgf/cm2(G)")
print(f"   （表を25℃以降へ直線延長すると alpha={T[25][0]+(T[25][0]-T[24][0])*15:.3f} になり、使えない）")
# Q8: 圧力計が 3.0 kgf/cm2 を指している。ゲージ表示、液温5℃
mpa = 3.0 * KGF
print(f"Q8 3.0 kgf/cm2(G) = {mpa:.4f} MPa(G)  GV = {gv(5, mpa):.3f}")
print(f"   （もし絶対圧の読みだったら ゲージ {mpa-ATM:.4f} MPa、GV = {gv(5, mpa-ATM):.3f}）")
