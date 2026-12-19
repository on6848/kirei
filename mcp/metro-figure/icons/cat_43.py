"""カテゴリ 43：検索・情報発見"""
CATEGORY = "検索・情報発見"


def _mag(cx=68, cy=68, r=16):
    """右下に重ねる小さな虫眼鏡（柄、白いレンズ、光の弧）。下の図柄の上に描く。"""
    h = r * 0.71
    return [f'N:<path d="M{cx + h:.1f} {cy + h:.1f} L88 88"/>', f'W:<circle cx="{cx}" cy="{cy}" r="{r}"/>',
            f'N:<path d="M{cx - r * 0.55:.1f} {cy - 2} A{r * 0.55:.1f} {r * 0.55:.1f} 0 0 1 {cx - 2} {cy - r * 0.55:.1f}"/>']


def _page(x, y, w, h, fill="W"):
    """右上を折った紙と折り目。"""
    return [f'{fill}:<path d="M{x} {y} H{x + w - 9} L{x + w} {y + 9} V{y + h} H{x} Z"/>',
            f'N:<path d="M{x + w - 9} {y} V{y + 9} H{x + w}"/>']


_FRAME = 'W:<rect x="10" y="12" width="66" height="54" rx="5"/>'

ICONS = {
    "web_search": ['N:<path d="M62 62 L86 86"/>', 'W:<circle cx="42" cy="42" r="28"/>', 'Y:<ellipse cx="42" cy="42" rx="11" ry="28"/>',
                   'N:<path d="M14 42 H70 M18 28 H66 M18 56 H66"/>'],
    "web_image_search": [_FRAME, 'Y:<circle cx="27" cy="28" r="7"/>', 'N:<path d="M10 58 L32 40 L46 52 L56 44 L70 56"/>'] + _mag(),
    "web_video_search": [_FRAME, 'Y:<path d="M32 24 L54 38 L32 52 Z"/>'] + _mag(),
    "web_voice_search": ['Y:<rect x="24" y="10" width="24" height="40" rx="12"/>', 'N:<path d="M16 38 A20 20 0 0 0 56 38 M36 58 V70 M24 72 H48"/>']
                        + _mag(70, 66),
    "web_search_suggest": ['W:<rect x="10" y="10" width="80" height="22" rx="11"/>', 'N:<path d="M80 26 L84 30"/>',
                           'N:<circle cx="76" cy="21" r="5"/>', 'N:<path d="M20 21 H50"/>',
                           'W:<rect x="10" y="40" width="80" height="50" rx="4"/>', 'Y:<rect x="16" y="46" width="68" height="13" rx="2"/>',
                           'N:<path d="M24 52.5 H62 M24 68 H70 M24 81 H56"/>'],
    "web_trending_search": ['N:<path d="M62 62 L86 86"/>', 'W:<circle cx="42" cy="42" r="28"/>',
                            'Y:<path d="M42 20 C54 32 56 42 54 50 A12 12 0 0 1 30 50 C30 43 33 38 37 33 C39 39 41 41 43 39 C45 33 45 27 42 20 Z"/>'],
    "web_search_results": ['Y:<rect x="10" y="12" width="14" height="14" rx="2"/>', 'N:<path d="M32 19 H88"/>',
                           'W:<rect x="10" y="36" width="14" height="14" rx="2"/>', 'N:<path d="M32 43 H74"/>',
                           'W:<rect x="10" y="60" width="14" height="14" rx="2"/>', 'N:<path d="M32 67 H44"/>'] + _mag(),
    "web_related_pages": ['N:<path d="M23 26 H77 M23 26 L50 72 M77 26 L50 72"/>'] + _page(10, 10, 28, 34, "Y") + _page(62, 10, 28, 34)
                         + _page(36, 56, 28, 34),
    "web_sitemap": ['N:<path d="M22 40 V79 M22 51 H50 M22 79 H50"/>'] + _page(8, 8, 30, 32, "Y") + _page(50, 40, 32, 22)
                   + _page(50, 68, 32, 22),
}

LABELS = {"web_search": "Web検索", "web_image_search": "画像検索", "web_video_search": "動画検索", "web_voice_search": "音声検索",
          "web_search_suggest": "検索候補", "web_trending_search": "人気検索", "web_search_filter": "検索フィルター",
          "web_search_results": "検索結果", "web_related_pages": "関連ページ", "web_sitemap": "サイトマップ"}

ALIASES = {"web_search_filter": "filter_funnel"}
