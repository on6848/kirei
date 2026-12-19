"""カテゴリ 10：セキュリティ・認証"""
CATEGORY = "セキュリティ・認証"

ICONS = {
    "unlock": ['N:<path d="M67 44 V26 A17 17 0 0 0 33 26 V32"/>', 'W:<rect x="22" y="44" width="56" height="44" rx="6"/>',
               'K:<circle cx="50" cy="61" r="5"/>', 'N:<path d="M50 65 V75"/>'],
    "password": ['N:<path d="M38 28 H84 M74 28 V40 M84 28 V38"/>', 'Y:<circle cx="26" cy="28" r="14"/>', 'W:<circle cx="26" cy="28" r="5"/>',
                 'W:<rect x="10" y="54" width="80" height="30" rx="6"/>', 'K:<circle cx="26" cy="69" r="4"/>', 'K:<circle cx="42" cy="69" r="4"/>',
                 'K:<circle cx="58" cy="69" r="4"/>', 'K:<circle cx="74" cy="69" r="4"/>'],
    "authentication": ['W:<circle cx="40" cy="28" r="16"/>', 'W:<path d="M12 90 L20 56 H60 L68 90 Z"/>',
                       'Y:<circle cx="70" cy="68" r="18"/>', 'N:<path d="M61 68 L67 74 L79 61"/>'],
    "two_factor": ['W:<rect x="14" y="10" width="40" height="80" rx="6"/>', 'N:<path d="M21 20 H47 V70 H21 Z M30 80 H38"/>',
                   'N:<path d="M72 50 V90 M72 78 H82 M72 88 H80"/>', 'Y:<circle cx="72" cy="36" r="14"/>', 'W:<circle cx="72" cy="36" r="5"/>'],
    "access_control": ['Y:<path d="M62 12 L90 22 V46 C90 66 78 80 62 88 C46 80 34 66 34 46 V22 Z"/>',
                       'W:<circle cx="30" cy="38" r="13"/>', 'W:<path d="M8 90 L14 62 H46 L52 90 Z"/>'],
    "encryption": ['W:<path d="M10 22 V72 A24 8 0 0 0 58 72 V22"/>', 'N:<path d="M10 39 A24 8 0 0 0 58 39 M10 56 A24 8 0 0 0 58 56"/>',
                   'W:<ellipse cx="34" cy="22" rx="24" ry="8"/>',
                   'N:<path d="M60 54 V46 A12 12 0 0 1 84 46 V54"/>', 'Y:<rect x="52" y="54" width="40" height="34" rx="5"/>',
                   'K:<circle cx="72" cy="67" r="4"/>', 'N:<path d="M72 70 V78"/>'],
    "firewall": ['Y:<path d="M50 8 C60 20 74 28 72 44 V50 H28 V44 C26 32 34 26 36 16 C42 24 44 28 46 32 C50 22 50 16 50 8 Z"/>',
                 'W:<rect x="10" y="48" width="80" height="40"/>',
                 'N:<path d="M10 61 H90 M10 74 H90 M36 48 V61 M63 48 V61 M23 61 V74 M50 61 V74 M77 61 V74 M36 74 V88 M63 74 V88"/>'],
    "vulnerability": ['W:<path d="M46 13.4 L16 24 V48 C16 66 28 78 46 88 L42 64 L52 46 L40 30 Z"/>',
                      'Y:<path d="M54 13.4 L84 24 V48 C84 66 72 78 54 88 L50 64 L60 46 L48 30 Z"/>'],
    "audit_log": ['W:<rect x="12" y="8" width="54" height="74" rx="4"/>', 'K:<circle cx="23" cy="22" r="3"/>', 'K:<circle cx="23" cy="34" r="3"/>',
                  'K:<circle cx="23" cy="46" r="3"/>', 'N:<path d="M31 22 H56 M31 34 H56 M31 46 H44"/>',
                  'N:<path d="M77 77 L90 90"/>', 'Y:<circle cx="66" cy="66" r="15"/>'],
}

LABELS = {"lock_closed": "ロック", "unlock": "ロック解除", "password": "パスワード", "authentication": "認証",
          "two_factor": "二要素認証", "access_control": "アクセス権限", "encryption": "暗号化", "firewall": "ファイアウォール",
          "vulnerability": "脆弱性", "audit_log": "監査ログ"}

ALIASES = {"lock_closed": "lock"}
