"""カテゴリ 11：データ管理"""
CATEGORY = "データ管理"


def _arc_arrow(d):
    """データ同期の 2 本の弧の矢印（線だけ。矢じりは弧の端の接線の向き）"""
    return f'N:<path d="{d}"/>'


ICONS = {
    "table": ['W:<rect x="12" y="16" width="76" height="68" rx="4"/>',
              'Y:<path d="M12 34 V20 A4 4 0 0 1 16 16 H84 A4 4 0 0 1 88 20 V34 Z"/>',
              'N:<path d="M12 51 H88 M12 68 H88 M37 16 V84 M63 16 V84"/>'],
    "record_row": ['W:<rect x="16" y="12" width="68" height="76" rx="4"/>',
                   'N:<path d="M16 30 H84 M16 70 H84 M39 12 V88 M61 12 V88"/>',
                   'Y:<rect x="8" y="40" width="84" height="20" rx="3"/>',
                   'N:<path d="M39 40 V60 M61 40 V60"/>'],
    "dataset": ['W:<rect x="36" y="10" width="54" height="46" rx="4"/>',
                'W:<rect x="23" y="23" width="54" height="46" rx="4"/>',
                'W:<rect x="10" y="36" width="54" height="50" rx="4"/>',
                'Y:<path d="M10 50 V40 A4 4 0 0 1 14 36 H60 A4 4 0 0 1 64 40 V50 Z"/>',
                'N:<path d="M10 68 H64 M28 50 V86 M46 50 V86"/>'],
    "data_import": ['W:<rect x="44" y="14" width="46" height="72" rx="5"/>',
                    'Y:<path d="M8 41 H40 V28 L66 50 L40 72 V59 H8 Z"/>'],
    "data_export": ['W:<rect x="10" y="14" width="46" height="72" rx="5"/>',
                    'Y:<path d="M34 41 H66 V28 L92 50 L66 72 V59 H34 Z"/>'],
    "filter_funnel": ['Y:<path d="M10 16 H90 L60 52 V80 L40 90 V52 Z"/>',
                      'N:<path d="M22 30 H78"/>'],
    "sort": ['N:<path d="M18 84 V16 M9 26 L18 16 L27 26"/>',
             'Y:<rect x="40" y="14" width="50" height="13" rx="2"/>',
             'W:<rect x="40" y="35" width="38" height="13" rx="2"/>',
             'W:<rect x="40" y="56" width="26" height="13" rx="2"/>',
             'W:<rect x="40" y="77" width="14" height="10" rx="2"/>'],
    "data_join": ['W:<rect x="10" y="12" width="48" height="54" rx="4"/>',
                  'W:<rect x="42" y="34" width="48" height="54" rx="4"/>',
                  'Y:<rect x="42" y="34" width="16" height="32"/>',
                  'N:<path d="M10 30 H42 M10 48 H42 M58 52 H90 M58 70 H90"/>'],
    "data_sync": ['W:<path d="M10 40 V66 A16 6 0 0 0 42 66 V40"/>', 'Y:<ellipse cx="26" cy="40" rx="16" ry="6"/>',
                  'W:<path d="M58 40 V66 A16 6 0 0 0 90 66 V40"/>', 'Y:<ellipse cx="74" cy="40" rx="16" ry="6"/>',
                  _arc_arrow("M28 26 C36 10 64 10 72 26 M72 26 L73 15 M72 26 L62 21"),
                  _arc_arrow("M72 80 C64 92 36 92 28 80 M28 80 L27 91 M28 80 L38 85")],
}
LABELS = {"database_cylinder": "データベース", "table": "テーブル", "record_row": "レコード", "dataset": "データセット",
          "data_import": "データ取り込み", "data_export": "データ出力", "filter_funnel": "フィルター", "sort": "ソート",
          "data_join": "データ結合", "data_sync": "データ同期"}
ALIASES = {"database_cylinder": "database"}
