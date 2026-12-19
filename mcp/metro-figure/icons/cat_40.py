"""カテゴリ 40：運用・再現性"""
import math

CATEGORY = "運用・再現性"


def _cube(x, y, w, h, d, f="W"):
    """正面 (x, y, w, h) と奥行き d の箱。モデルを表す（cat_14 の推論・モデル比較と同じ形）"""
    return [f'{f}:<path d="M{x} {y} L{x + d} {y - d} H{x + w + d} L{x + w} {y} Z"/>',
            f'{f}:<path d="M{x + w} {y} L{x + w + d} {y - d} V{y + h - d} L{x + w} {y + h} Z"/>',
            f'{f}:<rect x="{x}" y="{y}" width="{w}" height="{h}"/>']


def _cyl(cx, top, rx, ry, h, f="W", cap="Y"):
    """円柱（データ）。胴を f、上面を cap で塗る"""
    return [f'{f}:<path d="M{cx - rx} {top} V{top + h} A{rx} {ry} 0 0 0 {cx + rx} {top + h} V{top}"/>',
            f'{cap}:<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}"/>']


def _arc(cx, cy, r, t0, t1):
    """弧（角度が減る向き）。終点に線だけの矢じり（metro_icons._cycle と同じ作り）"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = P(t0), P(t1)
    a = math.radians(t1)
    dx, dy = math.sin(a), -math.cos(a)
    wing = " ".join(f"M{x1:.1f} {y1:.1f} l{(dx * math.cos(w) - dy * math.sin(w)) * 11:.1f} {(dx * math.sin(w) + dy * math.cos(w)) * 11:.1f}"
                    for w in (2.5, -2.5))
    return f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 0 {x1:.1f} {y1:.1f} {wing}"/>'


def _bell(c, h, w, base=84):
    """釣鐘形（中心 c、高さ h、半幅 w）を底辺で閉じたパス"""
    return f"M{c - w} {base} C{c - w * 0.45} {base} {c - w * 0.4} {base - h} {c} {base - h} C{c + w * 0.4} {base - h} {c + w * 0.45} {base} {c + w} {base} Z"


ICONS = {
    # 試行の記録表。各行の頭に実行の三角、いちばん良い試行の行を黄
    "ds_experiment_tracking": ['W:<rect x="10" y="12" width="80" height="76" rx="5"/>', 'N:<path d="M10 30 H90 M36 12 V88"/>',
                               'Y:<rect x="14" y="52" width="72" height="14" rx="2"/>',
                               'K:<path d="M20 36 L30 41 L20 46 Z"/>', 'K:<path d="M20 54 L30 59 L20 64 Z"/>', 'K:<path d="M20 72 L30 77 L20 82 Z"/>',
                               'N:<path d="M44 41 H66 M44 59 H78 M44 77 H60"/>'],
    # 円柱（データ）と、版の分岐線（線上の版を白、分かれた版を黄）
    "ds_data_versioning": _cyl(28, 30, 20, 8, 50) + ['N:<path d="M66 86 V14 M66 62 C66 48 84 50 84 36"/>',
                                                     'W:<circle cx="66" cy="80" r="7"/>', 'W:<circle cx="66" cy="50" r="7"/>',
                                                     'W:<circle cx="66" cy="20" r="7"/>', 'Y:<circle cx="84" cy="32" r="7"/>'],
    # 2 段の棚にモデル（箱）が並ぶ。1 つを黄
    "ds_model_registry": ['N:<path d="M10 8 V90 M90 8 V90"/>', 'W:<rect x="8" y="44" width="84" height="6" rx="2"/>',
                          'W:<rect x="8" y="84" width="84" height="6" rx="2"/>']
                         + _cube(16, 22, 20, 22, 6) + _cube(50, 22, 20, 22, 6, "Y") + _cube(16, 62, 20, 22, 6) + _cube(50, 62, 20, 22, 6),
    # モデル（箱）から線が伸び、先に接続端子（黄）
    "ds_inference_api": _cube(8, 40, 30, 32, 9) + ['N:<path d="M47 56 H56"/>', 'Y:<rect x="56" y="42" width="24" height="28" rx="5"/>',
                                                   'W:<rect x="80" y="47" width="10" height="6" rx="2"/>', 'W:<rect x="80" y="59" width="10" height="6" rx="2"/>'],
    # モデル（箱）と、それを見る目
    "ds_model_monitor": _cube(30, 54, 36, 34, 9) + ['W:<path d="M10 26 C26 4 66 4 82 26 C66 48 26 48 10 26 Z"/>',
                                                     'Y:<circle cx="46" cy="26" r="11"/>', 'K:<circle cx="46" cy="26" r="4"/>'],
    # 学習時の分布（白）と、右にずれた今の分布（黄）。上にずれの矢印
    "ds_data_drift": ['N:<path d="M8 86 H92"/>', f'W:<path d="{_bell(36, 46, 28)}"/>', f'Y:<path d="{_bell(64, 46, 28)}"/>',
                      'N:<path d="M36 18 H62 M56 12 L62 18 L56 24"/>'],
    # モデル（箱）を囲む循環矢印
    "ds_retrain": [_arc(50, 50, 38, -20, -160), _arc(50, 50, 38, 160, 20)] + _cube(33, 41, 28, 26, 8, "Y"),
    # 2 回の実行（黄の三角）が同じ結果（同じ棒の箱）を出す。間に＝
    "ds_reproducibility": ['Y:<path d="M15 8 L31 18 L15 28 Z"/>', 'Y:<path d="M69 8 L85 18 L69 28 Z"/>',
                           'W:<rect x="8" y="36" width="30" height="50" rx="4"/>', 'W:<rect x="62" y="36" width="30" height="50" rx="4"/>',
                           'N:<path d="M15 78 V60 M23 78 V48 M31 78 V66 M69 78 V60 M77 78 V48 M85 78 V66 M47 56 H56 M47 66 H56"/>'],
    # 2 つの出所（円柱）から処理（歯車の代わりの箱）を経て、結果（黄の文書）までの経路
    "ds_lineage": _cyl(20, 14, 12, 5, 20, "W", "W") + _cyl(20, 64, 12, 5, 20, "W", "W")
                  + ['N:<path d="M32 26 C42 26 40 50 48 50 M32 76 C42 76 40 50 48 50 M66 50 H70"/>',
                     'W:<rect x="44" y="40" width="22" height="20" rx="4"/>',
                     'Y:<path d="M70 32 H84 L92 40 V68 H70 Z"/>', 'N:<path d="M75 46 H86 M75 54 H86"/>'],
}

LABELS = {"ds_pipeline": "分析パイプライン", "ds_experiment_tracking": "実験管理", "ds_data_versioning": "データバージョン管理",
          "ds_model_registry": "モデルレジストリ", "ds_inference_api": "推論API", "ds_model_monitor": "モデル監視", "ds_data_drift": "データドリフト",
          "ds_retrain": "再学習", "ds_reproducibility": "再現可能性", "ds_lineage": "データリネージ"}
ALIASES = {"ds_pipeline": "workflow"}  # 連結した処理箱は既存の workflow と同じモチーフ
