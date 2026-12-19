"""カテゴリ 68：反復改善（研究用。部品は rs_parts、形の約束は README）"""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "反復改善"


def _pencil(x, y, s=1.0):
    """鉛筆（既存の pencil と同じ形）。(x, y) が芯の先、s=1 で幅・高さ 62。"""
    f = lambda px, py: f"{P._f(x + (px - 18) * s)} {P._f(y + (py - 82) * s)}"
    return [f'Y:<path d="M{f(26, 62)} L{f(68, 20)} L{f(80, 32)} L{f(38, 74)} Z"/>', f'W:<path d="M{f(18, 82)} L{f(26, 62)} L{f(38, 74)} Z"/>']


def _arc(cx, cy, r, a0, a1, head=7):
    """円弧の矢印：角度 a0 から a1（度、時計回り）へ。先端に矢じり。"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    t = math.radians(a1) + math.pi / 2  # 時計回りの接線
    wing = "".join(f" M{P._f(x1)} {P._f(y1)} L{P._f(x1 - head * math.cos(t + d))} {P._f(y1 - head * math.sin(t + d))}" for d in (0.7, -0.7))
    return [f'N:<path d="M{P._f(x0)} {P._f(y0)} A{P._f(r)} {P._f(r)} 0 0 1 {P._f(x1)} {P._f(y1)}{wing}"/>']


ICONS = {
    # 初期版：図のサムネイルと、線で描いた「v0」
    "rs_initial_version": P.thumb(8, 8, 84, 52) + ['N:<path d="M28 68 L38 90 L48 68"/>', 'N:<ellipse cx="64" cy="79" rx="8" ry="11"/>'],
    # 改善案：図（黄の帯なし）に鉛筆を重ねる
    "rs_revision_idea": P.thumb(8, 8, 72, 58, hi=False) + _pencil(44, 90, 0.72),
    # 評価実行：採点用紙と再生ボタン
    "rs_eval_run": P.sheet(10, 8, 54, 76, 3, (0,)) + ['W:<circle cx="68" cy="68" r="21"/>', 'Y:<path d="M62 57 L79 68 L62 79 Z"/>'],
    # 改善ループ：図（上）→採点用紙（右下）→鉛筆（左下）→図を、時計回りの円弧の矢印がつなぐ
    "rs_improve_loop": P.thumb(28, 8, 44, 32, 1) + P.sheet(64, 56, 28, 36, 1, (0,), ear=False) + _pencil(9, 91, 0.5)
                       + _arc(50, 54, 36, -40, 0) + _arc(50, 54, 36, 75, 112) + _arc(50, 54, 36, 190, 232),
    # 変更前後：左右に並ぶ二つの図（後の図だけ黄の帯）と、前から後への矢印
    "rs_before_after": P.thumb(8, 18, 36, 44, 2, hi=False) + P.thumb(56, 18, 36, 44, 2) + P.arrow(28, 80, 72, 80),
    # 差分強調：二つの図（後の図だけ黄の帯）で、変わった部分（右側）だけを点線の枠で囲む
    "rs_diff_highlight": P.thumb(8, 28, 34, 44, 2, hi=False) + P.thumb(54, 28, 34, 44, 2)
                         + ['N:<rect x="24" y="16" width="22" height="68" rx="4" stroke-dasharray="9 6"/>',
                            'N:<rect x="70" y="16" width="22" height="68" rx="4" stroke-dasharray="9 6"/>'],
    # 採用版：図と、チェック付きのしおり（黄）
    "rs_adopted_version": P.thumb(8, 24, 70, 60, hi=False) + ['Y:<path d="M60 8 H86 V54 L73 45 L60 54 Z"/>'] + P.check(73, 26, 0.6),
    # 最終確認用の設問：「?」の付いた設問用紙を南京錠で封じる
    "rs_sealed_question": P.sheet(12, 8, 56, 80, 0) + ['N:<path d="M29 32 C29 20 51 20 51 32 C51 42 40 41 40 52"/>', 'K:<circle cx="40" cy="62" r="3.5"/>']
                          + ['N:<path d="M64 60 V54 A10 10 0 0 1 84 54 V60"/>', 'Y:<rect x="56" y="60" width="36" height="30" rx="5"/>', 'K:<circle cx="74" cy="72" r="3.5"/>', 'N:<path d="M74 75 V82"/>'],
}

LABELS = {"rs_initial_version": "初期版", "rs_revision_idea": "改善案", "rs_eval_run": "評価実行", "rs_improve_loop": "改善ループ",
          "rs_before_after": "変更前後", "rs_diff_highlight": "差分強調", "rs_adopted_version": "採用版", "rs_sealed_question": "最終確認用の設問"}
ALIASES = {}
