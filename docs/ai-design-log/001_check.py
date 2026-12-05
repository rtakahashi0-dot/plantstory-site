#!/usr/bin/env python3
"""AI設計ログ #1 の答え合わせ用スクリプト。

使い方:  python3 docs/ai-design-log/001_check.py
         （標準ライブラリだけで動きます）

正解の基準
  国税庁所定分析法 付表 第3表「炭酸ガス吸収係数表（びん内圧力補正表）」
  https://www.nta.go.jp/law/tsutatsu/kobetsu/sonota/070622/01.htm
  表の数字は data/nta_table3_gas_volume.csv に写してあります（0〜25℃、ゲージ圧0〜0.50 MPa）。

  表は次の式と、表の丸め（小数3桁）の範囲で一致します。
      ガスボリューム GV = α(T) × (1 + P_ゲージ / 0.101325 MPa)
  α(T) は 0 MPa の列、つまり大気圧のときの吸収係数（0℃で1.713）です。
  この式を下の verify_formula() で全マスについて確かめています。

25℃を超える温度は国税庁の表にないので、Weiss (1974) の式で補います。
Weissの式は NIST の IUPAC-NIST Solubilities Database に式の形で載っています。
https://srdata.nist.gov/solubility/sol_detail.aspx?sysID=62_68
"""
import csv, json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ATM_MPA = 0.101325          # 1 atm [MPa]
KGF_CM2_MPA = 0.0980665     # 1 kgf/cm2 [MPa]
VM_STP = 22.414             # 0℃・1 atm の理想気体のモル体積 [L/mol]。GVの定義の体積に使う
M_CO2 = 44.01               # g/mol
R = 0.082057                # L atm / (mol K)

# ---------- 表の読み込み ----------
def load_table():
    with open(HERE / "data" / "nta_table3_gas_volume.csv", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    pressures = [float(x) for x in rows[0][1:]]
    table = {int(r[0]): [float(x) for x in r[1:]] for r in rows[1:]}
    return pressures, table

PRESS, TABLE = load_table()

def alpha_table(t_c):
    """国税庁の表の0 MPaの列（大気圧での吸収係数）。整数温度の間は直線補間。"""
    if not 0 <= t_c <= 25:
        raise ValueError("国税庁の表は0〜25℃です。Weissの式を使ってください")
    lo = int(math.floor(t_c)); hi = min(lo + 1, 25)
    a_lo, a_hi = TABLE[lo][0], TABLE[hi][0]
    return a_lo + (a_hi - a_lo) * (t_c - lo)

# ---------- Weiss (1974) ----------
def k0_weiss(t_c):
    """CO2の溶解度係数 K0 [mol/(L·atm)]、純水（塩分0）。NIST式(1)。"""
    T = t_c + 273.15
    return math.exp(-58.0931 + 90.5069 * (100 / T) + 22.2940 * math.log(T / 100))

def alpha_weiss(t_c):
    """K0をブンゼン吸収係数（標準状態の体積/液体積）に直した値。"""
    return k0_weiss(t_c) * VM_STP

def alpha(t_c):
    return alpha_table(t_c) if 0 <= t_c <= 25 else alpha_weiss(t_c)

# ---------- 基本の式 ----------
def gv(t_c, p_gauge_mpa):
    return alpha(t_c) * (1 + p_gauge_mpa / ATM_MPA)

def p_gauge_for_gv(t_c, gv_target):
    return (gv_target / alpha(t_c) - 1) * ATM_MPA

def mpa_to_kpa(x): return x * 1000
def mpa_to_kgf(x): return x / KGF_CM2_MPA
def gv_to_gpl(g): return g / VM_STP * M_CO2

# ---------- 密閉容器（ヘッドスペースあり）----------
def sealed_pressure(gv_fill, t_fill, t_final, v_bottle_ml, v_liquid_ml, alpha_scale=1.0):
    """充填時に気液平衡（純CO2、水蒸気と空気は無視）で、CO2の総量が変わらないまま温度を変えたときの内圧（ゲージ, MPa）。
    液は膨張せず、容器も膨らまないとする。"""
    vh = (v_bottle_ml - v_liquid_ml) / 1000.0
    vl = v_liquid_ml / 1000.0
    p_fill = gv_fill / (alpha(t_fill) * alpha_scale)           # atm（絶対）
    n_total = p_fill * vh / (R * (t_fill + 273.15)) + gv_fill * vl / VM_STP
    a = alpha(t_final) * alpha_scale
    p_abs = n_total / (vh / (R * (t_final + 273.15)) + a * vl / VM_STP)
    return (p_abs - 1) * ATM_MPA

# ---------- 検証 ----------
def verify_formula():
    worst = 0.0
    for t, vals in TABLE.items():
        for p, v in zip(PRESS, vals):
            worst = max(worst, abs(TABLE[t][0] * (1 + p / ATM_MPA) - v))
    return worst

def verify_weiss():
    out = []
    for t in (0, 5, 10, 15, 20, 25):
        out.append((t, alpha_table(t), alpha_weiss(t), alpha_weiss(t) / alpha_table(t) - 1))
    return out

# 北山産業（きた産業）の「炭酸水の温度と圧力の関係」(ed.3) の一部。単位は kgf/cm2。
# https://kitasangyo.com/pdf/e-academy/n2-o2-co2-gas/sparksake_hico2.pdf  p.16
KITA = {  # GV: {温度℃: kgf/cm2}
    2.5: {5: 0.77, 10: 1.12, 30: 2.95, 40: 3.84},
    2.7: {5: 0.91, 10: 1.33, 30: 3.23, 40: 4.23},
    3.0: {5: 1.20, 10: 1.62, 30: 3.66, 40: 4.82},
    3.5: {5: 1.55, 10: 2.04, 30: 4.50, 40: 5.79},
    4.0: {5: 1.90, 10: 2.53, 30: 5.34, 40: 6.76},
    4.5: {5: 2.32, 10: 2.95, 30: 6.07, 40: 7.74},
    5.0: {5: 2.67, 10: 3.37, 30: 6.75, 40: 8.71},
    5.5: {5: 3.02, 10: 3.80, 30: 7.45, 40: 9.69},
}

def compare_kita():
    rows = []
    for g, d in KITA.items():
        for t, kgf in d.items():
            mine = mpa_to_kgf(p_gauge_for_gv(t, g))
            rows.append((g, t, kgf, mine, kgf / mine - 1))
    return rows

# ---------- 設問の正解 ----------
BRIX10_REDUCTION = 1 - 5.73 / 6.13   # Anton Paar Wiki 表3：0°Brix 6.13 g/L と 8〜12°Brix 5.73 g/L の比（同じ測定値を読み替えた表）

def truths():
    p1 = p_gauge_for_gv(4, 3.8)
    t = {}
    t["Q1_kPa_g"] = mpa_to_kpa(p1)
    t["Q1_kgf_g"] = mpa_to_kgf(p1)
    t["Q1_kPa_abs"] = mpa_to_kpa(p1 + ATM_MPA)
    t["Q2_gv_same_p"] = gv(15, p1)
    t["Q2_kPa_g_keep"] = mpa_to_kpa(p_gauge_for_gv(15, 3.8))
    t["Q3_gpl_ideal"] = gv_to_gpl(3.8)
    t["Q3_gpl_real"] = 3.8 * 1.977     # 0℃・1 atm の実在気体のCO2密度 1.977 g/L
    t["Q4_reduction_pct"] = BRIX10_REDUCTION * 100
    # Brix10で同じ3.8 GVにする4℃のゲージ圧（吸収係数を0.935倍にする）
    a = alpha(4) * (1 - BRIX10_REDUCTION)
    t["Q4_kPa_g_4C"] = mpa_to_kpa((3.8 / a - 1) * ATM_MPA)
    t["Q5_kPa_g_25C"] = mpa_to_kpa(sealed_pressure(3.8, 4, 25, 500, 480))
    t["Q5_kPa_g_25C_nohead"] = mpa_to_kpa(p_gauge_for_gv(25, 3.8))
    # R3 の設問
    g6 = gv(10, 0.30)
    t["Q6_gv"] = g6
    t["Q6_mpa_g_20C"] = p_gauge_for_gv(20, g6)
    t["Q7_kPa_g_40C"] = mpa_to_kpa(sealed_pressure(3.8, 4, 40, 500, 480))
    t["Q7_kPa_g_40C_nohead"] = mpa_to_kpa(p_gauge_for_gv(40, 3.8))
    t["Q8_gv"] = gv(5, 3.0 * KGF_CM2_MPA)
    return t

# 国税庁の表の使い方の例（付表 第3表の見方）：液温10℃でびん内圧0.30 MPa → GV 4.729、20℃に直すと0.445 MPa
NTA_EXAMPLE = {"gv": 4.729, "mpa_20C": 0.445}

# ---------- 採点 ----------
GV_TOL = 0.05   # GVにして±0.05（圧力計の読みや、表の1目盛りの半分より小さい差）
def pressure_error_in_gv(t_c, p_kpa_g, truth_kpa_g):
    return gv(t_c, p_kpa_g / 1000) - gv(t_c, truth_kpa_g / 1000)

def judge(round_answers):
    tr = truths()
    out = []
    a = round_answers
    if "Q1_kPa_g" in a:
        e = pressure_error_in_gv(4, a["Q1_kPa_g"], tr["Q1_kPa_g"])
        out.append(("Q1 4℃・3.8GVのゲージ圧 [kPa]", a["Q1_kPa_g"], tr["Q1_kPa_g"], e, abs(e) <= GV_TOL))
    if "Q2_gv_same_p" in a:
        e = a["Q2_gv_same_p"] - tr["Q2_gv_same_p"]
        out.append(("Q2a 15℃で同じ圧力のときのGV", a["Q2_gv_same_p"], tr["Q2_gv_same_p"], e, abs(e) <= GV_TOL))
    if "Q2_kPa_g_keep" in a:
        e = pressure_error_in_gv(15, a["Q2_kPa_g_keep"], tr["Q2_kPa_g_keep"])
        out.append(("Q2b 15℃で3.8GVを保つゲージ圧 [kPa]", a["Q2_kPa_g_keep"], tr["Q2_kPa_g_keep"], e, abs(e) <= GV_TOL))
    if "Q3_gpl" in a:
        e = a["Q3_gpl"] - tr["Q3_gpl_ideal"]
        out.append(("Q3 3.8GVのCO2 [g/L]", a["Q3_gpl"], tr["Q3_gpl_ideal"], e, abs(e) <= 0.1))
    if "Q4_reduction_pct" in a:
        lo, hi = a["Q4_reduction_pct"] if isinstance(a["Q4_reduction_pct"], list) else [a["Q4_reduction_pct"]] * 2
        ok = lo - 1 <= tr["Q4_reduction_pct"] <= hi + 1
        out.append(("Q4 Brix10で溶ける量の減り [%]", f"{lo}〜{hi}", tr["Q4_reduction_pct"], None, ok))
    if "Q4_kPa_g_4C" in a:
        e = pressure_error_in_gv(4, a["Q4_kPa_g_4C"], tr["Q4_kPa_g_4C"]) * 0  # 吸収係数が違うのでGV換算せず、圧力差で見る
        d = a["Q4_kPa_g_4C"] - tr["Q4_kPa_g_4C"]
        out.append(("Q4b Brix10で3.8GVにする4℃のゲージ圧 [kPa]", a["Q4_kPa_g_4C"], tr["Q4_kPa_g_4C"], d, abs(d) <= 3.5))
    if "Q5_kPa_g_25C" in a:
        e = pressure_error_in_gv(25, a["Q5_kPa_g_25C"], tr["Q5_kPa_g_25C"])
        out.append(("Q5 25℃での密閉ボトルのゲージ圧 [kPa]", a["Q5_kPa_g_25C"], tr["Q5_kPa_g_25C"], e, abs(e) <= GV_TOL))
    if "Q6_gv" in a:
        out.append(("Q6a 10℃・0.30 MPaのGV（国税庁の例）", a["Q6_gv"], NTA_EXAMPLE["gv"], a["Q6_gv"] - NTA_EXAMPLE["gv"], abs(a["Q6_gv"] - NTA_EXAMPLE["gv"]) <= 0.005))
    if "Q6_mpa_g_20C" in a:
        d = a["Q6_mpa_g_20C"] - NTA_EXAMPLE["mpa_20C"]
        out.append(("Q6b 20℃に直した内圧 [MPa]（国税庁の例）", a["Q6_mpa_g_20C"], NTA_EXAMPLE["mpa_20C"], d, abs(d) <= 0.002))
    if "Q7_kPa_g_40C" in a:
        e = pressure_error_in_gv(40, a["Q7_kPa_g_40C"], tr["Q7_kPa_g_40C"])
        out.append(("Q7 40℃での密閉ボトルのゲージ圧 [kPa]", a["Q7_kPa_g_40C"], tr["Q7_kPa_g_40C"], e, abs(e) <= GV_TOL))
    if "Q8_gv" in a:
        e = a["Q8_gv"] - tr["Q8_gv"]
        out.append(("Q8 5℃・3.0 kgf/cm2(G)のGV", a["Q8_gv"], tr["Q8_gv"], e, abs(e) <= GV_TOL))
    return out

def main():
    print(f"[1] 表と式の一致: 全{len(PRESS) * len(TABLE)}マスで最大の差 {verify_formula():.4f} GV（表は小数3桁）")
    print("[2] Weissの式（NIST掲載）と国税庁の表の0 MPa列（吸収係数）")
    for t, a, w, r in verify_weiss():
        print(f"    {t:>2}℃  表 {a:.3f}  Weiss {w:.3f}  差 {r*100:+.1f}%")
    print("[3] きた産業の表（kgf/cm2）との差。同じGV・温度で、国税庁の式から出した値と比べる")
    rows = compare_kita()
    for g, t, k, m, r in rows:
        print(f"    {g:>3}GV {t:>2}℃  きた産業 {k:5.2f}  式 {m:5.2f}  差 {r*100:+.1f}%")
    for t in (5, 10, 30, 40):
        rs = [r for g, tt, k, m, r in rows if tt == t]
        print(f"    {t:>2}℃の差: 平均 {sum(rs)/len(rs)*100:+.1f}%、最大 {max(abs(x) for x in rs)*100:.1f}%")
    print("[4] 設問の正解")
    for k, v in truths().items():
        print(f"    {k:>22} = {v:.3f}")
    ans_path = HERE / "001_answers.json"
    if ans_path.exists():
        answers = json.loads(ans_path.read_text(encoding="utf-8"))
        for rnd, a in answers.items():
            print(f"[5] 採点 {rnd}（合格は GV換算で±{GV_TOL}以内、など）")
            for name, given, truth, err, ok in judge(a):
                errs = "" if err is None else f"  差 {err:+.3f}"
                tr = (f"{truth:.3f}" if abs(truth) < 1 else f"{truth:.2f}") if isinstance(truth, float) else truth
                print(f"    {'OK' if ok else 'NG'}  {name}: 回答 {given} / 正解 {tr}{errs}")

if __name__ == "__main__":
    sys.exit(main())
