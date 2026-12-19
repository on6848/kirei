"""カテゴリ 64：配置・最適化（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "配置・最適化"

ICONS = {
    # 並び順：左に番号 1・2・3、右に上下の矢印。並べ替える 1 本（黄の太い線）
    "rs_order_rank": ['N:<path d="M12 22 L16 18 V34 M11 44 C11 38 21 38 21 44 C21 48 11 52 11 58 H21 M11 68 H21 L15 74 C22 74 22 82 16 82 C14 82 12 81 11 79"/>']
                     + P.line([(34, 26), (72, 26)], r=5) + P.line([(38, 50), (72, 50)], w=5) + P.line([(34, 74), (72, 74)], r=5)
                     + P.arrow(86, 50, 86, 14) + P.arrow(86, 50, 86, 86),
    # Ordering：二つの時点（左右の列）で丸の並びが入れ替わる。追う 1 本の端点は黄
    "rs_ordering": P.line([(22, 22), (36, 22), (64, 50), (78, 50)], at="both", r=8)
                   + P.line([(22, 50), (36, 50), (64, 78), (78, 78)], at="both", r=8)
                   + P.line([(22, 78), (36, 78), (64, 22), (78, 22)], at="both", dot="Y", r=8),
    # Alignment：時点（目盛り）をまたいで水平につながる線（黄の太い線）と、もう 1 本の水平な線
    "rs_alignment": P.line([(20, 24), (92, 24)]) + P.line([(22, 52), (88, 52)], w=5)
                    + P.axis(8, 92, 82, 3) + [f'K:<circle cx="{x}" cy="{y}" r="3"/>' for x in (50, 71) for y in (24, 52)],
    # Compaction：上下の矢印で、線群（黄は帯の中の 1 本）の間隔を縮める
    "rs_compaction": P.line([(18, 34), (68, 34)], r=5) + P.line([(22, 50), (68, 50)], w=5) + P.line([(18, 66), (68, 66)], r=5)
                     + ['N:<path d="M76 30 H92 M76 70 H92"/>'] + P.arrow(84, 8, 84, 28) + P.arrow(84, 92, 84, 72),
    # 交差数最小化：交差する 2 本（交差点に黄の丸）から、矢印で平行な 2 本へ
    "rs_crossing_min": ['Y:<circle cx="29" cy="50" r="10"/>'] + P.line([(14, 18), (44, 82)]) + P.line([(14, 82), (44, 18)])
                       + P.arrow(48, 50, 62, 50) + P.line([(72, 24), (92, 24)]) + P.line([(72, 76), (92, 76)]),
    # 配置一貫性：変更前と変更後の図で、強調線（黄）が同じ高さを通る。ほかの線の位置は変わる
    "rs_layout_consistency": P.band(8, 12, 34, 76, "W", 5) + P.band(58, 12, 34, 76, "W", 5)
                             + P.line([(16, 26), (36, 26)], r=5) + P.line([(66, 74), (86, 74)], r=5)
                             + P.line([(20, 50), (37, 50)], w=5) + P.line([(70, 50), (87, 50)], w=5) + P.arrow(43, 50, 57, 50),
    # 相対順序の維持：3 本が並んだまま位置を変える（交差しない）。上の 1 本は黄
    "rs_relative_order": P.line([(19, 20), (36, 20), (64, 52), (88, 52)], w=5, at="both")
                         + P.line([(16, 40), (36, 40), (64, 70), (86, 70)], at="both")
                         + P.line([(16, 58), (36, 58), (64, 86), (86, 86)], at="both"),
    # 縦位置の維持：二つの時点（目盛り）の点が、同じ水平ガイドの上にある
    "rs_vertical_keep": ['N:<path d="M10 40 H90 M36 58 V70 M64 58 V70"/>', 'W:<circle cx="36" cy="40" r="11"/>', 'Y:<circle cx="64" cy="40" r="11"/>']
                        + P.axis(8, 92, 80, 2),
    # 間隔調整：2 本の線の間に両矢印。下の線は黄の太い線
    "rs_spacing": P.line([(16, 24), (90, 24)], r=7) + P.line([(18, 76), (90, 76)], w=5) + P.arrow(50, 50, 50, 32) + P.arrow(50, 50, 50, 68),
    # 制約条件：配置領域の枠と、右上の南京錠（黄）
    "rs_constraint": P.band(8, 24, 66, 64, "W", 5) + P.line([(20, 42), (60, 42)], r=5) + P.line([(20, 70), (60, 70)], r=5)
                     + ['N:<path d="M71 30 V22 A8 8 0 0 1 87 22 V30"/>', 'Y:<rect x="64" y="30" width="28" height="22" rx="3"/>', 'K:<circle cx="78" cy="41" r="3"/>'],
    # 重みα・λ：左にα とλ、右に二つのスライダー（黄と白のつまみ）
    "rs_weights": ['N:<path d="M33 18 C29 32 25 36 19 36 C14 36 11 32 11 27 C11 22 14 18 19 18 C25 18 29 30 33 37"/>',
                   'N:<path d="M12 58 C18 58 20 62 22 66 L31 84 M22 66 L12 84"/>',
                   'N:<path d="M44 27 H90 M44 71 H90"/>', 'Y:<rect x="56" y="18" width="13" height="18" rx="3"/>', 'W:<rect x="74" y="62" width="13" height="18" rx="3"/>'],
}

LABELS = {"rs_order_rank": "並び順", "rs_ordering": "Ordering", "rs_alignment": "Alignment", "rs_compaction": "Compaction",
          "rs_crossing_min": "交差数最小化", "rs_layout_consistency": "配置一貫性", "rs_relative_order": "相対順序の維持",
          "rs_vertical_keep": "縦位置の維持", "rs_spacing": "間隔調整", "rs_constraint": "制約条件", "rs_weights": "重みα・λ",
          "rs_tradeoff": "トレードオフ"}
# トレードオフは既存の scale（二つの皿に黄と白を載せた天秤）と同じモチーフなので別名にする
ALIASES = {"rs_tradeoff": "scale"}
