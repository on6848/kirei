"""カテゴリ 22：データ収集"""
CATEGORY = "データ収集"
ICONS = {
    # CSV の帯付きの紙と、紙へ入る矢印
    "ds_csv_import": ['W:<path d="M38 8 H72 L88 24 V92 H38 Z"/>', 'N:<path d="M72 8 V24 H88"/>',
                      'Y:<rect x="30" y="32" width="58" height="26" rx="3"/>',
                      'N:<path d="M48 39 C44 34 36 36 36 45 C36 54 44 56 48 51"/>',
                      'N:<path d="M66 39 C62 34 54 35 54 40 C54 45 66 44 66 50 C66 56 57 56 54 52"/>',
                      'N:<path d="M72 37 L78 54 L84 37"/>',
                      'W:<path d="M8 68 H40 V60 L58 74 L40 88 V80 H8 Z"/>'],
    # 接続端子（プラグ）と下向き矢印
    "ds_api_fetch": ['W:<rect x="18" y="12" width="7" height="16" rx="2"/>', 'W:<rect x="37" y="12" width="7" height="16" rx="2"/>',
                     'W:<rect x="10" y="28" width="42" height="30" rx="6"/>', 'W:<path d="M20 58 H42 L38 68 H24 Z"/>',
                     'N:<path d="M31 68 V74 C31 88 46 90 54 86"/>',
                     'Y:<path d="M66 12 H82 V52 H92 L74 76 L56 52 H66 Z"/>'],
    # Web ページ（黄の見出し帯）と、すくい取る網
    "ds_web_scraping": ['W:<rect x="8" y="10" width="62" height="56" rx="5"/>',
                        'Y:<path d="M8 22 V15 A5 5 0 0 1 13 10 H65 A5 5 0 0 1 70 15 V22 Z"/>',
                        'N:<path d="M16 34 H44 M16 46 H34"/>',
                        'W:<path d="M74 74 L92 88 L88 92 L70 78 Z"/>',
                        'W:<circle cx="62" cy="62" r="22"/>', 'N:<path d="M55 41 V83 M69 41 V83 M41 55 H83 M41 69 H83"/>'],
    # 円柱（データベース）とプラグ
    "ds_db_connect": ['W:<path d="M10 26 V74 A22 8 0 0 0 54 74 V26"/>', 'N:<path d="M10 42 A22 8 0 0 0 54 42 M10 58 A22 8 0 0 0 54 58"/>',
                      'W:<ellipse cx="32" cy="26" rx="22" ry="8"/>',
                      'N:<path d="M54 50 H62"/>', 'Y:<rect x="62" y="34" width="20" height="32" rx="4"/>',
                      'W:<rect x="82" y="39" width="10" height="7" rx="2"/>', 'W:<rect x="82" y="54" width="10" height="7" rx="2"/>'],
    # チェック欄が 3 つ並ぶ用紙（1 つ目に黄の欄とチェック）
    "ds_survey": ['W:<rect x="16" y="8" width="66" height="84" rx="4"/>',
                  'Y:<rect x="26" y="22" width="14" height="14" rx="2"/>', 'N:<path d="M29 28 L34 34 L46 18"/>',
                  'N:<rect x="26" y="44" width="14" height="14" rx="2"/>', 'N:<rect x="26" y="66" width="14" height="14" rx="2"/>',
                  'N:<path d="M52 31 H72 M50 51 H72 M50 73 H72"/>'],
    # 記録行が箱へ集まる
    "ds_log_collect": ['Y:<rect x="20" y="8" width="54" height="10" rx="3"/>', 'W:<rect x="28" y="22" width="52" height="10" rx="3"/>',
                       'N:<path d="M50 36 V52 M42 44 L50 52 L58 44"/>',
                       'W:<rect x="12" y="58" width="76" height="32" rx="3"/>', 'N:<path d="M24 69 H76 M24 79 H62"/>'],
    # 管の中を続いて流れる点と、黄の矢印
    "ds_streaming": ['W:<rect x="8" y="34" width="60" height="32" rx="16"/>',
                     'K:<circle cx="22" cy="50" r="4"/>', 'K:<circle cx="36" cy="50" r="4"/>', 'K:<circle cx="50" cy="50" r="4"/>',
                     'Y:<path d="M62 24 L92 50 L62 76 Z"/>'],
    # 3 つの入口（丸）から円柱へ集まる矢印
    "ds_source_merge": ['W:<circle cx="14" cy="16" r="7"/>', 'W:<circle cx="50" cy="12" r="7"/>', 'W:<circle cx="86" cy="16" r="7"/>',
                        'N:<path d="M20 22 L32 34 M24 34 H32 V26 M80 22 L68 34 M76 34 H68 V26 M50 20 V34 M44 28 L50 34 L56 28"/>',
                        'W:<path d="M28 50 V80 A22 7 0 0 0 72 80 V50"/>', 'N:<path d="M28 65 A22 7 0 0 0 72 65"/>',
                        'Y:<ellipse cx="50" cy="50" rx="22" ry="7"/>'],
}
LABELS = {"ds_csv_import": "CSV読み込み", "ds_api_fetch": "API取得", "ds_web_scraping": "Webスクレイピング",
          "ds_db_connect": "データベース接続", "ds_sensor_data": "センサーデータ取得", "ds_survey": "アンケート収集",
          "ds_log_collect": "ログ収集", "ds_streaming": "ストリーミング入力", "ds_file_upload": "ファイルアップロード",
          "ds_source_merge": "データソース統合"}
ALIASES = {"ds_sensor_data": "sensor", "ds_file_upload": "upload"}
