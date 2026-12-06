# 供給者の調査の仕方【要訂正】

下書き：参謀、2026年12月6日。発注の形を決める前に行います。

## 調べること（1行ずつ）
1. 対象の方式ごとに、装置メーカー、エンジニアリング会社、ユニットにまとめて出す会社を挙げる — 方式の候補は手順3で出したもの
2. 各社の製品の品ぞろえ（どの方式を、どの大きさで出しているか） — 必要な能力に合う型があるか
3. 得意なこと・不得意なこと（会社の資料と第三者の資料を分けて書く） — 宣伝と事実を分ける
4. 引き受ける範囲（単体、ユニット、据付・試運転込み、一式） — 発注の形が決まる
5. 納入の実績（同じ業界、同じくらいの規模） — 小さい案件を受けるかの目安
6. 国内での窓口、据付と保守の体制 — 立ち上げと保守
7. 国内メーカーを必ず調べる。国内外を同じ表で比べる — 見落とし防止（調査・ソーシングボットの決まりを借りる）

## 決まり
- `work/suppliers.csv` に、少なくとも3社、方式が2つ以上になるように書く
- 全行に出典URLを付ける。メーカーの主張は「〜としている」と書く
- 検索語・件数・URLは `logs/search-log.csv` に残す
- 社名や社内の数値は検索語に入れない

## 例：ノンアルビール（脱アルコール）の供給者の顔ぶれ（2026年12月6日に公開資料で確認。国内メーカーは未調査）

| 番号 | 会社 | 方式・製品 | 引き受ける範囲（会社の説明） | 公開資料からわかること | 国内の窓口 | 出典 |
|---|---|---|---|---|---|---|
| S-01 | Alfa Laval | 膜（逆浸透）とストリッピングの2方式 | ユニット（plug-and-play のモジュール） | ストリッピングは38〜40℃で大量・連続向き、膜は7〜15℃で小さめのバッチ向きとしている。膜の Lowal は 300〜1,000 hl/日 としている | 日本語サイトあり | https://www.alfalaval.com/products/process-solutions/brewery-solutions/beer-de-alcoholization-modules/ 、https://www.alfalaval.us/products/separation/membranes/membrane-filtration-systems/lowal-de-alcoholizer/ 、https://www.alfalaval.jp/products/process-solutions/brewery-solutions/beer-de-alcoholization-modules/ |
| S-02 | GEA | 膜（逆浸透）AromaPlus | ユニット（膜、ポンプ、CIP、制御を一体） | 50 hL のバッチから 50 hL/h 以上の連続まで、0.05% ABV まで下げられるとしている。運転温度は約10〜15℃ | GEAジャパン（イプロスに掲載） | https://www.gea.com/ja/products/membrane-filtration/membrane-plants-solutions/gea-aromaplus-membrane-dealcoholization-unit 、https://pr.mono.ipros.com/gea-pe/product/detail/2001544249/ |
| S-03 | Centec | 減圧での蒸留（DeAlcoTec） | 装置（全自動）。香りの回収、アルコールの濃縮も選べる | 0.01 vol% 未満まで下げられるとしている。膜との比較表を自社で出している（会社の主張） | 未確認 | https://www.centec.de/en/entalkoholisierung |
| S-04 | Flavourtech | スピニングコーン（回転する円錐を持つ減圧の蒸気ストリッピング塔）と、香りを吸着で回収する塔 | 装置 | 塔の中の滞留は約25秒としている。型は SCC 100／1,000／10,000 で、最大の供給量はそれぞれ毎時100／1,000／10,000 L としている | 未確認 | https://flavourtech.com/products/spinning-cone-column/ 、https://flavourtech.com/industries/alcoholic-beverages/ |
| S-05 | Koch-Glitsch（Montz） | 蒸留による脱アルコール | 装置。一式（ターンキー）にも広げているとしている | ビールとワインで130基を超える実績としている | コークアジアパシフィック（イプロスに掲載） | https://pr.mono.ipros.com/kochglitsch/product/detail/2001142438/ |
| 参考 | Krones（Steinecker） | 脱アルコールではなく、発酵の段階でアルコールを作らない方式（特別な酵母と循環装置） | 装置 | 醸造工程を変える方式なので、「仕込みや発酵を変えない」条件では選べない | 未確認 | https://www.krones.com/en/company/press/magazine/innovation/dynamic-fermentation-and-the-making-of-non-alcoholic-beers.php |

この表から言えること（見立て）：膜と減圧蒸留の両方に、ユニットで出す海外メーカーが複数あり、うち少なくとも2社は日本に窓口があります。方式ごとに複数の供給者がいるので、自社で方式を決めて装置メーカーに見積もりを頼む形（F2〜F4）を比べる意味があります。必要な能力（例の設定では毎時約160L）に合う小さい型があるかは、各社に確かめる必要があります。
