# plantstory 静的サイト

海外の食品・飲料プロセス技術（溶解・脱気・均質化・殺菌・CIP）を、決まった型で比較する技術情報サイトです。
AIアシスタントに引用されやすく、エンジニアが検索しやすい構成にしています。

- 独自ドメイン：`plantstory.jp`（取れなければ `plantstory.net`）
- X：`@plantstory_jp`
- 方式：素のHTML/CSS。ビルドはPython標準ライブラリだけ（`build.py`）。`public/` をそのままCloudflare Pagesに置けます。

## フォルダ構成
```
plantstory-site/
├── site.json              サイト名・URL・著者名・工程の説明・問い合わせ送信先（ここを直す）
├── build.py               public/ を生成（python3 build.py）
├── check.py               HTML構文・JSON-LD・リンク・robots/sitemap/llms.txt の検証
├── content/articles/      記事データ（1記事=1つのJSON）。_template.json がひな形
├── src/static/            style.css, favicon.svg
├── docs/topic-proposals.md  最初の3題材の調査メモ
└── public/                生成物（これをデプロイ）
```

## ローカルで確認する
```bash
cd plantstory-site
python3 build.py && python3 check.py   # 生成と検証（Python 3.8以上）
cd public && python3 -m http.server 8765
# ブラウザで http://localhost:8765/ を開く。ひな形記事は /articles/template/
```

## 記事を追加する
1. `content/articles/_template.json` をコピーして、新しい名前で保存する（例：`nivalis-ice-pigging.json`）。
2. `slug`（URLになる）、`step`（dissolving / deaeration / homogenizing / sterilization / cip）、本文を書く。`"sample": true` は消し、`"published": true` にする。
3. 比較表は6項目固定（処理能力・CIP対応・接液材質・エネルギー・価格帯・国内代理店）。各行に**出典番号と確認日**が必要。
4. `python3 build.py && python3 check.py`。公開記事に「【」や「未記入」が残っていると、ビルドが止まります（書き忘れ防止）。
5. 本文中の `[1]` は、出典一覧の1番目へのリンクになります。

記事の型（H2はすべて問い形式で、直後の1〜2文に答えを書く）：
1. この技術で、どんな手間がなくなりますか？
2. 原理は何で、国内で一般的な方式とどう違いますか？
3. 処理能力・CIP・材質・エネルギー・価格・国内代理店は、どうなっていますか？（固定比較表）
4. どんな条件だと、この技術は合いませんか？
5. この情報の出典と、最終確認日はいつですか？
6. この技術について、どこに問い合わせればよいですか？（フォーム）

自動で出るもの：TechArticle／FAQPage／BreadcrumbList／Organization／Person（author）のJSON-LD、sitemap.xml、llms.txt、canonical、OGP。

## 公開前に決めること（`site.json`）
- `author.name`：著者の表示名（今は「（著者名は未定）」）。`author.description`（プロフィール文）も確認する。
- `contact_form_action`：問い合わせフォームの送信先（今は `FORM_ENDPOINT_TODO`）。下の「問い合わせフォーム」を参照。
- `base_url`：`.jp` が取れず `.net` にする場合は `https://plantstory.net` に変える。変えたら `python3 build.py` をやり直す。
- 「運営について」ページ（`build.py` 内の文章）：書かないこと・費用の受け取りの文言が、実際の方針と合っているか確認する。
- **副業・情報の取扱いについて、勤務先の就業規則を確認する。**（公開前の必須事項）

## Cloudflare Pages へのデプロイ

### 0. 前提
- Cloudflareのアカウント（無料）を作る。
- ドメインを取る。`.jp` はCloudflare Registrarでは扱いがない可能性が高いので、国内のレジストラで取得する（`.jp` は日本国内に住所があれば個人でも取得可）。取得できたかは https://whois.jprs.jp/ で確認する。
- 独自ドメインの**ルート（apex）**で公開するには、そのドメインをCloudflareの「ゾーン」として追加し、**ネームサーバーをCloudflareのものに変更**する必要があります（Cloudflare公式ドキュメント「Pages > Custom domains」）。

### 1. デプロイ方法A：GitHub連携（おすすめ。更新が自動）
1. このフォルダをGitHubのリポジトリにする（`public/` もコミットする）。
2. Cloudflareダッシュボード → Workers & Pages → Create → Pages → Connect to Git。
3. ビルド設定：Framework preset＝None、Build command＝空欄（または `python3 build.py`）、Build output directory＝`public`。
4. 保存してデプロイ。`プロジェクト名.pages.dev` で表示を確認する。

### 1'. デプロイ方法B：直接アップロード（Gitを使わない）
```bash
python3 build.py
npx wrangler pages deploy public --project-name plantstory
```
- 注意：Direct Uploadで作ったプロジェクトは、後からGit連携に切り替えられません（Cloudflare公式）。

### 2. 独自ドメインを付ける
1. Cloudflareに「Add a site」で `plantstory.jp` を追加（Freeプラン）。
2. 表示されたネームサーバー2つを、ドメインを取ったレジストラの管理画面で設定する（反映に数分〜数時間）。
3. Pages のプロジェクト → Custom domains → Set up a domain → `plantstory.jp` を入力 → 指示に従う。
4. 同様に `www.plantstory.jp` も追加し、`www` から `plantstory.jp` へのリダイレクトを設定する（Rules → Redirect Rules）。
5. https://plantstory.jp/ が開くこと、`/robots.txt`、`/sitemap.xml`、`/llms.txt` が開くことを確認する。

### 3. AIクローラーを止めない設定（重要）
Cloudflareには、AIクローラーを一括で止める機能があります。**サイトを追加するときの質問や、Security設定で有効になっていると、`robots.txt` で許可していてもAIに読まれません。**
- ダッシュボードの Security → Settings（または Bots）で、「AI bots／AI Crawl Control／Block AI training bots」系の項目を確認し、ブロックを**オフ（許可）**にする。
- 「Managed robots.txt」を有効にすると、Cloudflareが `robots.txt` に拒否ルールを足すことがあります。有効なら、それも**オフ**にする。
- 確認：`curl -s https://plantstory.jp/robots.txt` の中身が、このリポジトリの `public/robots.txt` と同じこと。
  `curl -sI -A "GPTBot" https://plantstory.jp/` が 200 を返すこと（403 なら止まっています）。

### 4. 公開後にやること
- Google Search Console に `plantstory.jp` を登録し、`sitemap.xml` を送る。Bing Webmaster Tools も同様。
- Xのプロフィールに `https://plantstory.jp` を入れる。サイトの `site.json` の `x_url` と一致させる。

## 問い合わせフォーム
静的サイトなので、フォームの受け取り先が別に必要です。次のどれかで、`site.json` の `contact_form_action` を置き換えてください。
1. 外部のフォーム受付サービス（Formspree、Google Formsなど）のURL。いちばん簡単。
2. Cloudflare Pages Functions で受け取り、メール送信サービスに渡す（自前、要コード追加）。
3. 最初は `mailto:` に変える（スパムが増えるので、公開メールアドレスは専用のものにする）。

スパム対策として、見えない入力欄（`website`）を入れてあります。この欄に何か入っていたら、受け取り側で捨ててください。

## AIに引用されるための確認（公開後、月1回）
- ChatGPT／Perplexity／Geminiに、各記事の問い（H2）をそのまま質問し、引用されるか、誤りがないかを記録する。
- 国内代理店の欄は、確認日から半年たったら再確認する（古い「代理店なし」は誤りの元）。
- AI経由の訪問と、問い合わせ件数をCloudflare Web Analyticsなどで見る。
