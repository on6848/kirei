"""カテゴリ 58：EC・オンライン決済"""
import math

CATEGORY = "EC・オンライン決済"


def _bag(x, y, w, h, f="W"):
    """買い物袋：本体（左上 x, y、幅 w、高さ h）と上に出る持ち手。"""
    cx, hr = x + w / 2, w * 0.22
    return [f'N:<path d="M{cx - hr:.1f} {y} V{y - 4} A{hr:.1f} {hr:.1f} 0 0 1 {cx + hr:.1f} {y - 4} V{y}"/>',
            f'{f}:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>']


def _cycle(cx, cy, r):
    """中心 (cx, cy)、半径 r の 2 本の弧と線の矢じり（metro_icons の cycle と同じ描き方）。"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    out = []
    for t0, t1 in ((-15, -165), (165, 15)):
        (x0, y0), (x1, y1) = P(t0), P(t1)
        a = math.radians(t1)
        dx, dy = math.sin(a), -math.cos(a)
        wing = []
        for s in (2.5, -2.5):
            cs, sn = math.cos(s), math.sin(s)
            wing.append(f"M{x1:.1f} {y1:.1f} l{(dx * cs - dy * sn) * 8:.1f} {(dx * sn + dy * cs) * 8:.1f}")
        out.append(f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 0 {x1:.1f} {y1:.1f} {" ".join(wing)}"/>')
    return out


def _awning(x0, x1, y0, y1, n=4):
    """店の日よけ：上辺 y0、下端 y1 の台形に、下辺を n 個の半円で波形にする。"""
    w = (x1 - x0) / n
    d = f"M{x0 + 6} {y0} H{x1 - 6} L{x1} {y1} "
    for i in range(n):
        d += f"A{w / 2:.1f} {w / 2:.1f} 0 0 1 {x1 - (i + 1) * w:.1f} {y1} "
    return f'Y:<path d="{d}Z"/>'


ICONS = {
    # 波形の日よけ付きの店と矢印カーソル
    "web_online_shop": ['W:<rect x="14" y="34" width="60" height="54" rx="2"/>', _awning(8, 80, 12, 34),
                        'N:<path d="M26 88 V58 H44 V88"/>',
                        'W:<path d="M58 50 V88 L67 80 L73 92 L80 89 L74 77 L86 76 Z"/>'],
    # 買い物袋と虫眼鏡
    "web_product_search": _bag(10, 30, 54, 58) + ['N:<path d="M74 74 L90 90"/>', 'Y:<circle cx="64" cy="62" r="17"/>',
                                                  'N:<path d="M56 59 A9 9 0 0 1 62 53"/>'],
    # ショッピングカート
    "web_cart": ['N:<path d="M8 18 H20 L30 66 H82"/>', 'Y:<path d="M23 28 H90 L82 56 H29 Z"/>', 'N:<path d="M45 28 L48 56 M66 28 L64 56"/>',
                 'W:<circle cx="36" cy="80" r="8"/>', 'W:<circle cx="76" cy="80" r="8"/>'],
    # 値札とハート
    "web_favorite_item": ['W:<path d="M10 12 H48 L90 54 L54 90 L10 46 Z"/>', 'N:<circle cx="26" cy="28" r="6"/>',
                          'Y:<path d="M54 78 C34 64 32 50 42 45 C49 42 54 48 54 51 C54 48 59 42 66 45 C76 50 74 64 54 78 Z"/>'],
    # 買い物袋と時計
    "web_order_history": _bag(10, 30, 54, 58) + ['Y:<circle cx="68" cy="68" r="22"/>', 'N:<path d="M68 54 V68 L78 74"/>',
                                                 'K:<circle cx="68" cy="68" r="3"/>'],
    # クレジットカード（磁気帯とチップ、番号の線）
    "web_credit_card": ['W:<rect x="8" y="18" width="84" height="60" rx="6"/>', 'Y:<rect x="8" y="30" width="84" height="12"/>',
                        'W:<rect x="18" y="50" width="16" height="12" rx="2"/>', 'N:<path d="M18 70 H48 M56 70 H80"/>'],
    # スマホと QR コード
    "web_qr_payment": ['W:<rect x="10" y="8" width="40" height="82" rx="6"/>', 'N:<path d="M24 82 H36"/>',
                       'Y:<rect x="38" y="30" width="54" height="54" rx="3"/>',
                       'W:<rect x="44" y="36" width="16" height="16" rx="1"/>', 'K:<rect x="49" y="41" width="6" height="6"/>',
                       'W:<rect x="70" y="36" width="16" height="16" rx="1"/>', 'K:<rect x="75" y="41" width="6" height="6"/>',
                       'W:<rect x="44" y="62" width="16" height="16" rx="1"/>', 'K:<rect x="49" y="67" width="6" height="6"/>',
                       'K:<rect x="70" y="62" width="6" height="6"/>', 'K:<rect x="80" y="72" width="6" height="6"/>',
                       'K:<rect x="70" y="76" width="5" height="5"/>'],
    # 財布と非接触の電波
    "web_e_wallet": ['W:<rect x="8" y="34" width="72" height="54" rx="6"/>', 'Y:<rect x="50" y="50" width="30" height="22" rx="4"/>',
                     'K:<circle cx="62" cy="61" r="4"/>',
                     'N:<path d="M67.4 24.7 A8 8 0 0 1 71.7 29.9 M70.8 17.5 A16 16 0 0 1 79.5 27.9 M74.1 10.2 A24 24 0 0 1 87.2 25.8"/>'],
    # カード（上）と循環矢印
    "web_subscription": ['W:<rect x="8" y="10" width="62" height="42" rx="5"/>', 'Y:<rect x="8" y="19" width="62" height="9"/>',
                         'N:<path d="M16 42 H34"/>', 'W:<circle cx="66" cy="66" r="25"/>'] + _cycle(66, 66, 15),
    # テープを貼った荷物と位置のピン
    "web_delivery_tracking": ['W:<rect x="8" y="46" width="48" height="42" rx="2"/>', 'Y:<rect x="26" y="46" width="12" height="16"/>',
                              'Y:<path d="M72 74 C64 62 54 54 54 38 A18 18 0 0 1 90 38 C90 54 80 62 72 74 Z"/>',
                              'W:<circle cx="72" cy="38" r="7"/>', 'N:<path d="M60 86 H86"/>'],
}

LABELS = {"web_online_shop": "オンラインショップ", "web_product_search": "商品検索", "web_cart": "カート",
          "web_favorite_item": "お気に入り商品", "web_order_history": "注文履歴", "web_credit_card": "クレジットカード決済",
          "web_qr_payment": "QRコード決済", "web_e_wallet": "電子ウォレット", "web_subscription": "サブスクリプション",
          "web_delivery_tracking": "配送追跡"}

ALIASES = {}
