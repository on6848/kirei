"""カテゴリ 15：数学・アルゴリズム"""
import math

CATEGORY = "数学・アルゴリズム"


def _integral_sign():
    """∫ を太い閉じた形にする。中心線（3 次ベジェ）を左右に 5 ずつずらし、両端を半円で閉じる。"""
    P = [(50, 20), (36, 0), (36, 100), (16, 80)]
    pts, nor = [], []
    for i in range(41):
        t = i / 40
        u = 1 - t
        x = u**3 * P[0][0] + 3 * u * u * t * P[1][0] + 3 * u * t * t * P[2][0] + t**3 * P[3][0]
        y = u**3 * P[0][1] + 3 * u * u * t * P[1][1] + 3 * u * t * t * P[2][1] + t**3 * P[3][1]
        dx = -3 * u * u * P[0][0] + 3 * (u * u - 2 * u * t) * P[1][0] + 3 * (2 * u * t - t * t) * P[2][0] + 3 * t * t * P[3][0]
        dy = -3 * u * u * P[0][1] + 3 * (u * u - 2 * u * t) * P[1][1] + 3 * (2 * u * t - t * t) * P[2][1] + 3 * t * t * P[3][1]
        d = math.hypot(dx, dy)
        pts.append((x, y))
        nor.append((-dy / d, dx / d))
    w = 6
    a = [f"{x + nx * w:.1f} {y + ny * w:.1f}" for (x, y), (nx, ny) in zip(pts, nor)]
    b = [f"{x - nx * w:.1f} {y - ny * w:.1f}" for (x, y), (nx, ny) in zip(pts, nor)][::-1]
    d = f"M{a[0]} L{' L'.join(a[1:])} L{b[0]} L{' L'.join(b[1:])} Z"
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    return [f'W:<path d="{d}"/>', f'W:<circle cx="{x0:.1f}" cy="{y0:.1f}" r="7.5"/>', f'W:<circle cx="{x1:.1f}" cy="{y1:.1f}" r="7.5"/>']


def _arrow(x0, y0, x1, y1, shaft=10, head=28, hlen=24):
    """(x0,y0) から (x1,y1) へ向かう太い矢印の閉じた形。"""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    bx, by = x1 - ux * hlen, y1 - uy * hlen
    p = [(x0 + nx * shaft / 2, y0 + ny * shaft / 2), (bx + nx * shaft / 2, by + ny * shaft / 2), (bx + nx * head / 2, by + ny * head / 2),
         (x1, y1), (bx - nx * head / 2, by - ny * head / 2), (bx - nx * shaft / 2, by - ny * shaft / 2), (x0 - nx * shaft / 2, y0 - ny * shaft / 2)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + " Z"


def _graph():
    v = [(20, 26), (72, 16), (86, 62), (42, 84), (44, 48)]
    e = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 2), (1, 4)]
    lines = "".join(f"M{v[a][0]} {v[a][1]} L{v[b][0]} {v[b][1]} " for a, b in e)
    return [f'N:<path d="{lines}"/>'] + [f'{"Y" if i == 4 else "W"}:<circle cx="{x}" cy="{y}" r="8"/>' for i, (x, y) in enumerate(v)]


ICONS = {
    # Σ を太い閉じた形で描く
    "sigma": ['Y:<path d="M20 12 H80 V32 H67 V25 H43 L62 50 L43 75 H67 V68 H80 V88 H20 V80 L42 50 L20 20 Z"/>'],
    # 計器の枠の中に曲線、接点（黄）と接線
    "derivative": ['W:<rect x="10" y="12" width="80" height="76" rx="6"/>', 'N:<path d="M20 76 C44 76 60 62 80 24"/>',
                   'N:<path d="M31 82 L76 43"/>', 'Y:<circle cx="51.5" cy="64.3" r="7"/>'],
    # ∫ と、曲線の下の黄の領域
    "integral": _integral_sign() + ['Y:<path d="M60 86 V58 C70 42 78 40 90 28 V86 Z"/>', 'N:<path d="M54 86 H92"/>'],
    # 角括弧の中に 3×3 の格子（対角を黄）
    "matrix": ['N:<path d="M22 12 H12 V88 H22 M78 12 H88 V88 H78"/>'] + [
        f'{"Y" if r == c else "W"}:<rect x="{23 + c * 20}" y="{23 + r * 20}" width="14" height="14" rx="2"/>' for r in range(3) for c in range(3)],
    # 座標軸と、原点から伸びる太い矢印
    "vector": ['N:<path d="M14 12 V86 H90"/>', f'Y:<path d="{_arrow(14, 86, 80, 22)}"/>', 'K:<circle cx="14" cy="86" r="4"/>'],
    # 重なる 2 つの円、共通部分を黄
    "set_venn": ['W:<circle cx="36" cy="50" r="27"/>', 'W:<circle cx="64" cy="50" r="27"/>',
                 'Y:<path d="M50 26.9 A27 27 0 0 1 50 73.1 A27 27 0 0 1 50 26.9 Z"/>'],
    # 頂点と辺（層を持たない一般のグラフ）
    "graph_theory": _graph(),
    # 分岐した木と、見つけた節点（黄）にかざした虫眼鏡
    "tree_search": ['N:<path d="M30 14 L14 42 M30 14 L46 42 M46 42 L26 70 M46 42 L60 62 M72 74 L88 90"/>',
                    'W:<circle cx="30" cy="14" r="8"/>', 'W:<circle cx="14" cy="42" r="8"/>', 'W:<circle cx="46" cy="42" r="8"/>',
                    'W:<circle cx="26" cy="72" r="8"/>', 'W:<circle cx="62" cy="64" r="17"/>', 'Y:<circle cx="62" cy="64" r="8"/>'],
    # 谷の底（最小点）に落ちた玉と、下向きの矢印
    "optimization": ['W:<path d="M10 28 C34 28 34 80 50 80 C66 80 66 28 90 28 V88 H10 Z"/>', 'Y:<circle cx="50" cy="70" r="9"/>',
                     'N:<path d="M50 14 V46 M42 38 L50 46 L58 38"/>'],
    # 内側へ続く入れ子の箱（いちばん内側を黄）
    "recursion": ['W:<rect x="10" y="10" width="80" height="80" rx="5"/>', 'W:<rect x="26" y="26" width="60" height="60" rx="4"/>',
                  'W:<rect x="41" y="41" width="41" height="41" rx="3"/>', 'Y:<rect x="55" y="55" width="23" height="23" rx="2"/>'],
}

LABELS = {"sigma": "数式", "derivative": "微分", "integral": "積分", "matrix": "行列", "vector": "ベクトル", "set_venn": "集合",
          "graph_theory": "グラフ理論", "tree_search": "探索", "optimization": "最適化", "recursion": "再帰"}
ALIASES = {}
