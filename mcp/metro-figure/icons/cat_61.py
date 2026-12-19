"""カテゴリ 61：データ（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "データ"

ICONS = {
    # 人物・エンティティ：丸い始点から伸びる 1 本の太い線
    "rs_entity": P.line([(21, 66), (40, 66), (64, 34), (88, 34)], w=5),
    # 人物集合：丸い始点が 3 つ付いた線が、1 本の太い線（黄）にまとまる
    "rs_entity_group": P.line([(52, 50), (90, 50)], w=5, dot=None)
                       + P.line([(15, 18), (26, 18), (54, 46)]) + P.line([(15, 50), (54, 50)]) + P.line([(15, 82), (26, 82), (54, 54)]),
    # 地域：区画の地図の中で、隣り合う 3 区画（黄）を 1 つの地域としてまとめる
    "rs_region": P.region(10, 12, 80, 76, 3, 3, ((0, 0), (1, 0), (0, 1))),
    # 時間区間：時間軸の上に、両端の付いた横棒（黄）
    "rs_time_range": P.axis(8, 92, 72, 5) + P.band(28, 28, 44, 26, "Y", 3) + ['N:<path d="M28 20 V62 M72 20 V62"/>'],
    # 出来事：時間軸の上のひし形（黄）
    "rs_event": P.axis(8, 92, 62, 5) + ['Y:<path d="M50 34 L70 62 L50 90 L30 62 Z"/>'],
    # セッション（表形式データ：1 行が 人物×場所×開始〜終了）：見出し行が黄の表。各行に人物の端点（白丸）と、滞在の区間（黒の横棒）
    "rs_session": ['W:<rect x="10" y="14" width="80" height="72" rx="4"/>',
                   'Y:<path d="M10 32 V18 A4 4 0 0 1 14 14 H86 A4 4 0 0 1 90 18 V32 Z"/>',
                   'N:<path d="M10 50 H90 M10 68 H90 M34 14 V86"/>',
                   'W:<circle cx="22" cy="41" r="5"/>', 'W:<circle cx="22" cy="59" r="5"/>', 'W:<circle cx="22" cy="77" r="5"/>',
                   'K:<rect x="42" y="38" width="30" height="6" rx="3"/>', 'K:<rect x="54" y="56" width="30" height="6" rx="3"/>',
                   'K:<rect x="42" y="74" width="20" height="6" rx="3"/>'],
    # 同時滞在：同じピン（黄）の下に並ぶ 3 つの丸
    "rs_co_location": P.pin(50, 58) + ['W:<circle cx="22" cy="80" r="8"/>', 'W:<circle cx="50" cy="80" r="8"/>', 'W:<circle cx="78" cy="80" r="8"/>'],
    # 一緒に移動：平行な 2 本の人物線と、共通の矢印（黄）
    "rs_move_together": P.line([(15, 40), (60, 40)]) + P.line([(15, 60), (60, 60)])
                        + ['Y:<path d="M62 38 H72 V24 L92 50 L72 76 V62 H62 Z"/>'],
    # 移動履歴：3 つのピンを結ぶ経路
    "rs_move_history": ['N:<path d="M22 48 L52 88 L78 42"/>'] + P.pin(22, 48, 0.8, "W") + P.pin(52, 88, 0.8, "W") + P.pin(78, 42, 0.8),
    # 記録なし：時間軸の上で、太い人物線の途中に空白があり、空白の両端は白抜きの丸
    "rs_no_record": P.line([(15, 42), (40, 42)], w=6, r=7) + P.line([(64, 42), (92, 42)], w=6, dot=None)
                    + ['W:<circle cx="40" cy="42" r="6"/>', 'W:<circle cx="64" cy="42" r="6"/>'] + P.axis(8, 92, 74, 5),
}

LABELS = {"rs_entity": "人物・エンティティ", "rs_entity_group": "人物集合", "rs_place": "場所", "rs_region": "地域", "rs_time": "時間",
          "rs_time_range": "時間区間", "rs_event": "出来事", "rs_session": "セッション", "rs_co_location": "同時滞在",
          "rs_move_together": "一緒に移動", "rs_move_history": "移動履歴", "rs_no_record": "記録なし"}
# 場所はマップピン、時間は時計（形の約束で時計を使ってよいモチーフ）。既存の map_pin・clock と同じモチーフなので別名にする
ALIASES = {"rs_place": "map_pin", "rs_time": "clock"}
