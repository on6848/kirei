"""カテゴリ 62：粒度・表示（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "粒度・表示"


def _boxes(x, ys, w, h, fill="W"):
    return sum((P.band(x, y, w, h, fill, 3) for y in ys), [])


ICONS = {
    # 地方：地図を大きな 3 区画に分け、1 区画（黄）を示す
    "rs_region_coarse": P.region(10, 12, 80, 76, 2, 1) + ['N:<path d="M50 50 H90"/>'],
    # 都道府県：地図を 3×3 の区画に分ける
    "rs_prefecture": P.region(10, 12, 80, 76, 3, 3, ((1, 1),)),
    # 市区町村：地図を 5×5 の細かい区画に分ける
    "rs_municipality": P.region(10, 12, 80, 76, 5, 5, ((2, 2),)),
    # 階層展開：1 つの枠（黄）が、矢印で 3 つの小枠へ分かれる
    "rs_drill_down": P.band(10, 32, 28, 36, "Y", 4) + P.arrow(40, 46, 60, 22) + P.arrow(40, 50, 60, 50) + P.arrow(40, 54, 60, 78)
                     + _boxes(66, (11, 41, 71), 24, 18),
    # 階層集約：3 つの小枠が、矢印で 1 つの枠（黄）へまとまる
    "rs_roll_up": _boxes(10, (11, 41, 71), 24, 18) + P.arrow(38, 22, 58, 46) + P.arrow(38, 50, 58, 50) + P.arrow(38, 78, 58, 54)
                  + P.band(62, 32, 28, 36, "Y", 4),
    # 地理表示：区画の地図の上を、地図に沿って曲がる太い人物線（黄）
    "rs_geo_view": P.region(8, 10, 84, 80, 3, 3, ()) + P.line([(21, 74), (36, 74), (64, 30), (84, 30)], w=5),
    # 時間表示：時間軸に沿って伸びる 2 本の人物線（1 本は黄の太線）
    "rs_time_view": P.line([(19, 30), (84, 30)], w=5) + P.line([(15, 56), (40, 56), (60, 46), (84, 46)]) + P.axis(8, 92, 80, 5),
    # 地理と時間の調整：上の地図と下の時間軸の間に、つまみ（黄）付きのスライダー
    "rs_geo_time_slider": P.region(10, 8, 80, 32, 4, 2, ((1, 0),)) + ['N:<path d="M12 58 H88"/>'] + P.band(52, 48, 12, 20, "Y", 3)
                          + P.axis(8, 92, 84, 5),
    # 対象の追跡：3 本の線のうち 1 本だけ黄の太線で、その上に虫眼鏡
    "rs_track_target": P.line([(15, 16), (88, 16)]) + P.line([(15, 86), (44, 86)]) + ['W:<circle cx="64" cy="54" r="18"/>']
                       + P.line([(19, 44), (32, 44), (52, 54), (90, 54)], w=5) + ['N:<circle cx="64" cy="54" r="18"/>', 'N:<path d="M77 67 L90 84"/>'],
}

LABELS = {"rs_region_coarse": "地方", "rs_prefecture": "都道府県", "rs_municipality": "市区町村", "rs_granularity": "粒度切替",
          "rs_drill_down": "階層展開", "rs_roll_up": "階層集約", "rs_geo_view": "地理表示", "rs_time_view": "時間表示",
          "rs_geo_time_slider": "地理と時間の調整", "rs_track_target": "対象の追跡"}
# 粒度切替は、既存の granularity（粗い格子と細かい格子）と同じモチーフなので別名にする
ALIASES = {"rs_granularity": "granularity"}
