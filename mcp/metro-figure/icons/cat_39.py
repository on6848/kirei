"""カテゴリ 39：実験・因果・意思決定"""
import math

CATEGORY = "実験・因果・意思決定"


def _head(x0, y0, x1, y1, r=0, size=10):
    """(x0,y0)→(x1,y1) の線の終点に K の小さな三角の矢じり。終点から r だけ手前（節点の円の縁）に置く。"""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    tx, ty = x1 - ux * r, y1 - uy * r
    bx, by = tx - ux * size, ty - uy * size
    nx, ny = -uy * size * 0.55, ux * size * 0.55
    return f'K:<path d="M{tx:.1f} {ty:.1f} L{bx + nx:.1f} {by + ny:.1f} L{bx - nx:.1f} {by - ny:.1f} Z"/>'


def _edge(a, b, r):
    """節点 a から b への矢印（線は矢じりの根元まで）"""
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    return [f'N:<path d="M{x0 + ux * r:.1f} {y0 + uy * r:.1f} L{x1 - ux * (r + 6):.1f} {y1 - uy * (r + 6):.1f}"/>', _head(x0, y0, x1, y1, r)]


def _dash(x0, y0, x1, y1, n):
    """破線（stroke-dasharray は拡大・縮小で間隔が変わるので、短い線分を並べる）"""
    seg = []
    for i in range(n):
        t0, t1 = i / n, (i + 0.5) / n
        seg.append(f"M{x0 + (x1 - x0) * t0:.1f} {y0 + (y1 - y0) * t0:.1f} L{x0 + (x1 - x0) * t1:.1f} {y0 + (y1 - y0) * t1:.1f}")
    return f'N:<path d="{" ".join(seg)}"/>'


def _person(x, y, s, f):
    """小さな人物（頭と胴）。(x, y) は頭の中心、s は倍率"""
    return [f'{f}:<circle cx="{x}" cy="{y}" r="{7 * s:.1f}"/>',
            f'{f}:<path d="M{x - 12 * s:.1f} {y + 27 * s:.1f} L{x - 9 * s:.1f} {y + 11 * s:.1f} H{x + 9 * s:.1f} L{x + 12 * s:.1f} {y + 27 * s:.1f} Z"/>']


CG = [(20, 22), (80, 22), (20, 78), (80, 78)]

ICONS = {
    # 幹から 2 本に分かれ、先に A（白）と B（黄）の箱。文字は線で太く描く
    "ds_ab_test": ['N:<path d="M50 90 V70 L26 50 M50 70 L74 50"/>',
                   'W:<rect x="8" y="12" width="36" height="38" rx="4"/>', 'Y:<rect x="56" y="12" width="36" height="38" rx="4"/>',
                   'N:<path d="M18 42 L26 20 L34 42 M21 34 H31"/>',
                   'N:<path d="M67 20 V42 M67 20 H74 C82 20 82 31 74 31 H67 M74 31 C84 31 84 42 74 42 H67"/>'],
    # 上のさいころから二群（白・黄の人物）へ分かれる
    "ds_random_assign": ['W:<rect x="37" y="8" width="26" height="26" rx="4"/>', 'K:<circle cx="44" cy="15" r="3"/>',
                         'K:<circle cx="50" cy="21" r="3"/>', 'K:<circle cx="56" cy="27" r="3"/>',
                         'N:<path d="M44 38 L28 52 M56 38 L72 52"/>', _head(44, 38, 28, 52), _head(56, 38, 72, 52)]
                        + _person(16, 62, 0.95, "W") + _person(34, 62, 0.95, "W") + _person(66, 62, 0.95, "Y") + _person(84, 62, 0.95, "Y"),
    # 仕切り（破線）の左右に人物群。右の処置群にだけ薬（カプセル）、左の対照群は空の丸
    "ds_control_group": [_dash(50, 10, 50, 90, 6),
                         'W:<path d="M18 12 H28 A8 8 0 0 1 28 28 H18 A8 8 0 0 1 18 12 Z"/>', 'N:<path d="M23 12 V28 M12 32 L34 8"/>',
                         'Y:<path d="M72 12 H82 A8 8 0 0 1 82 28 H72 A8 8 0 0 1 72 12 Z"/>', 'N:<path d="M77 12 V28"/>']
                        + _person(36, 44, 1.0, "W") + _person(20, 56, 1.15, "W") + _person(82, 44, 1.0, "W") + _person(66, 56, 1.15, "W"),
    # 4 つの節点を矢印で結ぶ有向グラフ（結果の節点を黄）
    "ds_causal_graph": _edge(CG[0], CG[1], 10) + _edge(CG[0], CG[2], 10) + _edge(CG[1], CG[3], 10) + _edge(CG[2], CG[3], 10)
                       + _edge(CG[0], CG[3], 10)
                       + [f'{"Y" if i == 3 else "W"}:<circle cx="{x}" cy="{y}" r="10"/>' for i, (x, y) in enumerate(CG)],
    # 上の交絡因子（黄）から下の 2 変数へ矢印。2 変数の間は見かけの関係（破線）
    "ds_confounding": _edge((50, 22), (20, 76), 13) + _edge((50, 22), (80, 76), 13)
                      + [_dash(31, 78, 69, 78, 4), 'Y:<circle cx="50" cy="22" r="13"/>', 'W:<circle cx="20" cy="76" r="11"/>',
                         'W:<circle cx="80" cy="76" r="11"/>'],
    # 介入なし（白）とあり（黄）の棒、差を両矢印で示す
    "ds_treatment_effect": ['N:<path d="M8 86 H92"/>', 'W:<rect x="14" y="52" width="24" height="34"/>', 'Y:<rect x="48" y="22" width="24" height="64"/>',
                            _dash(38, 52, 72, 52, 3), 'N:<path d="M84 26 V48 M78 32 L84 26 L90 32 M78 42 L84 48 L90 42"/>'],
    # 左の群（白）と右の群（黄）の似た点どうしを線で結ぶ
    "ds_propensity_matching": ['N:<path d="M22 20 L78 28 M22 50 L78 50 M22 80 L78 72"/>']
                              + [f'W:<circle cx="22" cy="{y}" r="10"/>' for y in (20, 50, 80)]
                              + [f'Y:<circle cx="78" cy="{y}" r="10"/>' for y in (28, 50, 72)],
    # 介入（縦の破線）の前後で、対照群（白の点）と処置群（黄の点）の線。処置群は介入後に開く
    "ds_did": ['N:<path d="M10 10 V88 H92"/>', _dash(50, 12, 50, 84, 6),
               'N:<path d="M22 70 L50 60 L82 50 M22 46 L50 36 L82 14"/>',
               'W:<circle cx="22" cy="70" r="7"/>', 'W:<circle cx="50" cy="60" r="7"/>', 'W:<circle cx="82" cy="50" r="7"/>',
               'Y:<circle cx="22" cy="46" r="7"/>', 'Y:<circle cx="50" cy="36" r="7"/>', 'Y:<circle cx="82" cy="14" r="7"/>'],
    # 3 台の腕（レバー付きの箱）。真ん中の腕の上に報酬の硬貨（黄）
    "ds_bandit": ['N:<path d="M24 54 V44 M50 54 V44 M76 54 V44"/>', 'K:<circle cx="24" cy="42" r="4"/>', 'K:<circle cx="76" cy="42" r="4"/>', 'K:<circle cx="50" cy="42" r="4"/>',
                  'W:<rect x="12" y="54" width="24" height="34" rx="3"/>', 'W:<rect x="38" y="54" width="24" height="34" rx="3"/>',
                  'W:<rect x="64" y="54" width="24" height="34" rx="3"/>', 'N:<path d="M18 66 H30 M44 66 H56 M70 66 H82"/>',
                  'Y:<circle cx="50" cy="20" r="13"/>', 'N:<path d="M50 13 V27"/>'],
    # 座標軸、制約で囲まれた多角形（白）、目的の向きの矢印と、その先の頂点の最適点（黄）
    "ds_constrained_opt": ['N:<path d="M10 8 V90 H92"/>', 'W:<path d="M20 82 V54 L44 32 L78 24 L72 82 Z"/>',
                           'N:<path d="M38 66 L58 46 M50 46 H58 V54"/>', 'Y:<circle cx="78" cy="24" r="9"/>'],
}

LABELS = {"ds_ab_test": "A/Bテスト", "ds_random_assign": "ランダム割付", "ds_control_group": "対照群", "ds_causal_graph": "因果グラフ",
          "ds_confounding": "交絡", "ds_treatment_effect": "処置効果", "ds_propensity_matching": "傾向スコアマッチング", "ds_did": "差の差法",
          "ds_bandit": "多腕バンディット", "ds_constrained_opt": "数理最適化"}
ALIASES = {}
