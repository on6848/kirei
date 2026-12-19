"""カテゴリ 47：Webの仕組み"""
import math

CATEGORY = "Webの仕組み"


def _cookie():
    """クッキー：右上をかじった円（白）と、黄のチップ 3 つ、黒の粒 2 つ。"""
    cx, cy, r, bx, by, br = 50, 50, 37, 82, 20, 16
    d = math.hypot(bx - cx, by - cy)
    a = math.atan2(by - cy, bx - cx)
    t = math.acos((r * r + d * d - br * br) / (2 * r * d))
    p1 = (cx + r * math.cos(a - t), cy + r * math.sin(a - t))
    p2 = (cx + r * math.cos(a + t), cy + r * math.sin(a + t))
    body = (f'W:<path d="M{p2[0]:.1f} {p2[1]:.1f} A{r} {r} 0 1 1 {p1[0]:.1f} {p1[1]:.1f} '
            f'A{br} {br} 0 0 0 {p2[0]:.1f} {p2[1]:.1f} Z"/>')
    return [body, 'Y:<circle cx="34" cy="42" r="7"/>', 'Y:<circle cx="58" cy="62" r="7"/>', 'Y:<circle cx="30" cy="70" r="5"/>',
            'K:<circle cx="50" cy="38" r="3.5"/>', 'K:<circle cx="72" cy="46" r="3.5"/>']


# 数字の並び（1.1.1 の形）：縦棒と小数点
def _digits(xs, dots, y0, y1):
    return ['N:<path d="' + " ".join(f"M{x} {y0} V{y1}" for x in xs) + '"/>'] + [f'K:<circle cx="{x}" cy="{y1}" r="3"/>' for x in dots]


ICONS = {
    # ドメイン：地球と、右下に重なる名札
    "web_domain": ['W:<circle cx="42" cy="40" r="30"/>', 'N:<ellipse cx="42" cy="40" rx="12" ry="30"/>',
                   'N:<path d="M12 40 H72 M17 25 H67 M17 55 H67"/>',
                   'Y:<path d="M50 58 H88 V88 H50 L38 73 Z"/>', 'K:<circle cx="51" cy="73" r="3.5"/>', 'N:<path d="M62 73 H80"/>'],
    # DNS：名札から下向きの矢印、数字の並んだ箱
    "web_dns": ['W:<path d="M26 10 H86 V40 H26 L14 25 Z"/>', 'K:<circle cx="27" cy="25" r="3.5"/>', 'N:<path d="M38 25 H76"/>',
                'N:<path d="M50 44 V60 M42 52 L50 60 L58 52"/>', 'Y:<rect x="12" y="64" width="76" height="26" rx="3"/>']
               + _digits([24, 32, 48, 64, 72], [40, 56], 70, 83),
    # IPアドレス：画面に数字の並び
    "web_ip_address": ['W:<rect x="10" y="14" width="80" height="54" rx="5"/>', 'Y:<rect x="19" y="23" width="62" height="36" rx="2"/>',
                       'N:<path d="M43 68 L39 84 H61 L57 68 M28 86 H72"/>'] + _digits([28, 36, 52, 68, 76], [44, 60], 32, 50),
    # HTTP：二枚のページの間を行き来する太い矢印
    "web_http": ['W:<path d="M8 16 H24 L32 24 V84 H8 Z"/>', 'N:<path d="M24 16 V24 H32 M13 40 H27 M13 52 H27 M13 64 H27"/>',
                 'W:<path d="M68 16 H84 L92 24 V84 H68 Z"/>', 'N:<path d="M84 16 V24 H92 M73 40 H87 M73 52 H87 M73 64 H87"/>',
                 'Y:<path d="M36 32 H52 V24 L64 35 L52 46 V38 H36 Z"/>', 'W:<path d="M64 62 H48 V54 L36 65 L48 76 V68 H64 Z"/>'],
    # HTTPS：ブラウザ画面と、右下の南京錠
    "web_https": ['W:<rect x="8" y="12" width="74" height="62" rx="5"/>', 'N:<path d="M8 27 H82 M18 42 H46 M18 56 H40"/>',
                  'K:<circle cx="17" cy="19.5" r="3"/>', 'K:<circle cx="26" cy="19.5" r="3"/>',
                  'N:<path d="M61 60 V51 A11 11 0 0 1 83 51 V60"/>', 'Y:<rect x="52" y="60" width="40" height="30" rx="4"/>',
                  'K:<circle cx="72" cy="72" r="3.5"/>', 'N:<path d="M72 75 V81"/>'],
    # Cookie：かじったクッキー
    "web_cookie": _cookie(),
    # キャッシュ：ページが一時保存の箱に入る
    "web_cache": ['W:<path d="M30 10 H58 L70 22 V62 H30 Z"/>', 'N:<path d="M58 10 V22 H70 M38 32 H60 M38 42 H60"/>',
                  'Y:<rect x="12" y="50" width="76" height="38" rx="3"/>', 'N:<path d="M38 66 H62 V74 H38 Z"/>'],
    # セッション：人物から画面へ続く接続線
    "web_session": ['W:<circle cx="26" cy="32" r="13"/>', 'W:<path d="M8 84 L14 54 H38 L44 84 Z"/>',
                    'N:<path d="M44 70 H73 V44"/>', 'K:<circle cx="54" cy="70" r="3.5"/>', 'K:<circle cx="64" cy="70" r="3.5"/>',
                    'W:<rect x="54" y="14" width="38" height="30" rx="3"/>', 'Y:<rect x="60" y="20" width="26" height="18" rx="2"/>'],
    # リダイレクト：左のページから曲がって右のページへ向かう矢印
    "web_redirect": ['W:<path d="M8 42 H28 L38 52 V90 H8 Z"/>', 'N:<path d="M28 42 V52 H38 M15 64 H30 M15 76 H30"/>',
                     'Y:<path d="M62 42 H82 L92 52 V90 H62 Z"/>', 'N:<path d="M82 42 V52 H92"/>',
                     'N:<path d="M23 37 V28 C23 4 77 4 77 28 V35 M68 27 L77 36 L86 27"/>'],
    # WebSocket：端末とサーバーの間に、向きが逆の二本の通信線
    "web_websocket": ['W:<rect x="8" y="26" width="32" height="28" rx="3"/>', 'Y:<rect x="13" y="31" width="22" height="18" rx="2"/>',
                      'N:<path d="M24 54 V62 M16 64 H32"/>',
                      'N:<path d="M44 38 H60 M53 31 L60 38 L53 45 M60 62 H44 M51 55 L44 62 L51 69"/>',
                      'W:<rect x="64" y="14" width="28" height="72" rx="3"/>', 'N:<path d="M64 38 H92 M64 62 H92"/>',
                      'K:<circle cx="72" cy="26" r="3"/>', 'K:<circle cx="72" cy="50" r="3"/>', 'K:<circle cx="72" cy="74" r="3"/>'],
}

LABELS = {"web_domain": "ドメイン", "web_dns": "DNS", "web_ip_address": "IPアドレス", "web_http": "HTTP", "web_https": "HTTPS",
          "web_cookie": "Cookie", "web_cache": "キャッシュ", "web_session": "セッション", "web_redirect": "リダイレクト",
          "web_websocket": "WebSocket"}

ALIASES = {}
