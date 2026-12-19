"""カテゴリ 19：研究・学術活動"""
CATEGORY = "研究・学術活動"


def _t(shapes, s, dx, dy):
    """既存の形を縮小・移動して部品に使う（線の太さは icon() の non-scaling-stroke で変わらない）。"""
    return [x.replace(" ", f' transform="translate({dx} {dy}) scale({s})" ', 1) for x in shapes]


def _quote(cx, cy):
    """閉じ引用符（”）の 1 つ：上の丸と下へ伸びる尾。"""
    return (f'Y:<path d="M{cx - 9} {cy} A9 9 0 1 1 {cx + 9} {cy} C{cx + 9} {cy + 11} {cx + 3} {cy + 18} {cx - 5} {cy + 21} '
            f'C{cx - 1} {cy + 16} {cx + 1} {cy + 12} {cx + 1} {cy + 9} A9 9 0 0 1 {cx - 9} {cy} Z"/>')


_BULB = ['Y:<path d="M50 10 C30 10 19 27 23 43 C26 55 36 60 36 70 H64 C64 60 74 55 77 43 C81 27 70 10 50 10 Z"/>',
         'W:<rect x="37" y="70" width="26" height="11" rx="2"/>', 'N:<path d="M42 88 H58"/>']
_PEOPLE = ['W:<circle cx="66" cy="26" r="13"/>', 'W:<path d="M44 78 L51 50 H81 L88 78 Z"/>',
           'W:<circle cx="38" cy="36" r="15"/>', 'W:<path d="M12 92 L20 60 H56 L64 92 Z"/>']

ICONS = {
    # 段組みの紙：上に表題の帯、下に 2 段の本文
    "paper": ['W:<rect x="20" y="10" width="60" height="80" rx="3"/>', 'Y:<rect x="29" y="19" width="42" height="9" rx="1"/>',
              'N:<path d="M29 40 H45 M29 50 H45 M29 60 H45 M29 70 H45 M29 80 H40 M55 40 H71 M55 50 H71 M55 60 H71 M55 70 H71 M55 80 H66"/>'],
    # 本と虫眼鏡
    "literature_search": ['W:<path d="M36 46 C28 40 18 40 8 43 V86 C18 83 28 83 36 89 Z"/>',
                          'Y:<path d="M36 46 C44 40 54 40 64 43 V86 C54 83 44 83 36 89 Z"/>',
                          'N:<path d="M74 44 L89 59"/>', 'W:<circle cx="62" cy="31" r="19"/>', 'N:<path d="M52 28 A10 10 0 0 1 60 21"/>'],
    # 引用符の入った文書
    "citation": ['W:<path d="M16 10 H64 L84 30 V90 H16 Z"/>', 'N:<path d="M64 10 V30 H84"/>',
                 _quote(31, 33), _quote(55, 33), 'N:<path d="M28 70 H72 M28 80 H58"/>'],
    # 棚に並ぶ本の背。背の点の数が番号（1・2・3・4）
    "references": ['N:<path d="M8 88 H92"/>',
                   'W:<rect x="12" y="24" width="16" height="64" rx="2"/>', 'Y:<rect x="31" y="14" width="16" height="74" rx="2"/>',
                   'W:<rect x="50" y="30" width="16" height="58" rx="2"/>', 'W:<path d="M68 34 L82 30 L92 84 L78 88 Z"/>',
                   'K:<circle cx="20" cy="36" r="3"/>',
                   'K:<circle cx="39" cy="26" r="3"/>', 'K:<circle cx="39" cy="36" r="3"/>',
                   'K:<circle cx="58" cy="40" r="3"/>', 'K:<circle cx="58" cy="50" r="3"/>', 'K:<circle cx="58" cy="60" r="3"/>',
                   'N:<path d="M12 76 H28 M31 76 H47 M50 76 H66"/>'],
    # リング綴じのノートと鉛筆
    "lab_notebook": ['W:<rect x="16" y="10" width="56" height="80" rx="4"/>',
                     'N:<path d="M10 22 H22 M10 36 H22 M10 50 H22 M10 64 H22 M10 78 H22 M32 28 H62 M32 40 H62 M32 52 H52"/>',
                     'Y:<path d="M53 70 L80 43 L88 51 L61 78 Z"/>', 'W:<path d="M47 84 L53 70 L61 78 Z"/>', 'N:<path d="M75 48 L83 56"/>'],
    # 的と電球
    "research_theme": ['W:<circle cx="38" cy="62" r="28"/>', 'N:<circle cx="38" cy="62" r="17"/>', 'Y:<circle cx="38" cy="62" r="7"/>']
                      + _t(_BULB, 0.54, 46, 2),
    # 演台に立つ人とスクリーン
    "conference_talk": ['N:<path d="M67 52 V62"/>', 'W:<rect x="44" y="12" width="46" height="40" rx="3"/>',
                        'Y:<path d="M52 44 V34 H60 V44 Z"/>', 'Y:<path d="M66 44 V24 H74 V44 Z"/>', 'N:<path d="M50 44 H84"/>',
                        'W:<circle cx="26" cy="38" r="11"/>', 'W:<path d="M9 68 C9 50 43 50 43 68 Z"/>',
                        'W:<path d="M6 62 H46 L41 92 H11 Z"/>'],
    # 縦長のポスターと脚
    "poster": ['N:<path d="M34 82 L28 92 M66 82 L72 92"/>', 'W:<rect x="24" y="8" width="52" height="76" rx="2"/>',
               'Y:<rect x="32" y="16" width="36" height="9" rx="1"/>', 'N:<rect x="32" y="34" width="16" height="16"/>',
               'N:<path d="M54 36 H68 M54 44 H68 M32 60 H68 M32 68 H68 M32 76 H56"/>'],
    # 段組みの論文と丸付きチェック
    "peer_review": ['W:<rect x="12" y="10" width="54" height="76" rx="3"/>', 'N:<path d="M20 20 H58 M20 32 H34 M20 42 H34 M20 52 H34 M44 32 H58 M44 42 H58"/>',
                    'Y:<circle cx="66" cy="66" r="22"/>', 'N:<path d="M55 66 L63 74 L77 59"/>'],
    # 人物群とフラスコ
    "collaboration": _t(_PEOPLE, 0.7, -1, 27)
                     + ['W:<path d="M67 14 V40 L56 82 Q55 88 60 88 H84 Q89 88 88 82 L77 40 V14 Z"/>',
                        'Y:<path d="M61.2 62 H82.8 L88 82 Q89 88 84 88 H60 Q55 88 56 82 Z"/>', 'N:<path d="M63 14 H81"/>'],
}

LABELS = {"paper": "論文", "literature_search": "文献検索", "citation": "引用", "references": "参考文献", "lab_notebook": "実験ノート",
          "research_theme": "研究テーマ", "conference_talk": "学会発表", "poster": "ポスター発表", "peer_review": "査読", "collaboration": "共同研究"}
ALIASES = {}
