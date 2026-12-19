"""研究用アイコン（cat_61〜cat_69）の共通の部品。README の「形の約束」を関数にしたもの。

使い方（各 cat ファイルの冒頭）：
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import rs_parts as P
    ICONS = {"rs_x": P.band(52, 28, 32, 44) + P.line([(14, 20), (30, 20), (58, 42), (92, 42)])}

- どの関数も、ICONS の値と同じ「塗りの記号:SVG 要素」の文字列のリストを返す。+ でつなぐ。後に足した形が上に重なる。
- 塗りの記号は W＝白、Y＝黄、N＝塗りなし、K＝黒の点。座標は 100×100、形は 8〜92 に収める。
- 線の太さは icon() が 2.4px に固定する（60px では座標の約 4 に当たる）。平行な線は中心の間隔を 12 以上あける。
  太い線は帯（閉じた形）で描くので、line(w=5) のように半分の幅を渡す。
- 形と意味の対応：人物＝line、場所＝band・pin・region、時間＝axis、図＝thumb、評価＝sheet、VLM＝chip、人＝person。
- python3 icons/rs_parts.py で、部品だけを並べた見本（.check/rs_parts-60.png と -200.png）を作る。
"""
import math


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def curve(pts):
    """点の列 [(x, y), ...]（x は増える順）を、水平の接線で滑らかにつなぐパスの d を返す。同じ高さの区間は直線になる。"""
    d = f"M{_f(pts[0][0])} {_f(pts[0][1])}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        m = (x0 + x1) / 2
        d += f" L{_f(x1)} {_f(y1)}" if y0 == y1 else f" C{_f(m)} {_f(y0)} {_f(m)} {_f(y1)} {_f(x1)} {_f(y1)}"
    return d


def _sample(pts, n=12):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 == y1:
            out.append((x1, y1))
            continue
        m = (x0 + x1) / 2
        for i in range(1, n + 1):
            t, u = i / n, 1 - i / n
            out.append((u**3 * x0 + 3 * u * t * m + t**3 * x1, u**3 * y0 + 3 * u * u * t * y0 + 3 * u * t * t * y1 + t**3 * y1))
    return out


def _ribbon(pts, h):
    """折れ線 pts を幅 2h の帯（閉じた形）の d にする。"""
    nr = []
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b)
        nr.append((-(b[1] - a[1]) / L, (b[0] - a[0]) / L))
    side = lambda s: [(x + s * h * (nr[max(i - 1, 0)][0] + nr[min(i, len(nr) - 1)][0]) / 2,
                       y + s * h * (nr[max(i - 1, 0)][1] + nr[min(i, len(nr) - 1)][1]) / 2) for i, (x, y) in enumerate(pts)]
    return "M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in side(1) + side(-1)[::-1]) + " Z"


def line(pts, w=0, fill="Y", dot="W", r=None, at="start"):
    """人物線（人物・エンティティ）：丸い端点から伸びる線。人物の印は必ずこれで描く。
    pts  経路の点 [(x, y), ...]。x は増える順。高さが変わる区間は滑らかな曲線になる。
    w    0 なら細い線。5 以上なら幅 2w の太い線（強調する 1 本、色で区別する 1 本）。60px で色が見えるのは w=5 以上。
    fill 太い線の塗り（Y か W）。細い線では使わない。
    dot  端点の円の塗り（W か Y）。None なら円を描かない。
    r    端点の半径。省くと細い線は 6、太い線は w+4。束の中で線の間隔が 16 のときは 5 にする。
    at   端点の位置。"start"（始点、標準）、"end"、"both"。
    端点の円は線の後に描くので、線は円の中心から始めてよい。円の左端が 8 より左に出ないよう、始点の x は 8+r 以上にする。"""
    r = r or (w + 4 if w else 6)
    out = [f'{fill}:<path d="{_ribbon(_sample(pts), w)}"/>' if w else f'N:<path d="{curve(pts)}"/>']
    if dot:
        ends = {"start": pts[:1], "end": pts[-1:], "both": [pts[0], pts[-1]]}[at]
        out += [f'{dot}:<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}"/>' for x, y in ends]
    return out


def band(x, y, w, h, fill="Y", rx=3):
    """場所の帯・枠：セッション（線が集まる場所）、背景帯、束の留め具、凡例の枠など、角丸の四角。
    線より先に足すと線の背後の帯になり、線より後に足すと線を覆う。rx=0 で角のない帯（図の端まで続く背景帯）。"""
    return [f'{fill}:<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" rx="{_f(rx)}"/>']


def pin(cx, tip, s=1.0, fill="Y", hole="W"):
    """場所のマップピン。(cx, tip) が先端で、上に伸びる。s=1 で幅 28・高さ 39。60px で読めるのは s=0.7 以上。
    1 個を大きく描くときは既存の map_pin を別名で使う。hole=None で中の円を省く（s が 0.8 未満のとき）。"""
    R, cy = 14 * s, tip - 25 * s
    out = [f'{fill}:<path d="M{_f(cx)} {_f(tip)} C{_f(cx - 6 * s)} {_f(tip - 8 * s)} {_f(cx - R)} {_f(cy + 9 * s)} {_f(cx - R)} {_f(cy)} '
           f'A{_f(R)} {_f(R)} 0 0 1 {_f(cx + R)} {_f(cy)} C{_f(cx + R)} {_f(cy + 9 * s)} {_f(cx + 6 * s)} {_f(tip - 8 * s)} {_f(cx)} {_f(tip)} Z"/>']
    if hole:
        out.append(f'{hole}:<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(5.5 * s)}"/>')
    return out


def region(x, y, w, h, cols=2, rows=2, hi=((0, 0),), fill="W"):
    """区画の地図（地域・地方・都道府県・市区町村）：外枠を cols×rows の区画に分ける。hi は黄にする区画の (列, 行)。
    粒度は区画の数で示す（地方 2×2 程度、都道府県 3×3、市区町村 5×5）。区画の一辺は 8 以上にする。"""
    cw, ch = w / cols, h / rows
    out = band(x, y, w, h, fill, 4) + [f'Y:<rect x="{_f(x + c * cw)}" y="{_f(y + r * ch)}" width="{_f(cw)}" height="{_f(ch)}"/>' for c, r in hi]
    d = " ".join([f"M{_f(x + c * cw)} {_f(y)} V{_f(y + h)}" for c in range(1, cols)] + [f"M{_f(x)} {_f(y + r * ch)} H{_f(x + w)}" for r in range(1, rows)])
    return out + ([f'N:<path d="{d}"/>'] if d else [])


def axis(x0, x1, y, ticks=4, tick=5, arrow=True):
    """時間軸：目盛り付きの横線。時間はこれで示す（時計は「時間」「計算時間」だけ）。
    ticks 目盛りの数（両端を除いて等間隔）。小さく描くときは 2〜3 に減らす。目盛りの間隔は 10 以上にする。
    tick  目盛りの上下の長さ。arrow=True で右端に矢じり（x1 が先端）。"""
    step = (x1 - x0) / (ticks + 1)
    d = f"M{_f(x0)} {_f(y)} H{_f(x1)}" + "".join(f" M{_f(x0 + step * i)} {_f(y - tick)} V{_f(y + tick)}" for i in range(1, ticks + 1))
    if arrow:
        d += f" M{_f(x1 - 7)} {_f(y - 6)} L{_f(x1)} {_f(y)} L{_f(x1 - 7)} {_f(y + 6)}"
    return [f'N:<path d="{d}"/>']


def thumb(x, y, w, h, n=3, fill="W", hi=True, dots=True):
    """図のサムネイル（評価する Storyline 図）：角丸の枠の中に小さな Storyline。図・画像・版はこれで示す。
    n    線の本数（1〜3）。h が 40 未満なら 2、30 未満なら 1 にする（線の間隔がつぶれるため）。
    hi   True なら、線が集まる区間に黄の帯（セッション）を入れる（n=1 では入らない）。黄を他の強調に使うときは False。
    dots True なら、線の始点に黒い点を打つ（枠の中では小さいので、白丸の代わりに点にする）。
    大きさの目安：1 個なら 70×56 以上、2 個並べるなら 38×44、最小は 30×26（n=1）。"""
    p, top, mid, bot = max(5, w * 0.14), y + h * 0.25, y + h * 0.5, y + h * 0.76
    xa, xb, xc, xd = x + p, x + w * 0.36, x + w * 0.6, x + w - p
    gap = max(6, h * 0.17)
    ls = {1: [[(xa, bot), (xb, bot), (xc, top + gap / 2), (xd, top + gap / 2)]],
          2: [[(xa, top), (xb, top), (xc, mid - gap / 2), (xd, mid - gap / 2)], [(xa, bot), (xb, bot), (xc, mid + gap / 2), (xd, mid + gap / 2)]],
          3: [[(xa, top), (xb, top), (xc, mid - gap), (xd, mid - gap)], [(xa, mid), (xd, mid)], [(xa, bot), (xd, bot)]]}[n]
    out = band(x, y, w, h, fill, 5)
    if hi and n > 1:
        yy = [l[-1][1] for l in ls[:2]]
        out += band(xc, min(yy) - gap * 0.7, x + w - xc - p * 0.5, max(yy) - min(yy) + gap * 1.4, "Y", 2)
    out.append(f'N:<path d="{" ".join(curve(l) for l in ls)}"/>')
    if dots:
        out += [f'K:<circle cx="{_f(xa)}" cy="{_f(l[0][1])}" r="{_f(max(3, h * 0.05))}"/>' for l in ls]
    return out


def sheet(x, y, w, h, rows=3, checked=(0,), fill="W", ear=True):
    """採点用紙（評価・判定・基準・回答）：角を折った紙に、チェック欄と記入の線が並ぶ。評価はこれで示す。
    rows    行の数。行の間隔（h÷rows 程度）が 14 未満になるなら減らす。0 なら白紙（上に ○× や ? を描くとき）。
    checked 黄に塗る欄（チェック済み）の行番号。チェックの線は check() を上に重ねる。
    ear     False で角の折り返しを省く（幅 30 未満で描くとき）。
    大きさの目安：1 枚なら 56×76、他の部品と並べるなら 36×48（rows=2〜3）。"""
    c = min(12, w * 0.24) if ear else 0
    out = [f'{fill}:<path d="M{_f(x)} {_f(y)} H{_f(x + w - c)} L{_f(x + w)} {_f(y + c)} V{_f(y + h)} H{_f(x)} Z"/>']
    if ear:
        out.append(f'N:<path d="M{_f(x + w - c)} {_f(y)} V{_f(y + c)} H{_f(x + w)}"/>')
    if rows:
        pad, b = max(5, w * 0.13), min(10, max(7, w * 0.17))
        y0, step = y + c + 2 if ear else y + 2, (h - c - 4) / rows
        d = ""
        for i in range(rows):
            cy = y0 + step * (i + 0.5)
            out.append(f'{"Y" if i in checked else "W"}:<rect x="{_f(x + pad)}" y="{_f(cy - b / 2)}" width="{_f(b)}" height="{_f(b)}" rx="1"/>')
            d += f" M{_f(x + pad + b + 6)} {_f(cy)} H{_f(x + w - pad)}"
        out.append(f'N:<path d="{d.strip()}"/>')
    return out


def chip(cx, cy, s=44, pins=2, fill="W", core="Y"):
    """VLM チップ（VLM・モデル）：四辺に端子の出た四角。VLM はこれで示す（robot や brain は使わない）。
    s    本体の一辺。端子は外へ s×0.2（最小 6）伸びるので、全体は約 1.4s。1 個で描くなら s=56、並べるなら s=26〜30。
    pins 1 辺の端子の数。s が 30 未満なら 1 にする。core は中の四角の塗り（None で省く）。"""
    a, pl = s / 2, max(6, s * 0.2)
    d = ""
    for i in range(pins):
        o = -a + s * (i + 1) / (pins + 1)
        d += (f" M{_f(cx + o)} {_f(cy - a)} v{_f(-pl)} M{_f(cx + o)} {_f(cy + a)} v{_f(pl)}"
              f" M{_f(cx - a)} {_f(cy + o)} h{_f(-pl)} M{_f(cx + a)} {_f(cy + o)} h{_f(pl)}")
    out = [f'N:<path d="{d.strip()}"/>'] + band(cx - a, cy - a, s, s, fill, max(2, s * 0.1))
    if core:
        k = s * 0.24
        out += band(cx - k, cy - k, k * 2, k * 2, core, 1)
    return out


def person(cx, top, s=1.0, fill="W"):
    """人（評価者・利用者）：既存の person を縮めた形。top は頭の上端。s=1 で幅 56・高さ 80、並べるなら s=0.5〜0.6。
    1 個を大きく描くときは既存の person を別名で使う。Storyline の人物（エンティティ）には使わず、line を使う。"""
    return [f'{fill}:<circle cx="{_f(cx)}" cy="{_f(top + 16 * s)}" r="{_f(16 * s)}"/>',
            f'{fill}:<path d="M{_f(cx - 28 * s)} {_f(top + 80 * s)} L{_f(cx - 20 * s)} {_f(top + 44 * s)} H{_f(cx + 20 * s)} L{_f(cx + 28 * s)} {_f(top + 80 * s)} Z"/>']


def bubble(x, y, w, h, tx, ty, fill="W"):
    """吹き出し（注釈・設問・回答）：四角 (x, y, w, h) の下の辺から、先端 (tx, ty) へ尾が出る。ty は y+h より 10 以上下にする。
    中の文字は線で描く（短い横線 2 本、「?」など）。"""
    bx = min(max(tx, x + 10), x + w - 10)
    return [f'{fill}:<path d="M{_f(x)} {_f(y)} H{_f(x + w)} V{_f(y + h)} H{_f(bx + 7)} L{_f(tx)} {_f(ty)} L{_f(bx - 7)} {_f(y + h)} H{_f(x)} Z"/>']


def arrow(x0, y0, x1, y1, head=7):
    """矢印（変化・移動の向き）：(x0, y0) から (x1, y1) へ。head は矢じりの長さ。軸の長さは 14 以上にする。"""
    t = math.atan2(y1 - y0, x1 - x0)
    wing = "".join(f" M{_f(x1)} {_f(y1)} L{_f(x1 - head * math.cos(t + a))} {_f(y1 - head * math.sin(t + a))}" for a in (0.7, -0.7))
    return [f'N:<path d="M{_f(x0)} {_f(y0)} L{_f(x1)} {_f(y1)}{wing}"/>']


def check(cx, cy, s=1.0):
    """チェックの線（正解・採用・一致）：中心 (cx, cy)、s=1 で幅 26・高さ 18。60px で読めるのは s=0.6 以上。"""
    return [f'N:<path d="M{_f(cx - 13 * s)} {_f(cy)} L{_f(cx - 4 * s)} {_f(cy + 9 * s)} L{_f(cx + 13 * s)} {_f(cy - 9 * s)}"/>']


if __name__ == "__main__":
    # 部品だけを並べた見本。仮の名前で登録して sheet.py と同じ画像にする（ファイルには何も足さない）
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sheet as S
    demo = {
        "line": band(8, 8, 84, 84, "W", 6) + line([(18, 26), (40, 26), (62, 44), (84, 44)]) + line([(21, 70), (84, 70)], w=5),
        "band": band(8, 12, 84, 34, "Y", 0) + band(8, 54, 84, 34, "W") + line([(18, 29), (86, 29)], r=5),
        "pin": pin(30, 62) + pin(70, 86, 0.75, "W", None) + ['N:<path d="M14 88 H50"/>'],
        "region": region(10, 14, 80, 72, 3, 3, [(1, 0), (2, 1)]),
        "axis": band(30, 18, 40, 30, "Y") + axis(8, 92, 70),
        "thumb": thumb(12, 18, 76, 62),
        "thumb_small": thumb(8, 10, 38, 44, 2) + thumb(54, 10, 38, 44, 2, hi=False) + thumb(8, 62, 30, 26, 1) + thumb(54, 62, 38, 26, 1, "Y", False),
        "sheet": sheet(22, 10, 56, 78, 3, (0, 1)) + check(34, 31, 0.3),
        "sheet_small": sheet(8, 20, 36, 50, 2) + sheet(56, 20, 36, 50, 0, fill="Y"),
        "chip": chip(50, 50, 56),
        "chip_small": chip(27, 50, 26, 1) + chip(73, 50, 26, 1, "Y", "W"),
        "person": person(28, 24, 0.6) + person(70, 12, 0.9, "Y"),
        "bubble": bubble(12, 12, 76, 46, 30, 84) + ['N:<path d="M24 28 H76 M24 42 H58"/>'],
        "arrow_check": ['Y:<circle cx="68" cy="50" r="22"/>'] + arrow(10, 50, 38, 50) + check(68, 50, 1.0),
    }
    S.I.ICONS.update(demo)
    S.sheet("rs_parts", list(demo))
