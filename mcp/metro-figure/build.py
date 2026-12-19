"""python3 build.py — 路線図風のスライド見本 index.html（1920×1080）を作る。

デザイン規則（色6色＋路線色、Noto Sans JP の見出し・明朝の本文・Inter Tight の数字、線画と網点の影）は
README.md に書いた仕様に従う。発表資料を作るときは、このファイルをコピーして PAGES を書き換える。
"""
import os

H = os.path.dirname(os.path.abspath(__file__))
INK, SUB, RULE, YL, YLL, GRAY = '#161616', '#5d5d5d', '#dcdcdc', '#ffd23f', '#fff6cc', '#efeeea'
LINES = ['#E60012', '#0076C0', '#009944', '#F39800', '#8F76D6', '#00A0A0']   # 路線色（章ごとに1色）
S = f'fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
SF = f'fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'

# ---------- 図の部品 ----------
def svg(w, h, body, pid='ht'):  # pid は網点の pattern の id（全図で共通）
    return (f'<svg viewBox="0 0 {w} {h}" role="img">'
            f'<defs><pattern id="{pid}" width="12" height="12" patternUnits="userSpaceOnUse">'
            f'<circle cx="2.3" cy="2.3" r="2.3" fill="{INK}"/></pattern></defs>{body}</svg>')

def shadow(inner, dx=14, dy=14, pid='ht'):
    """同じ形を右下にずらし、網点で塗った影。グラデーションとぼかしは使わない。
    ずらし幅と網点は、仕様の紙面基準（5 px・直径2.3 px・6 px間隔）を 1920×1080 の画面に合わせて2倍にしている"""
    return f'<g transform="translate({dx} {dy})" fill="url(#{pid})" stroke="none">{inner}</g>'

def box(x, y, w, h, r=0, fill='#fff', pid='ht'):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
    return shadow(s + ' />', pid=pid) + s + f' fill="{fill}" stroke="{INK}" stroke-width="2.4"/>'

def person(x, y, s=1.3, pid='ht'):
    """丸い頭と台形の胴で描く人物"""
    g = (f'<circle cx="0" cy="-54" r="20"/>'
         f'<path d="M-26 0 L-16 -30 H16 L26 0 Z"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">' + shadow(g, pid=pid)
            + f'<g {SF}>{g}</g></g>')

def balloon(x, y, w, h, text, pid='ht'):
    d = f'M0 0 h{w} v{h} h-{w - 40} l-18 22 v-22 h-22 Z'
    return (f'<g transform="translate({x} {y})">' + shadow(f'<path d="{d}"/>', pid=pid)
            + f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            + f'<text x="{w / 2}" y="{h / 2 + 8}" text-anchor="middle" font-family="Noto Sans JP" font-weight="700" font-size="22">{text}</text></g>')

def station(x, y, name, color=INK, big=False):
    r, sw = (13, 4) if big else (9, 3)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{color if big else INK}" stroke-width="{sw}"/>'
            f'<text x="{x}" y="{y - r - 14}" text-anchor="middle" font-family="Noto Sans JP" font-weight="700" font-size="21" fill="{INK}">{name}</text>')

def cover_art():
    """表紙の線画：電車と駅名標"""
    g = ''
    # レール
    g += f'<path d="M40 372 H1500" {S}/>' + ''.join(f'<path d="M{x} 362 v20" {S}/>' for x in range(80, 1500, 60))
    # 電車（正面寄りの側面）
    g += box(70, 150, 520, 200, 24, '#fff')
    g += f'<rect x="70" y="282" width="520" height="40" fill="{YL}" stroke="{INK}" stroke-width="2.4"/>'
    for i, x in enumerate((110, 250, 390)):
        g += f'<rect x="{x}" y="186" width="120" height="76" rx="8" fill="{YLL}" stroke="{INK}" stroke-width="2.4"/>'
    g += f'<path d="M520 186 h50 v76 h-50 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    g += f'<circle cx="160" cy="366" r="22" {SF}/><circle cx="480" cy="366" r="22" {SF}/>'
    g += f'<path d="M180 150 L250 96 H420" {S}/>'          # パンタグラフ
    # 駅名標
    g += box(760, 150, 420, 120, 0, '#fff')
    g += (f'<text x="970" y="212" text-anchor="middle" font-family="Noto Sans JP" font-weight="900" font-size="34">研究の出発点</text>'
          f'<path d="M800 238 H1140" stroke="{YL}" stroke-width="8" stroke-linecap="round"/>')
    g += f'<path d="M800 270 v102 M1140 270 v102" {S}/>'
    # 人物
    g += person(1270, 372) + person(1410, 372, 1.15)
    return svg(1560, 420, g)

def fig_people():
    """図の見本：人物と吹き出しと箱（影は網点）"""
    g = person(130, 400) + balloon(230, 120, 340, 130, '問いを立てる')
    g += f'<path d="M620 290 h100" {S}/><path d="M730 290 l-18 -10 v20 Z" fill="{INK}"/>'
    g += box(745, 190, 340, 200, 6, YLL) + f'<text x="915" y="300" text-anchor="middle" font-family="Noto Sans JP" font-weight="700" font-size="30">データを集める</text>'
    g += f'<path d="M1105 290 h100" {S}/><path d="M1215 290 l-18 -10 v20 Z" fill="{INK}"/>'
    g += box(1230, 190, 340, 200, 6, '#fff') + f'<text x="1400" y="300" text-anchor="middle" font-family="Noto Sans JP" font-weight="700" font-size="30">結果を確かめる</text>'
    g += person(1640, 400, 1.2)
    return svg(1700, 480, g)

def fig_metro():
    """路線図風の図：節を駅、共通する概念を乗換駅として置く"""
    g = ''
    paths = [(LINES[0], 'M90 120 H430 L560 250 H900', ['調査', '課題', '原因', '対策']),
             (LINES[1], 'M90 390 H430 L560 250 H900', ['準備', '実装', '原因', '対策']),
             (LINES[2], 'M900 250 L1030 120 H1400', ['対策', '評価', '考察'])]
    for c, d, _ in paths:
        g += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    pts = [(90, 120, '文献調査', LINES[0], False), (430, 120, '課題の整理', LINES[0], False),
           (90, 390, '環境の準備', LINES[1], False), (430, 390, '手法の実装', LINES[1], False),
           (560, 250, '前処理', INK, True), (900, 250, '評価実験', INK, True),  # 乗換駅
           (1030, 120, '結果の考察', LINES[2], False), (1400, 120, '発表', LINES[2], False)]
    for x, y, n, c, big in pts:
        g += station(x, y, n, c, big)
    g += (f'<text x="730" y="420" text-anchor="middle" font-family="Noto Sans JP" font-weight="700" font-size="21" fill="{SUB}">'
          f'大きい丸は乗換駅で、2つの作業が合流する点を表す</text>')
    return svg(1500, 460, g)

# ---------- ページの部品 ----------
def h3(n, t):
    return f'<h3><span class="num">{n}</span>{t}</h3>'

def B(*items):
    def li(x):
        if isinstance(x, tuple):
            return f'<li>{x[0]}<ul class="s">' + ''.join(f'<li>{y}</li>' for y in x[1]) + '</ul></li>'
        return f'<li>{x}</li>'
    return '<ul class="b">' + ''.join(map(li, items)) + '</ul>'

BULB = (f'<svg viewBox="0 0 24 24" style="width:30px;height:30px;flex:none" fill="none" stroke="{INK}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2Z"/></svg>')

def point(*items):
    return f'<div class="point"><p class="ttl">{BULB}試験のポイント</p>{B(*items)}</div>'

def adv(*items):
    return f'<div class="adv"><span class="tag">▲ 発展</span>{B(*items)}</div>'

def cap(no, text):
    return f'<p class="cap"><span class="lbl">{no}</span><span>{text}</span></p>'

def chips(*xs):
    return '<div class="chips">' + ''.join(f'<span class="chip"><i style="border-color:{c}"></i>{t}</span>' for t, c in xs) + '</div>'

# ---------- ページ ----------
def p_cover():
    return ('<p class="pre">図解で読む 研究発表の資料</p>'
            '<h1>路線図のように、<b>話の道筋</b>を1枚で示す</h1>'
            '<p class="sub">〇〇大学 大学院 〇〇研究科　〇〇研究室　／　氏名　／　<span class="n">2026年12月11日</span></p>'
            f'<figure style="margin-top:28px;width:100%"><div style="width:100%">{cover_art()}</div></figure>')

def p_toc():
    rows = [('1　調査と課題', 3, LINES[0]), ('2　提案する手法', 5, LINES[1]), ('3　評価と考察', 7, LINES[2])]
    body = ''.join(f'<p style="display:flex;align-items:center;gap:20px"><span class="chip"><i style="border-color:{c}"></i>{t}</span>'
                   f'<span class="n" style="color:{SUB};font-size:24px">p.{n}</span></p>' for t, n, c in rows)
    return f'<div style="display:flex;flex-direction:column;gap:22px;margin-top:10px">{body}</div>'

def p_sec():
    return (h3(1, '課題と原因') + B(
        '発表資料は、<b>1枚に1つの主張</b>を置き、結論を題に書く。',
        ('現在、資料ごとに様式を作り直しているため、文字の大きさと配色がそろわないという課題が生じている。',
         ['原因は、様式を定めた元のファイルがないことにある。',
          '前の資料から部分的に写すため、見出しの大きさが毎回変わる。']),
        '対策として、色・フォント・部品を1つの規則にまとめ、<b>コピーして書き換える</b>手順にする。')
        + chips(('関連：2.1 部品の一覧', LINES[1]), ('関連：3.2 図の描き方', LINES[2])))

def p_point():
    return (h3(2, '要点の枠') + '<p>重要な点は、本文とは別に枠へ出す。枠は本文幅の80%とし、中央に置く。</p>'
            + point('色は6色と路線色だけを使う。影はぼかさず、網点で描く。',
                    '重要語はゴシックの太字にし、文字の下40%に淡い黄のマーカーを引く。',
                    '数字と図番号は <span class="n">Inter Tight</span> の太字で組む。'))

def p_adv():
    return (h3(3, '補足の枠') + '<p>規則を超える内容は、発展の枠に入れて本文と区別する。</p>'
            + adv('路線色は1章につき1色とし、章番号の丸とチップの点だけに使う。本文の文字には使わない。',
                  '図の中の文字は <span class="n">20〜24 px</span> とする。元の仕様の <span class="n">12〜13 px</span> は紙面の基準であり、1920×1080 の画面では読めないため、画面の基準に直した。'))

def p_fig():
    return (h3(4, '線画の図') + '<p>図は線画で描き、塗りは白・黄・淡い黄の3色に限る。影は右下にずらした同じ形を網点で塗る。</p>'
            + f'<figure>{fig_people()}{cap("図4.1", "研究の進め方。問いを立て、データを集め、結果を確かめる順に進む。")}</figure>')

def p_metro():
    return (h3(5, '路線図の型') + '<p>作業の流れは路線として描く。2つの作業が合流する点は、乗換駅として大きい丸で示す。</p>'
            + f'<figure>{fig_metro()}{cap("図5.1", "研究の工程を路線図として描いた例。色は章ごとに1色とする。")}</figure>')

def p_table():
    head = ['部品', '形', '使う場面']
    rows = [('小見出しの番号', '黄の地・黒の2px枠・角丸6px', '節の先頭'),
            ('箇条書きの記号', '1段目は黄の四角、2段目は白の丸', '本文'),
            ('図番号のラベル', '黒の地に白抜き・角丸3px', '図と表の説明'),
            ('チップ', '白地・黒の1.5px枠・完全な丸', '関連する節への案内')]
    t = ('<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>'
         + ''.join('<tr>' + ''.join(f'<td>{v}</td>' for v in r) + '</tr>' for r in rows) + '</table>')
    return (h3(6, '部品の一覧') + cap('表6.1', '部品と使う場面。縦の罫線は引かず、行の間は薄い罫線で区切る。') + t)

def p_sum():
    return (h3(7, 'まとめ') + B(
        'この規則では、色を<b>6色と路線色</b>に限り、フォントを3種に固定する。',
        '本文は明朝、見出しと図はゴシック、数字は <span class="n">Inter Tight</span> で組む。',
        '図は線画と網点の影で描き、写真は角を丸めず細い黒枠を付ける。')
        + '<p class="sub" style="margin-top:12px">次の作業：この build.py をコピーし、PAGES を発表の内容に書き換える。</p>')

PAGES = [
    ('cover', None, None, None, p_cover),
    ('toc', '目次', '', '目次', p_toc),
    ('sec', '1 調査と課題', '1.1 課題と原因', '課題は、様式が資料ごとに変わることである', p_sec),
    ('point', '1 調査と課題', '1.2 要点の枠', '要点は枠に出し、本文と分ける', p_point),
    ('adv', '2 提案する手法', '2.1 補足の枠', '規則を超える内容は発展の枠に入れる', p_adv),
    ('fig', '2 提案する手法', '2.2 線画の図', '図は線画で描き、影は網点で塗る', p_fig),
    ('metro', '2 提案する手法', '2.3 路線図の型', '作業の流れは路線として描く', p_metro),
    ('table', '3 評価と考察', '3.1 部品の一覧', '部品は7種に絞る', p_table),
    ('sum', '3 評価と考察', '3.2 まとめ', '色6色・フォント3種・線画の図で様式をそろえる', p_sum),
]

def render(pid, chap, sec, title, fn):
    if pid == 'cover':
        return f'<section id="cover" class="cover">{fn()}</section>'
    hd = f'<p class="hd"><span>{chap}</span><span>{sec}</span></p>'
    return f'<section id="{pid}">{hd}<h2>{title}</h2>{fn()}<p class="pno"></p></section>'

HEAD = '''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>路線図風スライドの見本</title>
<link href="vendor/noto-sans-jp/noto-sans-jp.css" rel="stylesheet">
<link href="vendor/fonts.css" rel="stylesheet">
<link rel="stylesheet" href="deck.css"><link rel="stylesheet" href="viewer.css">
<style>body{padding-top:12px}.deck{counter-reset:page}</style></head><body class="deckpage"><div class="deck">'''
TAIL = '</div><script src="viewer.js"></script></body></html>'

def build():
    return HEAD + ''.join(f'<div class="wrap">{render(*p)}</div>' for p in PAGES) + TAIL


if __name__ == '__main__':
    html = build()
    # 自己確認：指定の6色と路線色だけを使っているか（図と CSS の色指定を拾う）
    import re
    used = {c.lower() for c in re.findall(r'#[0-9A-Fa-f]{6}', html)}
    allowed = {c.lower() for c in ['#ffffff', '#161616', '#5d5d5d', '#dcdcdc', '#ffd23f', '#fff6cc', '#efeeea'] + LINES}
    assert used <= allowed, f'指定外の色を使っている: {sorted(used - allowed)}'
    assert html.count('<div class="wrap">') == len(PAGES) == 9, 'ページ数が合わない'
    assert 'Inter Tight' in open(f'{H}/deck.css', encoding='utf-8').read(), '数字のフォントが指定されていない'
    open(f'{H}/index.html', 'w', encoding='utf-8').write(html)
    print(f'index.html を書き出した（{len(PAGES)} ページ）')
