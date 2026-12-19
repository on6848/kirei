"""カテゴリ 01：基本操作"""
CATEGORY = "基本操作"
ICONS = {
    "add": ['Y:<path d="M40 12 H60 V40 H88 V60 H60 V88 H40 V60 H12 V40 H40 Z"/>'],
    "trash": ['N:<path d="M38 16 V10 H62 V16"/>', 'W:<path d="M22 28 H78 L72 90 H28 Z"/>', 'Y:<rect x="14" y="16" width="72" height="12" rx="3"/>',
              'N:<path d="M38 42 V76 M50 42 V76 M62 42 V76"/>'],
    "save_disk": ['W:<path d="M12 10 H72 L88 26 V90 H12 Z"/>', 'W:<rect x="28" y="10" width="38" height="24"/>', 'K:<rect x="50" y="15" width="8" height="14" rx="1"/>',
                  'Y:<rect x="24" y="50" width="52" height="30" rx="2"/>', 'N:<path d="M34 61 H66 M34 70 H58"/>'],
    "copy": ['Y:<rect x="12" y="10" width="48" height="60" rx="5"/>', 'W:<rect x="36" y="30" width="50" height="60" rx="5"/>',
             'N:<path d="M47 48 H75 M47 60 H75 M47 72 H65"/>'],
    "paste": ['W:<rect x="18" y="16" width="64" height="76" rx="6"/>', 'Y:<rect x="34" y="8" width="32" height="16" rx="3"/>',
              'N:<path d="M32 44 H68 M32 58 H68 M32 72 H56"/>'],
    "undo": ['N:<path d="M30 40 H58 A24 24 0 0 1 58 88 H34"/>', 'Y:<path d="M10 40 L34 20 V60 Z"/>'],
    "redo": ['N:<path d="M70 40 H42 A24 24 0 0 0 42 88 H66"/>', 'Y:<path d="M90 40 L66 20 V60 Z"/>'],
}
LABELS = {"add": "追加", "trash": "削除", "save_disk": "保存", "copy": "コピー", "paste": "貼り付け", "undo": "元に戻す", "redo": "やり直す",
          "search_query": "検索", "edit": "編集", "refresh": "更新"}
ALIASES = {"search_query": "search", "edit": "pencil", "refresh": "cycle"}
