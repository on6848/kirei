"""カテゴリ 30：可視化：基本"""
import math
CATEGORY = "可視化：基本"
AX = 'N:<path d="M14 14 V86 H90"/>'  # 棒グラフ（chart）と同じ縦軸と横軸



def _violin(cx, my, f):
    """中心 cx の左右対称の密度の形（y=my で最も太い）。y=18〜84 の幅を正規分布の形で決める"""
    ys = [18 + 66 * i / 22 for i in range(23)]
    w = [5 + 11 * math.exp(-((y - my) / 13) ** 2) for y in ys]
    right = [f"{cx + a:.1f} {y:.1f}" for a, y in zip(w, ys)]
    left = [f"{cx - a:.1f} {y:.1f}" for a, y in zip(reversed(w), reversed(ys))]
    return [f'{f}:<path d="M{" L".join(right + left)} Z"/>', f'N:<path d="M{cx - 9} {my} H{cx + 9}"/>']


ICONS = {
    # 隙間なく並ぶ棒（棒グラフ chart は棒の間に隙間がある）。最も高い中央の棒を黄
    "ds_histogram": [AX] + [f'{f}:<rect x="{22 + 13 * k}" y="{t}" width="13" height="{86 - t}"/>'
                            for k, (t, f) in enumerate(((68, "W"), (48, "W"), (26, "Y"), (42, "W"), (62, "W")))],
    # 2 群の左右対称の密度の形と中央値の横線（箱ひげ図 box_plot は箱とひげ）
    "ds_violin_plot": [AX] + _violin(38, 62, "W") + _violin(70, 40, "Y"),
    # 2 層の面：上の層を黄、下の層を白
    "ds_area_chart": [AX, 'Y:<path d="M20 86 V58 L40 38 L60 50 L84 22 V86 Z"/>', 'W:<path d="M20 86 V74 L40 62 L60 70 L84 54 V86 Z"/>'],
    # 大きさの異なる円（散布図 scatter_plot は同じ大きさの点）
    "ds_bubble_chart": [AX, 'W:<circle cx="36" cy="60" r="13"/>', 'Y:<circle cx="66" cy="36" r="18"/>', 'W:<circle cx="74" cy="72" r="8"/>',
                        'W:<circle cx="30" cy="30" r="7"/>'],
}
LABELS = {"ds_bar_chart": "棒グラフ", "ds_line_chart": "折れ線グラフ", "ds_scatter_plot": "散布図", "ds_histogram": "ヒストグラム",
          "ds_box_plot": "箱ひげ図", "ds_violin_plot": "バイオリンプロット", "ds_pie_chart": "円グラフ", "ds_area_chart": "面グラフ",
          "ds_heatmap": "ヒートマップ", "ds_bubble_chart": "バブルチャート"}
# 基本のグラフは既存の形（metro_icons の chart、グラフ・可視化 cat_13）と同じ
ALIASES = {"ds_bar_chart": "chart", "ds_line_chart": "line_chart", "ds_scatter_plot": "scatter_plot", "ds_box_plot": "box_plot",
           "ds_pie_chart": "pie_chart", "ds_heatmap": "heatmap"}
