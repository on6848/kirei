"""カテゴリ 51：チャット・コミュニティ"""
import math

CATEGORY = "チャット・コミュニティ"


def _person(cx, cy, f):
    """胸から上の人物（頭と肩）。cy は頭の中心。"""
    return [f'{f}:<circle cx="{cx}" cy="{cy}" r="8"/>',
            f'{f}:<path d="M{cx - 12} {cy + 20} A12 11 0 0 1 {cx + 12} {cy + 20} Z"/>']


def _community():
    """輪（線）の上に 4 人。上の 1 人を黄"""
    c, R = (50, 51), 27
    out = [f'N:<circle cx="{c[0]}" cy="{c[1]}" r="{R}"/>']
    for i, a in enumerate((-90, 0, 90, 180)):
        x, y = c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a))
        out += _person(round(x, 1), round(y - 8, 1), "Y" if i == 0 else "W")
    return out


ICONS = {
    # 吹き出しの中で順に点く三点（入力中の表示）。角の丸い吹き出しと大きな点で、既存の chat（角ばった吹き出しと黒点）と分ける
    "web_typing": ['W:<path d="M30 20 H70 A22 22 0 0 1 70 64 H40 L22 82 L26 60 A22 22 0 0 1 30 20 Z"/>',
                   'Y:<circle cx="30" cy="42" r="7.5"/>', 'Y:<circle cx="50" cy="42" r="7.5"/>', 'W:<circle cx="70" cy="42" r="7.5"/>'],
    # 人物群と吹き出し
    "web_group_chat": ['W:<path d="M48 10 H90 V44 H76 L64 56 V44 H48 Z"/>', 'K:<circle cx="59" cy="27" r="3.5"/>',
                       'K:<circle cx="69" cy="27" r="3.5"/>', 'K:<circle cx="79" cy="27" r="3.5"/>',
                       'Y:<circle cx="44" cy="60" r="10"/>', 'Y:<path d="M28 90 L33 72 H55 L60 90 Z"/>',
                       'W:<circle cx="22" cy="54" r="11"/>', 'W:<path d="M6 90 L12 68 H32 L38 90 Z"/>'],
    # 親の吹き出しから下へ枝分かれする返信の吹き出し
    "web_thread": ['N:<path d="M22 44 V80 H38 M22 58 H38"/>',
                   'Y:<path d="M10 10 H74 V38 H32 L22 48 V38 H10 Z"/>',
                   'W:<rect x="38" y="50" width="52" height="16" rx="5"/>', 'W:<rect x="38" y="72" width="52" height="16" rx="5"/>'],
    # @：中の丸を黄、外の弧を線で太く大きく
    "web_mention": ['N:<path d="M64 50 V58 C64 70 86 70 86 50 A36 36 0 1 0 68 81"/>', 'Y:<circle cx="50" cy="50" r="14"/>',
                    'N:<path d="M64 36 V50"/>'],
    # 笑顔と＋
    "web_reaction": ['W:<circle cx="40" cy="58" r="32"/>', 'K:<circle cx="29" cy="50" r="4"/>', 'K:<circle cx="51" cy="50" r="4"/>',
                     'N:<path d="M26 66 C32 76 48 76 54 66"/>',
                     'Y:<path d="M74 8 H82 V18 H92 V26 H82 V36 H74 V26 H64 V18 H74 Z"/>'],
    # 掲示板：板にピン留めした投稿の一覧
    "web_board": ['W:<rect x="10" y="16" width="80" height="74" rx="4"/>',
                  'W:<rect x="20" y="30" width="60" height="14" rx="3"/>', 'W:<rect x="20" y="50" width="60" height="14" rx="3"/>',
                  'W:<rect x="20" y="70" width="60" height="12" rx="3"/>',
                  'N:<path d="M50 24 V34"/>', 'Y:<circle cx="50" cy="18" r="9"/>'],
    # ？の吹き出し（白）と！の吹き出し（黄）
    "web_qa": ['W:<path d="M8 10 H56 V50 H30 L18 62 V50 H8 Z"/>',
               'N:<path d="M24 23 C24 14 40 14 40 23 C40 30 32 30 32 37"/>', 'K:<circle cx="32" cy="44" r="3"/>',
               'Y:<path d="M44 40 H92 V80 H82 V92 L70 80 H44 Z"/>', 'N:<path d="M68 49 V64"/>', 'K:<circle cx="68" cy="72" r="3.5"/>'],
    # 輪になった人物群
    "web_community": _community(),
    # 吹き出しと盾
    "web_moderation": ['W:<path d="M8 10 H76 V54 H34 L20 68 V54 H8 Z"/>', 'N:<path d="M20 25 H62 M20 39 H48"/>',
                       'Y:<path d="M70 42 L90 49 V64 C90 77 82 85 70 91 C58 85 50 77 50 64 V49 Z"/>',
                       'N:<path d="M61 66 L68 73 L80 59"/>'],
}

LABELS = {"web_chat": "チャット", "web_group_chat": "グループチャット", "web_thread": "スレッド", "web_mention": "メンション",
          "web_reaction": "リアクション", "web_typing": "返信中", "web_board": "掲示板", "web_qa": "質問と回答",
          "web_community": "コミュニティ", "web_moderation": "モデレーション"}

ALIASES = {"web_chat": "chat"}
