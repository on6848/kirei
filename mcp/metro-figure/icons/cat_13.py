"""カテゴリ 13：グラフ・可視化"""
import math

CATEGORY = "グラフ・可視化"
AX = 'N:<path d="M14 14 V86 H90"/>'  # 棒グラフ（chart）と同じ縦軸と横軸


def _radar():
    P = lambda r, k: (50 + r * math.cos(math.radians(-90 + 60 * k)), 52 + r * math.sin(math.radians(-90 + 60 * k)))
    hexa = " L".join(f"{x:.1f} {y:.1f}" for x, y in (P(38, k) for k in range(6)))
    spokes = " ".join(f"M50 52 L{x:.1f} {y:.1f}" for x, y in (P(38, k) for k in range(6)))
    inner = " L".join(f"{x:.1f} {y:.1f}" for x, y in (P(r, k) for k, r in enumerate((30, 22, 32, 14, 26, 18))))
    return [f'W:<path d="M{hexa} Z"/>', f'N:<path d="{spokes}"/>', f'Y:<path d="M{inner} Z"/>']


def _band(y0, y1, y2, y3):
    """左の節（x=18）の y0〜y1 から右の節（x=82）の y2〜y3 へ流れる帯"""
    return f'<path d="M18 {y0} C50 {y0} 50 {y2} 82 {y2} V{y3} C50 {y3} 50 {y1} 18 {y1} Z"/>'


ICONS = {
    "line_chart": [AX, 'N:<path d="M26 70 L44 46 L62 58 L80 26"/>', 'W:<circle cx="26" cy="70" r="6"/>', 'W:<circle cx="44" cy="46" r="6"/>',
                   'W:<circle cx="62" cy="58" r="6"/>', 'Y:<circle cx="80" cy="26" r="7"/>'],
    "pie_chart": ['W:<path d="M46 54 V18 A36 36 0 1 0 82 54 Z"/>', 'N:<path d="M46 54 L20.5 79.5"/>',
                  'Y:<path d="M54 46 V10 A36 36 0 0 1 90 46 Z"/>'],
    "scatter_plot": [AX, 'W:<circle cx="30" cy="62" r="6"/>', 'W:<circle cx="40" cy="34" r="6"/>', 'W:<circle cx="56" cy="70" r="6"/>',
                     'W:<circle cx="62" cy="44" r="6"/>', 'W:<circle cx="80" cy="60" r="6"/>', 'Y:<circle cx="78" cy="26" r="7"/>'],
    "heatmap": [f'{f}:<rect x="{14 + 18 * c}" y="{14 + 18 * r}" width="18" height="18"/>'
                for r, row in enumerate(("WLYW", "LYLW", "WLWL", "WWLY")) for c, f in enumerate(row)],
    "box_plot": [AX, 'N:<path d="M35 18 V30 M29 18 H41 M35 62 V78 M29 78 H41 M67 34 V46 M61 34 H73 M67 66 V78 M61 78 H73"/>',
                 'W:<rect x="25" y="30" width="20" height="32"/>', 'N:<path d="M25 44 H45"/>',
                 'Y:<rect x="57" y="46" width="20" height="20"/>', 'N:<path d="M57 58 H77"/>'],
    "radar_chart": _radar(),
    "treemap": ['W:<rect x="10" y="14" width="40" height="72"/>', 'W:<rect x="50" y="14" width="40" height="38"/>',
                'Y:<rect x="50" y="52" width="22" height="34"/>', 'W:<rect x="72" y="52" width="18" height="34"/>'],
    "sankey": ['Y:' + _band(58, 76, 36, 54), 'W:' + _band(14, 36, 14, 36), 'W:' + _band(36, 50, 62, 76), 'W:' + _band(76, 86, 76, 86),
               'W:<rect x="10" y="14" width="8" height="36"/>', 'W:<rect x="10" y="58" width="8" height="28"/>',
               'W:<rect x="82" y="14" width="8" height="40"/>', 'W:<rect x="82" y="62" width="8" height="24"/>'],
    "network_graph": ['N:<path d="M50 50 L20 24 M50 50 L78 18 M50 50 L84 64 M50 50 L28 82 M20 24 L16 56 L28 82 M78 18 L84 64 M84 64 L60 86"/>',
                      'W:<circle cx="20" cy="24" r="7"/>', 'W:<circle cx="78" cy="18" r="7"/>', 'W:<circle cx="84" cy="64" r="7"/>',
                      'W:<circle cx="28" cy="82" r="7"/>', 'W:<circle cx="16" cy="56" r="6"/>', 'W:<circle cx="60" cy="86" r="5"/>',
                      'Y:<circle cx="50" cy="50" r="11"/>'],
}
LABELS = {"bar_chart": "棒グラフ", "line_chart": "折れ線グラフ", "pie_chart": "円グラフ", "scatter_plot": "散布図", "heatmap": "ヒートマップ",
          "box_plot": "箱ひげ図", "radar_chart": "レーダーチャート", "treemap": "ツリーマップ", "sankey": "サンキーダイアグラム",
          "network_graph": "ネットワーク図"}
ALIASES = {"bar_chart": "chart"}
