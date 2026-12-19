"""カテゴリ 20：地理・時間・関係性"""
import math

CATEGORY = "地理・時間・関係性"


def _bez(p, t):
    (a, b), (c, d), (e, f), (g, h) = p
    u = 1 - t
    return (u**3 * a + 3 * u * u * t * c + 3 * u * t * t * e + t**3 * g, u**3 * b + 3 * u * u * t * d + 3 * u * t * t * f + t**3 * h)


def _dashed(p, dash=7, gap=7):
    """3 次ベジエ曲線を破線にする（破線は線分の並びで描く。stroke-dasharray は線の拡大・縮小で間隔が変わるため使わない）。"""
    pts = [_bez(p, i / 200) for i in range(201)]
    out, acc, on, seg = [], 0.0, True, [pts[0]]
    for a, b in zip(pts, pts[1:]):
        acc += math.dist(a, b)
        if on:
            seg.append(b)
        if acc >= (dash if on else gap):
            if on:
                out.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in seg))
            on, acc, seg = not on, 0.0, [b]
    if on and len(seg) > 1:
        out.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in seg))
    return f'N:<path d="{" ".join(out)}"/>'


def _story(ys):
    """人物線 1 本：x の区切りごとの高さ ys を、水平の接線で滑らかにつなぐ。"""
    xs = [8, 24, 44, 60, 80, 92]
    d = f"M{xs[0]} {ys[0]}"
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), list(zip(xs, ys))[1:]):
        if y0 == y1:
            d += f" H{x1}"
        else:
            m = (x0 + x1) / 2
            d += f" C{m} {y0} {m} {y1} {x1} {y1}"
    return f'N:<path d="{d}"/>'


def _band(pts, h=5):
    """太い路線：折れ線 pts を幅 2h の帯（閉じた形）にする。角は留め継ぎ。"""
    def nrm(a, b):
        L = math.dist(a, b)
        return (-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
    segs = [nrm(a, b) for a, b in zip(pts, pts[1:])]

    def side(sign):
        out = []
        for i, (x, y) in enumerate(pts):
            n1, n2 = segs[max(i - 1, 0)], segs[min(i, len(segs) - 1)]
            k = 1 + n1[0] * n2[0] + n1[1] * n2[1]
            out.append((x + sign * h * (n1[0] + n2[0]) / k, y + sign * h * (n1[1] + n2[1]) / k))
        return out
    ring = side(1) + side(-1)[::-1]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ring) + " Z"


def _person(cx, cy, f):
    """胸から上の人物（頭と肩）。cy は頭の中心。"""
    return [f'{f}:<circle cx="{cx}" cy="{cy}" r="8"/>', f'{f}:<path d="M{cx - 13} {cy + 24} A13 12 0 0 1 {cx + 13} {cy + 24} Z"/>']


ICONS = {
    # 3 つ折りの地図（中央の面を黄）
    "map": ['W:<path d="M8 22 L36 12 L64 22 L92 12 V78 L64 88 L36 78 L8 88 Z"/>', 'Y:<path d="M36 12 L64 22 V88 L36 78 Z"/>',
            'N:<path d="M36 12 V78 M64 22 V88"/>'],
    # マップピン
    "map_pin": ['N:<path d="M30 88 H70"/>', 'Y:<path d="M50 86 C38 70 22 56 22 38 A28 28 0 0 1 78 38 C78 56 62 70 50 86 Z"/>',
                'W:<circle cx="50" cy="38" r="11"/>'],
    # 出発点と目的地を結ぶ破線
    "route": [_dashed([(22, 76), (64, 76), (28, 44), (70, 44)], 8, 6), 'W:<circle cx="20" cy="76" r="11"/>',
              'Y:<path d="M74 54 C66 44 56 36 56 26 A18 18 0 0 1 92 26 C92 36 82 44 74 54 Z"/>', 'W:<circle cx="74" cy="26" r="7"/>'],
    # 路線図：太い黄の路線、太い白の路線、細い黒の路線。乗換駅は白丸
    "metro_map": [f'W:<path d="{_band([(30, 10), (30, 90)], 7)}"/>',
                  f'Y:<path d="{_band([(10, 34), (50, 34), (84, 68), (84, 90)], 7)}"/>',
                  'W:<circle cx="30" cy="34" r="11"/>', 'W:<circle cx="67" cy="51" r="6"/>', 'W:<circle cx="30" cy="72" r="6"/>',
                  'W:<circle cx="84" cy="84" r="6"/>'],
    # 時間軸と出来事のカード
    "timeline": ['N:<path d="M8 54 H88 M82 48 L88 54 L82 60 M22 54 V36 M50 54 V72 M76 54 V36"/>',
                 'W:<rect x="10" y="14" width="24" height="22" rx="2"/>', 'W:<rect x="38" y="72" width="24" height="18" rx="2"/>',
                 'W:<rect x="64" y="14" width="24" height="22" rx="2"/>',
                 'W:<circle cx="22" cy="54" r="6"/>', 'Y:<circle cx="50" cy="54" r="7"/>', 'W:<circle cx="76" cy="54" r="6"/>'],
    # Storyline：3 人の線が場面（黄の帯）で寄り添い、また離れる
    "storyline": ['Y:<rect x="42" y="30" width="20" height="40" rx="3"/>',
                  _story([16, 16, 40, 40, 22, 22]), _story([50, 50, 50, 50, 32, 32]), _story([84, 84, 60, 60, 84, 84]),
                  'W:<circle cx="12" cy="16" r="6"/>', 'W:<circle cx="12" cy="50" r="6"/>', 'W:<circle cx="12" cy="84" r="6"/>'],
    # 親の箱と子の箱
    "hierarchy": ['N:<path d="M50 32 V50 M19 66 V50 H81 V66 M50 50 V66"/>', 'Y:<rect x="33" y="10" width="34" height="22" rx="3"/>',
                  'W:<rect x="8" y="66" width="22" height="22" rx="3"/>', 'W:<rect x="39" y="66" width="22" height="22" rx="3"/>',
                  'W:<rect x="70" y="66" width="22" height="22" rx="3"/>'],
    # 粗い格子（2×2）と細かい格子（4×4）
    "granularity": ['W:<rect x="8" y="31" width="38" height="38"/>', 'Y:<rect x="8" y="31" width="19" height="19"/>',
                    'N:<path d="M27 31 V69 M8 50 H46"/>',
                    'W:<rect x="54" y="31" width="38" height="38"/>', 'Y:<rect x="54" y="31" width="9.5" height="9.5"/>',
                    'N:<path d="M63.5 31 V69 M73 31 V69 M82.5 31 V69 M54 40.5 H92 M54 50 H92 M54 59.5 H92"/>'],
    # 人物を結ぶ線
    "relationship": ['N:<path d="M50 30 L21 70 H79 Z"/>'] + _person(50, 16, "Y") + _person(21, 60, "W") + _person(79, 60, "W"),
    # 時計と巻き戻しの矢印
    "history": [],
}


def _history():
    c, r = (52, 50), 38
    P = lambda t: (c[0] + r * math.cos(math.radians(t)), c[1] + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = P(20), P(160)
    t = math.radians(160)
    dx, dy = math.sin(t), -math.cos(t)  # 角度が減る向き（反時計回り）の接線
    wing = []
    for a in (2.5, -2.5):
        wx, wy = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        wing.append(f"M{x1:.1f} {y1:.1f} l{wx * 11:.1f} {wy * 11:.1f}")
    return [f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 1 0 {x1:.1f} {y1:.1f} {" ".join(wing)}"/>',
            f'W:<circle cx="{c[0]}" cy="{c[1]}" r="27"/>', f'N:<path d="M{c[0]} 33 V{c[1]} L{c[0] + 12} {c[1] + 8}"/>',
            f'K:<circle cx="{c[0]}" cy="{c[1]}" r="3"/>']


ICONS["history"] = _history()

LABELS = {"map": "地図", "map_pin": "位置", "route": "移動経路", "metro_map": "路線図", "timeline": "タイムライン", "storyline": "Storyline",
          "hierarchy": "階層構造", "granularity": "粒度切替", "relationship": "関係性", "history": "履歴"}
ALIASES = {}
