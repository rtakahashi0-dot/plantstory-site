# 記事の図

図は本文の途中に置き、読者が現場の場面を思い描けるようにする。ただし、本文だけでは伝わらないときに限る。ライン上の位置、仕組み、ものの位置関係など、空間や動きが文章ではイメージしにくい点だけを図にする。本文や箇条書き、仕様の表を、そのまま図に言い換えて足してはいけない。

自作の模式図より、実物が写っている写真や公式映像を優先する。権利が確認できないものは使わない。メーカーのホームページをページごと埋め込んだり、外部の画像をホットリンクしたりはしない。

## 書き方

MDXの記事で、共通部品 `src/components/Figure.astro` を使う。写真には `frame="media"` を付ける。利用条件（CCなど）がある写真は、出典に加えて `license` も渡す。

```mdx
import Figure from '../../components/Figure.astro';
import IcePiggingLine from '../../components/figures/IcePiggingLine.astro';

<Figure n={1} caption="何を見る図か。模式図なら、その旨も書く。">
  <IcePiggingLine />
</Figure>
```

```mdx
<Figure
  n={2}
  frame="media"
  caption="何を見る写真か。"
  source={{ name: '作者名', title: '作品名', url: 'https://commons.wikimedia.org/wiki/File:example.jpg' }}
  license={{ name: 'CC BY-SA 4.0', url: 'https://creativecommons.org/licenses/by-sa/4.0/' }}
>
  <img src="/images/articles/slug/file.webp" alt="日本語の代替テキスト" width="1400" height="932" loading="lazy" />
</Figure>
```

キャプションは「図1」から通し番号にする。写真と自作の図のどちらにも、日本語の代替テキスト（`alt`、SVGなら `title` と `desc`）を付ける。

自作の図は、サイトの色（墨 `#1c1b19`、紙 `#f4f0e8`、青緑 `#2f5d62`）と見出しの書体に揃える。グラデーションや、立体、光沢は使わない。数字は、本文ですでに出典を示したものか、新たに出典を付けたものだけを書く。

画像ファイルは `public/images/` に置き、ホットリンクはしない。リサイズ以外の改変（トリミング、色の変更）はしない。WebP または AVIF で、目安は 150 KB 以下。

## 公式動画の埋め込み

転載できる写真がなく、公式チャンネルに、その節が述べている動きが写った映像があるときは、YouTubeの標準埋め込みを使う。`src/components/YouTubeFigure.astro` を使う。ドメインは `youtube-nocookie.com`、遅延読み込み、画面比は 16:9 とする。キャプションには、どこを見るかの案内と、チャンネル名を書く。

使えるのは、メーカー自身の公式チャンネルか、信頼できる業界団体・公的機関の公式チャンネルに限る。節の内容と映像が一致していること。メーカーのウェブページを iframe で埋め込んではいけない。Vimeoなど、この部品が対応していない配信は埋め込まない。

```mdx
import YouTubeFigure from '../../components/YouTubeFigure.astro';

<YouTubeFigure
  n={3}
  videoId="xxxxxxxxxxx"
  title="映像の原題"
  caption="公式の実演です。何を見るかを書く。チャンネルは ○○ です。"
  channel="チャンネル名"
  channelUrl="https://www.youtube.com/@Channel"
/>
```

## 写真の権利

使える写真の優先順は次のとおり。

1. 再利用の条件が明示されたもの（Wikimedia Commonsの CC BY、CC BY-SA、CC0、編集利用を許すメディアキット、CC BYの論文図など）。必要なクレジットをキャプションに書く。CC BY-SA の写真は、同じライセンス名とリンクを付ける。
2. 日本の著作権法第32条（引用）。その節が、その製品そのものを論じていて、転載できる写真がないときに限る。議論に必要であること、本文が主で写真は従であること、改変しないこと、本文と区別して置くこと、出典を写真の直下に書くこと。一つの節に、引用はおおむね1点まで。判断は、このファイルに残す。

条件が読み取れない写真は使わない。油・ガス向けの検査用ピグや、屋外の長大パイプラインの発射装置など、食品工場の読者が場面を取り違える写真も使わない。

## この記事での判断（2026年11月29日）

### 配管に残った製品を、どう押し出すか

- 図1。Wikimedia Commons の「Foto aseptischer hygienischer Molch」（作者 URESH AG、2016年8月31日、CC BY-SA 4.0）。食品・医薬品向けの無菌・衛生仕様の固形ピグの実物。固形ピグの節で、栓の形を見るために使う。オリジナル（4256×2832）を幅1400 pxの WebP にリサイズしただけである。
- 図2。HPS Product Recovery Solutions 公式チャンネルの "How HPS Pigging Systems Work - A Quick Demo"（https://www.youtube.com/watch?v=699YihgBY6E）。衛生仕様のピグが残液を送り、発射・回収の装置を往復する実演。
- 図3。Nivalis-Tech Ice Pigging 公式チャンネルの "Mayonnaise demonstration"（https://www.youtube.com/watch?v=IJPOtWPbEoQ）。粘度の高い食品を氷の栓で押し出す実演。氷の節の「冷たくて粘度の高い製品」に合わせる。

水だけで押す場面、ピグを使わず空気だけで押す場面は、権利がはっきりして、しかも食品工場の残液押し出しだと分かる写真・公式映像が見つからなかったので、入れなかった。飾りになる汎用の配管写真は使っていない。

候補にして使わなかったもの：

- Commons にある石油・ガス用の検査ピグ、ガス管の発射装置、屋外のトラップ写真。食品工場の読者が取り違えるため。
- 水道管のフォームピグ、氷スラリーの顕微鏡写真。この記事の用途とずれるため。
- アイスピグ研究会公式の「管内の様子」（SUEZ提供、https://www.youtube.com/watch?v=IfHVaWCghn0）。透明管の中を氷が進む映像だが、水道管向けの砂の実演である。食品の残液回収の節には、Nivalis のマヨネーズ実演のほうを置いた。
- SUEZ group 公式の "Cleaning water networks thanks to ice"（https://www.youtube.com/watch?v=ZeNgFv5nIi4）。水道網の洗浄で、食品工場の話ではない。
- Nivalis や HPS のサイト写真。メディアキットや転載条件が見当たらず、引用に頼らず公式映像で足りたため。

### アイスピギング（Nivalis Tech）

Nivalis Techのサイト（https://nivalis-tech.com/）には、編集転載を許可するメディアキットや、画像の利用条件が見当たらなかった。「Terms & Conditions」はプライバシーポリシーのみだった（2026年11月29日確認）。同社サイトの写真は使っていない。

残している自作図は、ライン上の位置（図1）と、水と氷の押し出しの違い（図2）だけである。手順、仕様、回収率の数字、向く条件と向かない条件は本文と表に書いてあるので、模式図にはしていない。

追加した公式映像：

- 図3。同社公式チャンネルの "NIV500 - The Nivalis Ice Pigging machine"（https://www.youtube.com/watch?v=9DM6_9rJfQs）。据え付け機の外形と、氷を送る接続。
- 図4。同社公式チャンネルの "Artificial biofilm removal using Ice Pigging - A demonstration"（https://www.youtube.com/watch?v=fKoE3hlOw5U）。透明な衛生配管で、水で押した場合と氷を入れた場合の違い、付着物の取れ方。清涼飲料工場の洗浄の話に合わせる。

### 蒸気を直接入れて温める、Hydro-ThermalのDSIヒーター（2026年11月29日）

Nivalisのときと同じく、メーカーサイトの製品写真は、転載条件が見当たらなかったので使っていない。入れたのは公式映像1本だけである。

- 図1。Hydro-Thermal Corporation 公式チャンネルの "Sanitary Hydroheater (Product Video)"（https://www.youtube.com/watch?v=lPSdPEQqu2I）。蒸気が製品の流れに直接入り、内部で混ざる形。衛生仕様ヒーターの節で使う。

候補にして使わなかったもの：

- 同社公式の "What is Direct Steam Injection?"（https://www.youtube.com/watch?v=w0MC17gqUus）。概要の説明動画だが、サムネイルが食品工場ではなく一般のプラントに見え、節の助けになりにくいため。
- 販売代理店 CGIS のウェビナー映像。公式チャンネルではないため。
- Commons の UHT 牛乳などの写真。この記事が述べるヒーターの形や、蒸気の混ざり方が写っていないため。

概要記事「蒸気で直接温めるか、壁越しに温めるか」には、権利が確認でき、方式の違いが写った写真・公式映像が見当たらなかったので、図は入れてない。

### 混ぜる・溶かす・炭酸を入れるを1台で、というSOLDO（2026年11月29日）

SOLDO Cavitators のサイト写真も、転載条件が見当たらなかったので使っていない。入れたのは公式映像1本だけである。

- 図1。Soldo Cavitators 公式チャンネルの "Soldo Cavitators - Controlled Cavitation for the Food and Beverage Industry!"（https://www.youtube.com/watch?v=RZJZLJpUgvs）。横置きのステンレス製本体と配管への接続。食品・飲料向けの紹介だが、炭酸飲料の効果を示す数字は映らない旨をキャプションに書いた。

候補にして使わなかったもの：

- 同社のビール工場向け、アイスクリーム、排水・バイオガスの映像。この記事の炭酸飲料の主張を示す映像ではないため。数字の流用を避ける。
- ドイツ Cavitator Systems やコーレンスの写真。別会社であり、引用の対象にしない。

概要記事「シロップを溶かし、炭酸を溶かし込む」には、方式の違いが写った、転載できる写真や公式映像が見当たらなかったので、図は入れてない。メーカーのページの埋め込みはしていない。

### カーボネーターは、溶かし方の原理で比べる（2026年11月29日）

自作の模式図は入れてない。表で方式を比べている。メーカーサイトの製品写真は転載条件が分からないので使っていない。入れたのは公式映像2本である。

- 図1。Krones AG 公式 "The Krones Contiflow: Blending and carbonating with maximum precision"（https://www.youtube.com/watch?v=2RmHXTfbxK8）。高圧ノズルと脱気・調合をまとめたスキッドの構成と流れ。
- 図2。3M Japan 公式「3M™ Liqui-Cel™ 分離膜モジュール　飲料製造開発向け炭酸溶解用途紹介動画 (本編）」（https://www.youtube.com/watch?v=pFlG4D0loRU）。膜で炭酸を溶かし込む開発・試験向けの映像。工場の連続機そのものではない旨をキャプションに書いた。

使わなかったもの：販売代理店のHow-to映像、展示会の紹介で装置の溶かし方が分からない映像、権利が不明な製品写真。


### 食品機械展で、新しい技術を探す効率（2026年11月29日）

自作の模式図や、転載写真、公式映像は入れてない。入れたのは、公式統計と公開調査を再掲したデータ図4点である。数字は本文ですでに出典を付けたものだけを使い、推計の棒は置いていない（FOOMAの海外出展比率は「未公表」と書いた）。

- 図1。1,056のます目で、FOOMA JAPAN 2026年の出展社数と、来場者が立ち寄る社数の最多（4〜6社）の差を見せる。下段に公式アンケートの指標を置く。『展示会白書』は食品展に限らない調査である旨を、図の中とキャプションに書いた。
- 図2。FOOMAの公式「新規」（2018年、2019年、2024〜2026年）と、JAPAN PACKの公式新規／継続（2023年、2025年）を、社数と面積・小間で並べる。2018年・2019年は開催前／開幕の公式であること、面積の新規が無いことを注記した。
- 図3。2016〜2029年の開催年の点列と、公式に出ている国際比率。FOOMAの出展海外比率は棒を置かず、未公表と書いた。

会場写真や、出展社一覧の転載はしていない。


## 一覧のサムネイル

記事一覧（トップ、記事一覧、工程、種類）に出す小さい図は、次のいずれかだけを使う。`thumb` と `thumbAlt` を frontmatter に書く。ファイルは `public/images/` に置く。

1. 記事ですでに使っている、転載条件が確認できた写真。リサイズ以外の改変（トリミング、色の変更）はしない。枠に収めるときは余白を残す（`object-fit: contain`）。
2. サイトの色で描いた、その記事の原理が一目で分かる模式図（SVG）。グラデーションや立体、光沢は使わない。

YouTube のサムネイル画像や、メーカーサイトの写真をホットリンクしたり、保存して使ったりはしない。公式映像は本文の埋め込みにとどめる。
