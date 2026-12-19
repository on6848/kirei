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
| 全体に対する構成比 | 帯グラフ（100% 積み上げ棒）、円グラフ | 長さ（帯）、面積・角度（円） | 1つの全体の割合はどちらでも正確に読める [10], [11]。使い分けは「構成比の図の選び方」の節に従う。区分どうしの量の大小を見せる場合は棒グラフにする |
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

## 構成比の図の選び方

全体に占める割合（構成比）は、帯グラフ（100% 積み上げ棒）か円グラフで示す。棒を並べる棒グラフは、全体を描かないため、区分どうしの量の大小の比較に使う。帯グラフと円グラフの違いは、以下の表2のとおりである。

表2　帯グラフと円グラフの比較

| 観点 | 帯グラフ（100% 積み上げ棒） | 円グラフ |
| --- | --- | --- |
| 1つの全体に占める割合の読み取り | 正確に読める。目盛りがない場合、円グラフとの差は小さい [10], [11] | 正確に読める。目盛りのない棒グラフ・折れ線グラフより速く正確である [11]。割合の判断では、帯グラフより正確であった [12] |
| 読み取りの手がかり | 帯の両端と、帯の中の目盛り | 25%・50%・75% の位置（四分円）が目安になる [12]。読み手は主に扇形の面積で値を読み、角度は主な手がかりではない [13], [14] |
| 複数の区分を合わせた割合 | 隣り合う区分の合計は読める | 区分を合わせた割合の判断では、帯グラフ・棒グラフよりわずかに正確である [10] |
| 区分どうしの大小・順位の比較 | 左端の区分のみ基準線にそろう。2番目以降の区分は両端がそろわない | 角度・面積は長さより正確に比べられない [2]。差の小さい区分の順位付けには向かない |
| 複数の全体（年・群）の比較 | 帯を同じ長さで縦に並べると比べられる。左端の区分は共通の基準線上で比べられる | 円を並べた比較は、測定に基づく根拠が見つかっていない（未確認）。Tufte は円を並べる比較を批判している [9] |
| 図の大きさ | 1行に収まるため、表の行や本文の横に置ける | 正方形の領域が必要である |

この比較から、図の形は以下の手順で選ぶ。

1. 区分どうしの量の大小や順位を見せる場合は、構成比の図にせず、棒グラフにする。
2. 1つの全体の構成比を見せる場合は、帯グラフと円グラフのどちらも妥当である。1つの区分が全体の半分か4分の1かを強調する場合は、四分円の目安がある円グラフが向く [12]。それ以外で形を決める根拠がない場合は、作り手が一方を選ばず、両案を描いて利用者に選んでもらう。
3. 複数の全体（年ごと、群ごと）の構成比を比べる場合は、帯グラフを同じ長さで縦に並べる。比べたい区分を左端（基準線の側）に置く。
4. いずれの形でも、強調する区分のみを強調色にし、区分名と割合を図形の中に直接書く（visual-ja 規則5・6）。区分の数の上限を定めた実験は見つかっていない（未確認）。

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
- [10] I. Spence and S. Lewandowsky, "Displaying proportions and percentages," *Appl. Cogn. Psychol.*, vol. 5, no. 1, pp. 61–77, 1991, doi: 10.1002/acp.2350050106.
- [11] J. G. Hollands and I. Spence, "Judgments of change and proportion in graphical perception," *Human Factors*, vol. 34, no. 3, pp. 313–334, 1992, doi: 10.1177/001872089203400306.
- [12] D. Simkin and R. Hastie, "An information-processing analysis of graph perception," *J. Amer. Statist. Assoc.*, vol. 82, no. 398, pp. 454–465, 1987.
- [13] D. Skau and R. Kosara, "Arcs, angles, or areas: Individual data encodings in pie and donut charts," *Comput. Graph. Forum*, vol. 35, no. 3, pp. 121–130, 2016, doi: 10.1111/cgf.12888.
- [14] R. Kosara, "Evidence for area as the primary visual cue in pie charts," in *Proc. IEEE VIS Short Papers*, 2019.
