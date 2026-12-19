"""カテゴリ 52：SNS"""
CATEGORY = "SNS"


def _card(y, f):
    """タイムラインの投稿カード 1 枚：アイコンの丸と本文の 2 行"""
    m = y + 11
    return [f'W:<rect x="12" y="{y}" width="76" height="22" rx="4"/>', f'{f}:<circle cx="25" cy="{m}" r="6"/>',
            f'N:<path d="M38 {m - 4} H78 M38 {m + 4} H64"/>']


ICONS = {
    # 丸い枠に収めた人物
    "web_profile": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<circle cx="50" cy="40" r="13"/>',
                    'Y:<path d="M25.4 79 C30 58 70 58 74.6 79 A38 38 0 0 1 25.4 79 Z"/>'],
    # 紙と鉛筆
    "web_post": ['W:<rect x="10" y="10" width="54" height="72" rx="4"/>', 'N:<path d="M20 26 H54 M20 38 H54 M20 50 H40"/>',
                 'Y:<path d="M38 70 L80 28 L92 40 L50 82 Z"/>', 'W:<path d="M30 90 L38 70 L50 82 Z"/>', 'N:<path d="M72 36 L84 48"/>'],
    # 人物と＋
    "web_follow": ['W:<circle cx="36" cy="30" r="16"/>', 'W:<path d="M8 90 L16 58 H56 L64 90 Z"/>',
                   'Y:<path d="M71 26 H81 V37 H92 V47 H81 V58 H71 V47 H60 V37 H71 Z"/>'],
    # 周りの点から人物へ集まる線
    "web_followers": ['N:<path d="M18 20 L40 46 M82 20 L60 46 M18 80 L36 70 M82 80 L64 70"/>',
                      'W:<circle cx="16" cy="18" r="8"/>', 'W:<circle cx="84" cy="18" r="8"/>',
                      'W:<circle cx="16" cy="82" r="8"/>', 'W:<circle cx="84" cy="82" r="8"/>',
                      'Y:<circle cx="50" cy="42" r="13"/>', 'Y:<path d="M30 82 A20 18 0 0 1 70 82 Z"/>'],
    # ハート（既存の心拍は白いハートに心電図。こちらは黄で線なし）
    "web_like": ['Y:<path d="M50 86 L18 54 C6 42 10 18 30 16 C40 15 46 21 50 28 C54 21 60 15 70 16 C90 18 94 42 82 54 Z"/>',
                 'N:<path d="M22 38 C22 31 26 27 32 27"/>'],
    # 三つの接続点
    "web_share": ['N:<path d="M26 50 L74 22 M26 50 L74 78"/>', 'Y:<circle cx="26" cy="50" r="14"/>',
                  'W:<circle cx="74" cy="22" r="13"/>', 'W:<circle cx="74" cy="78" r="13"/>'],
    # 角を回って循環する二本の矢印
    "web_repost": ['N:<path d="M22 32 V70 Q22 76 28 76 H58"/>', 'Y:<path d="M10 34 H34 L22 16 Z"/>',
                   'N:<path d="M78 68 V30 Q78 24 72 24 H42"/>', 'Y:<path d="M66 66 H90 L78 84 Z"/>'],
    # ＃：枠の中に太く大きく。交わりの中を黄
    "web_hashtag": ['W:<rect x="12" y="12" width="76" height="76" rx="10"/>', 'Y:<path d="M40.2 40 H62.2 L59.8 60 H37.8 Z"/>',
                    'N:<path d="M42 24 L36 76 M64 24 L58 76 M24 40 H78 M22 60 H76"/>'],
    # 縦に並ぶ投稿カード
    "web_timeline": _card(10, "Y") + _card(39, "W") + _card(68, "W"),
    # 炎と上向き矢印
    "web_trend": ['Y:<path d="M38 90 C20 90 10 76 14 62 C18 50 26 46 26 32 C34 38 36 44 36 52 C42 40 42 26 36 12 '
                  'C54 20 62 40 58 58 C62 54 64 50 64 44 C70 54 72 66 68 76 C64 85 54 90 38 90 Z"/>',
                  'W:<path d="M40 90 C30 90 26 80 30 72 C34 66 38 64 38 58 C46 64 50 74 48 82 C46 86 44 90 40 90 Z"/>',
                  'W:<path d="M78 88 V36 H72 L82 16 L92 36 H86 V88 Z"/>'],
}

LABELS = {"web_profile": "プロフィール", "web_post": "投稿", "web_follow": "フォロー", "web_followers": "フォロワー",
          "web_like": "いいね", "web_share": "シェア", "web_repost": "リポスト", "web_hashtag": "ハッシュタグ",
          "web_timeline": "タイムライン", "web_trend": "トレンド"}

ALIASES = {}
