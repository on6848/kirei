"""カテゴリ 03：ファイル・資料"""
CATEGORY = "ファイル・資料"
_PAPER = 'W:<path d="M24 10 H62 L78 26 V90 H24 Z"/>'
_HOLES = [f'K:<rect x="{x - 2}" y="{y}" width="4" height="4"/>' for y in (22, 74) for x in (20, 35, 50, 65, 80)]
ICONS = {
    "file": [_PAPER, 'Y:<path d="M62 10 V26 H78 Z"/>'],
    "folder": ['W:<path d="M10 22 H38 L46 30 H90 V82 H10 Z"/>', 'Y:<path d="M10 40 H90 V82 H10 Z"/>'],
    "pdf": ['W:<path d="M30 10 H66 L82 26 V90 H30 Z"/>', 'N:<path d="M66 10 V26 H82"/>',
            'Y:<rect x="12" y="44" width="64" height="36" rx="3"/>',
            'N:<path d="M20 74 V50 H27 A6.5 6.5 0 0 1 27 63 H20 M39 50 V74 H43 C55 74 55 50 43 50 Z M59 74 V50 H70 M59 61 H67"/>'],
    "spreadsheet": [_PAPER, 'N:<path d="M62 10 V26 H78"/>', 'Y:<rect x="32" y="36" width="38" height="12"/>',
                    'N:<path d="M32 48 V82 H70 V48 M32 65 H70 M51 36 V82"/>'],
    "slide_screen": ['W:<rect x="14" y="18" width="72" height="54"/>', 'W:<rect x="8" y="10" width="84" height="8" rx="3"/>',
                     'N:<path d="M50 72 V80 M36 90 L50 80 L64 90"/>', 'Y:<rect x="24" y="30" width="24" height="30"/>',
                     'N:<path d="M58 34 H76 M58 45 H76 M58 56 H70"/>'],
    "video": ['W:<rect x="10" y="16" width="80" height="68" rx="6"/>', 'N:<path d="M10 30 H90 M10 70 H90"/>', *_HOLES,
              'Y:<path d="M41 38 L63 50 L41 62 Z"/>'],
    "audio_wave": [f'{"Y" if x in (50,) else "W"}:<rect x="{x - 5}" y="{50 - h / 2}" width="10" height="{h}" rx="5"/>'
                   for x, h in ((16, 30), (33, 56), (50, 76), (67, 48), (84, 24))],
    "zip_folder": ['W:<path d="M10 22 H38 L46 30 H90 V82 H10 Z"/>', 'N:<path d="M10 40 H90"/>',
                   'N:<path d="M50 40 V48 M44 48 H56 M50 48 V56 M44 56 H56 M50 56 V64"/>', 'Y:<rect x="42" y="64" width="16" height="12" rx="2"/>'],
}
LABELS = {"file": "ファイル", "folder": "フォルダ", "pdf": "PDF", "text_document": "文書", "spreadsheet": "表計算",
          "slide_screen": "スライド", "image_file": "画像", "video": "動画", "audio_wave": "音声", "zip_folder": "圧縮ファイル"}
ALIASES = {"text_document": "document", "image_file": "image"}
