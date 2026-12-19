"""カテゴリ 27：探索的データ分析"""
CATEGORY = "探索的データ分析"


def _person(cx, f):
    """セグメント分析の小さな人物（幅 16）"""
    return [f'{f}:<circle cx="{cx}" cy="28" r="9"/>', f'{f}:<path d="M{cx - 8} 82 L{cx - 6} 46 H{cx + 6} L{cx + 8} 82 Z"/>']


_CORR = {(0, 1): 5, (0, 2): 3, (0, 3): 4, (1, 2): 4.5, (1, 3): 3, (2, 3): 5}  # 相関の強さを点の大きさで示す（対称）

ICONS = {
    # 隙間のないヒストグラムと、分布の形を映した虫眼鏡
    "ds_distribution_check": ['N:<path d="M10 12 V86 H68"/>',
                              'W:<rect x="14" y="64" width="12" height="22"/>', 'W:<rect x="26" y="44" width="12" height="42"/>',
                              'Y:<rect x="38" y="30" width="12" height="56"/>', 'W:<rect x="50" y="58" width="12" height="28"/>',
                              'N:<path d="M79 46 L90 58"/>', 'W:<circle cx="68" cy="34" r="17"/>',
                              'N:<path d="M57 41 C62 41 64 27 68 27 C72 27 74 41 79 41"/>'],
    # 2 つの群の分布（白と黄）を一つの基線に重ねる
    "ds_group_compare": ['W:<path d="M8 84 C22 84 24 34 36 34 C48 34 50 84 64 84 Z"/>',
                         'Y:<path d="M36 84 C50 84 52 20 64 20 C76 20 78 84 92 84 Z"/>',
                         'N:<path d="M8 84 H92"/>'],
    # 上と左に見出し（黄）を持つ格子。左上の角は斜線で二方向を示す
    "ds_cross_tab": ['W:<rect x="14" y="14" width="18" height="18"/>', 'N:<path d="M14 14 L32 32"/>',
                     'Y:<rect x="32" y="14" width="54" height="18"/>', 'N:<path d="M50 14 V32 M68 14 V32"/>',
                     'Y:<rect x="14" y="32" width="18" height="54"/>', 'N:<path d="M14 50 H32 M14 68 H32"/>',
                     'W:<rect x="32" y="32" width="54" height="54"/>', 'N:<path d="M50 32 V86 M68 32 V86 M32 50 H86 M32 68 H86"/>'],
    # 対角を黄にした 4×4 の格子。他のマスは相関の強さを点の大きさで示す
    "ds_corr_matrix": [f'{"Y" if r == c else "W"}:<rect x="{14 + 18 * c}" y="{14 + 18 * r}" width="18" height="18"/>'
                       for r in range(4) for c in range(4)]
                      + [f'K:<circle cx="{23 + 18 * c}" cy="{23 + 18 * r}" r="{_CORR[tuple(sorted((r, c)))]}"/>'
                         for r in range(4) for c in range(4) if r != c],
    # 縦線で区切った 3 人。中央の区画を黄
    "ds_segment_analysis": ['N:<path d="M36 10 V90 M64 10 V90"/>'] + _person(22, "W") + _person(50, "Y") + _person(78, "W"),
    # 行ごとに短くなる階段状の表。左の列（各コホートの始点）を黄
    "ds_cohort_analysis": ['Y:<rect x="14" y="14" width="18" height="72"/>', 'N:<path d="M14 32 H32 M14 50 H32 M14 68 H32"/>',
                           'W:<rect x="32" y="14" width="54" height="18"/>', 'N:<path d="M50 14 V32 M68 14 V32"/>',
                           'W:<rect x="32" y="32" width="36" height="18"/>', 'N:<path d="M50 32 V50"/>',
                           'W:<rect x="32" y="50" width="18" height="18"/>'],
    # 右上がりの点群と、その先を拡大する黄の虫眼鏡
    "ds_trend_explore": ['N:<path d="M12 12 V86 H90"/>',
                         'K:<circle cx="22" cy="76" r="4"/>', 'K:<circle cx="30" cy="66" r="4"/>', 'K:<circle cx="38" cy="72" r="4"/>',
                         'N:<path d="M77 59 L89 71"/>', 'Y:<circle cx="62" cy="44" r="21"/>',
                         'K:<circle cx="52" cy="54" r="4"/>', 'K:<circle cx="61" cy="46" r="4"/>', 'K:<circle cx="66" cy="36" r="4"/>',
                         'K:<circle cx="72" cy="44" r="4"/>'],
    # 2×2 に分けた大きな箱の一区画（黄）から、拡大した小さな箱への矢印
    "ds_drill_down": ['W:<rect x="10" y="10" width="52" height="40"/>', 'Y:<rect x="10" y="10" width="26" height="20"/>',
                      'N:<path d="M36 10 V50 M10 30 H62"/>',
                      'N:<path d="M23 50 V75 H46 M40 69 L46 75 L40 81"/>',
                      'Y:<rect x="54" y="60" width="34" height="28"/>', 'N:<path d="M71 60 V88 M54 74 H88"/>'],
    # 角が折れた付箋（折り返しを黄）に、折れ線グラフ
    "ds_analysis_memo": ['W:<path d="M14 12 H86 V66 L66 86 H14 Z"/>', 'Y:<path d="M66 86 V66 H86 Z"/>',
                         'N:<path d="M26 24 V68 H56"/>', 'N:<path d="M32 58 L42 44 L52 50 L68 28"/>',
                         'K:<circle cx="42" cy="44" r="4"/>', 'K:<circle cx="52" cy="50" r="4"/>', 'K:<circle cx="68" cy="28" r="4"/>'],
}
LABELS = {"ds_distribution_check": "分布確認", "ds_variable_relation": "変数間の関係", "ds_group_compare": "グループ比較",
          "ds_cross_tab": "クロス集計", "ds_corr_matrix": "相関行列", "ds_segment_analysis": "セグメント分析",
          "ds_cohort_analysis": "コホート分析", "ds_trend_explore": "傾向探索", "ds_drill_down": "ドリルダウン", "ds_analysis_memo": "分析メモ"}
ALIASES = {"ds_variable_relation": "scatter_plot"}
