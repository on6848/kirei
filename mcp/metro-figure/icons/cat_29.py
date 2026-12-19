"""カテゴリ 29：確率・推測統計"""
import math

CATEGORY = "確率・推測統計"
BASE = 84  # 分布の曲線の底（横軸）の高さ


def _gy(x, cx, s, h):
    return BASE - h * math.exp(-((x - cx) / s) ** 2 / 2)


def _bell(cx, s, h, x0=8, x1=92):
    """正規分布の曲線を x0〜x1 で折れ線にし、横軸まで閉じた形（x0・x1 を変えると裾の部分だけになる）"""
    xs = [x0 + (x1 - x0) * i / 40 for i in range(41)]
    return "M" + " L".join(f"{x:.1f} {_gy(x, cx, s, h):.1f}" for x in xs) + f" L{x1:.1f} {BASE} L{x0:.1f} {BASE} Z"


def _ring(r, cx=50, cy=50):
    """円（半径 r）の 2 本の弧と線の矢じり（metro_icons._cycle と同じ描き方で半径だけ変える）"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    out = []
    for t0, t1 in ((-15, -165), (165, 15)):
        (x0, y0), (x1, y1) = P(t0), P(t1)
        a1 = math.radians(t1)
        dx, dy = math.sin(a1), -math.cos(a1)
        wing = []
        for a in (2.5, -2.5):
            wx, wy = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
            wing.append(f"M{x1:.1f} {y1:.1f} l{wx * 11:.1f} {wy * 11:.1f}")
        out.append(f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 0 {x1:.1f} {y1:.1f} {" ".join(wing)}"/>')
    return out


ICONS = {
    # サイコロ（目は 3 つ）と、右下の ％（2 つの黄の丸と斜線）
    "ds_probability": ['W:<rect x="8" y="8" width="54" height="54" rx="9"/>',
                       'K:<circle cx="22" cy="22" r="5"/>', 'K:<circle cx="35" cy="35" r="5"/>', 'K:<circle cx="48" cy="48" r="5"/>',
                       'N:<path d="M62 92 L90 60"/>', 'Y:<circle cx="67" cy="70" r="7"/>', 'Y:<circle cx="85" cy="84" r="7"/>'],
    # 条件付き確率 P(A|B)：条件の B（白）だけを塗り、A は輪郭だけ、A∩B を黄。両方を白で塗る集合（set_venn）と区別する
    "ds_conditional_prob": ['W:<circle cx="64" cy="50" r="27"/>', 'N:<circle cx="36" cy="50" r="27"/>',
                            'Y:<path d="M50 26.9 A27 27 0 0 1 50 73.1 A27 27 0 0 1 50 26.9 Z"/>'],
    # 事前分布（低く広い白）から事後分布（高く細い黄）への矢印
    "ds_bayes_update": ['N:<path d="M8 88 H92"/>', 'W:<path d="' + _bell(30, 13, 30, 8, 62) + '"/>',
                        'Y:<path d="' + _bell(72, 6, 66, 52, 92) + '"/>',
                        'N:<path d="M18 42 C20 24 34 18 50 22 M50 22 l-10 -6 M50 22 l-6 9"/>'],
    # 分布の右の裾（黄）と境界の縦線、左上に線で描いた p
    "ds_p_value": ['N:<path d="M8 88 H92"/>', 'W:<path d="' + _bell(50, 14, 62) + '"/>',
                   'Y:<path d="' + _bell(50, 14, 62, 64, 92) + '"/>', 'N:<path d="M64 84 V12"/>',
                   'N:<path d="M12 12 V50"/>', 'N:<circle cx="22" cy="23" r="10"/>'],
    # 2 群の分布と、中心どうしを結ぶ両向きの矢印（黄）
    "ds_effect_size": ['N:<path d="M8 88 H92"/>', 'W:<path d="' + _bell(32, 11, 44) + '"/>', 'W:<path d="' + _bell(68, 11, 44) + '"/>',
                       'N:<path d="M32 84 V40 M68 84 V40"/>',
                       'Y:<path d="M32 22 L44 12 V18 H56 V12 L68 22 L56 32 V26 H44 V32 Z"/>'],
    # 点を入れた円（標本）と、そのまわりを回る矢印（復元抽出の繰り返し）
    "ds_bootstrap": _ring(38) + ['W:<circle cx="50" cy="50" r="22"/>',
                                 'K:<circle cx="42" cy="40" r="4"/>', 'K:<circle cx="58" cy="42" r="4"/>', 'K:<circle cx="40" cy="58" r="4"/>',
                                 'Y:<circle cx="57" cy="58" r="7"/>'],
    # 帰無仮説の分布と対立仮説の分布。境界の縦線より右の対立仮説の面積（検出力）を黄
    "ds_power": ['N:<path d="M8 88 H92"/>', 'W:<path d="' + _bell(34, 12, 58) + '"/>', 'W:<path d="' + _bell(66, 12, 58) + '"/>',
                 'Y:<path d="' + _bell(66, 12, 58, 52, 92) + '"/>', 'N:<path d="M52 84 V14"/>'],
}
LABELS = {"ds_probability": "確率", "ds_probability_dist": "確率分布", "ds_conditional_prob": "条件付き確率", "ds_bayes_update": "ベイズ更新",
          "ds_confidence_interval": "信頼区間", "ds_hypothesis_test": "仮説検定", "ds_p_value": "p値", "ds_effect_size": "効果量",
          "ds_bootstrap": "ブートストラップ", "ds_power": "検出力"}
# 確率分布〈曲線下の塗りつぶし〉は正規分布、信頼区間と仮説検定は統計・分析（cat_12）の形と同じ
ALIASES = {"ds_probability_dist": "normal_dist", "ds_confidence_interval": "confidence_interval", "ds_hypothesis_test": "hypothesis_test"}
