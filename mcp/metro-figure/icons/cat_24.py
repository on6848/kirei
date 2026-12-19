"""カテゴリ 24：データ品質"""
CATEGORY = "データ品質"


def _cells(skip=None, dot=True):
    """3×3 のセル。skip の位置は空ける。各セルの K の点は「値が入っている」印。"""
    out = []
    for r in range(3):
        for c in range(3):
            if (r, c) == skip:
                continue
            x, y = 10 + c * 28, 10 + r * 28
            out.append(f'W:<rect x="{x}" y="{y}" width="22" height="22" rx="3"/>')
            if dot:
                out.append(f'K:<circle cx="{x + 11}" cy="{y + 11}" r="3.5"/>')
    return out


def _hole(x, y, w):
    """欠けたセル：四隅の鉤だけを描く（中が空いて見える）。"""
    a = w / 3
    d = (f"M{x} {y + a} V{y} H{x + a} M{x + w - a} {y} H{x + w} V{y + a} M{x + w} {y + w - a} V{y + w} H{x + w - a}"
         f" M{x + a} {y + w} H{x} V{y + w - a}")
    return f'N:<path d="{d}"/>'


def _glyph(ch, cx, cy):
    d = {"1": f"M{cx - 3} {cy - 5} L{cx + 1} {cy - 7} V{cy + 7}",
         "7": f"M{cx - 4} {cy - 7} H{cx + 4} L{cx - 1} {cy + 7}",
         "4": f"M{cx + 2} {cy + 7} V{cy - 7} L{cx - 5} {cy + 3} H{cx + 5}",
         "A": f"M{cx - 6} {cy + 7} L{cx} {cy - 7} L{cx + 6} {cy + 7} M{cx - 3.4} {cy + 1.5} H{cx + 3.4}"}[ch]
    return f'N:<path d="{d}"/>'


def _table(x, y, w, h):
    """小さな表：白の枠、見出しの線、縦の区切り 1 本。"""
    return [f'W:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>',
            f'N:<path d="M{x} {y + h / 3:.1f} H{x + w} M{x} {y + 2 * h / 3:.1f} H{x + w} M{x + w / 2:.1f} {y} V{y + h}"/>']


ICONS = {
    # 欠損値：値の入ったセルの格子に、四隅の鉤だけの空きが 1 つ
    "ds_missing_value": _cells(skip=(1, 2)) + [_hole(66, 38, 22)],
    # 重複データ：同じ黄の行が二つ。右の括弧と ＝ で同じことを示す
    "ds_duplicate": ['W:<rect x="8" y="12" width="64" height="18" rx="3"/>', 'N:<path d="M30 12 V30 M50 12 V30"/>',
                     'Y:<rect x="8" y="40" width="64" height="18" rx="3"/>', 'N:<path d="M30 40 V58 M50 40 V58"/>',
                     'Y:<rect x="8" y="68" width="64" height="18" rx="3"/>', 'N:<path d="M30 68 V86 M50 68 V86"/>',
                     'N:<path d="M78 49 H84 V77 H78 M84 63 H92"/>'],
    # 型の不一致：数字の列に文字 A のセルが混じる（黄）
    "ds_type_mismatch": ['W:<rect x="22" y="8" width="56" height="84" rx="4"/>',
                         'N:<path d="M22 29 H78 M22 50 H78 M22 71 H78"/>',
                         _glyph("1", 50, 18.5), _glyph("7", 50, 39.5),
                         'Y:<rect x="16" y="50" width="68" height="21" rx="3"/>', _glyph("A", 50, 60.5),
                         _glyph("4", 50, 81.5)],
    # 表記揺れ：長さの違う 3 つの文字列から、一つの黄の文字列への矢印
    "ds_notation_variants": ['W:<rect x="8" y="12" width="30" height="14" rx="4"/>', 'W:<rect x="8" y="43" width="24" height="14" rx="4"/>',
                             'W:<rect x="8" y="74" width="34" height="14" rx="4"/>',
                             'N:<path d="M44 19 C56 19 54 50 62 50 M38 50 H62 M48 81 C56 81 54 50 62 50 M55 44 L62 50 L55 56"/>',
                             'Y:<rect x="66" y="36" width="26" height="28" rx="5"/>'],
    # 不正値：表の 1 つのセルに警告の三角
    "ds_invalid_value": ['W:<rect x="8" y="10" width="76" height="66" rx="4"/>',
                         'N:<path d="M8 32 H84 M8 54 H84 M33 10 V76 M58 10 V76"/>',
                         'Y:<path d="M70 44 L92 86 H48 Z"/>', 'N:<path d="M70 59 V71"/>', 'K:<circle cx="70" cy="79" r="3"/>'],
    # データ鮮度：円柱と黄の時計
    "ds_data_freshness": ['W:<path d="M8 22 V70 A26 8 0 0 0 60 70 V22"/>', 'N:<path d="M8 40 A26 8 0 0 0 60 40 M8 56 A26 8 0 0 0 60 56"/>',
                          'W:<ellipse cx="34" cy="22" rx="26" ry="8"/>',
                          'Y:<circle cx="68" cy="66" r="23"/>', 'N:<path d="M68 52 V66 L78 72"/>', 'K:<circle cx="68" cy="66" r="2.5"/>'],
    # 完全性：全部のセルに値が入った格子と、黄の丸付きチェック
    "ds_completeness": _cells() + ['Y:<circle cx="76" cy="76" r="15"/>', 'N:<path d="M69 76 L74 81 L83 70"/>'],
    # 整合性：二つの表を ＝ で結び、下に黄の丸付きチェック
    "ds_consistency": _table(8, 10, 34, 44) + _table(58, 10, 34, 44) +
                      ['N:<path d="M45 28 H55 M45 36 H55"/>', 'Y:<circle cx="50" cy="73" r="17"/>', 'N:<path d="M42 73 L48 79 L59 67"/>'],
    # 品質レポート：紙の上に品質ゲージ（黄の範囲と針）と本文の線
    "ds_quality_report": ['W:<path d="M20 8 H62 L80 26 V92 H20 Z"/>', 'N:<path d="M62 8 V26 H80"/>',
                          'Y:<path d="M30 56 A20 20 0 0 1 70 56 Z"/>', 'N:<path d="M50 56 L62 42"/>', 'K:<circle cx="50" cy="56" r="3"/>',
                          'N:<path d="M30 70 H70 M30 81 H58"/>'],
}
LABELS = {"ds_missing_value": "欠損値", "ds_duplicate": "重複データ", "ds_outlier": "外れ値", "ds_type_mismatch": "型の不一致",
          "ds_notation_variants": "表記揺れ", "ds_invalid_value": "不正値", "ds_data_freshness": "データ鮮度",
          "ds_completeness": "完全性", "ds_consistency": "整合性", "ds_quality_report": "品質レポート"}
ALIASES = {"ds_outlier": "outlier"}
