#!/usr/bin/env python3
"""dist/ の検証: HTMLのタグ対応、JSON-LD、内部リンク、robots.txt、sitemap、llms.txt。  使い方: npm run build && npm run check"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

DIST = Path(__file__).resolve().parent.parent / "dist"
BASE = "https://plantstory.net"
VOID = {"meta", "link", "input", "br", "hr", "img", "source", "path", "circle", "rect", "line", "stop"}
errors = []

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.ld, self.ids, self.links, self.h1 = [], [], set(), [], 0
        self._ld = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID: self.stack.append(tag)
        if "id" in a: self.ids.add(a["id"])
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "h1": self.h1 += 1
        if tag == "script" and a.get("type") == "application/ld+json": self._ld = []
    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.add(a["id"])
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack or self.stack[-1] != tag:
            errors.append(f"{self.name}: タグ不一致 </{tag}> open={self.stack[-3:]}"); 
            if tag in self.stack:
                while self.stack[-1] != tag: self.stack.pop()
                self.stack.pop()
            return
        self.stack.pop()
        if tag == "script" and self._ld is not None:
            self.ld.append("".join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self._ld is not None: self._ld.append(d)

pages = {}
for f in sorted(DIST.rglob("*.html")):
    rel = "/" + str(f.relative_to(DIST)).replace("index.html", "")
    p = P(); p.name = rel; p.feed(f.read_text(encoding="utf-8")); p.close()
    if p.stack: errors.append(f"{rel}: 閉じ忘れ {p.stack}")
    if p.h1 != 1: errors.append(f"{rel}: h1が{p.h1}個")
    types = []
    for raw in p.ld:
        try: j = json.loads(raw)
        except Exception as e: errors.append(f"{rel}: JSON-LDが壊れている {e}"); continue
        def walk(x):
            if isinstance(x, dict):
                if "@type" in x: types.append(x["@type"])
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(j)
    if rel.startswith("/articles/") and rel != "/articles/":
        for t in ("TechArticle", "BreadcrumbList", "Organization"):
            if t not in types: errors.append(f"{rel}: JSON-LDに{t}がない")
    pages[rel] = p
    print(f"OK  {rel:36s} JSON-LD types={sorted(set(types))}")

for rel, p in pages.items():
    for h in p.links:
        u = urlparse(h)
        if u.scheme in ("http", "https", "mailto"): continue
        tgt = u.path or rel
        if tgt not in pages and not (DIST / tgt.lstrip("/")).exists(): errors.append(f"{rel}: リンク切れ {h}")
        elif u.fragment and tgt in pages and u.fragment not in pages[tgt].ids: errors.append(f"{rel}: アンカー切れ {h}")

rb = (DIST / "robots.txt").read_text(encoding="utf-8")
for b in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Google-Extended"]:
    if not re.search(rf"User-agent: {b}\nAllow: /", rb): errors.append(f"robots: {b} 未許可")
if "Disallow" in rb: errors.append("robots: Disallowがある")
for sm in DIST.glob("sitemap-*.xml"):
    for loc in re.findall(r"<loc>(.*?)</loc>", sm.read_text(encoding="utf-8")):
        if loc.endswith(".xml"): continue
        if loc.replace(BASE, "") not in pages: errors.append(f"sitemap: {loc} が存在しない")
if not (DIST / "llms.txt").read_text(encoding="utf-8").startswith("# "): errors.append("llms.txt: 形式")

if errors:
    print("\n".join("ERROR " + e for e in errors)); sys.exit(1)
print(f"\nALL CHECKS PASSED ({len(pages)} pages)")
