"""路線図風の様式のアイコン（自作の SVG、visual-ja 規則1）。100×100 の座標で描き、icon() で任意の大きさに置く。

- 線は黒 #161616・2.4px・端と角は丸め。拡大・縮小しても線の太さは変えない（vector-effect="non-scaling-stroke"）。
- 塗りは W＝白、Y＝黄、L＝淡い黄、K＝黒（小さな点のみ）、N＝塗りなし（線だけ）。影は W・Y・L の閉じた形だけに付ける（網点、右下にずらす）。
- 1 行が 1 つの形：「塗りの記号:SVG の要素」。
"""
import math
from build import INK, YL, YLL

FILL = {"W": "#fff", "Y": YL, "L": YLL, "K": INK, "N": "none"}


def _gear():
    pts = []
    for i in range(32):
        a = math.pi * 2 * i / 32
        r = 38 if (i % 4) in (0, 1) else 28
        pts.append(f"{50 + r * math.cos(a):.1f} {50 + r * math.sin(a):.1f}")
    return [f'Y:<path d="M{" L".join(pts)} Z"/>', 'W:<circle cx="50" cy="50" r="12"/>']


def _cycle():
    """円（中心 50,50、半径 30）の 2 本の弧。矢じりは弧の端の接線の向きに、線だけで付ける（塗りの三角は他のアイコンより重く見えるため）。"""
    P = lambda t: (50 + 30 * math.cos(math.radians(t)), 50 + 30 * math.sin(math.radians(t)))
    out = []
    for t0, t1 in ((-10, -170), (170, 10)):  # 上の弧と下の弧。どちらも角度が減る向き（画面では反時計回り）
        (x0, y0), (x1, y1) = P(t0), P(t1)
        r = math.radians(t1)
        dx, dy = math.sin(r), -math.cos(r)  # 進む向き（角度が減る向きの接線）
        wing = []
        for a in (2.5, -2.5):  # 進む向きから ±約 143° 回した向きに羽を出す
            ca, sa = math.cos(a), math.sin(a)
            wx, wy = dx * ca - dy * sa, dx * sa + dy * ca
            wing.append(f"M{x1:.1f} {y1:.1f} l{wx * 11:.1f} {wy * 11:.1f}")
        out.append(f'N:<path d="M{x0:.1f} {y0:.1f} A30 30 0 0 0 {x1:.1f} {y1:.1f} {" ".join(wing)}"/>')
    return out


def _net():
    L = [(18, 30), (18, 70)]
    M = [(50, 18), (50, 50), (50, 82)]
    R = [(82, 50)]
    lines = "".join(f"M{a[0]} {a[1]} L{b[0]} {b[1]} " for A, Bs in ((L, M), (M, R)) for a in A for b in Bs)
    return [f'N:<path d="{lines}"/>'] + [f'{"Y" if p in M else "W"}:<circle cx="{p[0]}" cy="{p[1]}" r="8"/>' for p in L + M + R]


ICONS = {
    "person": ['W:<circle cx="50" cy="28" r="16"/>', 'W:<path d="M22 92 L30 56 H70 L78 92 Z"/>'],
    "people": ['Y:<circle cx="66" cy="26" r="13"/>', 'Y:<path d="M44 78 L51 50 H81 L88 78 Z"/>',
               'W:<circle cx="38" cy="36" r="15"/>', 'W:<path d="M12 92 L20 60 H56 L64 92 Z"/>'],
    "robot": ['N:<path d="M50 30 V18"/>', 'Y:<circle cx="50" cy="13" r="5"/>', 'W:<rect x="13" y="46" width="9" height="16" rx="2"/>',
              'W:<rect x="78" y="46" width="9" height="16" rx="2"/>', 'W:<rect x="22" y="30" width="56" height="48" rx="10"/>',
              'Y:<circle cx="38" cy="50" r="6"/>', 'Y:<circle cx="62" cy="50" r="6"/>', 'N:<path d="M40 65 H60"/>'],
    "brain": ['W:<path d="M50 18 C36 10 18 20 22 36 C10 42 10 62 22 68 C22 84 42 90 50 80 C58 90 78 84 78 68 C90 62 90 42 78 36 C82 20 64 10 50 18 Z"/>',
              'N:<path d="M50 18 V80 M30 44 C38 42 41 50 35 57 M70 44 C62 42 59 50 65 57 M28 66 C34 64 38 68 38 72 M72 66 C66 64 62 68 62 72"/>'],
    "database": ['W:<path d="M20 24 V76 A30 10 0 0 0 80 76 V24"/>', 'N:<path d="M20 42 A30 10 0 0 0 80 42 M20 59 A30 10 0 0 0 80 59"/>',
                 'Y:<ellipse cx="50" cy="24" rx="30" ry="10"/>'],
    "document": ['W:<path d="M24 10 H62 L78 26 V90 H24 Z"/>', 'N:<path d="M62 10 V26 H78 M34 44 H68 M34 56 H68 M34 68 H56"/>',
                 'Y:<rect x="34" y="76" width="16" height="6" rx="1"/>'],
    "chart": ['N:<path d="M14 14 V86 H90"/>', 'W:<rect x="24" y="58" width="13" height="28"/>', 'Y:<rect x="44" y="40" width="13" height="46"/>',
              'W:<rect x="64" y="24" width="13" height="62"/>'],
    "search": ['N:<path d="M59 59 L84 84"/>', 'W:<circle cx="42" cy="42" r="24"/>', 'N:<path d="M30 38 A13 13 0 0 1 40 29"/>'],
    "gear": _gear(),
    "idea": ['Y:<path d="M50 10 C30 10 19 27 23 43 C26 55 36 60 36 70 H64 C64 60 74 55 77 43 C81 27 70 10 50 10 Z"/>',
             'W:<rect x="37" y="70" width="26" height="11" rx="2"/>', 'N:<path d="M42 88 H58 M41 54 L45.5 47 L50 54 L54.5 47 L59 54"/>'],
    "eye": ['W:<path d="M8 50 C28 22 72 22 92 50 C72 78 28 78 8 50 Z"/>', 'Y:<circle cx="50" cy="50" r="15"/>', 'K:<circle cx="50" cy="50" r="5"/>'],
    "check": ['Y:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M31 51 L45 65 L70 37"/>'],
    "warning": ['Y:<path d="M50 10 L92 86 H8 Z"/>', 'N:<path d="M50 38 V60"/>', 'K:<circle cx="50" cy="73" r="3.5"/>'],
    "question": ['W:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M37 38 C37 23 63 23 63 38 C63 50 50 50 50 61"/>', 'K:<circle cx="50" cy="73" r="3.5"/>'],
    "image": ['W:<rect x="10" y="18" width="80" height="64" rx="6"/>', 'Y:<circle cx="33" cy="39" r="8"/>', 'N:<path d="M10 74 L37 50 L54 64 L67 53 L90 72"/>'],
    "chat": ['W:<path d="M10 16 H90 V66 H46 L27 84 V66 H10 Z"/>', 'K:<circle cx="33" cy="41" r="4"/>', 'K:<circle cx="50" cy="41" r="4"/>',
             'K:<circle cx="67" cy="41" r="4"/>'],
    "book": ['W:<path d="M50 26 C38 17 22 17 10 21 V80 C22 76 38 76 50 85 Z"/>', 'Y:<path d="M50 26 C62 17 78 17 90 21 V80 C78 76 62 76 50 85 Z"/>'],
    "computer": ['W:<rect x="10" y="14" width="80" height="54" rx="5"/>', 'Y:<rect x="19" y="23" width="62" height="36" rx="2"/>',
                 'N:<path d="M43 68 L39 84 H61 L57 68 M28 86 H72"/>'],
    "network": _net(),
    "lock": ['N:<path d="M33 44 V32 A17 17 0 0 1 67 32 V44"/>', 'Y:<rect x="22" y="44" width="56" height="44" rx="6"/>',
             'K:<circle cx="50" cy="61" r="5"/>', 'N:<path d="M50 65 V75"/>'],
    "clock": ['W:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M50 24 V50 L67 61"/>', 'K:<circle cx="50" cy="50" r="3"/>'],
    "goal": ['Y:<path d="M26 14 H80 L68 31 L80 48 H26 Z"/>', 'N:<path d="M26 90 V12"/>'],
    "hand": ['W:<path d="M34 90 V58 L22 44 C18 38 25 31 31 36 L38 44 V20 C38 13 47 13 47 20 V44 V14 C47 7 56 7 56 14 V44 V18 C56 11 65 11 65 18 V46 V28 C65 21 74 21 74 28 V62 C74 78 66 90 56 90 Z"/>'],
    "cloud": ['W:<path d="M28 76 H74 C90 76 94 53 78 49 C78 31 58 25 50 38 C43 27 24 31 25 48 C10 50 10 76 28 76 Z"/>'],
    "camera": ['N:<path d="M34 30 L41 19 H59 L66 30"/>', 'W:<rect x="10" y="30" width="80" height="52" rx="6"/>', 'Y:<circle cx="50" cy="56" r="17"/>',
               'W:<circle cx="50" cy="56" r="7"/>'],
    "target": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<circle cx="50" cy="50" r="26"/>', 'W:<circle cx="50" cy="50" r="13"/>', 'K:<circle cx="50" cy="50" r="4"/>'],
    "cycle": _cycle(),
    "pencil": ['Y:<path d="M26 62 L68 20 L80 32 L38 74 Z"/>', 'W:<path d="M18 82 L26 62 L38 74 Z"/>', 'N:<path d="M60 28 L72 40"/>'],
    "code": ['W:<rect x="8" y="16" width="84" height="68" rx="6"/>', 'N:<path d="M35 38 L23 50 L35 62 M65 38 L77 50 L65 62 M55 33 L45 67"/>'],
    "car": ['W:<path d="M10 66 V52 L24 34 H70 L86 52 H90 V66 Z"/>', 'Y:<path d="M29 50 L36 40 H48 V50 Z"/>', 'Y:<path d="M54 40 H66 L74 50 H54 Z"/>',
            'W:<circle cx="30" cy="68" r="9"/>', 'W:<circle cx="72" cy="68" r="9"/>'],
    "scale": ['N:<path d="M50 18 V80 M18 28 H82 M18 28 L6 58 M18 28 L30 58 M82 28 L70 58 M82 28 L94 58"/>',
              'W:<path d="M34 90 L42 80 H58 L66 90 Z"/>', 'Y:<path d="M4 58 A14 9 0 0 0 32 58 Z"/>', 'W:<path d="M68 58 A14 9 0 0 0 96 58 Z"/>',
              'K:<circle cx="50" cy="18" r="4"/>'],
}


# ---------- 追加のアイコン（icons/cat_NN.py、モチーフ案 200 個の 20 カテゴリ） ----------
# 各ファイルは CATEGORY（カテゴリ名）、ICONS（名前 → 形の一覧）、LABELS（名前 → 日本語の名前）、ALIASES（新しい名前 → 既存の名前）を持つ
LABELS = {"person": "人物", "people": "人物群・利用者", "robot": "ロボット・AI", "brain": "脳・学習", "database": "データベース", "document": "文書",
          "chart": "棒グラフ", "search": "検索・虫眼鏡", "gear": "歯車・処理", "idea": "電球・発想", "eye": "目・認識", "check": "チェック・成功",
          "warning": "注意", "question": "疑問", "image": "画像", "chat": "吹き出し・対話", "book": "本", "computer": "コンピューター・画面",
          "network": "ニューラルネットワーク", "lock": "ロック・南京錠", "clock": "時計", "goal": "旗・目的", "hand": "手・操作", "cloud": "クラウド",
          "camera": "カメラ", "target": "的・目標", "cycle": "更新・循環", "pencil": "鉛筆・編集", "code": "コード", "car": "自動車", "scale": "天秤・比較"}
CATEGORY_OF = {}


def _load_extra():
    import importlib.util
    from pathlib import Path
    import os
    only = set(filter(None, os.environ.get("METRO_ICONS_ONLY", "").split(",")))  # 確認中のカテゴリだけを読む（並行して描くとき、他の書きかけのファイルで止まらないため）
    for f in sorted((Path(__file__).resolve().parent / "icons").glob("cat_*.py")):
        if only and f.stem not in only:
            continue
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for n, shapes in getattr(m, "ICONS", {}).items():
            if n in ICONS:
                raise ValueError(f"{f.name}：アイコン名 {n} が重複している")
            ICONS[n] = shapes
        for n, base in getattr(m, "ALIASES", {}).items():
            if n in ICONS or base not in ICONS:
                raise ValueError(f"{f.name}：別名 {n} → {base} が不正（名前の重複か、元のアイコンが無い）")
            ICONS[n] = ICONS[base]
        LABELS.update(getattr(m, "LABELS", {}))
        for n in list(getattr(m, "ICONS", {})) + list(getattr(m, "ALIASES", {})):
            CATEGORY_OF[n] = m.CATEGORY


_load_extra()

# アイコン用の細かい網点（100 単位の座標で間隔 6）。図の網点（間隔 12）のままだと、アイコンの影が 1 列の点線に見えるため。
# 図 1 枚に 1 回だけ入れる（metro_mcp.save が url(#hti) を見つけたときに足す。アイコンごとに定義すると id が重複する）
DOTS = '<pattern id="hti" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.5" fill="#161616"/></pattern>'


def icon(name, cx, cy, size, ground="#fff"):
    """中心 (cx, cy)、一辺 size でアイコンを置く。影は塗りのある形だけ。
    ground はアイコンを置く地の色。黄の地では黄の塗りを白に替える（同じ色だと形が地に溶けるため）。"""
    if name not in ICONS:
        raise ValueError(f"アイコン {name} は無い。使えるのは {sorted(ICONS)}")
    s = size / 100
    shapes = [x.split(":", 1) for x in ICONS[name]]
    st = f'stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"'
    shadow = "".join(e for f, e in shapes if f in "WYL")
    fill = dict(FILL, Y="#fff") if ground.lower() == YL.lower() else FILL
    body = "".join(e.replace("/>", f' fill="{fill[f]}" {st if f != "K" else "stroke=" + chr(34) + "none" + chr(34)}/>', 1) for f, e in shapes)
    return (f'<g transform="translate({cx - size / 2:.1f} {cy - size / 2:.1f}) scale({s:.3f})">'
            f'<g transform="translate(6 6)" fill="url(#hti)" stroke="none">{shadow}</g>{body}</g>')
