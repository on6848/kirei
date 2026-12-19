"""カテゴリ 17：生物・医工学"""
import math

CATEGORY = "生物・医工学"


def _dna():
    """縦に 2 周期の二重らせん。横棒（塩基対）を黄の帯で描き、その上に 2 本の鎖を重ねる。"""
    def strand(ph):
        pts = [(50 + 30 * math.sin(2 * math.pi * (y - 10) / 54 + ph), y) for y in range(10, 92, 2)]
        return "M" + " L".join(f"{x:.1f} {y}" for x, y in pts)
    rungs, thin = [], ""
    for c in (23.5, 50.5, 77.5):  # 鎖の間がいちばん開く高さに黄の帯、その上下に細い線
        rungs.append(f'Y:<rect x="26" y="{c - 4:.1f}" width="48" height="8" rx="2"/>')
        for y in (c - 10, c + 10):
            w = 30 * abs(math.sin(2 * math.pi * (y - 10) / 54))
            thin += f"M{50 - w:.1f} {y:.1f} H{50 + w:.1f} "
    rungs.insert(0, f'N:<path d="{thin}"/>')
    return rungs + [f'N:<path d="{strand(0)}"/>', f'N:<path d="{strand(math.pi)}"/>']


def _microbe():
    """黄の丸い体と、先に黒い点の付いた突起 8 本。"""
    out = []
    d = ""
    for i in range(8):
        a = math.pi * 2 * i / 8 + math.pi / 8
        x0, y0 = 50 + 26 * math.cos(a), 50 + 26 * math.sin(a)
        x1, y1 = 50 + 37 * math.cos(a), 50 + 37 * math.sin(a)
        d += f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f} "
        out.append(f'K:<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.5"/>')
    return [f'N:<path d="{d}"/>', 'Y:<circle cx="50" cy="50" r="26"/>', 'W:<circle cx="42" cy="44" r="7"/>',
            'K:<circle cx="60" cy="58" r="3.5"/>', 'K:<circle cx="56" cy="38" r="3"/>'] + out


ICONS = {
    "dna": _dna(),
    "cell": ['W:<path d="M50 12 C72 10 90 28 88 50 C86 72 70 90 48 88 C26 86 10 70 12 48 C14 28 30 13 50 12 Z"/>',
             'Y:<circle cx="44" cy="46" r="15"/>', 'K:<circle cx="40" cy="42" r="4"/>',
             'N:<path d="M62 68 C66 62 76 62 76 68 C76 74 66 74 62 68 Z"/>', 'K:<circle cx="68" cy="34" r="3"/>',
             'K:<circle cx="30" cy="70" r="3"/>'],
    "microbe": _microbe(),
    "microscope": ['W:<rect x="20" y="81" width="60" height="9" rx="3"/>',
                   'W:<path d="M56 81 V68 C80 62 84 30 54 22 L50 32 C68 38 68 56 50 60 V81 Z"/>',
                   'W:<rect x="22" y="58" width="36" height="7" rx="2"/>',
                   'Y:<rect x="30" y="16" width="16" height="36" rx="2" transform="rotate(-24 38 34)"/>',
                   'W:<rect x="28" y="8" width="18" height="8" rx="2" transform="rotate(-24 38 34)"/>'],
    "protein": ['W:<path d="M14 18 H72 A19 19 0 0 1 72 56 H28 A7 7 0 0 0 28 70 H70 V82 H28 A19 19 0 0 1 28 44 H72 A7 7 0 0 0 72 30 H14 Z"/>',
                'Y:<path d="M68 62 L90 76 L68 90 Z"/>'],
    "neuron": ['N:<path d="M26 30 L12 18 M12 18 L8 28 M12 18 L22 9 M40 22 L44 8 M44 8 L54 10 M26 46 L10 54 M10 54 L9 66 '
               'M46 46 L84 84 M84 84 L91 80 M84 84 L80 91"/>',
               'Y:<circle cx="36" cy="36" r="17"/>', 'K:<circle cx="36" cy="36" r="5"/>',
               'W:<rect x="49" y="48" width="18" height="12" rx="6" transform="rotate(45 58 54)"/>',
               'W:<rect x="63" y="62" width="18" height="12" rx="6" transform="rotate(45 72 68)"/>'],
    "heartbeat": ['W:<path d="M50 86 L18 54 C6 42 10 18 30 16 C40 15 46 21 50 28 C54 21 60 15 70 16 C90 18 94 42 82 54 Z"/>',
                  'N:<path d="M8 50 H30 L37 38 L46 66 L55 30 L62 50 H92"/>'],
    "biometrics": ['W:<circle cx="26" cy="28" r="13"/>', 'Y:<path d="M8 88 L14 54 H38 L44 88 Z"/>',
                   'W:<rect x="52" y="24" width="40" height="44" rx="5"/>',
                   'N:<path d="M56 50 H63 L67 40 L72 60 L77 46 H88"/>'],
    "specimen": ['W:<rect x="26" y="10" width="48" height="16" rx="3"/>', 'N:<path d="M36 13 V23 M44 13 V23 M52 13 V23 M60 13 V23 M68 13 V23"/>',
                 'W:<path d="M30 26 H70 V82 C70 87 67 90 62 90 H38 C33 90 30 87 30 82 Z"/>',
                 'Y:<rect x="30" y="44" width="40" height="26"/>', 'N:<path d="M37 52 H63 M37 62 H55"/>'],
    "phylogenetic_tree": ['N:<path d="M10 50 H26 M26 27 V73 M26 27 H48 M48 16 V38 M48 16 H73 M48 38 H73 M26 73 H42 M42 62 V84 M42 62 H73 M42 84 H73"/>',
                          'W:<circle cx="80" cy="16" r="7"/>', 'W:<circle cx="80" cy="38" r="7"/>',
                          'Y:<circle cx="80" cy="62" r="7"/>', 'Y:<circle cx="80" cy="84" r="7"/>'],
}

LABELS = {"dna": "DNA", "cell": "細胞", "microbe": "微生物", "microscope": "顕微鏡", "protein": "タンパク質", "neuron": "神経",
          "heartbeat": "心拍", "biometrics": "生体計測", "specimen": "検体", "phylogenetic_tree": "生物系統樹"}
ALIASES = {}
