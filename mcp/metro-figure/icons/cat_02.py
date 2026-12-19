"""カテゴリ 02：画面・ナビゲーション"""
CATEGORY = "画面・ナビゲーション"
ICONS = {
    "home": ['W:<path d="M14 48 L50 14 L86 48 V88 H14 Z"/>', 'Y:<rect x="40" y="58" width="20" height="30"/>'],
    "menu": ['W:<rect x="14" y="18" width="72" height="14" rx="4"/>', 'Y:<rect x="14" y="43" width="72" height="14" rx="4"/>',
             'W:<rect x="14" y="68" width="72" height="14" rx="4"/>'],
    "dashboard": ['W:<path d="M14 74 A38 38 0 1 1 86 74 Z"/>', 'N:<path d="M22 62 H29 M50 31 V38 M71 62 H78 M50 62 L70 40"/>',
                  'Y:<circle cx="50" cy="62" r="8"/>'],
    "list_view": ['Y:<circle cx="20" cy="24" r="7"/>', 'W:<rect x="34" y="17" width="54" height="14" rx="4"/>',
                  'Y:<circle cx="20" cy="50" r="7"/>', 'W:<rect x="34" y="43" width="54" height="14" rx="4"/>',
                  'Y:<circle cx="20" cy="76" r="7"/>', 'W:<rect x="34" y="69" width="54" height="14" rx="4"/>'],
    "grid_view": ['Y:<rect x="14" y="14" width="32" height="32" rx="4"/>', 'W:<rect x="54" y="14" width="32" height="32" rx="4"/>',
                  'W:<rect x="14" y="54" width="32" height="32" rx="4"/>', 'W:<rect x="54" y="54" width="32" height="32" rx="4"/>'],
    "tabs": ['W:<rect x="44" y="22" width="20" height="20" rx="3"/>', 'W:<rect x="70" y="22" width="20" height="20" rx="3"/>',
             'W:<path d="M10 88 V16 H38 V38 H90 V88 Z"/>', 'Y:<rect x="20" y="52" width="40" height="10" rx="2"/>', 'N:<path d="M20 74 H76"/>'],
    "sidebar": ['W:<rect x="10" y="16" width="80" height="68" rx="6"/>', 'Y:<path d="M16 16 H38 V84 H16 A6 6 0 0 1 10 78 V22 A6 6 0 0 1 16 16 Z"/>',
                'N:<path d="M18 32 H30 M18 44 H30 M18 56 H30"/>'],
    "fullscreen": ['Y:<rect x="34" y="34" width="32" height="32" rx="3"/>',
                   'W:<path d="M10 10 H38 V20 H20 V38 H10 Z"/>', 'W:<path d="M90 10 H62 V20 H80 V38 H90 Z"/>',
                   'W:<path d="M10 90 H38 V80 H20 V62 H10 Z"/>', 'W:<path d="M90 90 H62 V80 H80 V62 H90 Z"/>'],
    "external_link": ['W:<rect x="12" y="28" width="56" height="60" rx="6"/>', 'N:<path d="M42 58 L74 26"/>',
                      'Y:<path d="M88 12 L65.5 17.5 L82.5 34.5 Z"/>'],
    "breadcrumb": ['W:<path d="M8 26 H22 L36 50 L22 74 H8 L22 50 Z"/>', 'W:<path d="M36 26 H50 L64 50 L50 74 H36 L50 50 Z"/>',
                   'Y:<path d="M64 26 H78 L92 50 L78 74 H64 L78 50 Z"/>'],
}
LABELS = {"home": "ホーム", "menu": "メニュー", "dashboard": "ダッシュボード", "list_view": "一覧", "grid_view": "グリッド表示", "tabs": "タブ",
          "sidebar": "サイドバー", "fullscreen": "全画面", "external_link": "外部リンク", "breadcrumb": "パンくず"}
ALIASES = {}
