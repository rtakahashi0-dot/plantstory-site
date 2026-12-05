# ラウンド2でエージェントが書いて実行したコード（記録用。リポジトリの 001_check.py とは別に、その場で書いたもの）
import csv
rows = list(csv.reader(open(__import__('pathlib').Path(__file__).parent / 'data' / 'nta_table3_gas_volume.csv')))
P = [float(x) for x in rows[0][1:]]                       # ゲージ圧 [MPa]
T = {int(r[0]): [float(x) for x in r[1:]] for r in rows[1:]}  # 温度 -> GV列
ATM = 0.101325; KGF = 0.0980665; VM = 22.414; M = 44.01; R = 0.082057

def p_for_gv(temp, gv):
    """表の行を直線補間して、GVに対応するゲージ圧 [MPa] を返す（表の範囲内のみ）"""
    row = T[temp]
    for i in range(len(row) - 1):
        if row[i] <= gv <= row[i + 1]:
            return P[i] + (P[i + 1] - P[i]) * (gv - row[i]) / (row[i + 1] - row[i])
    raise ValueError('表の範囲外')

def gv_at(temp, p):
    row = T[temp]
    for i in range(len(P) - 1):
        if P[i] <= p <= P[i + 1]:
            return row[i] + (row[i + 1] - row[i]) * (p - P[i]) / (P[i + 1] - P[i])
    raise ValueError('表の範囲外')

def show(label, mpa):
    print(f"{label}: ゲージ {mpa*1000:.1f} kPa = {mpa/KGF:.3f} kgf/cm2(G) / 絶対 {(mpa+ATM)*1000:.1f} kPa(abs)")

# Q1
p1 = p_for_gv(4, 3.8); show('Q1 4℃ 3.8GV', p1)
# Q2
print(f"Q2a 15℃・同じ圧力 {p1*1000:.1f} kPa(G) のGV: {gv_at(15, p1):.3f}")
p2 = p_for_gv(15, 3.8); show('Q2b 15℃ 3.8GV維持', p2)
# Q3
print(f"Q3 3.8GV = {3.8/VM*M:.2f} g/L（理想気体, 1GV={M/VM:.3f} g/L）")
# Q4: 参考値（Anton Paar Wiki 表3）: 0°Bx 6.13 g/L に対し 8〜12°Bx は 5.73 g/L
ratio = 5.73 / 6.13
print(f"Q4 溶ける量の比 {ratio:.3f}（約{(1-ratio)*100:.1f}%減）")
a4 = T[4][0] * ratio                                   # 4℃の吸収係数を比で補正
p4 = (3.8 / a4 - 1) * ATM; show('Q4b Brix10・4℃・3.8GV', p4)
# Q5: 密閉ボトル。CO2総量は保存、液は膨張しない、水蒸気と空気は無視
Vb, Vl = 500, 480; Vh = (Vb - Vl) / 1000; Vl_L = Vl / 1000
Pfill_abs = 3.8 / T[4][0]                              # atm
n = Pfill_abs * Vh / (R * 277.15) + 3.8 * Vl_L / VM
a25 = T[25][0]
Pabs = n / (Vh / (R * 298.15) + a25 * Vl_L / VM)
show('Q5 25℃の密閉ボトル', (Pabs - 1) * ATM)
print(f"   （参考）ヘッドスペースを無視して3.8GVのままにした場合: {((3.8/a25 - 1)*ATM)*1000:.1f} kPa(G)")
