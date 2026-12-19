"""カテゴリ 45：接続方法"""
import math

CATEGORY = "接続方法"


def _band(cx, cy, r1, r2, a0=-45, a1=45):
    """中心 (cx, cy)、半径 r1〜r2、真上から a0〜a1 度の扇形の帯（r1=0 なら扇形）。cat_09 の _band に角度の範囲を足したもの。"""
    P = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = P(r2, a0), P(r2, a1)
    o = f"M{x0:.1f} {y0:.1f} A{r2} {r2} 0 0 1 {x1:.1f} {y1:.1f} "
    if r1 == 0:
        return o + f"L{cx} {cy} Z"
    (x2, y2), (x3, y3) = P(r1, a1), P(r1, a0)
    return o + f"L{x2:.1f} {y2:.1f} A{r1} {r1} 0 0 0 {x3:.1f} {y3:.1f} Z"


def _phone(x, y, w, h, fill="W"):
    """スマホ：外形・画面の線・下の点。"""
    return [f'{fill}:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>',
            f'N:<path d="M{x + 6} {y + 9} H{x + w - 6} M{x + 6} {y + h - 13} H{x + w - 6}"/>',
            f'K:<circle cx="{x + w / 2}" cy="{y + h - 6.5}" r="2.5"/>']


def _tower(cx, top, bottom, half, fill="W"):
    """電波塔：細い三角の塔と頂上の丸。"""
    return [f'{fill}:<path d="M{cx - half} {bottom} L{cx - 3} {top} H{cx + 3} L{cx + half} {bottom} Z"/>',
            f'N:<path d="M{cx - half * 0.55:.1f} {(top + 2 * bottom) / 3:.1f} H{cx + half * 0.55:.1f}"/>',
            f'Y:<circle cx="{cx}" cy="{top - 6}" r="6"/>']


ICONS = {
    # モバイル通信：スマホと電波塔
    "web_mobile_network": _phone(10, 30, 34, 60) + _tower(70, 30, 90, 16)
                          + ['N:<path d="M57 14 A18 18 0 0 0 57 34 M83 14 A18 18 0 0 1 83 34"/>'],
    # 5G 通信：5G の文字の札と電波
    "web_5g": [f'Y:<path d="{_band(50, 42, 0, 13)}"/>', f'W:<path d="{_band(50, 42, 20, 32)}"/>',
               'W:<rect x="12" y="46" width="76" height="42" rx="6"/>',
               'N:<path d="M45 55 H28 L26 66 C34 62 44 64 44 72 C44 80 34 82 26 78"/>',
               'N:<path d="M74 58 C70 54 56 53 55 66 C54 80 70 82 74 76 V69 H65"/>'],
    # テザリング：スマホから広がる接続線（ノート PC 2 台とタブレット）
    "web_tethering": ['N:<path d="M50 50 L22 22 M50 50 L78 22 M50 50 L78 78"/>',
                      'W:<rect x="8" y="10" width="28" height="20" rx="3"/>', 'W:<rect x="64" y="10" width="28" height="20" rx="3"/>',
                      'W:<rect x="64" y="66" width="28" height="22" rx="3"/>'] + _phone(30, 36, 26, 50, "Y"),
    # 公衆無線 LAN：ベンチと Wi-Fi
    "web_public_wifi": [f'Y:<path d="{_band(50, 46, 0, 14)}"/>', f'W:<path d="{_band(50, 46, 22, 36)}"/>',
                        'W:<rect x="10" y="54" width="80" height="12" rx="3"/>', 'W:<rect x="10" y="72" width="80" height="8" rx="3"/>',
                        'N:<path d="M20 66 V72 M80 66 V72 M20 80 V90 M80 80 V90"/>'],
    # VPN：トンネルの中を通る通信線
    "web_vpn": ['W:<path d="M14 88 V50 A36 36 0 0 1 86 50 V88 Z"/>', 'Y:<path d="M28 88 V54 A22 22 0 0 1 72 54 V88 Z"/>',
                'N:<path d="M8 72 H92"/>', 'K:<circle cx="40" cy="72" r="4"/>', 'K:<circle cx="60" cy="72" r="4"/>'],
    # プロキシ：端末とインターネットの間で中継するサーバー
    "web_proxy": ['N:<path d="M28 50 H38 M62 50 H66"/>',
                  'W:<rect x="8" y="34" width="20" height="32" rx="3"/>',
                  'Y:<rect x="38" y="22" width="24" height="56" rx="4"/>', 'K:<circle cx="45" cy="32" r="3"/>',
                  'K:<circle cx="45" cy="46" r="3"/>', 'N:<path d="M42 66 H58"/>',
                  'W:<circle cx="78" cy="50" r="13"/>', 'N:<path d="M65 50 H91 M78 37 C69 45 69 55 78 63 M78 37 C87 45 87 55 78 63"/>'],
    # メッシュ Wi-Fi：互いにつながる 3 台のアクセスポイント
    "web_mesh_wifi": ['N:<path d="M50 26 L20 74 H80 Z"/>',
                      'Y:<rect x="34" y="14" width="32" height="22" rx="8"/>', 'K:<circle cx="50" cy="25" r="3"/>',
                      'W:<rect x="6" y="64" width="32" height="22" rx="8"/>', 'K:<circle cx="22" cy="75" r="3"/>',
                      'W:<rect x="62" y="64" width="32" height="22" rx="8"/>', 'K:<circle cx="78" cy="75" r="3"/>'],
    # ローミング：二つの電波塔と移動の矢印
    "web_roaming": _tower(20, 34, 90, 12) + _tower(80, 34, 90, 12)
                   + ['Y:<path d="M32 54 H56 V44 L72 60 L56 76 V66 H32 Z"/>'],
}

LABELS = {"web_wifi": "Wi-Fi", "web_wired": "有線接続", "web_mobile_network": "モバイル通信", "web_5g": "5G通信",
          "web_tethering": "テザリング", "web_public_wifi": "公衆無線LAN", "web_vpn": "VPN", "web_proxy": "プロキシ",
          "web_mesh_wifi": "メッシュWi-Fi", "web_roaming": "ローミング"}

ALIASES = {"web_wifi": "wifi", "web_wired": "lan_cable"}
