# 公開までのチェックリスト（良輔さんだけができること）

作成：2026-11-29。順番どおりに進めてください。「→私」は、頼まれればこちらでやれる作業です。

## 現在の状態
- サイトの骨組みと、1本目の記事（`content/articles/nivalis-ice-pigging.json`）はできています。ビルドと検証は通っています。
- ドメイン：`plantstory.jp` は、JPRSのWHOISで「該当するデータがありません」、DNSも存在せず（2026-11-29確認）。**未登録に見えますが、取得できるかは申し込みの画面で最終確認になります。**
  `plantstory.net` も未登録（Verisignの登録情報が「なし」、DNSなし）。`plantstory.com` は他者が登録済み（売り物として駐車されているように見えます）。
- git：この `plantstory-site/` フォルダでリポジトリ化済み。GitHubへのpushはしていません。

## A. 公開前に、まず確認すること（5分〜）
1. **勤務先の就業規則（副業・情報の取扱い・兼業の届出）を確認する。** 届出が必要なら、公開より先に出す。
2. 記事で取り上げた会社（Nivalis、ほか2社の候補）が、勤務先の取引先でないか確認する。取引があれば、その記事は出さない。
3. 記事をひととおり読み、事実の誤りや、言い方が強すぎる所がないか確認する。気になる所は私に伝えてください（→私が直す）。

## B. 決めること
4. **著者の表示名**を決める。`site.json` の `author.name` と `author.description` を書き換える（→私：決まった名前を伝えてくれれば直してビルドします）。
5. **問い合わせフォームの送信先**を決める。いちばん簡単なのは、Formspree か Google Forms。URLを `site.json` の `contact_form_action` に入れる。受け取り用のメールアドレスは、専用のものを作る。

## C. ドメインを取る
6. `.jp` を取る。日本国内に住所があれば個人でも取れます。価格の目安（2026-11-29に各社の公式ページで確認。申し込み直前に再確認してください）：
   - **XServerドメイン**：はじめて使う人は `.jp` が0円（通常980円、2027-01-29 17:00までのキャンペーン価格）。2年目以降の更新は年3,102円（比較サイトの値。公式ページで要確認）。調整費などの追加費用はなし、と同社が明記。
   - **お名前.com**：`.jp` の初年度1円（1人1個まで）。更新は年3,124円に、サービス維持調整費（比較サイトによれば25.5%）が上乗せ。
   - **ムームードメイン**：`.jp` の初年度770円と表示（価格表）。更新は年3,344円（調整費を含むと表示）。ただし比較サイトは調整費込みで更新4,196円としており、表示が食い違うので、申し込み画面の合計を確認。
   - 迷ったらXServerドメインが、取得・更新とも安く、追加費用の心配が少ない。
7. 申し込みのとき、次を選ぶ：**Whois情報公開代行（あり）**、**自動更新（あり）**。住所・電話番号が公開されるのを避けるため。
8. 取れたら、`plantstory.jp` が自分の名義で登録されたことを https://whois.jprs.jp/ で確認する。
9. 取れなかった場合は `.net` にする。`site.json` の `base_url` を `https://plantstory.net` にして `python3 build.py`（→私）。

## D. Cloudflare と GitHub
10. **Cloudflareの無料アカウントを作る。**
11. Cloudflareで「サイトを追加」→ `plantstory.jp` → 無料プラン。表示された**ネームサーバー2つ**を、ドメインを取ったレジストラの管理画面に設定する（反映まで数分〜数時間）。
12. **GitHubにリポジトリを作る**（非公開でも可）。`plantstory-site/` を push する。
    ```
    git remote add origin git@github.com:<ユーザー名>/plantstory-site.git
    git push -u origin main
    ```
    （手元のパソコンでの操作です。こちらでは、リモートの作成も push もしていません）
13. Cloudflare → Workers & Pages → Create → Pages → Connect to Git → このリポジトリ。
    設定は Framework preset＝None、Build command＝空欄、Build output directory＝`public`。
14. デプロイが終わったら、`〇〇.pages.dev` で表示を確認する。
15. Pagesのプロジェクト → Custom domains → `plantstory.jp` を追加。`www.plantstory.jp` も追加し、`www` から `plantstory.jp` へ転送する設定を入れる。

## E. AIの巡回を止めない設定（重要）
16. Cloudflareの Security 設定で、**AIボットのブロック（AI Crawl Control／Block AI bots 系の項目）を許可にする。**「Managed robots.txt」が有効なら無効にする。
17. 確認する：
    ```
    curl -s https://plantstory.jp/robots.txt        # GPTBot などが Allow になっている
    curl -sI -A "GPTBot" https://plantstory.jp/     # 200 が返る（403 なら止まっている）
    curl -sI -A "ClaudeBot" https://plantstory.jp/
    curl -sI -A "PerplexityBot" https://plantstory.jp/
    ```
    結果を貼ってくれれば、見ます（→私）。

## F. 公開したあと
18. 記事のページ、`/sitemap.xml`、`/llms.txt`、問い合わせフォームの送信（テスト送信して届くか）を確認する。
19. Google Search Console に `plantstory.jp` を登録し、`sitemap.xml` を送る。Bing Webmaster Tools も同様。
20. **Xのハンドルを `@plantstory_jp` に変える。** プロフィールを `docs/x-profile-draft.md` の下書きで設定し、最初の投稿をする（文面は同じファイル）。
21. 1週間後と1か月後に、ChatGPT・Perplexity・Geminiに、記事の問い（見出しの文）をそのまま聞いて、引用されるか記録する（→私：聞いた結果を貼ってくれれば整理します）。

## 記事を直したり足したりするとき
- `content/articles/` のJSONを直す → `python3 build.py && python3 check.py` → `git add -A && git commit` → `git push`。
- Cloudflare Pagesが、pushのたびに自動で更新します。
