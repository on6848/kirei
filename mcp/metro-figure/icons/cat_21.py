"""カテゴリ 21：データの種類"""
CATEGORY = "データの種類"
ICONS = {
    # 3 つのセルに 1・2・3（中央のセルを黄）
    "ds_numeric": ['W:<rect x="8" y="22" width="84" height="56" rx="5"/>', 'Y:<rect x="36" y="22" width="28" height="56"/>',
                   'N:<path d="M17 38 L24 32 V68 M17 68 H31"/>',
                   'N:<path d="M42 40 C42 30 58 30 58 40 C58 50 42 56 42 68 H58"/>',
                   'N:<path d="M70 36 C72 30 86 30 86 40 C86 46 82 49 77 49 C83 49 88 53 88 59 C88 70 72 70 70 64"/>'],
    # 色違いの 3 つの箱と、それぞれの印（丸・三角・四角）
    "ds_categorical": ['W:<rect x="10" y="12" width="36" height="36" rx="3"/>', 'Y:<rect x="54" y="12" width="36" height="36" rx="3"/>',
                       'W:<rect x="32" y="54" width="36" height="36" rx="3"/>',
                       'N:<circle cx="28" cy="30" r="9"/>', 'N:<path d="M72 21 L81 38 H63 Z"/>', 'N:<rect x="42" y="64" width="16" height="16"/>'],
    # 時計と、時間軸（目盛り付き）上の折れ線
    "ds_timeseries": ['N:<path d="M8 86 H90 M30 86 V80 M50 86 V80 M70 86 V80"/>',
                      'N:<path d="M14 72 L34 60 L50 68 L66 46 L84 30"/>',
                      'W:<circle cx="34" cy="60" r="5"/>', 'W:<circle cx="50" cy="68" r="5"/>', 'W:<circle cx="66" cy="46" r="5"/>',
                      'W:<circle cx="84" cy="30" r="6"/>',
                      'Y:<circle cx="30" cy="30" r="20"/>', 'N:<path d="M30 18 V30 L39 35"/>'],
    # 白い 3 つ折りの地図に点群（地図＝map は中央の面が黄）
    "ds_geospatial": ['W:<path d="M8 22 L36 12 L64 22 L92 12 V78 L64 88 L36 78 L8 88 Z"/>', 'N:<path d="M36 12 V78 M64 22 V88"/>',
                      'Y:<circle cx="22" cy="44" r="7"/>', 'Y:<circle cx="50" cy="60" r="7"/>', 'Y:<circle cx="78" cy="40" r="7"/>',
                      'K:<circle cx="20" cy="68" r="3.5"/>', 'K:<circle cx="50" cy="38" r="3.5"/>', 'K:<circle cx="78" cy="64" r="3.5"/>'],
}
LABELS = {"ds_numeric": "数値データ", "ds_categorical": "カテゴリデータ", "ds_text_data": "テキストデータ", "ds_image_data": "画像データ",
          "ds_audio_data": "音声データ", "ds_video_data": "動画データ", "ds_timeseries": "時系列データ", "ds_geospatial": "地理空間データ",
          "ds_graph_data": "グラフデータ", "ds_tabular": "表形式データ"}
ALIASES = {"ds_text_data": "document", "ds_image_data": "image", "ds_audio_data": "audio_wave", "ds_video_data": "video",
           "ds_graph_data": "graph_theory", "ds_tabular": "table"}
