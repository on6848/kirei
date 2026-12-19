"""カテゴリ 44：ネットワーク機器"""
CATEGORY = "ネットワーク機器"


def _plug(x, y, up=True):
    """LAN のプラグ：白い本体と接点の線、黄色のブーツ。(x, y) は本体の左上。up なら接点が上。"""
    body = f'W:<rect x="{x}" y="{y}" width="28" height="24" rx="2"/>'
    if up:
        return [body, f'N:<path d="M{x + 7} {y} V{y + 9} M{x + 14} {y} V{y + 9} M{x + 21} {y} V{y + 9}"/>',
                f'Y:<rect x="{x + 7}" y="{y + 24}" width="14" height="10" rx="2"/>']
    return [body, f'N:<path d="M{x + 7} {y + 24} V{y + 15} M{x + 14} {y + 24} V{y + 15} M{x + 21} {y + 24} V{y + 15}"/>',
            f'Y:<rect x="{x + 7}" y="{y - 10}" width="14" height="10" rx="2"/>']


def _port(x, y):
    """LAN の差し込み口（下に爪の切り欠きがある形）。"""
    return f'Y:<path d="M{x} {y} H{x + 12} V{y + 12} H{x + 9} V{y + 16} H{x + 3} V{y + 12} H{x} Z"/>'


ICONS = {
    "web_modem": ['N:<path d="M60 40 V26 H72"/>', 'W:<rect x="10" y="40" width="64" height="40" rx="5"/>',
                  'K:<circle cx="22" cy="52" r="3.5"/>', 'K:<circle cx="34" cy="52" r="3.5"/>', 'K:<circle cx="46" cy="52" r="3.5"/>',
                  'N:<path d="M20 68 H64"/>', 'N:<path d="M18 80 V86 M66 80 V86"/>',
                  'W:<rect x="72" y="10" width="18" height="30" rx="3"/>', 'Y:<rect x="76" y="18" width="10" height="12" rx="2"/>'],
    "web_access_point": ['N:<path d="M38 54 A17 17 0 0 1 62 54 M29 45 A30 30 0 0 1 71 45 M20 36 A43 43 0 0 1 80 36"/>',
                         'Y:<path d="M12 86 A38 20 0 0 1 88 86 Z"/>', 'K:<circle cx="50" cy="77" r="3.5"/>'],
    "web_switch": ['W:<rect x="8" y="26" width="84" height="48" rx="5"/>'] + [_port(x, 44) for x in (16, 36, 56, 76)]
                  + [f'K:<circle cx="{x + 6}" cy="35" r="2.5"/>' for x in (16, 36, 56, 76)],
    "web_lan_cable": ['N:<path d="M28 42 C28 66 72 34 72 58"/>'] + _plug(14, 8) + _plug(58, 68, up=False),
    "web_fiber_optic": ['N:<path d="M40 44 L76 18 M40 47 L80 40 M40 53 L80 60 M40 56 L76 82"/>',
                        'W:<rect x="8" y="38" width="34" height="24" rx="5"/>', 'N:<path d="M20 38 V62 M30 38 V62"/>',
                        'Y:<circle cx="80" cy="16" r="6"/>', 'Y:<circle cx="84" cy="39" r="6"/>', 'Y:<circle cx="84" cy="61" r="6"/>',
                        'Y:<circle cx="80" cy="84" r="6"/>'],
    "web_cell_tower": ['N:<path d="M66 13 A16 16 0 0 1 66 35 M74 6 A27 27 0 0 1 74 42 M34 13 A16 16 0 0 0 34 35 M26 6 A27 27 0 0 0 26 42"/>',
                       'W:<path d="M32 90 L50 32 L68 90 Z"/>', 'N:<path d="M40 64 H60 M37 74 L62 88 M63 74 L38 88"/>',
                       'Y:<circle cx="50" cy="24" r="8"/>'],
    "web_satellite": ['N:<path d="M30 36 H38 M62 36 H70 M50 48 V54 M34 72 Q50 82 66 72 M24 80 Q50 96 76 80"/>',
                      'W:<rect x="8" y="26" width="22" height="20" rx="2"/>', 'W:<rect x="70" y="26" width="22" height="20" rx="2"/>',
                      'N:<path d="M19 26 V46 M81 26 V46"/>', 'Y:<rect x="38" y="22" width="24" height="26" rx="3"/>',
                      'W:<path d="M38 54 H62 A12 8 0 0 1 38 54 Z"/>'],
    "web_submarine_cable": ['N:<path d="M8 20 Q15 13 22 20 T36 20 T50 20 T64 20 T78 20 T92 20 M8 34 Q15 27 22 34 T36 34"/>',
                            'W:<path d="M8 70 Q29 60 50 70 T92 70 V88 H8 Z"/>', 'N:<path d="M8 52 H92"/>',
                            'Y:<rect x="36" y="45" width="28" height="14" rx="7"/>'],
    "web_home_network": ['W:<path d="M12 46 L50 12 L88 46 V88 H12 Z"/>', 'N:<path d="M50 54 L29 72 M50 54 L71 72"/>',
                         'Y:<circle cx="50" cy="52" r="9"/>', 'W:<rect x="18" y="66" width="22" height="14" rx="2"/>',
                         'W:<rect x="60" y="66" width="22" height="14" rx="2"/>'],
}

LABELS = {"web_modem": "モデム", "web_router": "ルーター", "web_access_point": "Wi-Fiアクセスポイント", "web_switch": "ネットワークスイッチ",
          "web_lan_cable": "LANケーブル", "web_fiber_optic": "光ファイバー", "web_cell_tower": "通信アンテナ", "web_satellite": "衛星通信",
          "web_submarine_cable": "海底ケーブル", "web_home_network": "ホームネットワーク"}

ALIASES = {"web_router": "router"}
