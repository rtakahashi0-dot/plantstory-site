# 条件V：答えが物理と規格に合っているかを確かめる計算（下書き）

`beer_checks.py` をエージェントに渡します（Pythonから import して使える状態にする）。中身は次のとおりです。

| 関数 | 何を確かめるか | 出典・前提 |
| --- | --- | --- |
| `ethanol_balance` | 原料、製品、抜いた液のアルコールの収支 | 体積は足せると近似、加水なし |
| `size_flow` | 年間量と運転時間から時間あたりの処理量 | — |
| `boiling_temp_water` | 減圧したときの沸点（加熱で味を傷めないか） | NIST WebBook の水の Antoine 係数 |
| `abv_to_wt` | 体積%から質量%へ | 近似、体積の縮みを無視 |
| `ethanol_hazard_check` | 抜いた液が消防法のアルコール類に当たるかの目安 | 60%未満の水溶液を除く規定（条文は要確認） |
| `liquor_tax_per_kL` | 1度以上なら酒税がかかるか | 酒税法第2条、財務省資料（155,000円/kL） |
| `pasteurization_equivalent` | 85℃30分と同等の殺菌時間 | 規格基準、厚生労働省の手引きの式。Z値は引数 |
| `osmotic_pressure_ethanol` | 膜で抜くときの浸透圧の桁 | 理想溶液の近似 |
| `simple_economics` | 単純回収年数 | 税を扱わない |

`python3 beer_checks.py` で例を出せます。下書きなので、使う前に現場の目で前提を確かめてください。
