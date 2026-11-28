#!/usr/bin/env python3
"""plantstory 静的サイトの生成スクリプト（Python標準ライブラリのみ）。

使い方:  python3 build.py        -> public/ に出力
         python3 build.py --check -> 出力後に検証（HTML構文・JSON-LD・リンク）
"""
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "public"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["base_url"].rstrip("/")
STEPS = SITE["steps"]
STEP_BY_SLUG = {s["slug"]: s for s in STEPS}
UPDATED = SITE["site_updated"]

AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",
    "PerplexityBot", "Perplexity-User",
    "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
    "Google-Extended", "Googlebot", "Bingbot",
    "Applebot", "Applebot-Extended", "DuckAssistBot", "Amazonbot",
    "Meta-ExternalAgent", "MistralAI-User", "cohere-ai", "CCBot", "YouBot",
]
TABLE_ITEMS = ["処理能力", "CIP対応", "接液材質", "エネルギー", "価格帯", "国内代理店"]
PLACEHOLDER_MARKS = ("【", "未記入")


def esc(s):
    return html.escape(str(s), quote=True)


def url(path):
    return BASE + path


def cite(text):
    """本文中の [1] を出典リンクにする。"""
    return re.sub(r"\[(\d+)\]", lambda m: f'<a href="#src-{m.group(1)}">[{m.group(1)}]</a>', esc(text))


def src_cell(src):
    if not src:
        return "—"
    nums = src if isinstance(src, list) else [src]
    return cite("".join(f"[{n}]" for n in nums))


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def org():
    return {"@type": "Organization", "@id": url("/#organization"), "name": SITE["site_name"],
            "alternateName": SITE["site_name_ja"], "url": url("/"),
            "logo": url("/favicon.svg"), "sameAs": [SITE["x_url"]]}


def person():
    a = SITE["author"]
    return {"@type": "Person", "@id": url("/#author"), "name": a["name"],
            "description": a["description"], "url": url(a["url_path"])}


def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)}
                                for i, (n, p) in enumerate(items)]}


def faq(pairs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


NAV = [("ホーム", "/"), ("工程から探す", "/process/"), ("記事一覧", "/articles/"), ("運営について", "/about/"), ("問い合わせ", "/contact/")]


def layout(path, title, desc, body, ld=(), crumbs=None, noindex=False, og_type="website"):
    canonical = url(path)
    nav = ""
    for n, p in NAV:
        cur = ' aria-current="page"' if (p == path or (p != "/" and path.startswith(p))) else ""
        nav += f'<li><a href="{p}"{cur}>{n}</a></li>'

    bc = ""
    if crumbs:
        lis = "".join(
            f'<li><a href="{p}">{esc(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{esc(n)}</li>'
            for i, (n, p) in enumerate(crumbs))
        bc = f'<nav class="breadcrumb" aria-label="パンくずリスト"><ol>{lis}</ol></nav>'
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'
    full_title = title if path == "/" else f"{title} | {SITE['site_name']}"
    ldhtml = "\n".join(jsonld(x) for x in ld)
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">
<meta property="og:site_name" content="{esc(SITE['site_name'])}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary">
<meta name="twitter:site" content="@{SITE['x_handle']}">
{ldhtml}
</head>
<body>
<a class="skip" href="#main">本文へ移動</a>
<header class="site"><div class="wrap">
<a class="brand" href="/">{esc(SITE['site_name'])}<small>{esc(SITE['site_name_ja'])}</small></a>
<nav class="main" aria-label="主なページ"><ul>{nav}</ul></nav>
</div></header>
<main id="main"><div class="wrap">
{bc}
{body}
</div></main>
<footer class="site"><div class="wrap">
<p>{esc(SITE['site_name'])}：{esc(SITE['tagline'])}</p>
<ul><li><a href="/about/">運営について・書かないこと</a></li><li><a href="/contact/">問い合わせ</a></li><li><a href="/llms.txt">llms.txt</a></li><li><a href="/sitemap.xml">sitemap.xml</a></li><li><a href="{SITE['x_url']}" rel="me noopener">X @{SITE['x_handle']}</a></li></ul>
<p>各ページの情報は、公開されている資料だけに基づきます。最終確認日は各ページに記載しています。誤りがあればお知らせください。</p>
</div></footer>
</body>
</html>
"""


def write(path, content):
    rel = path.lstrip("/")
    f = OUT / rel
    if path.endswith("/"):
        f = OUT / rel / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


def inquiry_form(context, default_kind):
    kinds = ["この技術について質問したい", "記事の誤りを知らせたい", "取り上げてほしい技術・メーカーがある", "その他"]
    opts = "".join(f'<option{" selected" if k == default_kind else ""}>{esc(k)}</option>' for k in kinds)
    return f"""<form class="inq" method="post" action="{esc(SITE['contact_form_action'])}">
<input type="hidden" name="context" value="{esc(context)}">
<div class="hp" aria-hidden="true"><label>この欄は空のままにしてください<input name="website" tabindex="-1" autocomplete="off"></label></div>
<label for="f-kind">用件</label><select id="f-kind" name="kind">{opts}</select>
<label for="f-name">お名前（任意）</label><input id="f-name" name="name" autocomplete="name">
<label for="f-mail">メールアドレス（返信が必要な場合）</label><input id="f-mail" name="email" type="email" autocomplete="email">
<label for="f-msg">内容</label><textarea id="f-msg" name="message" rows="6" required></textarea>
<p class="meta">いただいた内容は、返信と記事の訂正のためだけに使います。勤務先の非公開情報や機密は書かないでください。</p>
<button type="submit">送信する</button>
</form>"""


# ---------- 記事 ----------
def load_articles():
    arts = []
    for f in sorted((ROOT / "content/articles").glob("*.json")):
        a = json.loads(f.read_text(encoding="utf-8"))
        a["_file"] = f.name
        arts.append(a)
    return arts


def validate_article(a):
    errs = []
    s = a["sections"]
    if a["step"] not in STEP_BY_SLUG:
        errs.append("step が不正")
    rows = [r["item"] for r in s["table"]["rows"]]
    if rows != TABLE_ITEMS:
        errs.append(f"比較表の行は {TABLE_ITEMS} の順に固定です: {rows}")
    if a.get("published"):
        blob = json.dumps(a, ensure_ascii=False)
        if any(m in blob for m in PLACEHOLDER_MARKS):
            errs.append("公開記事に【】または『未記入』が残っています")
        for r in s["table"]["rows"]:
            if not r["source"] or not r["checked"]:
                errs.append(f"比較表『{r['item']}』に出典番号と確認日がありません")
        if not s["sources"]:
            errs.append("出典がありません")
    return errs


def article_page(a):
    s = a["sections"]
    step = STEP_BY_SLUG[a["step"]]
    path = f"/articles/{a['slug']}/"
    sample = a.get("sample", False)
    H = {
        "hassle": "この技術で、どんな手間がなくなりますか？",
        "principle": "原理は何で、国内で一般的な方式とどう違いますか？",
        "table": "処理能力・CIP・材質・エネルギー・価格・国内代理店は、どうなっていますか？",
        "misfit": "どんな条件だと、この技術は合いませんか？",
        "sources": "この情報の出典と、最終確認日はいつですか？",
        "inquiry": "この技術について、どこに問い合わせればよいですか？",
    }
    qa = []

    def sec(key, inner):
        return f'<h2 id="{key}">{esc(H[key])}</h2>\n{inner}'

    def ans(key, text):
        qa.append((H[key], text))
        return f'<p class="answer">{cite(text)}</p>'

    parts = []
    parts.append(sec("hassle", ans("hassle", s["hassle"]["answer"]) + "".join(f"<p>{cite(p)}</p>" for p in s["hassle"]["body"])))
    parts.append(sec("principle", ans("principle", s["principle"]["answer"]) + "".join(f"<p>{cite(p)}</p>" for p in s["principle"]["body"])))
    rows = "".join(
        f'<tr><th scope="row">{esc(r["item"])}</th><td>{cite(r["value"])}</td>'
        f'<td>{src_cell(r["source"])}</td><td>{esc(r["checked"]) or "—"}</td></tr>'
        for r in s["table"]["rows"])
    table = (f'<div class="tablewrap"><table><caption>{esc(a["maker"]["name"])}／{esc(a["technology"])}の固定比較表</caption>'
             '<thead><tr><th scope="col">項目</th><th scope="col">内容</th><th scope="col">出典</th><th scope="col">確認日</th></tr></thead>'
             f"<tbody>{rows}</tbody></table></div>")
    parts.append(sec("table", ans("table", s["table"]["answer"]) + table))
    parts.append(sec("misfit", ans("misfit", s["misfit"]["answer"]) + "<ul>" + "".join(f"<li>{cite(i)}</li>" for i in s["misfit"]["items"]) + "</ul>"))
    srcs = "".join(
        f'<li id="src-{i}">{esc(x["publisher"])}「{esc(x["title"])}」 <a href="{esc(x["url"])}" rel="noopener">{esc(x["url"])}</a>（確認日：{esc(x["checked"])}）</li>'
        for i, x in enumerate(s["sources"], 1))
    latest_check = max(x["checked"] for x in s["sources"]) if s["sources"] else a["date_modified"]
    sources_answer = f"出典は下の一覧のとおりで、最終確認日は{latest_check}です。メーカー自身の説明と、第三者の資料は区別して記載します。"
    parts.append(sec("sources", ans("sources", sources_answer) + f'<ol class="sources">{srcs}</ol>'))
    parts.append(sec("inquiry", ans("inquiry", s["inquiry"]["answer"]) + inquiry_form(path, "この技術について質問したい")))

    notice = '<div class="notice"><strong>これは記事のひな形です。</strong>検索エンジンには載せない設定（noindex）です。公開記事ではありません。</div>' if sample else ""
    body = f"""<article>
<h1>{esc(a['title'])}</h1>
{notice}
<p class="meta">工程：<a href="/process/{step['slug']}/">{esc(step['name'])}</a>　｜　メーカー：<a href="{esc(a['maker']['url'])}" rel="noopener">{esc(a['maker']['name'])}</a>（{esc(a['maker']['country'])}）　｜　公開：{esc(a['date_published'])}　｜　更新：{esc(a['date_modified'])}　｜　著者：<a href="/about/">{esc(SITE['author']['name'])}</a></p>
<p class="lead">{esc(a['description'])}</p>
{''.join(parts)}
</article>"""
    crumbs = [("ホーム", "/"), ("記事一覧", "/articles/"), (a["title"], path)]
    tech = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "@id": url(path) + "#article", "headline": a["title"], "description": a["description"],
        "inLanguage": "ja", "datePublished": a["date_published"], "dateModified": a["date_modified"],
        "mainEntityOfPage": url(path), "url": url(path),
        "author": person(), "publisher": org(),
        "about": {"@type": "Thing", "name": a["technology"]},
        "keywords": ", ".join(a.get("keywords", [])),
        "articleSection": step["name"],
        "citation": [{"@type": "CreativeWork", "name": x["title"], "url": x["url"], "publisher": {"@type": "Organization", "name": x["publisher"]}} for x in s["sources"]],
    }
    ld = [tech, faq(qa), breadcrumb(crumbs)]
    write(path, layout(path, a["title"], a["description"], body, ld, crumbs, noindex=sample, og_type="article"))


# ---------- 固定ページ ----------
def article_list(arts, empty):
    if not arts:
        return f"<p>{esc(empty)}</p>"
    li = "".join(f'<li><a class="t" href="/articles/{a["slug"]}/">{esc(a["title"])}</a><p>{esc(a["description"])}</p></li>' for a in arts)
    return f'<ul class="cards">{li}</ul>'


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "src/static").iterdir():
        shutil.copy(f, OUT / f.name)

    arts = load_articles()
    bad = False
    for a in arts:
        for e in validate_article(a):
            print(f"ERROR {a['_file']}: {e}")
            bad = True
    if bad:
        sys.exit(1)
    pub = sorted([a for a in arts if a.get("published")], key=lambda a: a["date_published"], reverse=True)
    samples = [a for a in arts if a.get("sample")]

    # --- ホーム
    home_qa = [
        ("このサイトは何ですか？", f"{SITE['site_name']}は、日本に代理店がない、または情報が少ない海外の食品・飲料プロセス技術を、決まった型で比較して公開する技術情報サイトです。溶解・脱気・均質化・殺菌・CIPの5工程を扱います。"),
        ("どんな型で書かれていますか？", "全記事が同じ6つの問いで構成されます。なくなる手間、原理と国内方式との違い、固定比較表、合わない条件、出典と確認日、問い合わせです。"),
        ("情報はどこから集めていますか？", "メーカーの公式資料、特許、公的機関や学会の資料、国内取扱会社の公開ページなどの公開情報だけです。国内代理店の有無は、確認した日付つきで書きます。"),
        ("誰が書いていますか？", "食品・飲料工場のプロセス技術者が、個人として書いています。勤務先の非公開情報や、勤務先の取引先の評価は扱いません。詳しくは運営についてのページに書いています。"),
    ]
    steps_html = "".join(
        f'<li><a class="t" href="/process/{s["slug"]}/">{esc(s["name"])}</a><p>{esc(s["long"])}</p></li>' for s in STEPS)
    body = f"""<h1>{esc(SITE['tagline'])}</h1>
<p class="lead">{esc(SITE['description'])}</p>
<h2>{esc(home_qa[0][0])}</h2><p class="answer">{esc(home_qa[0][1])}</p>
<p>見るのは「何ができるか」だけではありません。処理能力、CIP（定置洗浄）のしやすさ、接液材質、エネルギー、価格帯、日本の代理店の有無を、全記事で同じ表にそろえます。現場の人が、問い合わせる前に判断できる材料を出すためです。</p>
<h2>どの工程の記事を読めますか？</h2>
<p class="answer">溶解、脱気、均質化、殺菌、CIPの5つの工程ごとに、記事を整理しています。</p>
<ul class="cards two">{steps_html}</ul>
<h2>新しい記事はありますか？</h2>
{article_list(pub[:5], "最初の記事を準備中です。公開したらXでもお知らせします。")}
<h2>{esc(home_qa[1][0])}</h2><p class="answer">{esc(home_qa[1][1])}</p>
<ol><li>この技術で、どんな手間がなくなりますか？</li><li>原理は何で、国内で一般的な方式とどう違いますか？</li><li>処理能力・CIP・材質・エネルギー・価格・国内代理店は、どうなっていますか？（固定比較表）</li><li>どんな条件だと、この技術は合いませんか？</li><li>この情報の出典と、最終確認日はいつですか？</li><li>この技術について、どこに問い合わせればよいですか？</li></ol>
<h2>{esc(home_qa[2][0])}</h2><p class="answer">{esc(home_qa[2][1])}</p>
<h2>{esc(home_qa[3][0])}</h2><p class="answer">{esc(home_qa[3][1])}</p>
<p><a href="/about/">運営について・書かないことを読む</a></p>"""
    ld = [{"@context": "https://schema.org", "@graph": [
              org(), person(),
              {"@type": "WebSite", "@id": url("/#website"), "url": url("/"), "name": SITE["site_name"],
               "alternateName": SITE["site_name_ja"], "inLanguage": "ja", "description": SITE["description"],
               "publisher": {"@id": url("/#organization")}}]},
          faq(home_qa)]
    write("/", layout("/", f"{SITE['site_name']}｜{SITE['tagline']}", SITE["description"], body, ld))

    # --- 工程一覧
    step_cards = "".join(
        f'<li><a class="t" href="/process/{s["slug"]}/">{esc(s["long"])}</a><p>{esc(s["answer"])}</p></li>' for s in STEPS)
    body = f"""<h1>工程から探す</h1>
<h2>どんな工程を扱っていますか？</h2>
<p class="answer">飲料・液状食品の製造で手間のかかる5つの工程（溶解、脱気、均質化、殺菌、CIP）を扱います。</p>
<ul class="cards">{step_cards}</ul>"""
    crumbs = [("ホーム", "/"), ("工程から探す", "/process/")]
    write("/process/", layout("/process/", "工程から探す", "溶解・脱気・均質化・殺菌・CIPの5工程ごとに、海外の食品・飲料プロセス技術の記事を整理します。", body,
                              [breadcrumb(crumbs)], crumbs))

    # --- 工程別
    for s in STEPS:
        mine = [a for a in pub if a["step"] == s["slug"]]
        pts = "".join(f"<li>{esc(p)}</li>" for p in s["points"])
        path = f"/process/{s['slug']}/"
        qa = [(s["question"], s["answer"]),
              (f"{s['name']}の海外技術を見るとき、何を確認しますか？", "次の4点を、全記事で同じ順に確認します。" + "／".join(s["points"]) + "。"),]
        body = f"""<h1>{esc(s['long'])}</h1>
<h2>{esc(qa[0][0])}</h2><p class="answer">{esc(qa[0][1])}</p>
<h2>{esc(qa[1][0])}</h2><p class="answer">次の4点を、全記事で同じ順に確認します。</p><ul>{pts}</ul>
<h2>{esc(s['name'])}の記事は、どれですか？</h2>
{article_list(mine, "この工程の記事は準備中です。")}
<p class="meta">ほかの工程：{'　'.join(f'<a href="/process/{o["slug"]}/">{esc(o["name"])}</a>' for o in STEPS if o is not s)}</p>"""
        crumbs = [("ホーム", "/"), ("工程から探す", "/process/"), (s["name"], path)]
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": s["long"], "url": url(path), "inLanguage": "ja",
               "isPartOf": {"@id": url("/#website")}}, faq(qa), breadcrumb(crumbs)]
        write(path, layout(path, s["long"], s["answer"], body, ld, crumbs))

    # --- 記事一覧
    body = f"""<h1>記事一覧</h1>
<h2>公開している記事は、どれですか？</h2>
<p class="answer">{'現在の公開記事は' + str(len(pub)) + '本です。新しい順に並べています。' if pub else '最初の記事を準備中です。公開したらここに並びます。'}</p>
{article_list(pub, "準備中です。")}"""
    crumbs = [("ホーム", "/"), ("記事一覧", "/articles/")]
    write("/articles/", layout("/articles/", "記事一覧", "公開済みの記事を新しい順に並べています。", body, [breadcrumb(crumbs)], crumbs))

    # --- 記事
    for a in arts:
        if a.get("published") or a.get("sample"):
            article_page(a)

    # --- 運営について
    about_qa = [
        ("このサイトを運営しているのは誰ですか？", f"食品・飲料工場のプロセス技術者が、個人として運営しています。著者名は「{SITE['author']['name']}」と表示しています。"),
        ("このサイトに書かないことは何ですか？", "勤務先で知った非公開の情報、勤務先の取引先やその製品の評価、勤務先の設備の仕様や価格は書きません。"),
        ("お金をもらって書いていますか？", "いいえ。現時点で、メーカーや販売会社から対価（広告料、取材費、紹介料など）は受け取っていません。受け取る場合は、そのページに明記します。"),
        ("誤りがあったらどうなりますか？", "確認できた誤りは、本文を直し、更新日を変えます。大きな訂正は、訂正の内容と日付を本文に残します。"),
    ]
    body = f"""<h1>運営について</h1>
<h2>{esc(about_qa[0][0])}</h2><p class="answer">{esc(about_qa[0][1])}</p>
<p>{esc(SITE['author']['description'])}</p>
<h2>このサイトの目的は何ですか？</h2>
<p class="answer">海外にある良い食品・飲料プロセス技術が、日本語の情報が少ないせいで検討の対象から外れている状態を、減らすことです。</p>
<p>メーカーが言っていることと、第三者が確認できたことを分けて書きます。国内代理店の有無は、確認日つきで書きます。見つからなかった場合は「未確認」と書き、「ない」とは書きません。</p>
<h2>{esc(about_qa[1][0])}</h2><p class="answer">{esc(about_qa[1][1])}</p>
<ul><li>勤務先で知った情報（設備、仕様、価格、不具合、取引条件）</li><li>勤務先の取引先やその製品の評価・比較</li><li>メーカーの営業担当者から非公開で受け取った資料</li></ul>
<p>記事の材料は、公式サイト、特許、論文、公的機関の資料、展示会の公開資料など、誰でも見られるものだけです。</p>
<h2>{esc(about_qa[2][0])}</h2><p class="answer">{esc(about_qa[2][1])}</p>
<h2>{esc(about_qa[3][0])}</h2><p class="answer">{esc(about_qa[3][1])}</p>
<p><a href="/contact/">誤りの連絡はこちら</a>。X：<a href="{SITE['x_url']}" rel="me noopener">@{SITE['x_handle']}</a></p>"""
    crumbs = [("ホーム", "/"), ("運営について", "/about/")]
    ld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": "運営について", "url": url("/about/"), "inLanguage": "ja",
           "mainEntity": {"@id": url("/#author")}}, {"@context": "https://schema.org", "@graph": [person()]},
          faq(about_qa), breadcrumb(crumbs)]
    write("/about/", layout("/about/", "運営について", "運営者、書かないこと、費用の受け取り、訂正の方針です。", body, ld, crumbs))

    # --- 問い合わせ
    body = f"""<h1>問い合わせ</h1>
<h2>どんなことを送れますか？</h2>
<p class="answer">記事の誤りの指摘、技術についての質問、取り上げてほしい技術やメーカーの提案を送れます。</p>
<p>返信は、内容によってはお時間をいただくか、できない場合があります。メーカーへの取り次ぎは、現時点では行っていません。</p>
{inquiry_form("/contact/", "記事の誤りを知らせたい")}"""
    crumbs = [("ホーム", "/"), ("問い合わせ", "/contact/")]
    ld = [{"@context": "https://schema.org", "@type": "ContactPage", "name": "問い合わせ", "url": url("/contact/"), "inLanguage": "ja"}, breadcrumb(crumbs)]
    write("/contact/", layout("/contact/", "問い合わせ", "記事の誤りの指摘や、取り上げてほしい技術の提案を受け付けます。", body, ld, crumbs))

    # --- 404
    f = OUT / "404.html"
    f.write_text(layout("/404.html", "ページが見つかりません", "お探しのページは見つかりませんでした。",
                        '<h1>ページが見つかりません</h1><p class="answer">アドレスが変わったか、まだ公開していないページです。</p><p><a href="/">ホームへ戻る</a>　<a href="/articles/">記事一覧へ</a></p>',
                        noindex=True), encoding="utf-8")

    # --- robots / sitemap / llms / headers
    lines = ["# plantstory: AI検索・AIアシスタントを含む、すべての巡回を許可します。", ""]
    for b in AI_BOTS:
        lines += [f"User-agent: {b}", "Allow: /", ""]
    lines += ["User-agent: *", "Allow: /", "", f"Sitemap: {url('/sitemap.xml')}", f"# llms.txt: {url('/llms.txt')}", ""]
    (OUT / "robots.txt").write_text("\n".join(lines), encoding="utf-8")

    pages = [("/", UPDATED), ("/process/", UPDATED)] + [(f"/process/{s['slug']}/", UPDATED) for s in STEPS] + \
            [("/articles/", UPDATED), ("/about/", UPDATED), ("/contact/", UPDATED)] + \
            [(f"/articles/{a['slug']}/", a["date_modified"]) for a in pub]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{url(p)}</loc><lastmod>{d}</lastmod></url>" for p, d in pages]
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")

    ll = [f"# {SITE['site_name']}（{SITE['site_name_ja']}）", "",
          f"> {SITE['description']}", "",
          "このサイトの記事は、全て同じ6つの問い（なくなる手間／原理と国内方式との比較／固定比較表／合わない条件／出典と確認日／問い合わせ）で書かれています。比較表の6項目は、処理能力、CIP対応、接液材質、エネルギー、価格帯、国内代理店です。国内代理店の有無は確認日つきで記載し、見つからない場合は「未確認」と書きます。",
          "引用する場合は、各記事の「出典と確認日」の節の日付を併記してください。", "",
          "## 工程", ""]
    ll += [f"- [{s['long']}]({url('/process/' + s['slug'] + '/')}): {s['answer']}" for s in STEPS]
    ll += ["", "## 記事", ""]
    ll += [f"- [{a['title']}]({url('/articles/' + a['slug'] + '/')}): {a['description']}" for a in pub] or ["- （準備中）"]
    ll += ["", "## このサイトについて", "",
           f"- [運営について]({url('/about/')}): 運営者、書かないこと、費用の受け取り、訂正の方針",
           f"- [問い合わせ]({url('/contact/')}): 誤りの指摘、取り上げてほしい技術の提案", ""]
    (OUT / "llms.txt").write_text("\n".join(ll), encoding="utf-8")

    (OUT / "_headers").write_text(
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n"
        "/llms.txt\n  Content-Type: text/plain; charset=utf-8\n"
        "/robots.txt\n  Content-Type: text/plain; charset=utf-8\n"
        "/style.css\n  Cache-Control: public, max-age=3600\n", encoding="utf-8")
    print(f"built: {sum(1 for _ in OUT.rglob('*') if _.is_file())} files, published articles: {len(pub)}, samples: {len(samples)}")


if __name__ == "__main__":
    build()
