"""カテゴリ 23：データの確認"""
CATEGORY = "データの確認"


def _glyph(ch, cx, cy, s=1.0):
    """表の番号や型の記号を線で描く（<text> は使えないため）。高さ約 14×s。"""
    p = {"1": [(-3, -5), (1, -7), (1, 7)],
         "7": [(-4, -7), (4, -7), (-1, 7)]}
    if ch in p:
        d = "M" + " L".join(f"{cx + x * s:.1f} {cy + y * s:.1f}" for x, y in p[ch])
    elif ch == "2":
        d = (f"M{cx - 4 * s:.1f} {cy - 3 * s:.1f} C{cx - 4 * s:.1f} {cy - 9 * s:.1f} {cx + 5 * s:.1f} {cy - 9 * s:.1f} {cx + 4 * s:.1f} {cy - 2 * s:.1f}"
             f" L{cx - 4 * s:.1f} {cy + 7 * s:.1f} H{cx + 5 * s:.1f}")
    elif ch == "3":
        d = (f"M{cx - 4 * s:.1f} {cy - 7 * s:.1f} H{cx + 4 * s:.1f} L{cx:.1f} {cy - 1 * s:.1f}"
             f" C{cx + 6 * s:.1f} {cy - 1 * s:.1f} {cx + 6 * s:.1f} {cy + 7 * s:.1f} {cx:.1f} {cy + 7 * s:.1f} C{cx - 2 * s:.1f} {cy + 7 * s:.1f} {cx - 4 * s:.1f} {cy + 6 * s:.1f} {cx - 4 * s:.1f} {cy + 5 * s:.1f}")
    elif ch == "A":
        d = f"M{cx - 6 * s:.1f} {cy + 7 * s:.1f} L{cx:.1f} {cy - 7 * s:.1f} L{cx + 6 * s:.1f} {cy + 7 * s:.1f} M{cx - 3.4 * s:.1f} {cy + 1.5 * s:.1f} H{cx + 3.4 * s:.1f}"
    elif ch == "#":
        d = (f"M{cx - 2 * s:.1f} {cy - 7 * s:.1f} L{cx - 4 * s:.1f} {cy + 7 * s:.1f} M{cx + 4 * s:.1f} {cy - 7 * s:.1f} L{cx + 2 * s:.1f} {cy + 7 * s:.1f}"
             f" M{cx - 7 * s:.1f} {cy - 2.5 * s:.1f} H{cx + 7 * s:.1f} M{cx - 7 * s:.1f} {cy + 2.5 * s:.1f} H{cx + 7 * s:.1f}")
    return f'N:<path d="{d}"/>'


ICONS = {
    # データプレビュー：表の右下に目
    "ds_preview": ['W:<rect x="8" y="10" width="66" height="60" rx="4"/>',
                   'N:<path d="M8 25 H74 M8 40 H74 M8 55 H74 M30 10 V70 M52 10 V70"/>',
                   'W:<path d="M38 72 C50 54 80 54 92 72 C80 90 50 90 38 72 Z"/>', 'Y:<circle cx="65" cy="72" r="10"/>',
                   'K:<circle cx="65" cy="72" r="4"/>'],
    # スキーマ確認：列名（左の線）と型（右の記号）の一覧。見出しは黄
    "ds_schema": ['W:<rect x="14" y="10" width="72" height="80" rx="4"/>',
                  'Y:<path d="M14 28 V14 A4 4 0 0 1 18 10 H82 A4 4 0 0 1 86 14 V28 Z"/>',
                  'N:<path d="M14 49 H86 M14 69 H86 M60 28 V90 M24 39 H48 M24 59 H44 M24 79 H50"/>',
                  'K:<circle cx="73" cy="39" r="4.5"/>', 'K:<rect x="68.5" y="54.5" width="9" height="9"/>',
                  'K:<path d="M73 74 L78 84 H68 Z"/>'],
    # データ型：数値（#）、文字（A）、日時（時計）
    "ds_data_type": ['W:<rect x="8" y="10" width="38" height="38" rx="5"/>', _glyph("#", 27, 29, 1.3),
                     'Y:<rect x="54" y="10" width="38" height="38" rx="5"/>', _glyph("A", 73, 29, 1.3),
                     'W:<circle cx="50" cy="72" r="18"/>', 'N:<path d="M50 61 V72 L58 77"/>'],
    # 行数：表の左側に黄の番号の帯（1・2・3）
    "ds_row_count": ['Y:<rect x="8" y="30" width="22" height="58" rx="3"/>',
                     'W:<rect x="30" y="12" width="60" height="76" rx="3"/>',
                     'N:<path d="M30 30 H90 M30 49 H90 M30 68 H90 M50 12 V88 M70 12 V88"/>',
                     _glyph("1", 19, 40), _glyph("2", 19, 59), _glyph("3", 19, 78)],
    # 列数：表の上側に黄の番号の帯（1・2・3）
    "ds_col_count": ['Y:<rect x="30" y="8" width="58" height="22" rx="3"/>',
                     'W:<rect x="12" y="30" width="76" height="60" rx="3"/>',
                     'N:<path d="M30 30 V90 M49 30 V90 M68 30 V90 M12 50 H88 M12 70 H88"/>',
                     _glyph("1", 40, 19), _glyph("2", 59, 19), _glyph("3", 78, 19)],
    # 要約統計：表と黄の Σ
    "ds_summary_stats": ['W:<rect x="8" y="10" width="46" height="58" rx="4"/>',
                         'N:<path d="M8 24.5 H54 M8 39 H54 M8 53.5 H54 M23 10 V68 M38 10 V68"/>',
                         'Y:<path d="M20 12 H80 V32 H67 V25 H43 L62 50 L43 75 H67 V68 H80 V88 H20 V80 L42 50 L20 20 Z" '
                         'transform="translate(52 38) scale(0.66) translate(-20 -12)"/>'],
    # 値の頻度：縦軸の左に値の種類（形の違う点）、右に横棒。最も多い値を黄
    "ds_value_counts": ['N:<path d="M28 10 V90"/>',
                        'K:<circle cx="15" cy="22" r="5"/>', 'Y:<rect x="28" y="14" width="62" height="16" rx="2"/>',
                        'K:<rect x="10" y="45" width="10" height="10"/>', 'W:<rect x="28" y="42" width="42" height="16" rx="2"/>',
                        'K:<path d="M15 72 L21 83 H9 Z"/>', 'W:<rect x="28" y="70" width="22" height="16" rx="2"/>'],
    # ユニーク値：波括弧の中に形の違う点
    "ds_unique_values": ['N:<path d="M18 12 C8 12 14 50 6 50 C14 50 8 88 18 88 M82 12 C92 12 86 50 94 50 C86 50 92 88 82 88"/>',
                         'Y:<circle cx="36" cy="34" r="12"/>', 'W:<rect x="53" y="22" width="24" height="24" rx="2"/>',
                         'W:<path d="M36 54 L49 78 H23 Z"/>', 'W:<path d="M65 52 L78 66 L65 80 L52 66 Z"/>'],
    # 値域：数直線の上に最小から最大までの黄の帯と両端の縦線
    "ds_value_range": ['N:<path d="M8 76 H92 M20 76 V70 M50 76 V70 M80 76 V70"/>',
                       'Y:<rect x="22" y="36" width="56" height="20" rx="3"/>',
                       'W:<rect x="12" y="22" width="10" height="48" rx="3"/>', 'W:<rect x="78" y="22" width="10" height="48" rx="3"/>'],
    # データ容量：円柱の中に黄の量、右に目盛り
    "ds_data_volume": ['W:<path d="M14 22 V78 A28 9 0 0 0 70 78 V22"/>',
                       'Y:<path d="M14 50 A28 9 0 0 0 70 50 V78 A28 9 0 0 1 14 78 Z"/>',
                       'W:<ellipse cx="42" cy="22" rx="28" ry="9"/>',
                       'N:<path d="M80 18 V84 M80 18 H90 M80 40 H87 M80 62 H87 M80 84 H90"/>'],
}
LABELS = {"ds_preview": "データプレビュー", "ds_schema": "スキーマ確認", "ds_data_type": "データ型", "ds_row_count": "行数",
          "ds_col_count": "列数", "ds_summary_stats": "要約統計", "ds_value_counts": "値の頻度", "ds_unique_values": "ユニーク値",
          "ds_value_range": "値域", "ds_data_volume": "データ容量"}
ALIASES = {}
