# plantstory

海外の食品・飲料の製造技術を、日本語でまとめる個人サイト（https://plantstory.net）。

- 方式：Astro（静的出力）＋ MDX ＋ Tailwind CSS v4 ＋ @tailwindcss/typography。フォントは Source Serif 4 と Noto Serif JP（fontsource、見出しのみ）。
- 公開先：Cloudflare Pages（ビルドすると `dist/` ができ、それを配信）。

## 構成
```
plantstory-site/
├── astro.config.mjs          サイトURL・sitemap・Tailwind
├── src/
│   ├── data/site.ts          サイト名・説明文・Xのアカウント・著者名・フォーム送信先、工程の一覧
│   ├── content/articles/     記事（Markdown または MDX。脚注は [^name] で書く）
│   ├── components/           記事一覧、共通の図（Figure.astro）、公式動画（YouTubeFigure.astro）、記事ごとの図
│   ├── layouts/Base.astro    共通のhead（OGP・JSON-LD）、ヘッダー、フッター
│   ├── pages/                トップ、記事、工程、このサイトについて、問い合わせ、robots.txt、llms.txt
│   └── styles/global.css     色・文字組み
├── scripts/check.py          dist/ の検証（HTML・JSON-LD・リンク・robots・sitemap・llms.txt）
├── scripts/shots.sh          スクリーンショット（headless Chrome）
└── docs/                     テーマ案、記事の書き方、図の書き方、Xのプロフィール下書き、公開チェックリスト
```

## 使い方
```
npm install
npm run dev                      # http://localhost:4321 で確認
npm run build && npm run check   # 生成と検証
```

## 記事を足す
1. `src/content/articles/<slug>.md` または `.mdx` を作る。先頭の項目は既存の記事に合わせる。図を本文の途中に置く記事は MDX にする。書く前に、読む人が何を得られるかを一文で決め、`purpose` に書く（画面には出ない）。`kind` は `maker`（海外の技術）か `survey`（方式の整理）。 一覧用の小さい図は `thumb` と `thumbAlt`（自作の模式図か、権利が確認できたローカル画像。YouTube サムネイルのホットリンクはしない）。文体と書き出しは `docs/voice.md`、構成は `docs/editorial.md`。
2. 出典は本文に `[^name]` を置き、末尾に `[^name]: [タイトル](URL)` と書く。JSON-LDの `citation` にも自動で入る。
3. 図は `src/components/Figure.astro` で包む。番号つきのキャプションと、写真なら出典（作者、作品名、URL）と、あればライセンスを渡す。図そのものは `src/components/figures/` にコンポーネントを置くか、`public/images/` の画像を載せる。転載できる写真がなく、公式チャンネルに節の内容が写った映像があるときは `src/components/YouTubeFigure.astro` で埋め込む（`youtube-nocookie.com`）。書き方は `docs/figures.md`。本文だけでは伝わらないときに限る。メーカーのページを iframe で埋め込んだり、画像をホットリンクしたりはしない。
4. 関連する記事があるときは `related:` にスラッグを書く。記事の末尾に出る。特定メーカーを読む記事（`kind: maker`）は、会社の `maker` 項目も付ける。方式の整理（`kind: survey`）には付けなくてよい。
5. 下書きのうちは `draft: true`。

## 公開前に決めること
- `src/data/site.ts` の `authorName`（空のあいだは、著者は「plantstory」として出ます）。
- `src/data/site.ts` の `formAction`（Formspree などの送信先URL。空のあいだは問い合わせページは「準備中」）。
- `.jp` が取れず `.net` にする場合は、`src/data/site.ts` の `url` と `astro.config.mjs` の `site` を変える。

## Cloudflare Pages の設定
- Framework preset：Astro
- Build command：`npm run build`
- Build output directory：`dist`
- Node：`.node-version`（22）を読みます。
- Security で AIボットのブロックを外し、Managed robots.txt を無効にする（このサイトの `robots.txt` が主要なAIクローラーを明示的に許可しているため）。

公開後の確認：
```
curl -s https://plantstory.net/robots.txt
curl -sI -A "GPTBot" https://plantstory.net/     # 200 ならOK、403 ならブロックされている
```

詳しい手順は `docs/launch-checklist.md`。
