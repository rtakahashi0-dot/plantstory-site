# 記事の図

図は本文の途中に置き、読者が現場の場面を思い描けるようにする。1本の記事に4〜6点を目安にする。

## 書き方

MDXの記事で、共通部品 `src/components/Figure.astro` を使う。

```mdx
import Figure from '../../components/Figure.astro';
import IcePiggingLine from '../../components/figures/IcePiggingLine.astro';

<Figure n={1} caption="何を見る図か。模式図なら、その旨も書く。">
  <IcePiggingLine />
</Figure>
```

メーカーの写真を引用する場合は、出典を必ず付ける。

```mdx
<Figure
  n={2}
  caption="何を見る図か。"
  source={{ name: '会社名', title: 'ページの見出し', url: 'https://example.com/page' }}
>
  <img src="/images/articles/slug/file.webp" alt="日本語の代替テキスト" width="1200" height="800" loading="lazy" />
</Figure>
```

キャプションは「図1」から通し番号にする。写真と自作の図のどちらにも、日本語の代替テキスト（`alt`、SVGなら `title` と `desc`）を付ける。

自作の図は、サイトの色（墨 `#1c1b19`、紙 `#f4f0e8`、青緑 `#2f5d62`）と見出しの書体に揃える。グラデーションや、立体、光沢は使わない。数字は、本文ですでに出典を示したものか、新たに出典を付けたものだけを書く。

画像ファイルは `public/images/` に置き、ホットリンクはしない。WebP または AVIF で、目安は 150 KB 以下。

## 引用写真について

日本の著作権法第32条（引用）で写真を使うときは、次を満たすこと。議論に必要であること、本文が主で写真は従であること、改変しないこと、本文と区別して置くこと、出典を写真の直下に書くこと。

利用を明示したプレス写真やメディアキットがあれば、それを優先する。依拠した利用条件は、このファイルか部品のコメントに残す。

条件が読み取れない写真は使わず、模式図を描く。

## この記事（アイスピギング）での判断

Nivalis Techのサイト（https://nivalis-tech.com/）には、編集転載を許可するメディアキットや、画像の利用条件が見当たらなかった。「Terms & Conditions」はプライバシーポリシーのみだった（2026年11月29日確認）。権利が不明なため、同社の写真は使わず、図はすべて自作の模式図にした。図の数字は、本文が引用している同社ページと事例記事に書かれたものだけを使っている。
