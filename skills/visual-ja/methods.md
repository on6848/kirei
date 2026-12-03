# 基本的な可視化手法の一覧

可視化手法は、読み手に行わせたい作業（タスク）と、データの属性の種類（カテゴリ・順序・量）の組み合わせで選ぶ [1]。本一覧では、タスクごとに第一候補の手法、その手法が使う視覚チャネル、注意点を示す。チャネルの有効性は、共通の軸上の位置が最も高く、長さ、角度・面積の順に下がる [2], [3]。そのため、量の比較には、位置か長さで値を表す手法を優先する。

## タスク別の手法

表1　タスクと第一候補の可視化手法

| タスク | 第一候補の手法 | 値を表すチャネル | 注意点 |
| --- | --- | --- | --- |
| カテゴリ間の量の比較 | 棒グラフ（横棒は項目名が長い場合） | 共通の軸上の長さ・位置 | 縦軸は0から始める。項目は値の順か意味のある順に並べる |
| 少数の値の精密な比較 | ドットプロット | 共通の軸上の位置 | 軸を0から始める必要がないため、差が小さい値の比較に向く |
| 2時点・2条件の変化 | スロープグラフ、ダンベルチャート | 位置と傾き | 変化の大きい項目を強調色にし、残りは灰色にする |
| 時系列の推移 | 折れ線グラフ | 位置（横軸＝時間） | 系列は5本程度までとし、それを超える場合はスモールマルチプルにする |
| 1変数の分布 | ヒストグラム、密度曲線 | 長さ・位置 | 階級幅で見え方が変わるため、階級幅を明記する |
| 群間の分布の比較 | 箱ひげ図（個々の点を重ねる）、バイオリン図 | 位置 | 平均値の棒グラフは分布を隠すため、分布の比較には使わない [4] |
| 2変数の関係・相関 | 散布図 | 2軸の位置 | 点が重なる場合は透明度か2次元ヒストグラムを使う。相関係数と n を添える |
| 多変量の比較 | 平行座標 [5]、散布図行列、スモールマルチプル | 位置 | 軸の順序で読みやすさが変わるため、関連の強い軸を隣に置く |
| 全体に対する構成比 | 積み上げ棒グラフ（100%） | 長さ | 円グラフは角度・面積で読むため、比較が必要な場合は使わない [2] |
| 順位の変化 | バンプチャート | 位置 | 順位のみを表すため、量の差は表せないことを明記する |
| 2つのカテゴリ変数の組み合わせ | ヒートマップ（表の色付け） | 色の明度 | 量は単色の明度の段階で表す。色相を量に使わない |
| 階層構造 | ツリー図（ノードリンク）、ツリーマップ [6] | 位置と接続（ツリー図）、面積（ツリーマップ） | ツリーマップは面積で量を表すため、量の精密な比較には向かない |
| ネットワーク（関係） | ノードリンク図、隣接行列 | 接続、位置 | ノード数が多く密なネットワークでは、隣接行列の方が多くの読み取り課題で正確に読める [7] |
| 流れ・遷移 | サンキー図、フローチャート | 幅（量）、接続 | 流れの量を帯の幅で表す。手順の流れは矢印でつないだ図にする |
| 関係の時間変化 | Storyline 可視化 | 位置（横軸＝時間、縦の近さ＝同じ場面） | 交差と線の揺れが少ないほど読みやすいという前提は実証されていない [8] |
| 地理的な分布 | コロプレス図（単位面積あたりの値）、点の地図 | 色の明度、位置 | 面積の大きい地域が目立つため、総数ではなく割合や密度を塗る |

## 手法を選ぶ手順

1. 読み手に行わせたいタスク（比較・分布・推移・関係など）を1つに決める。タスクが複数ある場合は、図を分ける。
2. 各属性の種類（カテゴリ・順序・量）を決める。
3. 表1から第一候補を選び、最も重要な量を、共通の軸上の位置か長さに割り当てる。
4. カテゴリは空間上の領域（並べ方・小分け）か色相に割り当てる。色相は3〜5色までとする。
5. 1枚の図に系列や要素が多すぎる場合は、同じ軸のスモールマルチプルに分ける [9]。

## 参考文献

- [1] T. Munzner, *Visualization Analysis and Design*. Boca Raton, FL, USA: CRC Press, 2014.
- [2] W. S. Cleveland and R. McGill, "Graphical perception: Theory, experimentation, and application to the development of graphical methods," *J. Amer. Statist. Assoc.*, vol. 79, no. 387, pp. 531–554, 1984.
- [3] J. Heer and M. Bostock, "Crowdsourcing graphical perception: Using Mechanical Turk to assess visualization design," in *Proc. ACM CHI*, 2010, pp. 203–212.
- [4] T. L. Weissgerber, N. M. Milic, S. J. Winham, and V. D. Garovic, "Beyond bar and line graphs: Time for a new data presentation paradigm," *PLoS Biol.*, vol. 13, no. 4, Art. no. e1002128, 2015.
- [5] A. Inselberg, "The plane with parallel coordinates," *The Visual Computer*, vol. 1, no. 2, pp. 69–91, 1985.
- [6] B. Shneiderman, "Tree visualization with tree-maps: 2-d space-filling approach," *ACM Trans. Graph.*, vol. 11, no. 1, pp. 92–99, 1992.
- [7] M. Ghoniem, J.-D. Fekete, and P. Castagliola, "A comparison of the readability of graphs using node-link and matrix-based representations," in *Proc. IEEE Symp. Inf. Vis. (InfoVis)*, 2004, pp. 17–24.
- [8] S. Di Bartolomeo, A. Dobler, V. Filipov, M. Nöllenburg, and H. Ehlers, "The story(line) so far: A survey on storyline visualization," *Comput. Graph. Forum*, vol. 45, no. 3, 2026.
- [9] E. R. Tufte, *The Visual Display of Quantitative Information*. Cheshire, CT, USA: Graphics Press, 1983.
