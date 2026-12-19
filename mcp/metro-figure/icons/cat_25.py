"""カテゴリ 25：クリーニング・前処理"""
import math

CATEGORY = "クリーニング・前処理"


def _wrench(x0, y0, x1, y1, r=12, w=10):
    """スパナ：柄（白）と口の開いた頭（黄）。頭の中心 (x0, y0)、柄の端 (x1, y1)。cat_06 と同じ形。"""
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    P = lambda s, t: f"{x0 + ux * s + vx * t:.1f} {y0 + uy * s + vy * t:.1f}"
    L = math.hypot(x1 - x0, y1 - y0)
    handle = f'W:<path d="M{P(r - 3, -w / 2)} L{P(L, -w / 2)} L{P(L, w / 2)} L{P(r - 3, w / 2)} Z"/>'
    g = 4.5
    t0 = math.asin(g / r)
    pts = [P(-r * math.cos(t), r * math.sin(t)) for t in [t0 + (2 * math.pi - 2 * t0) * i / 24 for i in range(25)]]
    head = f'Y:<path d="M{P(-r * math.cos(t0) + 7, g)} L{" L".join(pts)} L{P(-r * math.cos(t0) + 7, -g)} Z"/>'
    return [handle, head]


def _impute():
    """3×3 の格子。右上の穴に黄の四角が上から入る"""
    out = []
    for r in range(3):
        for c in range(3):
            x, y = 14 + 24 * c, 28 + 22 * r
            out.append(f'{"Y" if (r, c) == (0, 2) else "W"}:<rect x="{x}" y="{y}" width="18" height="16" rx="2"/>')
    return out + ['N:<path d="M71 8 V21 M65 15 L71 21 L77 15"/>']


ICONS = {
    # 欠損値補完：格子の穴に入る四角
    "ds_impute": _impute(),
    # 重複除去：同じ二つの行から一つの行へ
    "ds_dedup": ['W:<rect x="10" y="10" width="80" height="16" rx="2"/>', 'W:<rect x="10" y="32" width="80" height="16" rx="2"/>',
                 'N:<path d="M37 10 V26 M63 10 V26 M37 32 V48 M63 32 V48"/>',
                 'N:<path d="M50 53 V66 M44 60 L50 66 L56 60"/>',
                 'Y:<rect x="10" y="72" width="80" height="16" rx="2"/>', 'N:<path d="M37 72 V88 M63 72 V88"/>'],
    # 外れ値処理：点群と離れた点、スパナ
    "ds_outlier_fix": ['W:<circle cx="30" cy="58" r="22"/>',
                       'K:<circle cx="22" cy="50" r="4"/>', 'K:<circle cx="36" cy="46" r="4"/>', 'K:<circle cx="28" cy="66" r="4"/>',
                       'K:<circle cx="40" cy="60" r="4"/>',
                       'Y:<circle cx="74" cy="20" r="9"/>'] + _wrench(72, 60, 89, 87),
    # 型変換：A の箱から 1 の箱へ
    "ds_type_convert": ['W:<rect x="8" y="24" width="32" height="52" rx="4"/>', 'N:<path d="M14 66 L24 34 L34 66 M18 55 H30"/>',
                        'N:<path d="M44 50 H56 M50 44 L56 50 L50 56"/>',
                        'Y:<rect x="60" y="24" width="32" height="52" rx="4"/>', 'N:<path d="M70 41 L78 34 V66 M70 66 H86"/>'],
    # 正規化：長さの違う棒を、同じ尺度（上下の線の間）に収める
    "ds_normalize": ['W:<rect x="10" y="12" width="11" height="76" rx="1"/>', 'W:<rect x="27" y="66" width="11" height="22" rx="1"/>',
                     'N:<path d="M43 52 H55 M50 47 L55 52 L50 57"/>',
                     'W:<rect x="60" y="28" width="32" height="54" rx="2"/>',
                     'Y:<rect x="65" y="28" width="11" height="54"/>', 'W:<rect x="81" y="66" width="7" height="16"/>'],
    # 標準化：中心を 0 に置いた分布
    "ds_standardize": ['W:<path d="M8 58 C26 58 34 10 50 10 C66 10 74 58 92 58 Z"/>', 'N:<path d="M50 10 V58 M8 58 H92"/>',
                       'Y:<ellipse cx="50" cy="77" rx="10" ry="13"/>', 'W:<ellipse cx="50" cy="77" rx="3.5" ry="6.5"/>'],
    # ノイズ除去：ぎざぎざの波形がフィルターを通って滑らかな波になる
    "ds_denoise": ['N:<path d="M8 50 L12 36 L16 62 L20 40 L24 66 L28 34 L32 58 L36 44 L40 50"/>',
                   'Y:<rect x="42" y="14" width="16" height="72" rx="3"/>', 'N:<path d="M42 32 H58 M42 50 H58 M42 68 H58"/>',
                   'N:<path d="M60 50 Q68 26 76 50 T92 50"/>'],
    # データ抽出：表の一部（2×2）を取り出して強調
    "ds_extract": ['W:<rect x="8" y="8" width="60" height="60" rx="3"/>', 'N:<path d="M8 28 H68 M8 48 H68 M28 8 V68 M48 8 V68"/>',
                   'Y:<rect x="48" y="48" width="40" height="40" rx="3"/>', 'N:<path d="M48 68 H88 M68 48 V88"/>'],
    # 縦横変換：縦長の表が直角の矢印で横長の表になる
    "ds_pivot": ['W:<rect x="10" y="30" width="20" height="60" rx="2"/>', 'N:<path d="M10 45 H30 M10 60 H30 M10 75 H30"/>',
                 'Y:<rect x="32" y="10" width="60" height="20" rx="2"/>', 'N:<path d="M47 10 V30 M62 10 V30 M77 10 V30"/>',
                 'N:<path d="M38 74 H72 V40 M66 46 L72 40 L78 46"/>'],
}
LABELS = {"ds_impute": "欠損値補完", "ds_dedup": "重複除去", "ds_outlier_fix": "外れ値処理", "ds_type_convert": "型変換",
          "ds_normalize": "正規化", "ds_standardize": "標準化", "ds_denoise": "ノイズ除去", "ds_extract": "データ抽出",
          "ds_data_merge": "データ結合", "ds_pivot": "縦横変換"}
ALIASES = {"ds_data_merge": "data_join"}
