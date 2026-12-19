"""カテゴリ 65：指標（研究用。部品は rs_parts、形の約束は README）"""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "指標"


def _gear(cx, cy, r, n=8):
    """歯車の外形（歯 n 枚、外半径 r）。既存の gear と同じ作り方を小さくしたもの。"""
    pts = []
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4)
        rr = r if i % 4 in (0, 1) else r * 0.76
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


ICONS = {
    # 交差数：交差する 2 本の線、交差点を黄の丸で囲む。右に「#」
    "rs_crossing_count": ['Y:<circle cx="34" cy="50" r="11"/>'] + P.line([(16, 24), (52, 76)], r=5) + P.line([(16, 76), (52, 24)], r=5)
                         + ['N:<path d="M74 34 L70 66 M86 34 L82 66 M64 44 H91 M62 56 H89"/>'],
    # Kendall距離：二列の順位（四角）を結ぶ線。入れ替わった 2 組（黄）の線が交わる
    "rs_kendall": ['N:<path d="M28 21 H72 M28 50 C50 50 50 79 72 79 M28 79 C50 79 50 50 72 50"/>']
                  + [f'W:<rect x="{x}" y="{y - 8}" width="18" height="16" rx="2"/>' for x in (10, 72) for y in (21, 50, 79)]
                  + ['Y:<rect x="10" y="42" width="18" height="16" rx="2"/>', 'Y:<rect x="72" y="71" width="18" height="16" rx="2"/>'],
    # 重なりフレーム数：フィルムの 3 コマ。線が重なったコマ（中央）を黄にする
    "rs_overlap_frames": P.band(8, 16, 84, 68, "W", 4)
                         + [f'K:<circle cx="{x}" cy="{y}" r="3"/>' for x in range(16, 90, 12) for y in (24, 76)]
                         + P.band(14, 33, 22, 34, "W", 2) + P.band(39, 33, 22, 34, "Y", 2) + P.band(64, 33, 22, 34, "W", 2)
                         + ['N:<path d="M18 43 H32 M18 57 H32 M43 50 H57 M68 43 H82 M68 57 H82"/>'],
    # 線の曲がり：人物線の折れ曲がる点（黄の丸。線は白の太い線）を示す
    "rs_line_bends": P.line([(17, 76), (42, 76), (62, 28), (88, 28)], w=5, fill="W") + ['Y:<circle cx="42" cy="76" r="9"/>', 'Y:<circle cx="62" cy="28" r="9"/>'],
    # 使用面積：図のサムネイル（外接枠）と、縦横の寸法線
    "rs_area": P.thumb(26, 10, 66, 56) + ['N:<path d="M26 80 H92 M26 74 V86 M92 74 V86 M14 10 V66 M8 10 H20 M8 66 H20"/>'],
    # 計算時間：ストップウォッチ（白）と歯車（黄）
    "rs_compute_time": ['W:<rect x="34" y="10" width="14" height="9" rx="2"/>', 'W:<circle cx="41" cy="50" r="30"/>',
                        'N:<path d="M41 32 V50 L52 58"/>', 'K:<circle cx="41" cy="50" r="3"/>',
                        f'Y:<path d="{_gear(73, 72, 19)}"/>', 'W:<circle cx="73" cy="72" r="6"/>'],
}

LABELS = {"rs_crossing_count": "交差数", "rs_kendall": "Kendall距離", "rs_overlap_frames": "重なりフレーム数",
          "rs_line_bends": "線の曲がり", "rs_area": "使用面積", "rs_compute_time": "計算時間"}
ALIASES = {}
