#!/usr/bin/env python3
"""Mechanically derive scorer-rubric.md from rubric-requirements.md: drop the column naming the checklist and the arm-related text."""
import re
s = open("rubric-requirements.md", encoding="utf-8").read()
a = s.index("## 項目の点")
b = s.index("## 過程の指標")
body = s[a:b]
c = s.index("## 過程の指標"); d = s.index("## 採点の手順")
metrics = "\n".join(l for l in s[c:d].splitlines() if not l.startswith("| Q6"))
out = []
for l in body.splitlines():
    if l.startswith("「一覧での名前」") or l.startswith("A11 を除く22項目"):
        continue
    if l.startswith("| A") or l.startswith("| # | 正解の中身"):
        cells = l.split("|")
        # | '' | # | 正解の中身 | 一覧での名前 | ''
        l = "|".join(cells[:3] + [""])
    if l.startswith("**一覧は項目の話題を挙げるだけで"):
        l = l.replace("**一覧は項目の話題を挙げるだけで、下の結論は挙げていません。** 一覧をなぞっただけでは取れず、", "")
    out.append(l)
text = "# 採点表（要件定義書の採点）\n\n" + "\n".join(out) + "\n" + metrics + "\n"
text = text.replace("|---|---|---|\n| A1 ", "|---|---|\n| A1 ").replace("隠し項目（一覧に名前がない結論。7項目", "隠し項目（7項目")
open("scorer-rubric.md", "w", encoding="utf-8").write(text)
print(len(text))
