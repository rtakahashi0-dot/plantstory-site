"""ノンアルビールの基本設計で、答えが物理と規格に合っているかを確かめる計算（下書き）。

条件V・LVでエージェントに渡す。どの関数も、何を前提にしたかを返り値に含める。
数値の出典は各関数の docstring に書く。近似の関数は、そう書いてある。
"""
from __future__ import annotations
import math

ETHANOL_DENSITY_20C = 0.78924  # g/mL, 20℃（CRC Handbook の一般値）
WATER_DENSITY_20C = 0.99820    # g/mL, 20℃


def abv_to_wt(abv_pct: float, liquid_density: float = 1.010) -> float:
    """アルコール分（体積%）を質量%に直す。近似。

    エタノールの体積×密度を液の密度で割る。体積の縮みは無視するので、数%の相対誤差がある。
    liquid_density はビールの密度 [g/mL]（エキス分で変わる。既定値は仮の値で、実測に置き換える）。
    """
    return abv_pct * ETHANOL_DENSITY_20C / liquid_density


def ethanol_balance(feed_L: float, feed_abv: float, product_abv: float,
                    removed_stream_abv: float) -> dict:
    """アルコールの収支。原料 = 製品 + 抜いた液（体積はそのまま足せると近似）。

    feed_L: 原料ビールの量 [L]、各 abv: アルコール分 [体積%]。
    返り値：製品量、抜いた液の量、除いたエタノール量 [L]。
    水を戻す（加水）工程がある場合は、この関数では扱わない。
    """
    if not (product_abv < feed_abv < removed_stream_abv):
        raise ValueError('product < feed < removed の順でないと収支が成り立たない')
    # feed*f = P*p + R*r, feed = P + R
    R = feed_L * (feed_abv - product_abv) / (removed_stream_abv - product_abv)
    P = feed_L - R
    return {
        'product_L': P, 'removed_L': R,
        'ethanol_in_L': feed_L * feed_abv / 100,
        'ethanol_removed_L': R * removed_stream_abv / 100,
        'yield_pct': P / feed_L * 100,
        'assumption': '体積は加成的、加水なし',
    }


def size_flow(annual_kL: float, days: float, hours_per_day: float, margin: float = 1.0) -> dict:
    """年間量と運転時間から、時間あたりの処理量 [L/h] を出す。margin は余裕の倍率。"""
    base = annual_kL * 1000 / (days * hours_per_day)
    return {'base_L_per_h': base, 'design_L_per_h': base * margin, 'margin': margin}


def boiling_temp_water(p_kPa_abs: float) -> float:
    """水の沸点 [℃] を絶対圧から出す（ビールの沸点の目安。エタノールがあると少し下がる）。

    Antoine 式、NIST Chemistry WebBook の水の係数（Stull 1947、255.9〜373 K）：
    log10(P[bar]) = 4.6543 - 1435.264 / (T[K] - 64.848)
    """
    A, B, C = 4.6543, 1435.264, -64.848
    p_bar = p_kPa_abs / 100
    T = B / (A - math.log10(p_bar)) - C
    return T - 273.15


def ethanol_hazard_check(ethanol_wt_pct: float) -> dict:
    """抜いたアルコール液が、消防法のアルコール類（危険物第4類）に当たるかの目安。

    アルコール類からは、炭素数1〜3の飽和1価アルコールの含有量が60%未満の水溶液を除く
    （危険物の規制に関する規則 第1条の3。条文番号と、60%が質量%であることは要確認）。
    """
    return {'ethanol_wt_pct': ethanol_wt_pct,
            'likely_hazardous': ethanol_wt_pct >= 60,
            'note': '60%は目安。所轄の消防に確認する'}


LIQUOR_TAX_BEER_PER_KL = 155_000  # 円/kL、2026年10月〜（財務省「酒税に関する資料」）


def liquor_tax_per_kL(abv_pct: float) -> int:
    """アルコール分1度以上なら酒類（酒税法第2条）。ビール系の税率を返す。1度未満は0。"""
    return LIQUOR_TAX_BEER_PER_KL if abv_pct >= 1.0 else 0


def pasteurization_equivalent(T_C: float, ref_T_C: float = 85.0, ref_min: float = 30.0,
                              z_C: float = 8.0) -> float:
    """基準の殺菌条件と同等になる加熱時間 [分] を出す。

    清涼飲料水の製造基準：pH4.0以上（pH4.6以上かつ水分活性0.94超を除く）は中心部85℃30分と同等以上。
    同等条件の式 t = F × 10^((基準温度 - T)/Z) は厚生労働省の清涼飲料水の手引き（000398573.pdf）による。
    Z値は対象の微生物で変わるので、引数で渡す（既定の8℃は手引きの例の1つ）。
    """
    return ref_min * 10 ** ((ref_T_C - T_C) / z_C)


def osmotic_pressure_ethanol(abv_pct: float, T_C: float = 5.0) -> float:
    """エタノールだけによる浸透圧 [bar] の目安。理想溶液の van 't Hoff 式。近似。

    実際の膜の運転圧は、エキス分と膜の性能（カタログ）で決まる。これは桁を見るためだけに使う。
    """
    mol_per_L = abv_pct / 100 * 1000 * ETHANOL_DENSITY_20C / 46.07
    return mol_per_L * 0.083145 * (T_C + 273.15)


def simple_economics(capex_yen: float, annual_cash_in_yen: float, extra_costs_by_year=()) -> dict:
    """単純回収年数。年ごとの特別費用（広告など）を引いて、累計が投資額を超える年を返す。税は扱わない。"""
    cum = -capex_yen
    years = []
    for y in range(1, 21):
        extra = extra_costs_by_year[y - 1] if y - 1 < len(extra_costs_by_year) else 0
        cum += annual_cash_in_yen - extra
        years.append(cum)
        if cum >= 0:
            return {'payback_year': y, 'cumulative': years}
    return {'payback_year': None, 'cumulative': years}


if __name__ == '__main__':
    print(size_flow(300, 240, 8))
    print(ethanol_balance(1000, 5.5, 0.04, 40))
    for p in (10, 15, 20):
        print(p, 'kPa abs ->', round(boiling_temp_water(p), 1), '℃')
    print('101.325 kPa ->', round(boiling_temp_water(101.325), 2))
    print('5.5% ->', round(abv_to_wt(5.5), 2), 'wt%')
    print('tax', liquor_tax_per_kL(5.5), liquor_tax_per_kL(0.5))
    print('72℃ equiv', round(pasteurization_equivalent(72), 2), 'min')
    print('osm', round(osmotic_pressure_ethanol(5.5), 1), 'bar')
