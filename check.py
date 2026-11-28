#!/usr/bin/env python3
"""public/ の検証: HTML構文（タグの対応）、JSON-LD、内部リンク、robots/sitemap/llms、問い形式の見出し。"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).parent
PUB = ROOT / "public"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["base_url"]
VOID = {"meta", "link", "input", "br", "hr", "img"}
errors, warnings = [], []


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.ld, self._in_ld, self.ids, self.links = [], [], False, set(), []
        self.h2 = []; self._h2 = None; self.after_h2 = []; self.canon = None; self.title = ""; self._t = False
        self.seen_h1 = 0; self.noindex = False; self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if tag not in VOID: self.stack.append(tag)
        if "id" in a: self.ids.add(a["id"])
        if tag == "a" and a.get("href"): self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical": self.canon = a.get("href")
        if tag == "meta" and a.get("name") == "robots" and "noindex" in a.get("content", ""): self.noindex = True
        if tag == "h1": self.seen_h1 += 1
        if tag == "title": self._t = True
        if tag == "script" and a.get("type") == "application/ld+json": self._in_ld = True; self._buf = []
        if tag == "h2": self._h2 = []
        if tag == "p" and "answer" in (a.get("class") or "") and self.h2 and self.after_h2 and self.after_h2[-1] is None:
            self.after_h2[-1] = True

    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack or self.stack[-1] != tag:
            errors.append(f"タグ不一致: </{tag}> (open={self.stack[-3:]})")
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag: self.stack.pop()
                self.stack.pop()
            return
        self.stack.pop()
        if tag == "script" and self._in_ld:
            self.ld.append("".join(self._buf)); self._in_ld = False
        if tag == "title": self._t = False
        if tag == "h2":
            self.h2.append("".join(self._h2)); self._h2 = None; self.after_h2.append(None)

    def handle_data(self, d):
        if self._in_ld: self._buf.append(d)
        if self._t: self.title += d
        if self._h2 is not None: self._h2.append(d)


pages = {}
for f in sorted(PUB.rglob("*.html")):
    rel = "/" + str(f.relative_to(PUB)).replace("index.html", "")
    p = P()
    p.feed(f.read_text(encoding="utf-8")); p.close()
    if p.stack: errors.append(f"{rel}: 閉じ忘れ {p.stack}")
    pages[rel] = p
    if p.lang != "ja": errors.append(f"{rel}: lang!=ja")
    if p.seen_h1 != 1 and rel != "/404.html": errors.append(f"{rel}: h1が{p.seen_h1}個")
    if not p.title.strip(): errors.append(f"{rel}: title空")
    types = []
    for raw in p.ld:
        try:
            j = json.loads(raw)
        except Exception as e:
            errors.append(f"{rel}: JSON-LDが壊れている {e}"); continue
        def walk(x):
            if isinstance(x, dict):
                if "@type" in x: types.append(x["@type"])
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(j)
        if isinstance(j, dict) and j.get("@context") != "https://schema.org": errors.append(f"{rel}: @context不正")
    if rel not in ("/404.html",):
        if rel != "/" and "BreadcrumbList" not in types: errors.append(f"{rel}: BreadcrumbListなし")
        if "FAQPage" not in types: warnings.append(f"{rel}: FAQPageなし")
        if rel.startswith("/articles/") and rel != "/articles/":
            for t in ("TechArticle", "FAQPage", "Organization", "Person"):
                if t not in types: errors.append(f"{rel}: {t} がJSON-LDにない")
            if "Person" in types and "author" not in " ".join(p.ld): errors.append(f"{rel}: author なし")
            # 見出しは問い形式か、直後に答えがあるか
            for h, ok in zip(p.h2, p.after_h2):
                if not h.endswith("？"): errors.append(f"{rel}: 見出しが問い形式でない: {h}")
                if not ok: errors.append(f"{rel}: 見出し直後に答え段落がない: {h}")
            if len(p.h2) != 6: errors.append(f"{rel}: H2が6個でない ({len(p.h2)})")
    if p.canon and p.canon != BASE + rel and rel != "/404.html": errors.append(f"{rel}: canonical不一致 {p.canon}")
    print(f"OK  {rel:34s} JSON-LD={len(p.ld)} types={sorted(set(map(str,types)))}")

# 内部リンクとアンカー
for rel, p in pages.items():
    for h in p.links:
        u = urlparse(h)
        if u.scheme in ("http", "https", "mailto"): continue
        tgt = u.path or rel
        if tgt not in pages and not (PUB / tgt.lstrip("/")).exists():
            errors.append(f"{rel}: リンク切れ {h}")
        elif u.fragment and tgt in pages and u.fragment not in pages[tgt].ids:
            errors.append(f"{rel}: アンカー切れ {h}")

# sitemap
sm = (PUB / "sitemap.xml").read_text(encoding="utf-8")
for loc in re.findall(r"<loc>(.*?)</loc>", sm):
    path = loc.replace(BASE, "")
    if path not in pages: errors.append(f"sitemap: {loc} が存在しない")
    elif pages[path].noindex: errors.append(f"sitemap: noindexページ {loc}")
import xml.dom.minidom; xml.dom.minidom.parseString(sm)

# robots
rb = (PUB / "robots.txt").read_text(encoding="utf-8")
for b in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Google-Extended"]:
    if not re.search(rf"User-agent: {b}\nAllow: /", rb): errors.append(f"robots: {b} 未許可")
if re.search(r"Disallow:\s*/", rb): errors.append("robots: Disallowがある")
if "Sitemap:" not in rb: errors.append("robots: Sitemapなし")
ll = (PUB / "llms.txt").read_text(encoding="utf-8")
if not ll.startswith("# "): errors.append("llms.txt: H1で始まっていない")

for w in warnings: print("WARN", w)
if errors:
    print("\n".join("ERROR " + e for e in errors)); sys.exit(1)
print(f"\nALL CHECKS PASSED ({len(pages)} html pages)")
