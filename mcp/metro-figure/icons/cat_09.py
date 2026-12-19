"""カテゴリ 09：ネットワーク・通信"""
import math

CATEGORY = "ネットワーク・通信"


def _band(cx, cy, r1, r2, deg=45):
    """中心 (cx, cy)、内側の半径 r1・外側の半径 r2、真上から左右 deg 度に開いた扇形の帯（r1=0 なら扇形）。"""
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    o = f"M{cx - r2 * s:.1f} {cy - r2 * c:.1f} A{r2} {r2} 0 0 1 {cx + r2 * s:.1f} {cy - r2 * c:.1f} "
    if r1 == 0:
        return o + f"L{cx} {cy} Z"
    return o + f"L{cx + r1 * s:.1f} {cy - r1 * c:.1f} A{r1} {r1} 0 0 0 {cx - r1 * s:.1f} {cy - r1 * c:.1f} Z"


ICONS = {
    "internet_globe": ['W:<circle cx="50" cy="50" r="37"/>', 'Y:<ellipse cx="50" cy="50" rx="15" ry="37"/>',
                       'N:<path d="M13 50 H87 M18 32 H82 M18 68 H82"/>'],
    "wifi": [f'Y:<path d="{_band(50, 84, 0, 18)}"/>', f'W:<path d="{_band(50, 84, 28, 40)}"/>',
             f'W:<path d="{_band(50, 84, 50, 62)}"/>'],
    "lan_cable": ['W:<rect x="40" y="62" width="20" height="14" rx="2"/>', 'W:<rect x="45" y="76" width="10" height="14"/>',
                  'W:<rect x="24" y="12" width="52" height="50" rx="4"/>', 'Y:<rect x="32" y="20" width="36" height="16" rx="1"/>',
                  'N:<path d="M41 20 V36 M50 20 V36 M59 20 V36"/>'],
    "router": ['N:<path d="M26 52 L20 22 M74 52 L80 22"/>', 'Y:<circle cx="20" cy="17" r="6"/>', 'Y:<circle cx="80" cy="17" r="6"/>',
               'W:<rect x="10" y="52" width="80" height="30" rx="6"/>', 'K:<circle cx="26" cy="67" r="4"/>',
               'K:<circle cx="40" cy="67" r="4"/>', 'N:<path d="M56 67 H78"/>'],
    "network_topology": ['N:<path d="M50 50 L30 28 M50 50 L70 28 M50 50 L30 72 M50 50 L70 72"/>',
                         'W:<rect x="10" y="12" width="28" height="20" rx="3"/>', 'W:<rect x="62" y="12" width="28" height="20" rx="3"/>',
                         'W:<rect x="10" y="66" width="28" height="20" rx="3"/>', 'W:<rect x="62" y="66" width="28" height="20" rx="3"/>',
                         'Y:<circle cx="50" cy="50" r="12"/>'],
    "two_way": ['Y:<path d="M10 25 H60 V14 L88 32 L60 50 V39 H10 Z"/>', 'W:<path d="M90 61 H40 V50 L12 68 L40 86 V75 H90 Z"/>'],
    "packet": ['N:<path d="M8 74 H88 M78 64 L88 74 L78 84"/>', 'W:<rect x="12" y="44" width="26" height="24" rx="2"/>',
               'Y:<rect x="44" y="34" width="34" height="34" rx="2"/>', 'N:<path d="M44 46 H78"/>'],
    "latency": ['N:<path d="M51.7 21.9 A38 38 0 0 1 76.1 46.3 M54.8 12.3 A48 48 0 0 1 85.7 43.2"/>',
                'Y:<circle cx="40" cy="58" r="30"/>', 'N:<path d="M40 38 V58 L54 66"/>', 'K:<circle cx="40" cy="58" r="3"/>'],
    "bandwidth": ['W:<path d="M10 12 H80 L86 17 L80 22 H10 Z"/>', 'W:<path d="M10 32 H76 L88 41 L76 50 H10 Z"/>',
                  'Y:<path d="M10 60 H72 L90 74 L72 88 H10 Z"/>'],
    "disconnected": ['N:<path d="M8 50 H14 M86 50 H92 M40 42 H50 M40 58 H50 M47 16 L51 26 M63 16 L59 26 M47 84 L51 74 M63 84 L59 74"/>',
                     'W:<rect x="14" y="32" width="26" height="36" rx="3"/>', 'Y:<rect x="60" y="32" width="26" height="36" rx="3"/>'],
}

LABELS = {"internet_globe": "インターネット", "wifi": "Wi-Fi", "lan_cable": "有線接続", "router": "ルーター",
          "network_topology": "ネットワーク構成", "two_way": "通信", "packet": "パケット", "latency": "通信遅延",
          "bandwidth": "帯域幅", "disconnected": "接続切断"}

ALIASES = {}
