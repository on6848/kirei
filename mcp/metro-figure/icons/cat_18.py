"""カテゴリ 18：ハードウェア・計測"""
import math

CATEGORY = "ハードウェア・計測"


def _link(a, b, w=14):
    """点 a から点 b へ伸びる、端の丸い腕（回転した角丸の四角）。"""
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0) + w
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return (f'W:<rect x="{cx - L / 2:.1f}" y="{cy - w / 2:.1f}" width="{L:.1f}" height="{w}" rx="{w / 2}" '
            f'transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})"/>')


def _fan(cx, cy):
    d = ""
    for i in range(3):
        a = math.pi * 2 * i / 3 - math.pi / 2
        d += f"M{cx + 6 * math.cos(a):.1f} {cy + 6 * math.sin(a):.1f} L{cx + 14 * math.cos(a + 0.5):.1f} {cy + 14 * math.sin(a + 0.5):.1f} "
    return [f'Y:<circle cx="{cx}" cy="{cy}" r="15"/>', f'N:<path d="{d}"/>', f'W:<circle cx="{cx}" cy="{cy}" r="5"/>']


_PINS = "".join(f"M{p} 12 V26 M{p} 74 V88 M12 {p} H26 M74 {p} H88 " for p in (38, 50, 62))

ICONS = {
    "cpu": [f'N:<path d="{_PINS}"/>', 'W:<rect x="26" y="26" width="48" height="48" rx="4"/>',
            'Y:<rect x="38" y="38" width="24" height="24" rx="2"/>'],
    "gpu_card": ['W:<rect x="24" y="68" width="44" height="12" rx="1"/>', 'N:<path d="M32 70 V80 M40 70 V80 M48 70 V80 M56 70 V80"/>',
                 'W:<rect x="8" y="22" width="84" height="48" rx="5"/>'] + _fan(32, 46) + _fan(68, 46),
    "memory_module": ['Y:<rect x="12" y="62" width="76" height="14" rx="1"/>',
                      'N:<path d="M20 66 V76 M28 66 V76 M36 66 V76 M44 66 V76 M58 66 V76 M66 66 V76 M74 66 V76 M82 66 V76"/>',
                      'W:<path d="M8 24 H92 V66 H54 V72 H46 V66 H8 Z"/>',
                      'W:<rect x="17" y="34" width="16" height="22" rx="1"/>', 'W:<rect x="42" y="34" width="16" height="22" rx="1"/>',
                      'W:<rect x="67" y="34" width="16" height="22" rx="1"/>'],
    "circuit": ['N:<path d="M18 28 H34 M66 28 H82 V43 M82 57 V74 H62 M38 74 H18 V28 M70 43 H92 M70 57 H92"/>',
                'Y:<rect x="34" y="20" width="32" height="16" rx="2"/>',
                'W:<circle cx="50" cy="74" r="12"/>', 'N:<path d="M42 74 C45 66 48 66 50 74 C52 82 55 82 58 74"/>',
                'K:<circle cx="18" cy="28" r="4"/>', 'K:<circle cx="82" cy="74" r="4"/>'],
    "sensor": ['N:<path d="M50 32 A26 26 0 0 1 68 50 M50 20 A38 38 0 0 1 80 50 M50 8 A50 50 0 0 1 92 50"/>',
               'N:<path d="M22 80 V90 M46 80 V90"/>', 'W:<rect x="8" y="40" width="52" height="40" rx="5"/>',
               'Y:<circle cx="34" cy="60" r="12"/>', 'K:<circle cx="34" cy="60" r="4"/>'],
    "oscilloscope": ['N:<path d="M18 80 V88 M82 80 V88"/>', 'W:<rect x="8" y="16" width="84" height="64" rx="5"/>',
                     'W:<rect x="16" y="24" width="50" height="48" rx="2"/>',
                     'N:<path d="M20 48 C26 30 32 30 36 48 C40 66 46 66 50 48 C54 30 60 30 62 40"/>',
                     'Y:<circle cx="79" cy="36" r="6"/>', 'Y:<circle cx="79" cy="58" r="6"/>'],
    "robot_arm": ['W:<path d="M14 90 L20 78 H52 L58 90 Z"/>', _link((36, 72), (28, 38)), _link((28, 38), (64, 22)),
                  _link((64, 22), (72, 46), 12),
                  'W:<rect x="61" y="48" width="22" height="8" rx="2" transform="rotate(-18 72 52)"/>',
                  'N:<path d="M64 59 L66 70 M82 53 L86 64"/>',
                  'Y:<circle cx="36" cy="72" r="8"/>', 'Y:<circle cx="28" cy="38" r="8"/>', 'W:<circle cx="64" cy="22" r="7"/>'],
    "microcontroller": ['W:<rect x="16" y="18" width="72" height="64" rx="4"/>', 'W:<rect x="8" y="40" width="16" height="20" rx="2"/>',
                        'Y:<rect x="40" y="38" width="26" height="24" rx="2"/>'] +
                       [f'K:<circle cx="{x}" cy="{y}" r="3"/>' for y in (27, 73) for x in (30, 41, 52, 63, 74)],
    "power": ['Y:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M50 24 V50 M35.9 35.1 A22 22 0 1 0 64.1 35.1"/>'],
    "battery": ['W:<rect x="82" y="40" width="9" height="20" rx="2"/>', 'W:<rect x="8" y="28" width="74" height="44" rx="6"/>',
                'Y:<rect x="16" y="36" width="15" height="28" rx="2"/>', 'Y:<rect x="37" y="36" width="15" height="28" rx="2"/>'],
}

LABELS = {"cpu": "CPU", "gpu_card": "GPU", "memory_module": "メモリ", "circuit": "回路", "sensor": "センサー",
          "oscilloscope": "オシロスコープ", "robot_arm": "ロボットアーム", "microcontroller": "マイコン", "power": "電源",
          "battery": "バッテリー"}
ALIASES = {}
