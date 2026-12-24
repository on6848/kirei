#!/usr/bin/env python3
"""路線図風（G検定 AIメトロ風）の図を作る私用 MCP サーバー（stdio）。中身だけを受け取り、配置と装飾はこのコードが決める。

登録：claude mcp add --scope user metro-figure -- python3 <このフォルダー>/metro_mcp.py
自己検査：python3 metro_mcp.py --selftest（3 種類の図を一時フォルダに書き出し、色・はみ出し・PNG を確かめる）

- 図の部品（影付きの箱・人物・吹き出し・駅）と色は build.py のものを使う。様式の仕様は README.md。
- 出力は SVG と PNG（chromium で描画。フォントは vendor/ の Noto Sans JP）。PNG は図の座標と同じ大きさ（等倍）。
- stdio の処理は同じフォルダーの mcp_stdio.py（標準ライブラリのみ）。PNG の描画には Chromium が要る（環境変数 CHROME で場所を指定できる）。
"""
import math, os, re, shutil, subprocess, sys, tempfile
from html import escape
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import build as B  # noqa: E402
CHROME = os.environ.get("CHROME") or next((c for c in ("chromium-browser", "chromium", "google-chrome", "chrome") if shutil.which(c)), "chromium-browser")
from metro_icons import CATEGORY_OF, DOTS, ICONS, LABELS, icon  # noqa: E402
import mcp_stdio as portal_mcp  # noqa: E402

INK, SUB, YL, YLL, GRAY, LINES = B.INK, B.SUB, B.YL, B.YLL, B.GRAY, B.LINES
FONT = "'Noto Sans JP','IPAGothic',sans-serif"
ALLOWED = {c.lower() for c in ['#ffffff', '#fff', '#161616', '#5d5d5d', '#dcdcdc', '#ffd23f', '#fff6cc', '#efeeea'] + LINES}


# ---------- 文字 ----------

def tw(s, fs):
    """文字列の幅の近似。全角はフォントサイズ、半角は 0.58 倍。"""
    return sum(fs if ord(c) > 0x2000 else fs * 0.58 for c in s)


def _kind(c):
    o = ord(c)
    if 0x3041 <= o <= 0x309F:
        return "h"  # ひらがな
    if 0x30A0 <= o <= 0x30FF or c == "ー":
        return "k"  # カタカナ
    if c.isascii() and c.isalnum():
        return "a"
    if c in "、。，．・：；）」』】!?！？":
        return "p"  # 句読点・閉じかっこ（前の語に付ける）
    return "x"  # 漢字ほか


NOSTART = set("、。，．・：；）」』】ーぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮ!?！？")


def chunks(s):
    """文節に近い単位に分ける。切れ目：ひらがなの後に漢字・カタカナ・英字が来る所、句読点の後、空白、開きかっこの前。"""
    out, cur = [], ""
    for c in s:
        if cur and c != " ":  # 空白は直前の語に付ける（切れ目は空白の後）
            a, b = _kind(cur[-1]), _kind(c)
            if cur[-1] == " " or a == "p" and b != "p" or (a == "h" and b in "kax") or c in "（「『【":
                out.append(cur)
                cur = ""
        cur += c
    return [x for x in out + [cur] if x.strip()]


def wrap(s, fs, maxw, maxlines=3):
    """幅 maxw に収まるように、文節の切れ目で折り返す。1 文節が 1 行に入らないときだけ文字で切る（行頭禁則あり）。
    入りきらない行は「…」で切り、切ったことを返す。ponytail: 文節は文字種の切れ目による近似。誤りが目立つなら BudouX に替える"""
    lines, cur = [], ""
    for ch in chunks(s):
        t = cur + ch
        if tw(t.strip(), fs) <= maxw:
            cur = t
            continue
        if cur.strip():
            lines.append(cur.strip())
            cur = ""
        ch = ch.strip()
        while tw(ch, fs) > maxw:  # 長すぎる文節は文字で切る
            k = len(ch)
            while k > 1 and tw(ch[:k], fs) > maxw:
                k -= 1
            while 1 < k < len(ch) and ch[k] in NOSTART:  # 次の行頭が句読点・小書き・長音にならないように前へずらす
                k -= 1
            lines.append(ch[:k])
            ch = ch[k:]
        cur = ch
    if cur.strip():
        lines.append(cur.strip())
    lines = lines or [""]
    cut = len(lines) > maxlines
    if cut:
        lines = lines[:maxlines]
        last = lines[-1]
        while last and tw(last + "…", fs) > maxw:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines, cut


def text(cx, y, lines, fs, fill=INK, weight=700, anchor="middle", lh=1.35):
    """y は 1 行目のベースライン。"""
    return "".join(f'<text x="{cx}" y="{y + i * fs * lh:.0f}" text-anchor="{anchor}" font-family="{FONT}" font-weight="{weight}" '
                   f'font-size="{fs}" fill="{fill}">{escape(l)}</text>' for i, l in enumerate(lines))


def arrow(x1, y1, x2, y2):
    """矢印（線＋黒い三角）。水平か垂直のみ。"""
    if y1 == y2:
        return f'<path d="M{x1} {y1} H{x2 - 12}" {B.S}/><path d="M{x2} {y2} l-18 -10 v20 Z" fill="{INK}"/>'
    return f'<path d="M{x1} {y1} V{y2 - 12}" {B.S}/><path d="M{x2} {y2} l-10 -18 h20 Z" fill="{INK}"/>'


# ---------- 図 ----------

def figure_flow(steps, out, direction="row", actor_say=None):
    if not 2 <= len(steps) <= 6:
        raise ValueError("steps は 2〜6 個")
    LF, SF_ = 30, 22
    row = direction == "row"
    if direction not in ("row", "column"):
        raise ValueError("direction は row か column")
    bw = 300 if row else 620
    cut, blocks = False, []
    for s in steps:
        if not str(s.get("label", "")).strip():
            raise ValueError("各 step に label が要る")
        lab, c1 = wrap(s["label"], LF, bw - 48, 2)
        sub, c2 = wrap(s.get("sub") or "", SF_, bw - 48, 3) if s.get("sub") else ([], False)
        cut |= c1 or c2
        blocks.append((lab, sub, bool(s.get("highlight")), s.get("icon")))
    IC = 84 if any(b[3] for b in blocks) else 0  # アイコンを 1 つでも使うなら、全部の箱にアイコンの高さを取る（ラベルの位置をそろえる）
    bh = max(48 + IC + (14 if IC else 0) + len(l) * LF * 1.35 + (12 + len(s) * SF_ * 1.35 if s else 0) for l, s, _, _ in blocks)
    bh = max(bh, 150 if row else 110)
    gap = 110 if row else 80
    ox, oy = 40, 40
    g = ""
    if actor_say:  # 先頭に人物と吹き出し
        bl, c = wrap(actor_say, 22, 300, 1)
        cut |= c
        w = tw(bl[0], 22) + 70
        g += B.person(ox + 40, oy + 300) + B.balloon(ox + 100, oy, w, 90, escape(bl[0]))
        ox, oy = (ox + 150, oy + 150) if row else (ox, oy + 360)  # 吹き出しは箱より上にあるので、横は人物の幅だけ空ける
    for i, (lab, sub, hl, ic) in enumerate(blocks):
        x, y = (ox + i * (bw + gap), oy) if row else (ox, oy + i * (bh + gap))
        g += B.box(x, y, bw, bh, 6, YLL if hl else "#fff")
        th = (IC + 14 if IC else 0) + len(lab) * LF * 1.35 + (12 + len(sub) * SF_ * 1.35 if sub else 0)
        top = y + (bh - th) / 2
        if ic:
            g += icon(ic, x + bw / 2, top + IC / 2, IC, YLL if hl else "#fff")
        ty = top + (IC + 14 if IC else 0) + LF * 0.95
        g += text(x + bw / 2, ty, lab, LF)
        if sub:
            g += text(x + bw / 2, ty + len(lab) * LF * 1.35 + 8, sub, SF_, SUB, 500)
        if i < len(blocks) - 1:
            g += arrow(x + bw + 14, y + bh / 2, x + bw + gap - 6, y + bh / 2) if row else arrow(x + bw / 2, y + bh + 18, x + bw / 2, y + bh + gap - 6)
    W = (ox + len(blocks) * (bw + gap) - gap + 54) if row else max(ox + bw + 54, 700 if actor_say else 0)
    Ht = (oy + bh + 54) if row else (oy + len(blocks) * (bh + gap) - gap + 54)
    return save(B.svg(int(W), int(Ht), g), out, cut)


def figure_metro(stations, out, color=1):
    if not 2 <= len(stations) <= 8:
        raise ValueError("stations は 2〜8 個")
    if not 1 <= int(color) <= len(LINES):
        raise ValueError(f"color は 1〜{len(LINES)}（章の番号。路線色）")
    c = LINES[int(color) - 1]
    sp, x0 = 250, 150
    y = 120 + (100 if any(s.get("icon") for s in stations) else 0)
    y += 32 if any(len(wrap(str(s.get("name", "")), 24, sp - 20, 2)[0]) > 1 for s in stations) else 0
    cut, g, lowest = False, "", y
    g += f'<path d="M{x0} {y} H{x0 + sp * (len(stations) - 1)}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
    for i, s in enumerate(stations):
        x = x0 + i * sp
        big = bool(s.get("transfer"))
        r = 13 if big else 9
        name, c1 = wrap(str(s.get("name", "")), 24, sp - 20, 2)
        if not name[0]:
            raise ValueError("各 station に name が要る")
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c if big else INK}" stroke-width="{4 if big else 3}"/>'
        ny = y - 31 - (len(name) - 1) * 24 * 1.35
        g += text(x, ny, name, 24)  # 乗換駅（大きい丸）でも駅名の高さをそろえる
        if s.get("icon"):
            g += icon(s["icon"], x, ny - 24 - 40, 76)
        cut |= c1
        if s.get("note"):
            note, c2 = wrap(s["note"], 20, sp - 10, 3)
            cut |= c2
            g += text(x, y + r + 38, note, 20, SUB, 500)
            lowest = max(lowest, y + r + 38 + (len(note) - 1) * 27)
    W = x0 * 2 + sp * (len(stations) - 1)
    return save(B.svg(W, int(lowest + 50), g), out, cut)


def figure_compare(columns, out):
    if not 2 <= len(columns) <= 4:
        raise ValueError("columns は 2〜4 個")
    cw, gap, IF, TF = {2: 620, 3: 470, 4: 380}[len(columns)], 60, 24, 28
    cut, cols = False, []
    for col in columns:
        if not str(col.get("title", "")).strip() or not col.get("items"):
            raise ValueError("各 column に title と items が要る")
        t, c1 = wrap(col["title"], TF, cw - (140 if col.get("icon") else 60), 2)
        items = []
        for it in col["items"][:6]:
            l, c2 = wrap(str(it), IF, cw - 90, 3)
            items.append(l)
            cut |= c2
        cut |= c1 or len(col["items"]) > 6
        cols.append((t, items, bool(col.get("highlight")), col.get("icon")))
    th = max(max(len(c[0]) for c in cols) * TF * 1.35 + 36, 84 if any(c[3] for c in cols) else 0)
    bh = th + max(sum(len(l) * IF * 1.35 + 18 for l in items) for _, items, _, _ in cols) + 40
    g = ""
    for i, (t, items, hl, ic) in enumerate(cols):
        x, y = 40 + i * (cw + gap), 40
        g += B.box(x, y, cw, bh, 10, "#fff")
        g += f'<path d="M{x} {y + th} H{x + cw}" stroke="{INK}" stroke-width="2.4"/>'
        g += f'<path d="M{x + 1.2} {y + th - 1.2} V{y + 10} a8.8 8.8 0 0 1 8.8 -8.8 H{x + cw - 10} a8.8 8.8 0 0 1 8.8 8.8 V{y + th - 1.2} Z" fill="{YL if hl else GRAY}"/>'
        if ic:  # アイコンは題の左。題は残りの幅の中央
            g += icon(ic, x + 46, y + th / 2, 60, YL if hl else GRAY)
        g += text(x + cw / 2 + (30 if ic else 0), y + th / 2 - (len(t) - 1) * TF * 1.35 / 2 + TF * 0.36, t, TF)
        yy = y + th + 30 + IF * 0.4
        for l in items:
            g += f'<rect x="{x + 30}" y="{yy - IF * 0.45:.0f}" width="13" height="13" fill="{YL}" stroke="{INK}" stroke-width="1.6"/>'
            g += text(x + 58, yy + IF * 0.1, l, IF, INK, 500, "start")
            yy += len(l) * IF * 1.35 + 18
    W = 40 + len(cols) * (cw + gap) - gap + 54
    return save(B.svg(int(W), int(bh + 94), g), out, cut)


def figure_concept(center, nodes, out):
    """中心の概念（淡い黄の大きな丸＋アイコン）と、周りの関連する概念（アイコン付きの丸）を線でつなぐ図。"""
    if not 3 <= len(nodes) <= 8:
        raise ValueError("nodes は 3〜8 個")
    if not str(center.get("label", "")).strip() or not center.get("icon"):
        raise ValueError("center に label と icon が要る")
    R0, R1, RX, RY, LF, SF_ = 125, 64, 520, 310, 26, 20
    cut, g, fg = False, "", ""
    xs, ys = [-R0 - 20, R0 + 34], [-R0 - 20, R0 + 34]
    for k, nd in enumerate(nodes):
        if not str(nd.get("label", "")).strip() or not nd.get("icon"):
            raise ValueError("各 node に label と icon が要る")
        a = -math.pi / 2 + 2 * math.pi * k / len(nodes)  # 真上から時計回り
        ux, uy = math.cos(a), math.sin(a)
        nx, ny = RX * ux, RY * uy
        d = math.hypot(nx, ny)
        ex, ey = nx / d, ny / d
        g += f'<path d="M{ex * R0:.1f} {ey * R0:.1f} L{nx - ex * R1:.1f} {ny - ey * R1:.1f}" {B.S}/>'
        if nd.get("relation"):  # 線の中ほどに関係の語（白の地で線を切る）
            rl, c = wrap(nd["relation"], 20, 200, 1)
            cut |= c
            mx, my = (ex * R0 + nx - ex * R1) / 2, (ey * R0 + ny - ey * R1) / 2
            w = tw(rl[0], 20) + 18
            fg += f'<rect x="{mx - w / 2:.1f}" y="{my - 16:.1f}" width="{w:.1f}" height="32" rx="16" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            fg += text(mx, my + 7, rl, 20, INK, 500)
        circ = f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{R1}"/>'
        fg += B.shadow(circ) + circ.replace("/>", f' fill="{YLL if nd.get("highlight") else "#fff"}" stroke="{INK}" stroke-width="2.4"/>')
        fg += icon(nd["icon"], nx, ny, 80)
        lab, c1 = wrap(nd["label"], LF, 260, 2)
        sub, c2 = wrap(nd.get("sub") or "", SF_, 260, 2) if nd.get("sub") else ([], False)
        cut |= c1 or c2
        hb = len(lab) * LF * 1.35 + (6 + len(sub) * SF_ * 1.35 if sub else 0)
        top = ny - R1 - 14 - hb if uy < -0.2 else ny + R1 + 22  # 上半分の概念は丸の上に、それ以外は下に書く（線と重ねない）
        fg += text(nx, top + LF * 0.95, lab, LF)
        if sub:
            fg += text(nx, top + len(lab) * LF * 1.35 + 6 + SF_ * 0.95, sub, SF_, SUB, 500)
        half = max(tw(l, LF) for l in lab + [""]) / 2
        half = max(half, max([tw(l, SF_) for l in sub] or [0]) / 2, R1 + 14)
        xs += [nx - half, nx + half]
        ys += [top, top + hb + 8, ny - R1, ny + R1 + 14]
    circ = f'<circle cx="0" cy="0" r="{R0}"/>'
    fg += B.shadow(circ) + circ.replace("/>", f' fill="{YLL}" stroke="{INK}" stroke-width="3.2"/>')
    fg += icon(center["icon"], 0, -26, 108)
    cl, c = wrap(center["label"], 28, 210, 2)
    cut |= c
    fg += text(0, 58 - (len(cl) - 1) * 16, cl, 28)
    m = 50
    W, Ht = max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m
    body = f'<g transform="translate({m - min(xs):.1f} {m - min(ys):.1f})">{g}{fg}</g>'
    return save(B.svg(int(W), int(Ht), body), out, cut)


# ---------- シーン図（アイコンを自由に配置する） ----------

SW = 'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
SCENE_TYPES = ("box", "arrow", "bubble", "icon", "mark", "text")  # この順に描く（枠 → 線 → 上に乗る物）


def _lines(v):
    return [str(x) for x in v] if isinstance(v, list) else [str(v)]


def _scene_icon(it):
    x, y, s = it["x"], it["y"], it.get("size", 100)
    circ = it.get("circle", True)
    out = ""
    if circ:
        c = f'<circle cx="{x}" cy="{y}" r="{s * 0.62:.1f}"/>'
        out += B.shadow(c) + c.replace("/>", f' fill="{YLL if it.get("highlight") else "#fff"}" stroke="{INK}" {SW}/>')
    out += icon(it["icon"], x, y, s * (0.62 if circ else 1))
    ty = y + s * (0.62 if circ else 0.5) + 34
    if it.get("label"):
        out += text(x, ty, _lines(it["label"]), 26)
        ty += 34 * len(_lines(it["label"]))
    if it.get("sub"):
        out += text(x, ty, _lines(it["sub"]), 20, SUB, 500)
    return out


def _scene_box(it):
    dash = ' stroke-dasharray="10 8"' if it.get("dashed") else ""
    r = f'<rect x="{it["x"]}" y="{it["y"]}" width="{it["w"]}" height="{it["h"]}" rx="10"/>'
    out = ("" if it.get("dashed") else B.shadow(r)) + r.replace("/>", f' fill="{YLL if it.get("highlight") else "#fff"}" stroke="{INK}" {SW}{dash}/>')
    if it.get("label"):
        out += text(it["x"] + 20, it["y"] + 38, _lines(it["label"]), 24, anchor="start")
    return out


def _scene_arrow(it):
    pts = it.get("points") or [it["from"], it["to"]]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    ex, ey = x2 - 14 * math.cos(a), y2 - 14 * math.sin(a)
    dash = ' stroke-dasharray="10 8"' if it.get("dashed") else ""
    p1 = (x2 - 20 * math.cos(a) + 10 * math.sin(a), y2 - 20 * math.sin(a) - 10 * math.cos(a))
    p2 = (x2 - 20 * math.cos(a) - 10 * math.sin(a), y2 - 20 * math.sin(a) + 10 * math.cos(a))
    d = "M" + " L".join(f"{x} {y}" for x, y in pts[:-1]) + f" L{ex:.1f} {ey:.1f}"
    out = (f'<path d="{d}" fill="none" stroke="{INK}" {SW}{dash}/>'
           f'<path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{INK}"/>')
    if it.get("label"):  # 最も長い区間の中ほど（線の上側）
        seg = max(zip(pts, pts[1:]), key=lambda q: math.dist(q[0], q[1]))
        mx, my = (seg[0][0] + seg[1][0]) / 2, (seg[0][1] + seg[1][1]) / 2
        lab = _lines(it["label"])
        w, h = max(tw(l, 20) for l in lab) + 24, 30 * len(lab) + 8
        out += (f'<rect x="{mx - w / 2:.0f}" y="{my - h - 6:.0f}" width="{w:.0f}" height="{h}" rx="{h / 2 if len(lab) == 1 else 10}" '
                f'fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + text(mx, my - h + 20, lab, 20, INK, 500))
    return out


def _scene_bubble(it):
    lab = _lines(it["text"])
    x, y = it["x"], it["y"]
    w, h = it.get("w") or max(tw(l, 22) for l in lab) + 40, 34 * len(lab) + 26
    out = ""
    if it.get("tail"):
        tx, ty = it["tail"]
        cx, cy = x + w / 2, y + h / 2
        a = math.atan2(ty - cy, tx - cx)
        b1, b2 = (cx + 18 * math.sin(a), cy - 18 * math.cos(a)), (cx - 18 * math.sin(a), cy + 18 * math.cos(a))
        out += f'<path d="M{b1[0]:.1f} {b1[1]:.1f} L{tx} {ty} L{b2[0]:.1f} {b2[1]:.1f} Z" fill="#fff" stroke="{INK}" {SW}/>'
    return out + f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="16" fill="#fff" stroke="{INK}" {SW}/>' + text(x + w / 2, y + 40, lab, 22, INK, 500)


def _scene_text(it):
    return text(it["x"], it["y"], _lines(it["text"]), it.get("size", 24), SUB if it.get("muted") else INK, it.get("weight", 700), it.get("anchor", "middle"))


def _scene_mark(it):
    return icon("check" if it["kind"] == "ok" else "test_fail", it["x"], it["y"], it.get("size", 56))


SCENE_DRAW = {"box": _scene_box, "arrow": _scene_arrow, "bubble": _scene_bubble, "icon": _scene_icon, "mark": _scene_mark, "text": _scene_text}


def figure_scene(w, h, items, out):
    """アイコン・枠・矢印・吹き出し・正誤の印・文字を、座標を指定して自由に置く図。仕組みそのもの（何が何を見て、どこで何が起きるか）を絵で見せる。"""
    if not items:
        raise ValueError("items が空")
    for i, it in enumerate(items):
        t = it.get("type")
        if t not in SCENE_DRAW:
            raise ValueError(f"items[{i}] の type は {SCENE_TYPES} のどれか")
        if t == "icon" and it.get("icon") not in ICONS:
            raise ValueError(f"items[{i}] のアイコン {it.get('icon')} は無い。icon_search で探す")
        if t == "mark" and it.get("kind") not in ("ok", "ng"):
            raise ValueError(f"items[{i}] の kind は ok か ng")
        if t == "arrow" and not (it.get("points") or (it.get("from") and it.get("to"))):
            raise ValueError(f"items[{i}] の arrow に from と to（または points）が要る")
        xs = [it[k] for k in ("x",) if k in it] + [p[0] for p in it.get("points") or [it.get("from") or [0, 0], it.get("to") or [0, 0]]]
        ys = [it[k] for k in ("y",) if k in it] + [p[1] for p in it.get("points") or [it.get("from") or [0, 0], it.get("to") or [0, 0]]]
        if min(xs) < 0 or max(xs) > w or min(ys) < 0 or max(ys) > h:
            raise ValueError(f"items[{i}] が図の外（0〜{w}, 0〜{h}）にある")
    body = f'<rect width="{w}" height="{h}" fill="#fff"/>' + "".join(
        SCENE_DRAW[it["type"]](it) for it in sorted(items, key=lambda it: SCENE_TYPES.index(it["type"])))
    return save(B.svg(int(w), int(h), body), out, False)


def icon_search(query, limit=20):
    """アイコンを日本語の名前・英語の名前・カテゴリ名の部分一致で探す。空白で区切った語はどれかに当たれば候補にし、当たった語の数で並べる。"""
    words = [w for w in str(query).replace("、", " ").split() if w]
    if not words:
        raise ValueError("query が空")
    hits = []
    for n in ICONS:
        hay = f"{n} {LABELS.get(n, '')} {CATEGORY_OF.get(n, '基本')}".lower()
        k = sum(w.lower() in hay for w in words)
        if k:
            lab = LABELS.get(n, "")
            exact = sum(w.lower() == n or lab == w or lab.split("・")[0] == w for w in words)  # 名前・日本語名と完全に一致
            head = sum(lab.startswith(w) or n.startswith(w.lower()) for w in words)  # 検索語で始まる
            hits.append((-k, -exact, -head, len(lab), n))
    out, seen = [], set()
    for *_, n in sorted(hits):
        if id(ICONS[n]) in seen:  # 別名は元のアイコンと同じ形なので 1 件にまとめる
            continue
        seen.add(id(ICONS[n]))
        out.append({"icon": n, "label": LABELS.get(n, ""), "category": CATEGORY_OF.get(n, "基本")})
    return out[:max(1, min(int(limit), 50))]


def icon_svg(icons, out_dir=None, size=100, ground="#fff"):
    """アイコンを単独で開ける SVG ファイルに書き出す（PNG は作らない）。icons に "all" を渡すと全アイコン（別名は元の名前の 1 枚にまとめる）。
    ground は置く地の色（黄の地では黄の塗りが白になる）。返り値は書き出したファイルの一覧。"""
    if ground.lower() not in ALLOWED:
        raise ValueError(f"ground は {sorted(ALLOWED)} のどれか")
    if icons == "all" or icons == ["all"]:
        first = {}
        for n, v in ICONS.items():
            first.setdefault(id(v), n)
        icons = list(first.values())
    bad = [n for n in icons if n not in ICONS]
    if bad:
        raise ValueError(f"アイコンが無い：{bad}。icon_search で探す")
    d = Path(out_dir).expanduser() if out_dir else H / "icons" / "svg"
    d.mkdir(parents=True, exist_ok=True)
    s, pad = int(size), int(size) * 0.06  # 影が右下に 6 % ずれる分も枠に入れる
    out = []
    for n in icons:
        body = icon(n, s / 2, s / 2, s, ground)
        bg = "" if ground.lower() == "#fff" else f'<rect width="{s + pad:.0f}" height="{s + pad:.0f}" fill="{ground}"/>'
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s + pad:.0f} {s + pad:.0f}" width="{s + pad:.0f}" height="{s + pad:.0f}">'
               f'<title>{LABELS.get(n, n)}</title><defs>{DOTS}</defs>{bg}{body}</svg>')
        f = d / f"{n}.svg"
        f.write_text(svg, encoding="utf-8")
        out.append(str(f))
    return {"count": len(out), "dir": str(d), "files": out[:50]}


# ---------- 書き出し ----------

def save(svg, out, cut):
    used = {c.lower() for c in re.findall(r"#[0-9A-Fa-f]{3,6}\b", svg)}
    assert used <= ALLOWED, f"指定外の色：{sorted(used - ALLOWED)}"
    base = Path(out).expanduser()
    base = base.with_suffix("") if base.suffix.lower() in (".svg", ".png") else base
    base.parent.mkdir(parents=True, exist_ok=True)
    svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    if "url(#hti)" in svg:  # アイコンの網点の定義を 1 回だけ入れる（B.svg が作る defs の中へ）
        svg = svg.replace("<defs>", "<defs>" + DOTS, 1)
    sp, pp = base.with_suffix(".svg"), base.with_suffix(".png")
    sp.write_text(svg, encoding="utf-8")
    w, h = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).groups())
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link href="vendor/noto-sans-jp/noto-sans-jp.css" rel="stylesheet">'
            f'<style>html,body{{margin:0;background:#fff}}svg{{display:block;width:{w}px;height:{h}px}}</style></head><body>{svg}</body></html>')
    (H / ".check").mkdir(exist_ok=True)
    shot = H / ".check" / f"mcp-{os.getpid()}.png"
    fd, tmp = tempfile.mkstemp(suffix=".html", dir=H)  # フォントの相対パスを解決するため metro/ に置く
    try:
        os.write(fd, html.encode())
        os.close(fd)
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--hide-scrollbars", "--disable-gpu", "--force-device-scale-factor=1",
                        "--virtual-time-budget=3000", f"--window-size={w},{h}", f"--screenshot={shot}", tmp], check=True, capture_output=True, timeout=60)
        shutil.move(shot, pp)  # snap 版の chromium は /tmp などホームの外に書けないので、metro/.check に書いてから移す
    finally:
        os.remove(tmp)
    r = {"svg": str(sp), "png": str(pp), "width": w, "height": h}
    if cut:
        r["warning"] = "入りきらない文字を「…」で切った。短くするか、項目を減らす"
    return r


S, STR = portal_mcp.S, portal_mcp.STR
ICON = {"type": "string", "enum": sorted(ICONS), "description": "アイコンの名前（自作の線画）。robot＝AI、brain＝知能・学習、network＝ニューラルネット、database＝データ、"
        "chart＝評価・統計、gear＝処理・仕組み、idea＝発想、eye＝認識・画像、chat＝言語・対話、scale＝倫理・公平性、lock＝安全・秘密、cycle＝反復・フィードバック、"
        "goal＝目的、target＝正解・目標値、hand＝人の操作、people＝利用者・社会"}
OUT = {"type": "string", "description": "書き出し先（拡張子なし、または .svg）。.svg と .png ができる"}
STYLE_NOTE = ("この図の様式（路線図風：白地・黒の線・黄の強調・網点の影）は一例である。資料に載せるときは、この図を下書きにして、"
              "載せるページのデザインに合うイラスト・色味・線の太さ・フォントに描き直す。")
TOOLS = {
    "figure_flow": (figure_flow, "手順・処理の流れを、影付きの箱と矢印でつないだ図にする（路線図風の様式：白地・黒の線・黄の強調・網点の影）。"
                    "label は 15 字程度まで、sub は補足。highlight で淡い黄の箱にする。icon で箱の上部にアイコンを置く。actor_say を渡すと先頭に人物と吹き出しを置く。" + STYLE_NOTE,
                    S({"steps": {"type": "array", "items": S({"label": STR, "sub": STR, "highlight": {"type": "boolean"}, "icon": ICON}, ["label"])},
                       "out": OUT, "direction": {"type": "string", "enum": ["row", "column"]}, "actor_say": STR}, ["steps", "out"])),
    "figure_metro": (figure_metro, "工程・時系列を路線図にする（駅＝段階、transfer＝乗換駅の大きい丸、note＝駅の下の注記）。color は章の番号 1〜6 で、路線色を決める。" + STYLE_NOTE,
                     S({"stations": {"type": "array", "items": S({"name": STR, "note": STR, "transfer": {"type": "boolean"}, "icon": ICON}, ["name"])},
                        "out": OUT, "color": {"type": "integer"}}, ["stations", "out"])),
    "figure_compare": (figure_compare, "2〜4 列の比較の図（列ごとに題と箇条書き、各列 6 項目まで）。highlight の列は題の地を黄にする。" + STYLE_NOTE,
                       S({"columns": {"type": "array", "items": S({"title": STR, "items": {"type": "array", "items": STR}, "highlight": {"type": "boolean"}, "icon": ICON}, ["title", "items"])},
                          "out": OUT}, ["columns", "out"])),
    "icon_svg": (icon_svg, "アイコンを単独の SVG ファイルに書き出す（PNG は作らない）。icons は icon_search で探した名前の配列、全部なら [\"all\"]。"
                 "out_dir を省くと metro/icons/svg/。size は一辺の px、ground は置く地の色（#fff、#fff6cc、#ffd23f など）。",
                 S({"icons": {"type": "array", "items": STR}, "out_dir": STR, "size": {"type": "integer"}, "ground": STR}, ["icons"])),
    "figure_scene": (figure_scene, "アイコンを座標で自由に置くシーン図。流れ・比較・概念の型に収まらない「仕組みそのもの」（何が何を見て、どこで何が起きるか、"
                     "条件を変えると結果がどう変わるか）を絵で見せる。w・h は図の大きさ（px、目安 1200×400〜600）、原点は左上。items の type："
                     "icon（icon・x・y・size、circle＝丸で囲む［既定 true］、highlight、label・sub は下に出る）、"
                     "box（x・y・w・h、label は左上、highlight、dashed：グループや条件の枠）、"
                     "arrow（from・to か points［折れ線］、label は最も長い区間の上、dashed）、"
                     "bubble（x・y・w、text［行の配列］、tail［吹き出しの先の点］）、"
                     "mark（kind＝ok［✓］か ng［✗］、x・y・size：正誤や成否）、"
                     "text（x・y［1 行目のベースライン］、text、size、weight、anchor、muted）。"
                     "条件を比べるときは同じ配置の枠を 2 つ並べ、違う部分だけを変える。出力の PNG を必ず見て、文字の重なりを直す。" + STYLE_NOTE,
                     S({"w": {"type": "integer"}, "h": {"type": "integer"},
                        "items": {"type": "array", "items": {"type": "object", "properties": {"type": {"type": "string", "enum": list(SCENE_TYPES)}}, "required": ["type"]}},
                        "out": OUT}, ["w", "h", "items", "out"])),
    "icon_search": (icon_search, f"図に使うアイコン（{len(ICONS)} 種類、{len(set(CATEGORY_OF.values())) + 1} カテゴリ）を日本語の名前で探す（例：「推論」「サーバー バックアップ」）。返った icon の名前を各図の icon 欄に渡す。",
                    S({"query": STR, "limit": {"type": "integer"}}, ["query"])),
    "figure_concept": (figure_concept, "概念の関係をアイコンで見せる図。中心の概念（淡い黄の大きな丸）の周りに 3〜8 個の関連する概念（アイコン付きの丸）を並べ、線でつなぐ。"
                       "relation で線の中ほどに関係の語（10 字程度まで）、sub で概念の下に補足、highlight で丸を淡い黄にする。用語の定義や、ある手法を構成する要素の説明に使う。" + STYLE_NOTE,
                       S({"center": S({"label": STR, "icon": ICON}, ["label", "icon"]),
                          "nodes": {"type": "array", "items": S({"label": STR, "icon": ICON, "sub": STR, "relation": STR, "highlight": {"type": "boolean"}}, ["label", "icon"])},
                          "out": OUT}, ["center", "nodes", "out"])),
}


def selftest():
    import json
    for src, fs, w, want in (("既存手法の限界を表にする", 20, 200, ["既存手法の限界を", "表にする"]), ("クラスタリングと次元削減", 24, 220, ["クラスタリングと", "次元削減"]),
                             ("訓練データに合わせすぎる", 20, 180, ["訓練データに", "合わせすぎる"]), ("ReLU で非線形変換", 22, 150, ["ReLU で", "非線形変換"])):
        assert wrap(src, fs, w)[0] == want, (src, wrap(src, fs, w))
    assert all(l[:1] not in NOSTART for l in wrap("アーキテクチャーアーキテクチャー", 24, 100, 9)[0])
    d = Path(tempfile.mkdtemp())
    call = lambda n, a: portal_mcp.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": n, "arguments": a}}, TOOLS, "metro-figure")["result"]
    try:
        r = [json.loads(call(*x)["content"][0]["text"]) for x in (
            ("figure_flow", {"steps": [{"label": "データを集める", "sub": "公開データセット", "icon": "database"}, {"label": "前処理", "highlight": True, "icon": "gear"},
                                       {"label": "モデルを学習する", "icon": "brain"}], "out": str(d / "flow"), "actor_say": "問いを立てる"}),
            ("figure_flow", {"steps": [{"label": "入力層"}, {"label": "隠れ層", "sub": "ReLU で非線形変換"}, {"label": "出力層"}], "out": str(d / "col.svg"), "direction": "column"}),
            ("figure_metro", {"stations": [{"name": "文献調査", "icon": "book"}, {"name": "課題の整理", "note": "既存手法の限界を表にする", "icon": "pencil"},
                                            {"name": "評価実験", "transfer": True, "icon": "chart"}, {"name": "発表", "icon": "people"}],
                              "out": str(d / "metro"), "color": 2}),
            ("figure_compare", {"columns": [{"title": "教師あり学習", "items": ["正解ラベルが要る", "分類と回帰"], "highlight": True, "icon": "target"},
                                            {"title": "教師なし学習", "items": ["ラベルが要らない", "クラスタリングと次元削減" * 6]}], "out": str(d / "cmp")}),
            ("figure_scene", {"w": 1000, "h": 420, "out": str(d / "scene"), "items": [
                {"type": "box", "x": 20, "y": 20, "w": 460, "h": 380, "label": "A　解答だけ"},
                {"type": "icon", "icon": "image", "x": 120, "y": 160, "size": 90, "label": "画像", "sub": "立方体は 3 個"},
                {"type": "icon", "icon": "robot", "x": 360, "y": 160, "size": 90, "highlight": True, "label": "判定役"},
                {"type": "arrow", "points": [[180, 160], [290, 160]], "label": "見比べる"},
                {"type": "bubble", "x": 560, "y": 80, "text": ["推論「立方体が 4 個」", "解答「4 個」"], "tail": [700, 300]},
                {"type": "mark", "kind": "ok", "x": 360, "y": 330, "size": 50},
                {"type": "text", "x": 750, "y": 380, "text": "誤答を受け入れる", "muted": True}]}),
            ("figure_concept", {"center": {"label": "深層学習", "icon": "network"},
                                "nodes": [{"label": "大量のデータ", "icon": "database", "relation": "学習に使う"}, {"label": "GPU", "icon": "computer", "sub": "並列計算で高速化"},
                                          {"label": "画像認識", "icon": "eye", "relation": "応用", "highlight": True}, {"label": "自然言語処理", "icon": "chat", "relation": "応用"},
                                          {"label": "過学習", "icon": "warning", "sub": "訓練データに合わせすぎる"}], "out": str(d / "concept")}))]
        for x in r:
            assert Path(x["svg"]).exists() and Path(x["png"]).stat().st_size > 5000, x
        assert "warning" not in r[0] and "warning" in r[3], r  # 長すぎる項目だけを「…」で切った
        assert r[1]["svg"].endswith("col.svg") and r[1]["height"] > 400
        for bad in (("figure_flow", {"steps": [{"label": "1つだけ"}], "out": str(d / "x")}), ("figure_metro", {"stations": [{"name": "a"}, {"name": "b"}], "out": str(d / "x"), "color": 9}),
                    ("figure_compare", {"columns": [{"title": "a", "items": []}, {"title": "b", "items": ["x"]}], "out": str(d / "x")})):
            assert call(*bad).get("isError"), bad
        assert ICONS[json.loads(call("icon_search", {"query": "検索"})["content"][0]["text"])[0]["icon"]] is ICONS["search"]  # 別名でも形が同じならよい
        import xml.dom.minidom
        r = json.loads(call("icon_svg", {"icons": ["search", "check"], "out_dir": str(Path(d) / "svg"), "ground": "#ffd23f"})["content"][0]["text"])
        assert r["count"] == 2 and all(xml.dom.minidom.parse(f) for f in r["files"]) and "#ffd23f" in Path(r["files"][0]).read_text(), r
        assert call("figure_scene", {"w": 100, "h": 100, "items": [{"type": "icon", "icon": "eye", "x": 500, "y": 50}], "out": str(d / "x")}).get("isError")  # 図の外
        assert call("figure_scene", {"w": 100, "h": 100, "items": [{"type": "mark", "kind": "maybe", "x": 5, "y": 5}], "out": str(d / "x")}).get("isError")
        assert call("figure_scene", {"w": 100, "h": 100, "items": [{"type": "box", "x": 5, "y": 5}], "out": str(d / "x")}).get("isError")  # w と h が無い（KeyError でも接続を切らない）
        assert call("figure_concept", {"center": {"label": "a", "icon": "unicorn"}, "nodes": [{"label": "b", "icon": "eye"}] * 3, "out": str(d / "x")}).get("isError")
        print("metro_mcp selftest ok", d if "--keep" in sys.argv else "")
    finally:
        if "--keep" not in sys.argv:
            shutil.rmtree(d)


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else portal_mcp.main(TOOLS, "metro-figure")
