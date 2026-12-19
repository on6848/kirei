"""カテゴリ 31：可視化：多変量・構造"""
import math

CATEGORY = "可視化：多変量・構造"


def _scatter_matrix():
    """2×2 の小さな散布図。対角のセルは変数自身の分布（棒）、右上のセルを黄にする"""
    s = ['W:<rect x="10" y="10" width="38" height="38" rx="3"/>', 'Y:<rect x="52" y="10" width="38" height="38" rx="3"/>',
         'W:<rect x="10" y="52" width="38" height="38" rx="3"/>', 'W:<rect x="52" y="52" width="38" height="38" rx="3"/>',
         'N:<path d="M18 40 V30 M25 40 V20 M32 40 V26 M39 40 V34"/>',
         'N:<path d="M60 82 V74 M67 82 V64 M74 82 V60 M81 82 V70"/>']
    for x, y in ((62, 38), (70, 28), (79, 21)):
        s.append(f'K:<circle cx="{x}" cy="{y}" r="3.5"/>')
    for x, y in ((19, 62), (28, 72), (38, 80)):
        s.append(f'K:<circle cx="{x}" cy="{y}" r="3.5"/>')
    return s


def _sunburst():
    """中心の円と、2 段の扇形の輪（内側の輪は 3 分割、外側の輪は一部の扇形だけ）"""
    cx, cy = 50, 50

    def seg(r0, r1, a0, a1, f):
        p = lambda r, a: (cx + r * math.cos(math.radians(a - 90)), cy + r * math.sin(math.radians(a - 90)))
        x0, y0 = p(r1, a0); x1, y1 = p(r1, a1); x2, y2 = p(r0, a1); x3, y3 = p(r0, a0)
        big = 1 if a1 - a0 > 180 else 0
        return (f'{f}:<path d="M{x0:.1f} {y0:.1f} A{r1} {r1} 0 {big} 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} '
                f'A{r0} {r0} 0 {big} 0 {x3:.1f} {y3:.1f} Z"/>')
    return [seg(26, 40, 0, 70, "W"), seg(26, 40, 70, 150, "Y"), seg(26, 40, 210, 300, "W"),
            seg(13, 26, 0, 150, "W"), seg(13, 26, 150, 260, "W"), seg(13, 26, 260, 360, "W"),
            'Y:<circle cx="50" cy="50" r="13"/>']


ICONS = {
    # 散布図行列：小さな散布図の格子
    "ds_scatter_matrix": _scatter_matrix(),
    # 平行座標：3 本の縦軸（細い面）を横切る折れ線。1 本だけ黄の帯で強調する
    "ds_parallel_coords": ['W:<rect x="10" y="10" width="10" height="80" rx="2"/>', 'W:<rect x="45" y="10" width="10" height="80" rx="2"/>',
                           'W:<rect x="80" y="10" width="10" height="80" rx="2"/>',
                           'N:<path d="M15 24 L50 74 L85 40 M15 80 L50 26 L85 78"/>',
                           'Y:<path d="M15 44 L50 52 L85 18 V30 L50 64 L15 56 Z"/>'],
    # サンバースト：階層化された同心円
    "ds_sunburst": _sunburst(),
    # デンドログラム：下に並ぶ葉（データ）を、高さの違うコの字で順に束ねる。黄の帯はクラスタを切る高さ
    "ds_dendrogram": ['Y:<rect x="8" y="29" width="84" height="7" rx="2"/>',
                      'N:<path d="M14 76 V56 H32 V76 M50 76 V64 H68 V76 M59 64 V42 H86 V76 M23 56 V22 H72.5 V42 M48 22 V10"/>']
                     + [f'W:<rect x="{x}" y="76" width="12" height="12" rx="2"/>' for x in (8, 26, 44, 62, 80)],
    # 等高線図：二つの山を囲む外側の曲線と、山ごとの入れ子の曲線（高い山の頂を黄）
    "ds_contour": ['W:<path d="M10 56 C8 30 30 14 50 20 C66 8 92 20 90 46 C88 70 72 90 48 86 C26 84 12 76 10 56 Z"/>',
                   'W:<path d="M50 52 C48 36 60 26 72 30 C84 34 84 54 74 62 C64 70 52 64 50 52 Z"/>',
                   'Y:<path d="M60 47 C60 40 66 37 71 40 C76 44 74 52 68 54 C63 55 60 52 60 47 Z"/>',
                   'W:<path d="M18 58 C18 48 28 42 36 46 C44 50 44 64 36 70 C28 74 18 68 18 58 Z"/>'],
    # コロプレスマップ：地域の境界で区切った地図。地域ごとに白・黄で塗り分ける
    "ds_choropleth": ['W:<path d="M10 30 L30 14 L52 20 L50 48 L24 54 L12 46 Z"/>',
                      'Y:<path d="M52 20 L74 12 L90 28 L84 50 L50 48 Z"/>',
                      'Y:<path d="M12 46 L24 54 L50 48 L44 74 L30 88 L14 74 Z"/>',
                      'W:<path d="M50 48 L84 50 L90 70 L70 88 L44 74 Z"/>'],
}
LABELS = {"ds_scatter_matrix": "散布図行列", "ds_parallel_coords": "平行座標", "ds_radar_chart": "レーダーチャート",
          "ds_treemap": "ツリーマップ", "ds_sunburst": "サンバースト", "ds_sankey": "サンキーダイアグラム",
          "ds_network_graph": "ネットワーク図", "ds_dendrogram": "デンドログラム", "ds_contour": "等高線図",
          "ds_choropleth": "コロプレスマップ"}
ALIASES = {"ds_radar_chart": "radar_chart", "ds_treemap": "treemap", "ds_sankey": "sankey", "ds_network_graph": "network_graph"}
