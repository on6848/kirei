"""カテゴリ 05：Git・共同開発"""
CATEGORY = "Git・共同開発"
ICONS = {
    # リポジトリ：表紙に分岐図を描いた本
    "git_repo": ['W:<rect x="20" y="10" width="62" height="80" rx="4"/>', 'N:<path d="M31 10 V90"/>',
                 'N:<path d="M54 30 V70 M54 60 C54 48 70 54 70 42"/>',
                 'W:<circle cx="54" cy="72" r="6"/>', 'W:<circle cx="54" cy="28" r="6"/>', 'Y:<circle cx="70" cy="36" r="6"/>'],
    # ブランチ：幹から枝が分かれる
    "git_branch": ['N:<path d="M32 27 V73 M32 64 C32 46 68 54 68 39"/>',
                   'W:<circle cx="32" cy="18" r="9"/>', 'W:<circle cx="32" cy="82" r="9"/>', 'Y:<circle cx="68" cy="30" r="9"/>'],
    # コミット：線上の丸
    "git_commit": ['N:<path d="M8 50 H28 M72 50 H92"/>', 'Y:<circle cx="50" cy="50" r="22"/>', 'W:<circle cx="50" cy="50" r="9"/>'],
    # マージ：二本の線が一点に合流する
    "git_merge": ['N:<path d="M28 27 C28 52 50 50 50 72 M72 27 C72 52 50 50 50 72"/>',
                  'W:<circle cx="28" cy="18" r="9"/>', 'W:<circle cx="72" cy="18" r="9"/>', 'Y:<circle cx="50" cy="80" r="11"/>'],
    # プルリクエスト：並行する二本の線と、元の線へ戻る矢印
    "pull_request": ['N:<path d="M28 29 V71"/>', 'W:<circle cx="28" cy="20" r="9"/>', 'W:<circle cx="28" cy="80" r="9"/>',
                     'N:<path d="M72 71 V36 C72 29 69 26 62 26 H46 M55 17 L46 26 L55 35"/>', 'Y:<circle cx="72" cy="80" r="9"/>'],
    # フォーク：一つの元から二本の矢印が分かれる
    "git_fork": ['N:<path d="M50 70 V56 C50 42 26 46 26 16 M50 56 C50 42 74 46 74 16 M16 25 L26 13 L36 25 M64 25 L74 13 L84 25"/>',
                 'Y:<circle cx="50" cy="78" r="11"/>'],
    # 差分：＋と−の入った紙
    "diff": ['W:<path d="M22 10 H62 L78 26 V90 H22 Z"/>', 'N:<path d="M62 10 V26 H78"/>', 'Y:<rect x="31" y="30" width="38" height="28" rx="3"/>',
             'N:<path d="M50 35 V53 M41 44 H59 M41 73 H59"/>'],
    # コードレビュー：コードの画面と虫眼鏡
    "code_review": ['W:<rect x="8" y="10" width="70" height="54" rx="5"/>', 'N:<path d="M27 26 L18 37 L27 48 M47 26 L56 37 L47 48 M40 23 L34 51"/>',
                    'N:<path d="M78 78 L90 90"/>', 'Y:<circle cx="66" cy="66" r="16"/>'],
    # 競合：向かい合ってぶつかる矢印
    "git_conflict": ['W:<path d="M8 42 H26 V30 L44 50 L26 70 V58 H8 Z"/>', 'Y:<path d="M92 42 H74 V30 L56 50 L74 70 V58 H92 Z"/>',
                     'N:<path d="M50 12 V24 M36 18 L42 28 M64 18 L58 28 M50 76 V88 M36 82 L42 72 M64 82 L58 72"/>'],
    # リリース：ロケットとタグ
    "release": ['W:<path d="M58 46 L46 60 V72 L58 64 Z"/>', 'W:<path d="M80 46 L92 60 V72 L80 64 Z"/>',
                'Y:<path d="M63 62 L69 82 L75 62 Z"/>', 'W:<path d="M69 8 C82 18 85 38 80 62 H58 C53 38 56 18 69 8 Z"/>',
                'Y:<circle cx="69" cy="32" r="7"/>',
                'W:<path d="M8 58 H30 L42 72 L30 86 H8 Z"/>', 'K:<circle cx="16" cy="72" r="3.5"/>'],
}
LABELS = {"git_repo": "リポジトリ", "git_branch": "ブランチ", "git_commit": "コミット", "git_merge": "マージ",
          "pull_request": "プルリクエスト", "git_fork": "フォーク", "diff": "差分", "code_review": "コードレビュー",
          "git_conflict": "競合", "release": "リリース"}
ALIASES = {}
