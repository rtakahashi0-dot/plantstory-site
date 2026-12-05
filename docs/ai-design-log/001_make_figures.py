#!/usr/bin/env python3
"""記事の図1・図2を、001_check.py の計算結果から作る。数字は手で書かない。

出力:
  public/images/articles/ai-design-log-001/fig1-pressure-vs-temp.svg  （X・LinkedIn用に .png も作る）
  public/images/articles/ai-design-log-001/fig2-sealed-bottle.svg
  src/components/figures/AiLog001Pressure.astro
  src/components/figures/AiLog001Sealed.astro
  public/images/thumbs/ai-design-log-001.svg
"""
import importlib.util, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
spec = importlib.util.spec_from_file_location("chk", HERE / "001_check.py")
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)

INK, PAPER, TEAL, SOFT, MUTE = "#1F1D1A", "#F4F0E8", "#2F5D62", "#C9D6D3", "#6b665d"
FONT = "Hiragino Sans, Noto Sans JP, Noto Sans CJK JP, sans-serif"
W, H = 440, 400
L, Rr, Tp, B = 54, 16, 18, 62
PW, PH = W - L - Rr, H - Tp - B

def sx(x, x0, x1): return L + (x - x0) / (x1 - x0) * PW
def sy(y, y0, y1): return Tp + PH - (y - y0) / (y1 - y0) * PH

def wrap(inner, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{label}" style="width: 100%; height: auto; display: block;" font-family="{FONT}">\n'
            f'  <rect width="{W}" height="{H}" fill="{PAPER}" />\n{inner}</svg>\n')

def axes(x0, x1, xt, y0, y1, yt, xlabel, ylabel, ytick_fmt="{:.0f}"):
    s = ""
    for y in yt:
        yy = sy(y, y0, y1)
        s += f'  <line x1="{L}" y1="{yy:.1f}" x2="{L+PW}" y2="{yy:.1f}" stroke="{SOFT}" stroke-width="1" />\n'
        s += f'  <text x="{L-7}" y="{yy+4.5:.1f}" text-anchor="end" fill="{INK}" font-size="13">{ytick_fmt.format(y)}</text>\n'
    for x in xt:
        xx = sx(x, x0, x1)
        s += f'  <line x1="{xx:.1f}" y1="{Tp+PH}" x2="{xx:.1f}" y2="{Tp+PH+5}" stroke="{INK}" stroke-width="1.5" />\n'
        s += f'  <text x="{xx:.1f}" y="{Tp+PH+20}" text-anchor="middle" fill="{INK}" font-size="13">{x}</text>\n'
    s += f'  <path d="M{L} {Tp} V{Tp+PH} H{L+PW}" fill="none" stroke="{INK}" stroke-width="1.8" />\n'
    s += f'  <text x="{L+PW/2:.1f}" y="{Tp+PH+40}" text-anchor="middle" fill="{INK}" font-size="13.5">{xlabel}</text>\n'
    s += f'  <text x="14" y="{Tp+PH/2:.1f}" text-anchor="middle" fill="{INK}" font-size="13.5" transform="rotate(-90 14 {Tp+PH/2:.1f})">{ylabel}</text>\n'
    return s

def polyline(pts, color, width, dash=None):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'  <polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{da} />\n'

def cross(x, y, r=5.5):
    return (f'  <path d="M{x-r:.1f} {y-r:.1f} L{x+r:.1f} {y+r:.1f} M{x-r:.1f} {y+r:.1f} L{x+r:.1f} {y-r:.1f}" '
            f'stroke="{INK}" stroke-width="2.4" stroke-linecap="round" />\n')

# ---------- 図1：3.8 GVに必要なゲージ圧と液温 ----------
def fig1():
    x0, x1, y0, y1 = 0, 25, 0, 550
    inner = axes(x0, x1, [0, 5, 10, 15, 20, 25], y0, y1, [0, 100, 200, 300, 400, 500], "液温（℃）", "ゲージ圧（kPa）")
    temps = [t / 2 for t in range(0, 51)]
    for g, color, w in ((3.0, MUTE, 1.6), (4.5, MUTE, 1.6), (3.8, TEAL, 3.4)):
        pts = [(sx(t, x0, x1), sy(chk.mpa_to_kpa(chk.p_gauge_for_gv(t, g)), y0, y1)) for t in temps]
        inner += polyline(pts, color, w)
        ty = chk.mpa_to_kpa(chk.p_gauge_for_gv(25, g))
        inner += f'  <text x="{sx(25,x0,x1)-4:.1f}" y="{sy(ty,y0,y1)-7:.1f}" text-anchor="end" fill="{color if g==3.8 else INK}" font-size="13" font-weight="{600 if g==3.8 else 400}">{g} GV</text>\n'
    # R1の回答（×）と正解（線上の点）
    marks = [(4, 155, chk.mpa_to_kpa(chk.p_gauge_for_gv(4, 3.8)), "left"),
             (15, 285, chk.mpa_to_kpa(chk.p_gauge_for_gv(15, 3.8)), "right")]
    for t, ans, truth, side in marks:
        x = sx(t, x0, x1); ya = sy(ans, y0, y1); yt = sy(truth, y0, y1)
        inner += f'  <line x1="{x:.1f}" y1="{ya:.1f}" x2="{x:.1f}" y2="{yt:.1f}" stroke="{INK}" stroke-width="1.4" />\n'
        inner += f'  <circle cx="{x:.1f}" cy="{yt:.1f}" r="4.6" fill="{TEAL}" stroke="{PAPER}" stroke-width="1.5" />\n'
        inner += cross(x, ya)
        diff = ans - truth
        sign = "＋" if diff > 0 else "−"
        if diff < 0:
            inner += f'  <text x="{x+10:.1f}" y="{ya+19:.1f}" text-anchor="start" fill="{INK}" font-size="13">{ans} kPa（{sign}{abs(diff):.0f}）</text>\n'
        else:
            inner += f'  <text x="{x-10:.1f}" y="{ya-5:.1f}" text-anchor="end" fill="{INK}" font-size="13">{ans} kPa（{sign}{abs(diff):.0f}）</text>\n'
    # 凡例
    lx, ly = L + 12, Tp + 14
    inner += f'  <circle cx="{lx+5}" cy="{ly-4}" r="4.6" fill="{TEAL}" />\n  <text x="{lx+16}" y="{ly}" fill="{INK}" font-size="13">正解（国税庁の表）</text>\n'
    inner += cross(lx + 5, ly + 19, 5) + f'  <text x="{lx+16}" y="{ly+23}" fill="{INK}" font-size="13">AIの最初の回答</text>\n'
    label = ("4℃から25℃までの液温と、ガスボリューム3.0、3.8、4.5を保つのに必要なゲージ圧の関係。温度が上がるほど必要な圧力は急に高くなる。"
             "3.8の線の4℃と15℃に、AIの最初の回答（155と285キロパスカル）がバツ印で、正解の点から5キロと8キロずれて並ぶ")
    return wrap(inner, label)

# ---------- 図2：ヘッドスペースを数えないときの、内圧の見積もりの過大分 ----------
def over(t, vb, vl):
    fixed = chk.mpa_to_kpa(chk.p_gauge_for_gv(t, 3.8))
    sealed = chk.mpa_to_kpa(chk.sealed_pressure(3.8, 4, t, vb, vl))
    return fixed - sealed

def fig2():
    x0, x1, y0, y1 = 4, 40, 0, 160
    inner = axes(x0, x1, [4, 10, 20, 30, 40], y0, y1, [0, 50, 100, 150], "保管温度（℃）", "液のGV固定による過大分（kPa）")
    xb = sx(25, x0, x1)
    inner += f'  <line x1="{xb:.1f}" y1="{Tp}" x2="{xb:.1f}" y2="{Tp+PH}" stroke="{MUTE}" stroke-width="1.2" stroke-dasharray="4 4" />\n'
    inner += f'  <text x="{xb+5:.1f}" y="{Tp+PH-8}" fill="{MUTE}" font-size="12">25℃より右は別の式</text>\n'
    temps = [4 + i * 0.5 for i in range(0, 73)]
    for (vb, vl, color, w, tag) in ((500, 480, TEAL, 3.4, "20"), (500, 400, INK, 2.2, "100")):
        pts = [(sx(t, x0, x1), sy(over(t, vb, vl), y0, y1)) for t in temps]
        inner += polyline(pts, color, w)
        for t in (25, 40):
            v = over(t, vb, vl)
            x = sx(t, x0, x1); y = sy(v, y0, y1)
            inner += f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.4" fill="{color}" stroke="{PAPER}" stroke-width="1.5" />\n'
            inner += f'  <text x="{x-9:.1f}" y="{y-8:.1f}" text-anchor="end" fill="{color}" font-size="13" font-weight="600">＋{v:.0f}</text>\n'
    lx, ly = L + 12, Tp + 14
    inner += polyline([(lx, ly - 4), (lx + 26, ly - 4)], TEAL, 3.4) + f'  <text x="{lx+34}" y="{ly}" fill="{INK}" font-size="13">ヘッドスペース20 mL（500 mL・液480 mL）</text>\n'
    inner += polyline([(lx, ly + 19), (lx + 26, ly + 19)], INK, 2.2) + f'  <text x="{lx+34}" y="{ly+23}" fill="{INK}" font-size="13">ヘッドスペース100 mL（液400 mL）</text>\n'
    o20_25, o20_40 = over(25, 500, 480), over(40, 500, 480)
    o100_25, o100_40 = over(25, 500, 400), over(40, 500, 400)
    label = ("4℃で3.8GVに調整して密閉したボトルを温めたとき、液のガスボリュームを3.8に固定する見積もりが、実際の内圧より高く出る量。"
             f"ヘッドスペース20ミリリットルでは25℃で{o20_25:.0f}、40℃で{o20_40:.0f}キロパスカル。"
             f"100ミリリットルでは25℃で{o100_25:.0f}、40℃で{o100_40:.0f}キロパスカル。温度が高く、ヘッドスペースが大きいほどずれが広がる")
    return wrap(inner, label)

def thumb():
    pts = []
    for i in range(0, 41):
        t = i / 40 * 25
        g = chk.mpa_to_kpa(chk.p_gauge_for_gv(t, 3.8))
        pts.append((24 + i / 40 * 112, 82 - (g / 450) * 62))
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" width="160" height="100" role="img" aria-labelledby="t d">
  <title id="t">液温が上がるほど必要な圧力が急に上がる曲線</title>
  <desc id="d">縦軸が圧力、横軸が液温の簡単なグラフ。右上がりの太い曲線と、線から少しずれた×印がある。</desc>
  <rect width="160" height="100" fill="{SOFT}"/>
  <path d="M24 12 V86 H144" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="{d}" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M92 52 L104 64 M104 52 L92 64" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
</svg>
'''

def main():
    out = ROOT / "public/images/articles/ai-design-log-001"; out.mkdir(parents=True, exist_ok=True)
    comp = ROOT / "src/components/figures"
    for name, svg, comp_name in (("fig1-pressure-vs-temp", fig1(), "AiLog001Pressure"), ("fig2-sealed-bottle", fig2(), "AiLog001Sealed")):
        (out / f"{name}.svg").write_text(svg, encoding="utf-8")
        (comp / f"{comp_name}.astro").write_text("---\n---\n" + svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", "-w", "1320", "-b", PAPER, "-o", str(out / f"{name}.png"), str(out / f"{name}.svg")], check=True)
    (ROOT / "public/images/thumbs/ai-design-log-001.svg").write_text(thumb(), encoding="utf-8")

if __name__ == "__main__":
    main()
