"""カテゴリ 32：教師あり学習"""
import math

CATEGORY = "教師あり学習"
AX = 'N:<path d="M12 10 V88 H90"/>'  # 回帰（regression）と同じ縦軸と横軸


def _dash_line(x0, y0, x1, y1, dash=7, gap=6):
    """直線の破線（stroke-dasharray は拡大・縮小で間隔が変わるので、短い線分を並べる）"""
    n = math.dist((x0, y0), (x1, y1))
    out, t = [], 0.0
    while t < n:
        a, b = t / n, min(t + dash, n) / n
        out.append(f"M{x0 + (x1 - x0) * a:.1f} {y0 + (y1 - y0) * a:.1f} L{x0 + (x1 - x0) * b:.1f} {y0 + (y1 - y0) * b:.1f}")
        t += dash + gap
    return " ".join(out)


def _dash_circle(cx, cy, r, k=12):
    """円の破線（k 本の弧）"""
    out = []
    for i in range(k):
        a0, a1 = 2 * math.pi * i / k, 2 * math.pi * (i + 0.55) / k
        out.append(f"M{cx + r * math.cos(a0):.1f} {cy + r * math.sin(a0):.1f} A{r} {r} 0 0 1 {cx + r * math.cos(a1):.1f} {cy + r * math.sin(a1):.1f}")
    return " ".join(out)


def _diamond(cx, cy, h, f):
    """条件分岐の節（ひし形）"""
    return f'{f}:<path d="M{cx} {cy - h} L{cx + h} {cy} L{cx} {cy + h} L{cx - h} {cy} Z"/>'


def _mini_tree(cx, cy, f="W"):
    """小さな決定木：ひし形の根と 2 枚の葉（ランダムフォレスト・勾配ブースティングで共通）"""
    return [f'N:<path d="M{cx} {cy} L{cx - 11} {cy + 16} M{cx} {cy} L{cx + 11} {cy + 16}"/>', _diamond(cx, cy, 10, f),
            f'W:<rect x="{cx - 18}" y="{cy + 16}" width="14" height="14" rx="2"/>',
            f'W:<rect x="{cx + 4}" y="{cy + 16}" width="14" height="14" rx="2"/>']


ICONS = {
    # 線形回帰：点群と直線。各点から直線への残差を縦の線で示す
    "ds_linear_regression": [AX, 'N:<path d="M18 78 L88 22 M30 56 V68.4 M46 70 V55.6 M62 30 V42.8 M78 44 V30"/>',
                             'W:<circle cx="30" cy="56" r="6"/>', 'W:<circle cx="46" cy="70" r="6"/>',
                             'W:<circle cx="62" cy="30" r="6"/>', 'Y:<circle cx="78" cy="44" r="7"/>'],
    # ロジスティック回帰：S 字曲線と、0 と 1 の高さに並ぶ点
    "ds_logistic_regression": [AX, 'N:<path d="M14 76 C46 76 42 22 86 22"/>',
                               'W:<circle cx="22" cy="76" r="6"/>', 'W:<circle cx="36" cy="76" r="6"/>', 'W:<circle cx="52" cy="76" r="6"/>',
                               'Y:<circle cx="50" cy="22" r="6"/>', 'Y:<circle cx="66" cy="22" r="6"/>', 'Y:<circle cx="80" cy="22" r="6"/>'],
    # 決定木：ひし形の条件節で二つに分かれ、四角の葉に至る
    "ds_decision_tree": ['N:<path d="M50 24 L28 46 M50 24 L74 62 M28 46 L16 70 M28 46 L40 70"/>',
                         _diamond(50, 22, 14, "Y"), _diamond(28, 48, 12, "W"),
                         'W:<rect x="64" y="62" width="20" height="20" rx="3"/>',
                         'W:<rect x="8" y="70" width="16" height="16" rx="2"/>', 'W:<rect x="32" y="70" width="16" height="16" rx="2"/>'],
    # ランダムフォレスト：並列に学習した 3 本の小さな決定木
    "ds_random_forest": _mini_tree(27, 18) + _mini_tree(73, 18) + _mini_tree(50, 60, "Y"),
    # 勾配ブースティング：前の木の誤りを、矢印でつないだ次の木（黄）が補正する
    "ds_gradient_boosting": ['N:<path d="M18 56 C18 74 28 76 42 76 M35 69 L42 76 L35 83"/>']
                            + _mini_tree(27, 18) + _mini_tree(68, 54, "Y"),
    # SVM：二つのクラス（白と黄）を分ける境界線と、破線で示す余白。余白の上の点はサポートベクター
    "ds_svm": [f'N:<path d="M18 82 L82 18 {_dash_line(10, 76, 76, 10)} {_dash_line(24, 90, 90, 24)}"/>',
               'W:<circle cx="22" cy="24" r="6"/>', 'W:<circle cx="38" cy="16" r="6"/>', 'W:<circle cx="16" cy="42" r="6"/>',
               'W:<circle cx="36" cy="40" r="6"/>',
               'Y:<circle cx="64" cy="64" r="6"/>', 'Y:<circle cx="84" cy="58" r="6"/>', 'Y:<circle cx="60" cy="84" r="6"/>',
               'Y:<circle cx="80" cy="80" r="6"/>'],
    # k 近傍法：中心の点（黄）と、破線の円の中の近い点（白）。円の外の点は小さな黒点
    "ds_knn": [f'N:<path d="{_dash_circle(50, 50, 32)} M50 50 L34 32 M50 50 L72 42 M50 50 L44 72"/>',
               'W:<circle cx="34" cy="32" r="7"/>', 'W:<circle cx="72" cy="42" r="7"/>', 'W:<circle cx="44" cy="72" r="7"/>',
               'Y:<circle cx="50" cy="50" r="9"/>',
               'K:<circle cx="12" cy="14" r="3.5"/>', 'K:<circle cx="88" cy="86" r="3.5"/>', 'K:<circle cx="86" cy="12" r="3.5"/>',
               'K:<circle cx="12" cy="86" r="3.5"/>'],
    # ナイーブベイズ：根の節から各カテゴリへ分かれる枝と、カテゴリごとの確率の横棒
    "ds_naive_bayes": ['N:<path d="M28 50 L42 22 M28 50 H42 M28 50 L42 78"/>', 'W:<circle cx="20" cy="50" r="11"/>',
                       'Y:<rect x="42" y="14" width="48" height="16" rx="2"/>', 'W:<rect x="42" y="42" width="30" height="16" rx="2"/>',
                       'W:<rect x="42" y="70" width="16" height="16" rx="2"/>'],
}
LABELS = {"ds_classification": "分類", "ds_regression": "回帰", "ds_linear_regression": "線形回帰",
          "ds_logistic_regression": "ロジスティック回帰", "ds_decision_tree": "決定木", "ds_random_forest": "ランダムフォレスト",
          "ds_gradient_boosting": "勾配ブースティング", "ds_svm": "SVM", "ds_knn": "k近傍法", "ds_naive_bayes": "ナイーブベイズ"}
ALIASES = {"ds_classification": "classification", "ds_regression": "regression"}
