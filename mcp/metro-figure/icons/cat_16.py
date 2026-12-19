"""カテゴリ 16：物理・化学"""
import math

CATEGORY = "物理・化学"


def _atom():
    orbits = [f'N:<ellipse cx="50" cy="50" rx="40" ry="14" transform="rotate({a} 50 50)"/>' for a in (0, 60, 120)]
    e = []
    for a, k in ((0, 1), (60, -1), (120, 1)):  # 各軌道の端に電子を 1 つ
        r = math.radians(a)
        e.append(f'W:<circle cx="{50 + 40 * k * math.cos(r):.1f}" cy="{50 + 40 * k * math.sin(r):.1f}" r="5"/>')
    return orbits + ['Y:<circle cx="50" cy="50" r="9"/>'] + e


def _sine():
    """正弦波 2 周期。山を黄、谷を白で塗り、軸を引く。"""
    out = []
    for k in range(4):
        x0 = 10 + k * 20
        pts = [f"{x0 + i:.1f} {50 - (1 if k % 2 == 0 else -1) * 24 * math.sin(math.pi * i / 20):.1f}" for i in range(0, 21)]
        out.append(f'{"Y" if k % 2 == 0 else "W"}:<path d="M{" L".join(pts)} Z"/>')
    return out + ['N:<path d="M8 50 H92"/>']


def _radiation():
    """放射線標識（三つ葉）。黄の円に黒の羽 3 枚と中心の点。"""
    out = ['Y:<circle cx="50" cy="50" r="38"/>']
    r0, r1 = 10, 31
    for c in (90, 210, 330):
        a0, a1 = math.radians(c - 30), math.radians(c + 30)
        P = lambda r, a: f"{50 + r * math.cos(a):.1f} {50 + r * math.sin(a):.1f}"
        out.append(f'K:<path d="M{P(r0, a0)} L{P(r1, a0)} A{r1} {r1} 0 0 1 {P(r1, a1)} L{P(r0, a1)} A{r0} {r0} 0 0 0 {P(r0, a0)} Z"/>')
    return out + ['K:<circle cx="50" cy="50" r="6"/>']


ICONS = {
    # 核（黄）と 3 本の電子軌道、軌道上の電子
    "atom": _atom(),
    # 結合した球（中心の原子を黄）
    "molecule": ['N:<path d="M46 52 L20 24 M46 52 L80 28 M46 52 L76 78 M46 52 L22 80"/>', 'W:<circle cx="20" cy="24" r="11"/>',
                 'W:<circle cx="80" cy="28" r="11"/>', 'W:<circle cx="76" cy="78" r="11"/>', 'W:<circle cx="22" cy="80" r="9"/>',
                 'Y:<circle cx="46" cy="52" r="16"/>'],
    # 三角フラスコと黄の液体
    "lab_flask": ['W:<path d="M42 12 V38 L18 82 Q15 90 24 90 H76 Q85 90 82 82 L58 38 V12 Z"/>',
                  'Y:<path d="M30 60 H70 L82 82 Q85 90 76 90 H24 Q15 90 18 82 Z"/>', 'N:<path d="M36 12 H64"/>',
                  'K:<circle cx="44" cy="74" r="3"/>', 'K:<circle cx="56" cy="80" r="3"/>'],
    # 傾けた試験管と黄の試料
    "test_tube": ['W:<path d="M35 8 V68 A15 15 0 0 0 65 68 V8 Z" transform="rotate(30 50 50)"/>',
                  'Y:<path d="M35 44 V68 A15 15 0 0 0 65 68 V44 Z" transform="rotate(30 50 50)"/>',
                  'N:<path d="M29 8 H71" transform="rotate(30 50 50)"/>'],
    # 温度計（黄の液柱と球）と目盛り
    "thermometer": ['W:<rect x="30" y="10" width="28" height="64" rx="14"/>', 'Y:<rect x="38" y="30" width="12" height="44" rx="6"/>',
                    'Y:<circle cx="44" cy="74" r="17"/>', 'N:<path d="M64 22 H76 M64 36 H72 M64 50 H76"/>'],
    # 正の電荷と、流れる向きの矢印
    "electric_current": ['W:<circle cx="20" cy="32" r="12"/>', 'W:<circle cx="50" cy="32" r="12"/>', 'W:<circle cx="80" cy="32" r="12"/>',
                         'N:<path d="M14 32 H26 M20 26 V38 M44 32 H56 M50 26 V38 M74 32 H86 M80 26 V38"/>',
                         'Y:<path d="M10 64 H62 V54 L90 70 L62 86 V76 H10 Z"/>'],
    # U 字の磁石（極を黄）と磁力線
    "magnetic_field": ['W:<path d="M20 46 H40 V60 A10 10 0 0 0 60 60 V46 H80 V60 A30 30 0 0 1 20 60 Z"/>',
                       'Y:<rect x="20" y="46" width="20" height="12"/>', 'Y:<rect x="60" y="46" width="20" height="12"/>',
                       'N:<path d="M30 40 C30 18 70 18 70 40 M22 40 C18 2 82 2 78 40"/>'],
    # 正弦波
    "sine_wave": _sine(),
    # プリズムと、入る光・分かれて出る光
    "prism": ['N:<path d="M8 40 L25 46 L62 50"/>', 'Y:<path d="M62 50 L92 52 L92 80 Z"/>', 'N:<path d="M62 50 L92 61 M62 50 L92 70"/>',
              'W:<path d="M42 14 L74 72 H10 Z"/>', 'N:<path d="M25 46 L62 50"/>'],
    # 放射線標識
    "radiation": _radiation(),
}

LABELS = {"atom": "原子", "molecule": "分子", "lab_flask": "実験", "test_tube": "試料", "thermometer": "温度", "electric_current": "電流",
          "magnetic_field": "磁場", "sine_wave": "波動", "prism": "光学", "radiation": "放射線"}
ALIASES = {}
