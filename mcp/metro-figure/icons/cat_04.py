"""カテゴリ 04：開発・コード"""
import math
CATEGORY = "開発・コード"


def _asterisk(cx, cy, R, w):
    """太いアスタリスク（6 本の腕を 1 つの閉じた形にする）。腕と腕の間の内側の角は中心から w の距離。"""
    pts = []
    for i in range(6):  # 数学の向き（y 上向き）で反時計回りに角を並べ、最後に y を反転する
        a = math.radians(90 + 60 * i)
        ux, uy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
        pts += [(R * ux - w / 2 * nx, R * uy - w / 2 * ny), (R * ux + w / 2 * nx, R * uy + w / 2 * ny)]
        b = a + math.radians(30)
        pts.append((w * math.cos(b), w * math.sin(b)))
    pts = [(cx + x, cy - y) for x, y in pts]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


ICONS = {
    "terminal": ['W:<rect x="8" y="16" width="84" height="68" rx="6"/>', 'Y:<path d="M8 30 V22 A6 6 0 0 1 14 16 H86 A6 6 0 0 1 92 22 V30 Z"/>',
                 'N:<path d="M22 44 L36 56 L22 68 M44 70 H68"/>'],
    "function": ['W:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M64 24 C56 18 48 22 46 32 L38 70 C36 80 28 82 22 76 M32 44 H60"/>'],
    "variable": ['W:<path d="M14 40 H64 V88 H14 Z"/>', 'Y:<path d="M14 40 L32 22 H84 L64 40 Z"/>', 'W:<path d="M64 40 L84 22 V70 L64 88 Z"/>',
                 'N:<path d="M27 54 C34 51 37 56 39 64 C41 72 44 77 51 74 M51 54 C45 52 42 57 39 64 C36 71 33 76 27 74"/>'],
    "class_box": ['W:<rect x="16" y="12" width="68" height="76" rx="2"/>', 'Y:<rect x="16" y="12" width="68" height="22" rx="2"/>',
                  'N:<path d="M16 60 H84 M28 47 H66 M28 74 H60"/>'],
    "module_blocks": ['W:<rect x="18" y="46" width="12" height="8"/>', 'W:<rect x="12" y="54" width="76" height="32" rx="2"/>',
                      'Y:<rect x="42" y="16" width="12" height="8"/>', 'Y:<rect x="66" y="16" width="12" height="8"/>',
                      'Y:<rect x="34" y="24" width="52" height="30" rx="2"/>'],
    "package_box": ['W:<rect x="14" y="36" width="72" height="52" rx="2"/>', 'W:<rect x="10" y="22" width="80" height="16" rx="2"/>',
                    'Y:<rect x="43" y="22" width="14" height="38"/>'],
    "api_plug": ['W:<rect x="36" y="12" width="8" height="22" rx="2"/>', 'W:<rect x="56" y="12" width="8" height="22" rx="2"/>',
                 'Y:<rect x="28" y="34" width="44" height="30" rx="6"/>', 'W:<path d="M40 64 H60 L56 74 H44 Z"/>',
                 'N:<path d="M50 74 V78 C50 90 72 90 80 80"/>'],
    "sdk_toolbox": ['W:<path d="M72 46 V26 C62 24 60 12 66 8 H70 V18 H82 V8 H86 C92 12 90 24 80 26 V46 Z"/>',
                    'N:<path d="M28 46 V36 H52 V46"/>', 'W:<rect x="10" y="46" width="80" height="40" rx="4"/>',
                    'N:<path d="M10 60 H90"/>', 'Y:<rect x="34" y="54" width="16" height="12" rx="2"/>'],
    "regex": [f'W:<path d="{_asterisk(60, 42, 30, 12)}"/>', 'Y:<circle cx="22" cy="76" r="12"/>'],
}
LABELS = {"source_code": "コード", "terminal": "ターミナル", "function": "関数", "variable": "変数", "class_box": "クラス",
          "module_blocks": "モジュール", "package_box": "パッケージ", "api_plug": "API", "sdk_toolbox": "SDK", "regex": "正規表現"}
ALIASES = {"source_code": "code"}
