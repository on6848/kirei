"""カテゴリ 41：インターネットの基本"""
import math

CATEGORY = "インターネットの基本"


def _stadium(cx, cy, half, r, deg=-45):
    """中心 (cx, cy)、両端の円の中心間の半分の長さ half、半径 r、角度 deg の角丸の長円（鎖の輪）。"""
    t = math.radians(deg)
    dx, dy, nx, ny = math.cos(t), math.sin(t), -math.sin(t), math.cos(t)
    ax, ay, bx, by = cx - dx * half, cy - dy * half, cx + dx * half, cy + dy * half
    f = lambda x, y: f"{x:.1f} {y:.1f}"
    return (f"M{f(ax + nx * r, ay + ny * r)} L{f(bx + nx * r, by + ny * r)} A{r} {r} 0 0 0 {f(bx - nx * r, by - ny * r)} "
            f"L{f(ax - nx * r, ay - ny * r)} A{r} {r} 0 0 0 {f(ax + nx * r, ay + ny * r)} Z")



ICONS = {
    # ブラウザ画面：上の帯に三つの点、本文に見出しと行
    "web_site": ['W:<rect x="8" y="14" width="84" height="72" rx="6"/>', 'Y:<path d="M14 14 H86 A6 6 0 0 1 92 20 V32 H8 V20 A6 6 0 0 1 14 14 Z"/>',
                 'K:<circle cx="18" cy="23" r="3"/>', 'K:<circle cx="28" cy="23" r="3"/>', 'K:<circle cx="38" cy="23" r="3"/>',
                 'N:<path d="M20 48 H60 M20 60 H80 M20 72 H70"/>'],
    # 折り目付きの画面：右上を折った縦長の画面と上の帯
    "web_page": ['W:<path d="M16 10 H64 L84 30 V90 H16 Z"/>', 'N:<path d="M64 10 V30 H84"/>',
                 'Y:<rect x="24" y="40" width="52" height="16" rx="2"/>', 'N:<path d="M24 68 H76 M24 80 H62"/>'],
    # アドレスバー：横長の欄、左の地球、// の印
    "web_url": ['W:<rect x="8" y="32" width="84" height="36" rx="18"/>', 'Y:<circle cx="26" cy="50" r="11"/>',
                'N:<path d="M26 39 V61 M15 50 H37"/>', 'N:<path d="M48 60 L56 40 M60 60 L68 40 M74 50 H82"/>'],
    # 鎖：斜めにつながる二つの輪
    "web_link": [f'Y:<path d="{_stadium(36, 64, 14, 15)}"/>', f'W:<path d="{_stadium(36, 64, 14, 6)}"/>',
                 f'W:<path d="{_stadium(64, 36, 14, 15)}"/>', f'N:<path d="{_stadium(64, 36, 14, 6)}"/>'],
    # つながったプラグ：差し込み口に入ったプラグと両側のケーブル
    "web_connect": ['N:<path d="M8 50 H14 M84 50 H92"/>', 'W:<rect x="14" y="30" width="28" height="40" rx="4"/>',
                    'W:<rect x="42" y="40" width="12" height="20"/>', 'Y:<rect x="52" y="22" width="32" height="56" rx="4"/>'],
    # 地球とチェック
    "web_online": ['W:<circle cx="42" cy="42" r="32"/>', 'N:<ellipse cx="42" cy="42" rx="13" ry="32"/>', 'N:<path d="M10 42 H74"/>',
                   'Y:<circle cx="70" cy="70" r="20"/>', 'N:<path d="M61 70 L68 77 L80 63"/>'],
    # 地球と斜線
    "web_offline": ['W:<circle cx="50" cy="50" r="37"/>', 'N:<ellipse cx="50" cy="50" rx="15" ry="37"/>', 'N:<path d="M13 50 H87"/>',
                    'Y:<path d="M18 26 L26 18 L82 74 L74 82 Z"/>'],
}

LABELS = {"web_internet": "インターネット", "web_site": "Webサイト", "web_page": "Webページ", "web_url": "URL", "web_link": "ハイパーリンク",
          "web_external_link": "外部リンク", "web_connect": "接続", "web_disconnect": "切断", "web_online": "オンライン", "web_offline": "オフライン"}

ALIASES = {"web_internet": "internet_globe", "web_external_link": "external_link", "web_disconnect": "disconnected"}
