"""カテゴリ 14：AI・機械学習"""
import math
import re

CATEGORY = "AI・機械学習"
BRAIN = "M50 18 C36 10 18 20 22 36 C10 42 10 62 22 68 C22 84 42 90 50 80 C58 90 78 84 78 68 C90 62 90 42 78 36 C82 20 64 10 50 18 Z"  # 既存の brain と同じ輪郭


def _fit(d, s, t):
    """絶対座標だけのパスを s 倍して t ずらす（x と y に同じ変換をかけるので V・H にも使える）"""
    return re.sub(r"-?\d+(?:\.\d+)?", lambda m: f"{float(m.group()) * s + t:.1f}", d)


def _gear(cx, cy, ro, ri, hole, n=8):
    pts = []
    for i in range(n * 4):
        a = math.pi * 2 * i / (n * 4)
        r = ro if (i % 4) in (0, 1) else ri
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return [f'Y:<path d="M{" L".join(pts)} Z"/>', f'W:<circle cx="{cx}" cy="{cy}" r="{hole}"/>']


def _cube(x, y, w, h, d, f="W"):
    """正面 (x, y, w, h) と奥行き d の箱。モデルを表す（推論・モデル比較で共通）"""
    return [f'{f}:<path d="M{x} {y} L{x + d} {y - d} H{x + w + d} L{x + w} {y} Z"/>',
            f'{f}:<path d="M{x + w} {y} L{x + w + d} {y - d} V{y + h - d} L{x + w} {y + h} Z"/>',
            f'{f}:<rect x="{x}" y="{y}" width="{w}" height="{h}"/>']


ICONS = {
    "ai_brain": [f'W:<path d="{BRAIN}"/>',
                 'N:<path d="M50 18 V80 M50 38 H40 L34 32 M50 54 H32 M50 68 H42 L37 73 M50 38 H60 L66 32 M50 54 H68 M50 68 H58 L63 73"/>',
                 'K:<circle cx="34" cy="32" r="3.5"/>', 'Y:<circle cx="31" cy="54" r="5"/>', 'K:<circle cx="37" cy="73" r="3.5"/>',
                 'K:<circle cx="66" cy="32" r="3.5"/>', 'Y:<circle cx="69" cy="54" r="5"/>', 'K:<circle cx="63" cy="73" r="3.5"/>'],
    "ml_training": [f'W:<path d="{_fit(BRAIN, 0.72, 0)}"/>', f'N:<path d="{_fit("M50 18 V80 M30 44 C38 42 41 50 35 57", 0.72, 0)}"/>']
                   + _gear(66, 66, 25, 18, 8),
    "inference": _cube(8, 38, 32, 32, 9) + ['N:<path d="M48 54 H69 M61 46 L69 54 L61 62"/>', 'Y:<circle cx="81" cy="54" r="11"/>'],
    "classification": ['N:<path d="M36 27 L72 60 M64 27 L28 60"/>', 'Y:<circle cx="36" cy="20" r="8"/>', 'W:<circle cx="64" cy="20" r="8"/>',
                       'W:<rect x="10" y="60" width="34" height="28" rx="3"/>', 'Y:<rect x="56" y="60" width="34" height="28" rx="3"/>'],
    "clustering": ['W:<circle cx="28" cy="30" r="19"/>', 'Y:<circle cx="72" cy="36" r="17"/>', 'W:<circle cx="48" cy="74" r="16"/>',
                   'K:<circle cx="22" cy="26" r="3.5"/>', 'K:<circle cx="34" cy="28" r="3.5"/>', 'K:<circle cx="27" cy="38" r="3.5"/>',
                   'K:<circle cx="66" cy="34" r="3.5"/>', 'K:<circle cx="78" cy="32" r="3.5"/>', 'K:<circle cx="73" cy="43" r="3.5"/>',
                   'K:<circle cx="42" cy="72" r="3.5"/>', 'K:<circle cx="54" cy="70" r="3.5"/>', 'K:<circle cx="48" cy="80" r="3.5"/>'],
    "generative_ai": ['W:<path d="M10 22 H82 V70 H44 L26 86 V70 H10 Z"/>',
                      'Y:<path d="M46 28 C48 40 50 44 62 46 C50 48 48 52 46 64 C44 52 42 48 30 46 C42 44 44 40 46 28 Z"/>',
                      'Y:<path d="M80 8 C81 14 82 15 88 16 C82 17 81 18 80 24 C79 18 78 17 72 16 C78 15 79 14 80 8 Z"/>'],
    "chatbot": ['N:<path d="M33 44 V36"/>', 'K:<circle cx="33" cy="33" r="3.5"/>', 'W:<rect x="10" y="44" width="46" height="40" rx="8"/>',
                'Y:<circle cx="24" cy="62" r="5"/>', 'Y:<circle cx="42" cy="62" r="5"/>', 'N:<path d="M26 74 H40"/>',
                'W:<path d="M54 12 H90 V40 H74 L64 50 V40 H54 Z"/>', 'K:<circle cx="64" cy="26" r="3"/>', 'K:<circle cx="72" cy="26" r="3"/>',
                'K:<circle cx="80" cy="26" r="3"/>'],
    "embedding": ['N:<path d="M30 68 V12 M24 20 L30 12 L36 20 M30 68 H90 M82 62 L90 68 L82 74 M30 68 L12 86"/>',
                  'N:<path d="M30 68 L73 30"/>', 'W:<circle cx="46" cy="32" r="6"/>', 'W:<circle cx="62" cy="58" r="6"/>',
                  'W:<circle cx="80" cy="50" r="6"/>', 'W:<circle cx="50" cy="80" r="6"/>', 'Y:<circle cx="79" cy="25" r="8"/>'],
    "model_compare": ['W:<rect x="8" y="60" width="84" height="7" rx="2"/>', 'Y:<path d="M50 67 L64 88 H36 Z"/>']
                     + _cube(12, 34, 24, 26, 8) + _cube(58, 34, 24, 26, 8),
}
LABELS = {"ai_brain": "AI", "neural_net": "ニューラルネットワーク", "ml_training": "学習", "inference": "推論", "classification": "分類",
          "clustering": "クラスタリング", "generative_ai": "生成AI", "chatbot": "チャットボット", "embedding": "埋め込み", "model_compare": "モデル比較"}
ALIASES = {"neural_net": "network"}
