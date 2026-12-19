"""カテゴリ 42：ブラウザ"""
CATEGORY = "ブラウザ"

_WIN = 'W:<rect x="8" y="36" width="84" height="52" rx="6"/>'


def _tab(x, w, top=14):
    """窓の上辺（y=36）に立つ台形の見出し。左端 x・幅 w。"""
    return f"M{x} 36 L{x + 6} {top} H{x + w - 6} L{x + w} 36 Z"


ICONS = {
    # 窓の上のタブと＋
    "web_new_tab": [f'W:<path d="{_tab(12, 40)}"/>', _WIN,
                    'Y:<path d="M43 44 H57 V55 H68 V69 H57 V80 H43 V69 H32 V55 H43 Z"/>'],
    # 窓の上に並んで重なったタブ
    "web_tab_list": [f'W:<path d="{_tab(60, 32, 18)}"/>', f'W:<path d="{_tab(36, 34, 16)}"/>', f'Y:<path d="{_tab(10, 36)}"/>', _WIN,
                     'N:<path d="M22 54 H78 M22 70 H64"/>'],
    # 丸の中の左矢印・右矢印
    "web_back": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<path d="M22 50 L46 28 V42 H76 V58 H46 V72 Z"/>'],
    "web_forward": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<path d="M78 50 L54 28 V42 H24 V58 H54 V72 Z"/>'],
    # 太い×
    "web_stop_loading": ['Y:<path d="M14 26 L26 14 L50 38 L74 14 L86 26 L62 50 L86 74 L74 86 L50 62 L26 86 L14 74 L38 50 Z"/>'],
    # しおり：リボンと星
    "web_bookmark": ['W:<path d="M24 10 H76 V90 L50 70 L24 90 Z"/>',
                     'Y:<path d="M50 24 L54.7 34.5 L66 35.6 L57.5 43.2 L59.9 54.4 L50 48.6 L40.1 54.4 L42.5 43.2 L34 35.6 L45.3 34.5 Z"/>'],
    # 帽子と眼鏡
    "web_private": ['W:<path d="M28 44 L34 14 H66 L72 44 Z"/>', 'Y:<path d="M30.4 32 H69.6 L72 44 H28 Z"/>',
                    'W:<rect x="8" y="42" width="84" height="10" rx="5"/>',
                    'W:<circle cx="31" cy="72" r="14"/>', 'W:<circle cx="69" cy="72" r="14"/>', 'N:<path d="M45 70 Q50 64 55 70"/>'],
}

LABELS = {"web_new_tab": "新規タブ", "web_tab_list": "タブ一覧", "web_back": "戻る", "web_forward": "進む", "web_reload": "再読み込み",
          "web_stop_loading": "読み込み停止", "web_homepage": "ホームページ", "web_history": "閲覧履歴", "web_bookmark": "ブックマーク",
          "web_private": "プライベート閲覧"}

ALIASES = {"web_reload": "cycle", "web_homepage": "home", "web_history": "history"}
