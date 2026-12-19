"""python3 build.py — スライドのテンプレート見本 index.html（1920×1080）を作る。

使い方は README.md を読む。新しい発表資料を作るときは、このファイルを deck/ にコピーして
PAGES の中身を書き換える。配色は PALETTES の id を body の data-theme に入れて切り替える。
"""
import os

H = os.path.dirname(os.path.abspath(__file__))

# ---------- 配色（主色 25 %・差し色 5 %・白 70 %。背景は白基調で固定） ----------
# main=主色（見出し・強調）, acc=差し色（注意点・1か所だけ）, s3=3本目の系列色, panel=まとまりを囲む薄い面
PALETTES = [
    ('soken',   '紺と橙', '#1F4E79', '#C8641E', '#6B5E8E', '#FAFAF7', '#EEF2F6'),
    ('sumi',    '墨と朱（白黒印刷に強い）', '#2B2F33', '#B5342B', '#556070', '#FAFAF8', '#EFEFEC'),
    ('ai',      '藍と金茶（学会発表向け）', '#1B3C6E', '#A8761B', '#2F7D74', '#FAFAFA', '#EDF0F5'),
    ('shinryoku', '深緑と赤茶（土木・環境）', '#1C5B3F', '#B9552B', '#3A5A86', '#FAFAF7', '#EAF1EC'),
    ('seiji',   '青磁と橙（機械・計測）',   '#126B70', '#CF5F1A', '#5A5E9E', '#F9FAFA', '#E6F1F1'),
    ('budou',   '紫と金（情報可視化）',     '#553189', '#B07C18', '#1F6F8B', '#FAF9FB', '#F0ECF6'),
    ('tetsu',   '鉄と青緑（装置・設備）',   '#38485A', '#0E7A7A', '#8A5A2B', '#FAFAFA', '#ECEFF2'),
    ('enji',    '臙脂と藍（人文・調査）',   '#8A2B35', '#1F6F8B', '#6B5E2B', '#FBF9F9', '#F4EBEC'),
    ('gunjo',   '群青と朱橙（企業向け）',   '#10529E', '#DD6B20', '#2F7D5B', '#FAFBFC', '#E9F0F8'),
    ('tsuchi',  '茶と青緑（建築・設計）',   '#65452C', '#2A7A68', '#8A5A86', '#FBFAF7', '#F2EDE6'),
    ('aimetro', '青と茶・ざらついた紙',     '#2456E6', '#6F6151', '#253B77', '#F5F2EB', '#EDE9E2'),
    ('aipop',   '黒と黄・水玉（AIメトロ）',   '#161616', '#FFDF24', '#8C8782', '#EDEDED', '#FFFFFF'),
    ('minipop', '黒と黄と薄紫・ミニマルポップ', '#161616', '#D9D1F0', '#8A8A8A', '#EDEDED', '#FFFFFF'),
]
# 配色ごとの追加指定（文字色・補助線・紙の粒の濃さ・しきい値の色）
EXTRA = {
    'aimetro': '--ink:#1F1915;--gray:#6C6761;--line:#D6D2CB;--grain:0.42;--danger:#C9574E;--caution:#D7A041',
    'aipop': '--ink:#161616;--gray:#5A5A5A;--line:#161616;--bw:3px;--acct:#8A6B00;--mark:#FFDF24;--bcol:#161616;--bar-stroke:#161616;--dotc:#161616;--s2:#8A6B00',
    'minipop': '--ink:#161616;--gray:#5F5F5F;--line:#161616;--bw:2.5px;--acct:#161616;--mark:#FFDF24;--bcol:#161616;--bar-stroke:#161616;--dotc:#161616;--s2:#6E5BB5',
}
THEME_CSS = '\n'.join(
    'body[data-theme="%s"]{--main:%s;--acc:%s;--s3:%s;--bg:%s;--panel:%s%s}' % (i, m, a, s, b, p, ';' + EXTRA[i] if i in EXTRA else '')
    for i, _, m, a, s, b, p in PALETTES)

# ---------- 部品 ----------
def ico(paths, size=48, color='var(--main)'):
    return (f'<svg class="ico" style="width:{size}px;height:{size}px;color:{color}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')

I_DOC = '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8ZM14 2v6h6M8 13h8M8 17h6"/>'
I_CHART = '<path d="M3 3v18h18M7 16V9M12 16V5M17 16v-4"/>'
I_GEAR = '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.2 2.2M16.9 16.9l2.2 2.2M19.1 4.9l-2.2 2.2M7.1 16.9l-2.2 2.2"/>'
I_USER = '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'
I_CLOCK = '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'
I_WARN = '<path d="M12 3 22 20H2z"/><path d="M12 10v4M12 17v.5"/>'
I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4.5-4.5"/>'
I_DB = '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>'

ARROW = ('<svg viewBox="0 0 48 40" style="width:48px;flex:none;align-self:center" aria-hidden="true">'
         '<path d="M4 20h30" stroke="var(--gray)" stroke-width="4"/><path d="M44 20l-12-8v16z" fill="var(--gray)"/></svg>')

def B(*items, cls='b'):
    def li(x):
        if isinstance(x, tuple):
            return f'<li>{x[0]}<ul class="s">' + ''.join(f'<li>{y}</li>' for y in x[1]) + '</ul></li>'
        return f'<li>{x}</li>'
    return f'<ul class="{cls}">' + ''.join(map(li, items)) + '</ul>'

def svg(w, h, body, style='width:100%;height:auto'):
    return f'<svg viewBox="0 0 {w} {h}" style="{style}" role="img">{body}</svg>'

def fig(no, cap, inner, legend='', src=''):
    lg = f'<div class="lg">{legend}</div>' if legend else ''
    s = f'<p class="src">{src}</p>' if src else ''
    return f'<figure class="fg">{inner}{lg}<figcaption>図{no}　{cap}</figcaption>{s}</figure>'

def sw(color, name, kind='box'):
    """凡例の記号（色見本・線・形）＋短い名前"""
    g = {'box': f'<rect x="2" y="6" width="20" height="14" fill="{color}"/>',
         'line': f'<path d="M1 13h22" stroke="{color}" stroke-width="4"/>',
         'dash': f'<path d="M1 13h22" stroke="{color}" stroke-width="4" stroke-dasharray="6 5"/>',
         'circle': f'<circle cx="12" cy="13" r="7" fill="{color}"/>',
         'square': f'<rect x="5" y="6" width="14" height="14" fill="{color}"/>',
         'tri': f'<path d="M12 5l8 14H4z" fill="{color}"/>',
         'diamond': f'<path d="M12 4l8 9-8 9-8-9z" fill="{color}"/>',
         'dim': f'<rect x="2" y="6" width="20" height="14" fill="{color}" opacity="0.45"/>',
         'open': f'<rect x="4" y="6" width="16" height="14" fill="#fff" stroke="{color}" stroke-width="2.5"/>'}[kind]
    return f'<span><svg viewBox="0 0 24 26" style="width:24px;height:26px;flex:none">{g}</svg>{name}</span>'

# ---------- 図の型 ----------
def f_line():
    """系列の折れ線＋記号の凡例。系列は色と記号の2つの視覚チャネルで区別する"""
    W, Hh, L, R, T, Bm = 1680, 620, 140, 40, 74, 84
    xs = list(range(0, 13, 2))
    data = [('var(--s1, var(--main))', 'circle', [71, 78, 84, 88, 91, 93, 94]),
            ('var(--s2, var(--acc))', 'square', [68, 72, 75, 77, 78, 79, 79]),
            ('var(--s3)', 'tri', [60, 69, 73, 80, 85, 87, 90])]
    px = lambda v: L + (W - L - R) * v / 12
    py = lambda v: Hh - Bm - (Hh - Bm - T) * (v - 50) / 50
    g = f'<path d="M{L} {py(50)}H{W-R}M{L} {T}V{py(50)}" stroke="var(--ink)" stroke-width="2.5" fill="none"/>'
    for v in range(50, 101, 10):
        g += (f'<path d="M{L} {py(v)}h{W-L-R}" stroke="#C9CED6" stroke-width="1"/>'
              f'<text x="{L-14}" y="{py(v)+9}" text-anchor="end" font-size="24" fill="var(--ink)">{v}</text>')
    for v in xs:
        g += f'<text x="{px(v)}" y="{py(50)+40}" text-anchor="middle" font-size="24" fill="var(--ink)">{v}</text>'
    g += (f'<text x="{L-16}" y="{T-26}" text-anchor="end" font-size="24" fill="var(--ink)">合格率 [%]</text>'
          f'<text x="{W-R}" y="{py(50)+78}" text-anchor="end" font-size="24" fill="var(--ink)">プロンプトの改訂回数 [回]</text>')
    mk = {'circle': lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>',
          'square': lambda x, y, c: f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="{c}"/>',
          'tri': lambda x, y, c: f'<path d="M{x} {y-9}l9 16h-18z" fill="{c}"/>'}
    for c, k, ys in data:
        pts = ' '.join(f'{px(x)},{py(y)}' for x, y in zip(xs, ys))
        g += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="4"/>'
        g += ''.join(mk[k](px(x), py(y), c) for x, y in zip(xs, ys))
    lg = sw('var(--s1, var(--main))', 'モデルA', 'circle') + sw('var(--s2, var(--acc))', 'モデルB', 'square') + sw('var(--s3)', 'モデルC', 'tri')
    return fig(1, 'プロンプトの改訂回数に対するあらすじの合格率の変化（モデルごとに色と記号を変える）。', svg(W, Hh, g), lg, '出典：シネメモの評価データ [1]。')

def f_threshold():
    """しきい値の色分け：危険＝赤・注意＝黄・安全＝青緑を背景帯と点の両方に使い、文字ラベルも付ける"""
    W, Hh, L, R, T, Bm = 1680, 620, 140, 230, 74, 84
    vals = [1.2, 1.8, 2.4, 3.1, 2.8, 3.9, 4.6, 5.2, 4.1, 3.3, 2.1, 1.5]
    px = lambda i: L + (W - L - R) * i / 11
    py = lambda v: Hh - Bm - (Hh - Bm - T) * v / 6
    bands = [(4, 6, 'var(--danger)', '危険（4 万字超）'), (2, 4, 'var(--caution)', '注意（2〜4 万字）'), (0, 2, 'var(--safe)', '安全（2 万字未満）')]
    g = ''
    for lo, hi, c, name in bands:
        g += (f'<rect x="{L}" y="{py(hi)}" width="{W-L-R}" height="{py(lo)-py(hi)}" fill="{c}" opacity="0.14"/>'
              f'<text x="{W-R+16}" y="{(py(lo)+py(hi))/2+9}" font-size="24" font-weight="700" fill="{c}">{name}</text>')
    g += f'<path d="M{L} {py(0)}H{W-R}M{L} {T}V{py(0)}" stroke="var(--ink)" stroke-width="2.5" fill="none"/>'
    for v in range(0, 7, 2):
        g += f'<text x="{L-14}" y="{py(v)+9}" text-anchor="end" font-size="24" fill="var(--ink)">{v}</text>'
    for i in range(0, 12, 2):
        g += f'<text x="{px(i)}" y="{py(0)+40}" text-anchor="middle" font-size="24" fill="var(--ink)">{i+1}</text>'
    g += (f'<text x="{L-16}" y="{T-26}" text-anchor="end" font-size="24" fill="var(--ink)">入力の文字数 [万字]</text>'
          f'<text x="{W-R}" y="{py(0)+78}" text-anchor="end" font-size="24" fill="var(--ink)">バッチの番号</text>')
    col = lambda v: 'var(--danger)' if v > 4 else ('var(--caution)' if v >= 2 else 'var(--safe)')
    g += '<polyline points="' + ' '.join(f'{px(i)},{py(v)}' for i, v in enumerate(vals)) + '" fill="none" stroke="var(--gray)" stroke-width="3"/>'
    g += ''.join(f'<circle cx="{px(i)}" cy="{py(v)}" r="10" fill="{col(v)}"/>' for i, v in enumerate(vals))
    lg = sw('var(--danger)', '危険', 'circle') + sw('var(--caution)', '注意', 'circle') + sw('var(--safe)', '安全', 'circle')
    return fig(2, 'バッチごとの入力の文字数と、読み落としの起きやすさの区分（帯と点の色で区分を示す）。', svg(W, Hh, g), lg, '出典：区分は長い入力の読み落としの文献 [2]、文字数はシネメモの処理記録 [1]。')

def f_schem():
    """模式図：ノード（アイコン＋名前）を矢印でつなぎ、処理の流れと分岐を示す"""
    W, Hh = 1750, 560
    def node(x, y, w, h, name, paths, main=False):
        bw, bc = (3, 'var(--main)') if main else (2, 'var(--line)')
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{bc}" stroke-width="{bw}"/>'
                f'<g transform="translate({x+w/2-29} {y+26}) scale(2.4)" fill="none" stroke="var(--main)" stroke-width="1.6" '
                f'stroke-linecap="round" stroke-linejoin="round">{paths}</g>'
                f'<text x="{x+w/2}" y="{y+h-26}" text-anchor="middle" font-size="32" font-weight="700" fill="var(--ink)">{name}</text>')
    def arr(x1, y1, x2, y2, label=''):
        s = (f'<path d="M{x1} {y1}L{x2-16} {y2}" stroke="var(--gray)" stroke-width="3"/>'
             f'<path d="M{x2} {y2}l-16-8v16z" fill="var(--gray)"/>')
        if label:
            s += f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-14}" text-anchor="middle" font-size="24" fill="var(--gray)">{label}</text>'
        return s
    g = (node(20, 180, 340, 200, '作品ページ', I_DB)
         + arr(360, 280, 500, 280, '取得')
         + node(500, 180, 340, 200, '本文の抽出', I_GEAR, main=True)
         + arr(840, 280, 940, 150) + arr(840, 280, 940, 410)
         + node(940, 50, 340, 200, 'あらすじ生成', I_CHART)
         + node(940, 310, 340, 200, 'タグ抽出', I_SEARCH)
         + arr(1280, 150, 1390, 255) + arr(1280, 410, 1390, 305)
         + node(1390, 180, 340, 200, '評価', I_DOC, main=True))
    return fig(3, 'シネメモの処理の流れ（本文を抽出した後、あらすじ生成とタグ抽出に分岐し、同じ基準で評価する）。', svg(W, Hh, g))

def f_gantt():
    """ガントチャート：月を横軸、作業の種類をレーンにし、完了・進行中・予定とマイルストーンを1つの図にまとめる"""
    W, Hh, L, R, T = 1680, 560, 300, 40, 70
    rows = [('文献調査', 0, 3, '完了'), ('手法の実装', 2, 6, '進行中'), ('評価実験', 5, 9, '予定'),
            ('論文執筆', 7, 11, '予定'), ('発表準備', 10, 12, '予定')]
    rh = (Hh - T - 60) / len(rows)
    cw = (W - L - R) / 12
    g = ''
    for m in range(13):
        x = L + cw * m
        g += f'<path d="M{x} {T}V{T+rh*len(rows)}" stroke="#C9CED6" stroke-width="1"/>'
        if m < 12:
            g += f'<text x="{x+cw/2}" y="{T-16}" text-anchor="middle" font-size="24" fill="var(--ink)">{(m+3)%12+1}</text>'
    g += f'<text x="{L-16}" y="{T-16}" text-anchor="end" font-size="24" fill="var(--ink)">月</text>'
    style = {'完了': 'fill="var(--main)"', '進行中': 'fill="var(--main)" opacity="0.45"', '予定': 'fill="#fff" stroke="var(--main)" stroke-width="2.5"'}
    for i, (name, a, b, st) in enumerate(rows):
        y = T + rh * i
        g += (f'<text x="{L-24}" y="{y+rh/2+10}" text-anchor="end" font-size="28" fill="var(--ink)">{name}</text>'
              f'<rect x="{L+cw*a+3}" y="{y+rh*0.22}" width="{cw*(b-a)-6}" height="{rh*0.56}" {style[st]}/>')
    g += (f'<path d="M{L+cw*6} {T-4}V{T+rh*len(rows)+10}" stroke="var(--acc)" stroke-width="3" stroke-dasharray="8 6"/>'
          f'<path d="M{L+cw*9} {T+rh*2.5-22}l22 22-22 22-22-22z" fill="var(--acc)"/>'
          f'<text x="{L+cw*9+34}" y="{T+rh*2.5+9}" font-size="24" font-weight="700" fill="var(--acct)">中間発表</text>')
    lg = (sw('var(--main)', '完了') + sw('var(--main)', '進行中', 'dim') + sw('var(--main)', '予定', 'open')
          + sw('var(--acc)', 'マイルストーン', 'diamond') + sw('var(--acc)', '現在', 'dash'))
    return fig(4, '作業の種類ごとの日程（横軸は月、帯の塗り分けは進捗の状態）。', svg(W, Hh, g), lg)

def f_bar():
    """同じ軸に並べた横棒。数値を大きな文字だけで置かず、比較の相手と同じ軸で示す"""
    W, Hh, L, R, T = 1680, 280, 300, 120, 20
    rows = [('手法A：既存の方法', 79.1, 'var(--main)', 'var(--main)'), ('手法B：提案する方法', 94.2, 'var(--acc)', 'var(--acct)')]
    bw = (W - L - R)
    g = f'<path d="M{L} {T}V{T+180}" stroke="var(--ink)" stroke-width="2.5"/>'
    for v in range(0, 101, 20):
        x = L + bw * v / 100
        g += (f'<path d="M{x} {T}V{T+180}" stroke="#C9CED6" stroke-width="1"/>'
              f'<text x="{x}" y="{T+214}" text-anchor="middle" font-size="24" fill="var(--ink)">{v}</text>')
    for i, (name, v, c, t) in enumerate(rows):
        y = T + 24 + i * 86
        g += (f'<text x="{L-24}" y="{y+40}" text-anchor="end" font-size="28" fill="var(--ink)">{name}</text>'
              f'<rect x="{L}" y="{y}" width="{bw*v/100}" height="56" fill="{c}" stroke="var(--bar-stroke, none)" stroke-width="2.5"/>'
              f'<text x="{L+bw*v/100+16}" y="{y+40}" font-size="28" font-weight="700" fill="{t}">{v} %</text>')
    g += f'<text x="{W-R}" y="{T+256}" text-anchor="end" font-size="24" fill="var(--ink)">タグの一致率 [%]</text>'
    return fig(5, '手法ごとのタグの一致率（同じ軸に並べて差を示す）。', svg(W, Hh, g), '', '出典：シネメモの評価データ [1]。')


# ---------- ページの型 ----------
def p_cover():
    return ('<div class="band dot"></div>'
            '<div class="rule"></div>'
            '<h1>発表の題目を<b>ここに置く</b><br>（2行までに収める）</h1>'
            '<p class="body" style="margin-top:24px">〇〇大学 大学院 〇〇研究科　〇〇研究室</p>'
            '<p class="body">氏名　／　2026年12月11日　／　中間発表</p>')

def p_toc():
    items = [('1', '基本の型', 3), ('2', '並べ方の型', 6), ('3', '図の型', 10), ('4', '参考文献', 14)]
    rows = ''.join(f'<p class="body" style="font-size:34px"><b>{n}</b>　{t}'
                   f'<span style="float:right;color:var(--gray)">{p}</span></p>' for n, t, p in items)
    return f'<div style="display:flex;flex-direction:column;gap:28px;margin-top:24px">{rows}</div>'

def p_question():
    return ('<p class="key">テンプレートを13種類の配色で用意すると、発表の分野に合わせて<b>配色を選ぶだけ</b>でスライドの様式がそろう。</p>'
            '<div class="row" style="margin-top:12px">'
            f'<div class="col" style="gap:16px">{ico(I_SEARCH, 56)}<h3>問い</h3>'
            '<p class="body">発表ごとに様式を作り直すと、文字サイズと配色がそろわない。どの型を用意すれば作り直しが不要になるか。</p></div>'
            f'<div class="col" style="gap:16px">{ico(I_DOC, 56)}<h3>答え</h3>'
            '<p class="body">ページの型14種と配色13種を1つの見本にまとめ、必要な section をコピーして使う。</p></div>'
            '</div>')

def p_problem():
    return ('<p class="key">現在、発表資料ごとに様式を作り直しているため、文字サイズと配色がそろわないという課題が生じている。</p>'
            '<div class="row" style="gap:0;align-items:stretch">'
            + ARROW.join(f'<div class="grp" style="flex:1"><div style="display:flex;align-items:center;gap:14px">{ico(i, 44)}'
                      f'<h3>{t}</h3></div><p class="body">{d}</p></div>'
                      for i, t, d in [(I_WARN, '課題', '見出しの大きさと配色が資料ごとに違い、読み手が同じ資料の続きだと分からない。'),
                                      (I_SEARCH, '原因', '原因は、様式を定めた元のファイルがなく、前の資料から部分的に写していることにある。'),
                                      (I_GEAR, '対策', 'ページの型と配色を1つの見本に集め、コピーして使う手順に変える。')])
            + '</div><p class="note">対策の効果は、次のページのまとめで数値とともに示す。</p>')

def p_conclusion():
    return ('<p class="key">ページの型14種・配色13種を見本にまとめ、<b>コピーして書き換える</b>手順にした。</p>'
            + B('<b>様式</b>：文字サイズ（本文30 px・見出し52 px）と余白を deck.css に固定した。',
                ('<b>配色</b>：主色と差し色の組を13種用意し、data-theme で切り替える。',
                 ['背景は白基調で固定し、主色25 %・差し色5 %の比に収める。',
                  'しきい値の色（危険・注意・安全）は意味に結びつくため配色を変えない。']),
                '<b>残る作業</b>：発表ごとに図の中身を入れ替える作業は手で行う。')
            + '<p class="note" style="margin-top:12px">次の作業：発表資料を作るときは build.py を deck/ にコピーし、PAGES を書き換える。</p>')

def p_fig1():
    return ('<p class="key">図は1ページに1つだけ置き、そのページに入る<b>最大の大きさ</b>にする。</p>' + f_line())

def p_compare():
    cols = [('手法A：既存の方法', I_CHART, ['入力：作品ページの全文をそのまま渡す。', '処理：1回の呼び出しであらすじとタグを作る。', '結果：タグの一致率は79 %で頭打ちになる。']),
            ('手法B：提案する方法', I_SEARCH, ['入力：本文だけを抽出して渡す。', '処理：あらすじとタグを別の呼び出しで作る。', '結果：タグの一致率は94 %まで上がる。'])]
    return ('<p class="key">左右に並べるときは、<b>同じ順番の項目</b>を同じ高さに置いて比べられるようにする。</p>'
            '<div class="row" style="flex:1;align-items:stretch">'
            + ''.join(f'<div class="col" style="gap:18px"><div style="display:flex;align-items:center;gap:14px">{ico(i, 48)}<h3>{t}</h3></div>'
                      + B(*xs) + '</div>' for t, i, xs in cols)
            + '</div>' + f_bar())

def p_table():
    head = ['条件', '作品数', 'タグの一致率 [%]', '処理時間 [s]']
    rows = [('条件A', '120', '94.2', '31'), ('条件B', '120', '79.1', '48'), ('条件C', '120', '90.4', '35')]
    tb = ('<table class="t"><tr>' + ''.join(f'<th class="l">{h}</th>' if i == 0 else f'<th>{h}</th>' for i, h in enumerate(head)) + '</tr>'
          + ''.join('<tr><td class="l">' + r[0] + '</td>' + ''.join(f'<td{" class=hl" if (r[0] == "条件A" and j == 1) else ""}>{v}</td>'
                                                                    for j, v in enumerate(r[1:])) + '</tr>' for r in rows)
          + '</table>')
    return ('<p class="key">表は<b>比べる列を1つ</b>に絞り、その列だけ差し色で示す。</p>'
            f'<div><p class="tcap">表1　条件ごとのタグの一致率と処理時間（評価した作品120本、2026年11月の評価 [1]）</p>{tb}</div>'
            '<p class="note">条件Aの一致率94.2 %は条件Bより15.1ポイント高く、処理時間も17 s短い。</p>')

def p_flow():
    steps = [('1　データ取得', '作品ページを1日1回取得する。', I_DB), ('2　前処理', '広告と目次を本文から除く。', I_GEAR),
             ('3　指標の計算', 'タグの一致率と処理時間を条件ごとに集計する。', I_CHART), ('4　評価', '条件間の差を検定で確かめる。', I_DOC)]
    body = ARROW.join(f'<div class="step"><div style="display:flex;align-items:center;gap:12px">{ico(i, 40)}'
                      f'<p class="sh">{t}</p></div><p class="sb">{d}</p></div>' for t, d, i in steps)
    return ('<p class="key">順番のある処理は、矢印でつないだ<b>図</b>にする。文章の羅列にしない。</p>'
            f'<div class="row" style="gap:0;align-items:stretch">{body}</div>'
            '<p class="note">各段の説明は1文に収め、長くなるときは図を分ける。</p>')

def p_refs():
    refs = ['[1] 著者名, "論文の題目," 学会誌名, vol. 12, no. 3, pp. 45–58, 2025.',
            '[2] 著者名, 書名, 第2版. 東京: 出版社, 2024, pp. 101–120.',
            '[3] A. Author and B. Author, "Title of the paper," in Proc. Conf. Name, 2026, pp. 1–10.',
            '[4] 機関名, "資料の題名," 2026. [Online]. Available: https://example.ac.jp/doc.pdf （2026年12月11日閲覧）']
    return ('<p class="note">参照は IEEE 形式の番号で本文中に示す。</p>'
            '<div class="refs">' + ''.join(f'<p class="ref">{r}</p>' for r in refs) + '</div>')

PAGES = [
    ('cover', None, None, None, p_cover),
    ('toc', None, '目次', None, p_toc),
    ('question', '1.1', '問いと答え', '1 基本の型', p_question),
    ('problem', '1.2', '課題・原因・対策', '1 基本の型', p_problem),
    ('conclusion', '1.3', 'まとめ', '1 基本の型', p_conclusion),
    ('fig1', '2.1', '図1枚（最大の大きさ）', '2 並べ方の型', p_fig1),
    ('compare', '2.2', '左右2分割の比較', '2 並べ方の型', p_compare),
    ('table', '2.3', '表', '2 並べ方の型', p_table),
    ('flow', '2.4', '手順', '2 並べ方の型', p_flow),
    ('line', '3.1', '系列の折れ線', '3 図の型', lambda: '<p class="key">系列は<b>色と記号</b>の2つで区別し、凡例は記号で示す。</p>' + f_line()),
    ('threshold', '3.2', 'しきい値の色分け', '3 図の型', lambda: '<p class="key">危険は赤、注意は黄、安全は青緑に固定し、<b>文字ラベル</b>も併記する。</p>' + f_threshold()),
    ('schem', '3.3', '模式図', '3 図の型', lambda: '<p class="key">処理の関係は、アイコン付きのノードを<b>矢印</b>でつないで示す。</p>' + f_schem()),
    ('gantt', '3.4', 'ガントチャート', '3 図の型', lambda: '<p class="key">日程は作業の種類をレーンにし、<b>進捗の状態</b>を塗りで分ける。</p>' + f_gantt()),
    ('refs', '4', '参考文献', '4 参考文献', p_refs),
]

def render(pid, cn, title, foot, fn):
    if pid == 'cover':
        return f'<section id="cover" class="cover">{fn()}</section>'
    h = f'<h2><span class="cn">{cn}</span>　{title}</h2>' if cn else f'<h2>{title}</h2>'
    ft = f'<p class="foot">{foot}</p>' if foot else ''
    return f'<section id="{pid}">{h}{fn()}{ft}<p class="pno"></p></section>'

DEFAULT_THEME = 'minipop'
OPTS = ''.join(f'<option value="{i}"{" selected" if i == DEFAULT_THEME else ""}>{n}</option>' for i, n, *_ in PALETTES)
HEAD = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>スライドのテンプレート見本</title>
<link href="vendor/noto-sans-jp/noto-sans-jp.css" rel="stylesheet">
<link rel="stylesheet" href="deck.css"><link rel="stylesheet" href="viewer.css">
<style>body{{padding-top:12px}}.deck{{counter-reset:page}}
{THEME_CSS}</style></head><body class="deckpage" data-theme="{DEFAULT_THEME}"><div class="deck">'''
TAIL = ('</div><select id="theme" onchange="document.body.dataset.theme=this.value" title="配色を切り替える">'
        + OPTS + '</select><script src="viewer.js"></script></body></html>')

def build():
    slides = [render(*p) for p in PAGES]
    return HEAD + ''.join(f'<div class="wrap">{s}</div>' for s in slides) + TAIL


if __name__ == '__main__':
    html = build()
    # 自己確認：配色10種・ページ14種がすべて出力に入っているか
    assert len(PALETTES) == 13 and len({p[0] for p in PALETTES}) == 13, '配色の id が重複している'
    assert html.count('<div class="wrap">') == len(PAGES) == 14, 'ページ数が合わない'
    for i, *_ in PALETTES:
        assert f'body[data-theme="{i}"]' in html and f'value="{i}"' in html, f'{i} の配色が出力に無い'
    assert all(f'図{n}' in html for n in (1, 2, 3, 4, 5)), '図の型が欠けている'
    open(f'{H}/index.html', 'w', encoding='utf-8').write(html)
    print(f'index.html を書き出した（{len(PAGES)} ページ・配色 {len(PALETTES)} 種）')
