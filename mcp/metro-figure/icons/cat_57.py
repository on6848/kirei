"""カテゴリ 57：プライバシー・利用管理"""
import math

CATEGORY = "プライバシー・利用管理"


def _gear(cx, cy, ro, ri, hole, fill="Y", hole_fill="W"):
    """歯車（8 枚の歯）。中心 (cx, cy)、歯先の半径 ro、歯元の半径 ri、穴の半径 hole。"""
    pts = []
    for i in range(32):
        a = math.pi * 2 * i / 32
        r = ro if (i % 4) in (0, 1) else ri
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return [f'{fill}:<path d="M{" L".join(pts)} Z"/>', f'{hole_fill}:<circle cx="{cx}" cy="{cy}" r="{hole}"/>']


def _person(cx, cy, r, f):
    """頭（中心 cx, cy、半径 r）と肩の台形の人物。"""
    return [f'{f}:<circle cx="{cx}" cy="{cy}" r="{r}"/>',
            f'{f}:<path d="M{cx - 1.75 * r:.1f} {cy + 3.9 * r:.1f} L{cx - 1.25 * r:.1f} {cy + 1.75 * r:.1f} '
            f'H{cx + 1.25 * r:.1f} L{cx + 1.75 * r:.1f} {cy + 3.9 * r:.1f} Z"/>']


def _dashed_circle(cx, cy, r, n=14):
    """円を n 本の弧の破線にする（stroke-dasharray は使わない）。"""
    d = ""
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.55) / n
        d += (f"M{cx + r * math.cos(t0):.1f} {cy + r * math.sin(t0):.1f} "
              f"A{r} {r} 0 0 1 {cx + r * math.cos(t1):.1f} {cy + r * math.sin(t1):.1f} ")
    return f'N:<path d="{d.strip()}"/>'


def _cookie(cx, cy, R, bx, by, br):
    """かじった跡（中心 bx, by、半径 br の円で欠いた）のあるクッキー。"""
    d = math.dist((cx, cy), (bx, by))
    a = (R * R - br * br + d * d) / (2 * d)
    h = math.sqrt(R * R - a * a)
    ux, uy = (bx - cx) / d, (by - cy) / d
    mx, my = cx + ux * a, cy + uy * a
    p1 = (mx - uy * h, my + ux * h)
    p2 = (mx + uy * h, my - ux * h)
    return (f'Y:<path d="M{p1[0]:.1f} {p1[1]:.1f} A{R} {R} 0 1 1 {p2[0]:.1f} {p2[1]:.1f} '
            f'A{br} {br} 0 0 0 {p1[0]:.1f} {p1[1]:.1f} Z"/>')


SHIELD = "M66 10 L90 19 V44 C90 66 80 80 66 90 C52 80 42 66 42 44 V19 Z"

ICONS = {
    # 人物と右下の歯車
    "web_privacy_settings": _person(38, 26, 15, "W") + _gear(70, 70, 21, 15, 7),
    # 破線の境界の内側に人物（黄）、外側に人物（白）
    "web_visibility": [_dashed_circle(40, 44, 31)] + _person(40, 32, 10, "Y") + _person(80, 66, 7, "W"),
    # 目と斜線
    "web_hidden": ['W:<path d="M8 50 C28 22 72 22 92 50 C72 78 28 78 8 50 Z"/>', 'Y:<circle cx="50" cy="50" r="14"/>',
                    'K:<circle cx="50" cy="50" r="5"/>', 'N:<path d="M18 84 L82 16"/>'],
    # 輪郭だけの人物と丸付きの？
    "web_anonymous": ['N:<circle cx="36" cy="28" r="16"/>', 'N:<path d="M8 90 L16 56 H56 L62 78"/>',
                      'Y:<circle cx="68" cy="68" r="22"/>', 'N:<path d="M60 61 C60 51 76 51 76 61 C76 68 68 68 68 75"/>',
                      'K:<circle cx="68" cy="82" r="3"/>'],
    # 位置のピンと丸付きのチェック
    "web_location_permission": ['Y:<path d="M40 88 C29 72 14 58 14 38 A26 26 0 0 1 66 38 C66 58 51 72 40 88 Z"/>',
                                'W:<circle cx="40" cy="38" r="10"/>', 'W:<circle cx="70" cy="70" r="20"/>',
                                'N:<path d="M60 70 L67 77 L80 63"/>'],
    # かじったクッキーと歯車
    "web_cookie_settings": [_cookie(42, 44, 32, 70, 18, 13), 'K:<circle cx="28" cy="36" r="4"/>', 'K:<circle cx="44" cy="58" r="4"/>',
                            'K:<circle cx="24" cy="58" r="3.5"/>', 'K:<circle cx="50" cy="32" r="3.5"/>']
                           + _gear(70, 70, 22, 16, 7, "W", "Y"),
    # 追跡の破線（点から伸びる矢印）を盾が止める
    "web_anti_tracking": ['N:<path d="M18 66 L24 61 M30 56 L36 52 M30 44 L38 50 L30 56"/>', 'W:<circle cx="14" cy="70" r="9"/>',
                          f'Y:<path d="{SHIELD}"/>', 'N:<path d="M54 50 H78"/>'],
    # 人物と禁止マーク
    "web_block": _person(36, 26, 15, "W") + ['Y:<circle cx="70" cy="70" r="21"/>', 'W:<circle cx="70" cy="70" r="13"/>',
                                             'N:<path d="M61 61 L79 79"/>'],
    # 人物の入ったファイルとごみ箱
    "web_data_deletion": ['W:<path d="M10 10 H44 L58 24 V84 H10 Z"/>', 'N:<path d="M44 10 V24 H58"/>']
                         + _person(32, 36, 7, "Y")
                         + ['N:<path d="M66 44 V38 H80 V44"/>', 'W:<path d="M58 52 H88 L84 90 H62 Z"/>',
                            'Y:<rect x="54" y="44" width="38" height="9" rx="3"/>', 'N:<path d="M68 62 V80 M78 62 V80"/>'],
}

LABELS = {"web_privacy_settings": "プライバシー設定", "web_visibility": "公開範囲", "web_hidden": "非公開", "web_anonymous": "匿名",
          "web_location_permission": "位置情報許可", "web_cookie_settings": "Cookie設定", "web_anti_tracking": "トラッキング防止",
          "web_block": "ブロック", "web_report": "通報", "web_data_deletion": "データ削除"}

ALIASES = {"web_report": "goal"}
