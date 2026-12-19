"""カテゴリ 63：Storyline（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "Storyline"

ICONS = {
    # バンドリング：離れた 3 本が寄り、留め具（黄）で束になる
    "rs_bundling": P.line([(14, 16), (28, 16), (56, 38), (92, 38)]) + P.line([(14, 50), (92, 50)])
                   + P.line([(14, 84), (28, 84), (56, 62), (92, 62)]) + P.band(66, 26, 14, 48, "Y", 4),
    # 束の分離：留め具で束ねた 3 本から、上と下の線が離れる
    "rs_unbundling": P.line([(13, 32), (46, 32), (72, 14), (92, 14)], r=5) + P.line([(13, 50), (92, 50)], r=5)
                     + P.line([(13, 68), (46, 68), (72, 86), (92, 86)], r=5) + P.band(26, 20, 14, 60, "Y", 4),
    # 束の内部配置：束の枠（黄）の中に、等間隔の 3 本
    "rs_bundle_layout": P.band(8, 12, 84, 76, "Y", 6) + P.line([(22, 30), (78, 30)]) + P.line([(22, 50), (78, 50)]) + P.line([(22, 70), (78, 70)]),
    # 線の合流：離れた 2 本が近づき、同じ場所（黄の帯）で平行になる
    "rs_line_merge": P.band(54, 26, 30, 48) + P.line([(14, 16), (28, 16), (56, 42), (92, 42)]) + P.line([(14, 84), (28, 84), (56, 58), (92, 58)]),
    # 線の分岐：同じ場所（黄の帯）で平行だった 2 本が離れる
    "rs_line_split": P.band(8, 26, 36, 48) + P.line([(20, 42), (46, 42), (74, 16), (92, 16)], r=5) + P.line([(20, 58), (46, 58), (74, 84), (92, 84)], r=5),
    # 線の交差：細い線と太い線（黄）が上下を入れ替える
    "rs_line_cross": P.line([(14, 74), (32, 74), (68, 26), (92, 26)]) + P.line([(17, 26), (32, 26), (68, 74), (90, 74)], w=5),
    # 線の重なり：2 本が同じ高さに重なって 1 本に見える。重なった区間の上に警告
    "rs_line_overlap": P.line([(14, 34), (26, 34), (50, 64), (92, 64)]) + P.line([(14, 86), (26, 86), (50, 64), (92, 64)])
                       + ['Y:<path d="M70 10 L91 46 H49 Z"/>', 'N:<path d="M70 24 V33"/>', 'K:<circle cx="70" cy="40" r="3"/>'],
    # 背景帯：場所ごとの横の帯（黄と白）。1 本は上の帯にとどまり、1 本は下の帯から上の帯へ移る
    "rs_background_band": P.band(8, 10, 84, 36, "Y", 0) + P.band(8, 54, 84, 34, "W", 0)
                          + P.line([(18, 21), (84, 21)], r=5) + P.line([(18, 71), (38, 71), (62, 35), (84, 35)], r=5),
    # 注釈：人物線の上の点（黄）に付いた吹き出し
    "rs_annotation": P.bubble(22, 10, 68, 40, 56, 64) + ['N:<path d="M32 24 H80 M32 37 H64"/>'] + P.line([(14, 78), (92, 78)])
                     + ['Y:<circle cx="56" cy="78" r="7"/>'],
    # 凡例：枠の中に、線見本（人物線）と短いラベルが 3 行
    "rs_legend": P.band(8, 12, 84, 76, "W", 6) + P.line([(22, 30), (44, 30)], dot="Y", r=5) + P.line([(22, 50), (44, 50)], r=5)
                 + P.line([(22, 70), (44, 70)], r=5) + ['N:<path d="M56 30 H80 M56 50 H72 M56 70 H78"/>'],
}

LABELS = {"rs_storyline": "Storyline図", "rs_metro_map": "路線図", "rs_bundling": "バンドリング", "rs_unbundling": "束の分離",
          "rs_bundle_layout": "束の内部配置", "rs_line_merge": "線の合流", "rs_line_split": "線の分岐", "rs_line_cross": "線の交差",
          "rs_line_overlap": "線の重なり", "rs_background_band": "背景帯", "rs_annotation": "注釈", "rs_legend": "凡例"}
# Storyline図と路線図は、既存の storyline・metro_map（cat_20）と同じモチーフで、形の約束（丸い端点の線、場所は黄の帯）も満たすので別名にする
ALIASES = {"rs_storyline": "storyline", "rs_metro_map": "metro_map"}
