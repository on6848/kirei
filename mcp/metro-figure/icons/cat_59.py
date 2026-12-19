"""カテゴリ 59：Web制作・運営"""
import math

CATEGORY = "Web制作・運営"


def _brush(ax, ay, tx, ty):
    """絵筆：柄（白）、口金（白）、穂先（黄）。柄の端 (ax, ay) から穂先 (tx, ty) へ。"""
    L = math.hypot(tx - ax, ty - ay)
    ux, uy = (tx - ax) / L, (ty - ay) / L
    vx, vy = -uy, ux
    P = lambda s, t: f"{ax + ux * s + vx * t:.1f} {ay + uy * s + vy * t:.1f}"
    quad = lambda s0, s1, w0, w1: f"M{P(s0, -w0)} L{P(s1, -w1)} L{P(s1, w1)} L{P(s0, w0)} Z"
    tip = f"M{P(L * 0.62, -8)} C{P(L * 0.8, -9)} {P(L * 0.92, -4)} {P(L, 0)} C{P(L * 0.92, 4)} {P(L * 0.8, 9)} {P(L * 0.62, 8)} Z"
    return [f'W:<path d="{quad(0, L * 0.5, 4.5, 5.5)}"/>', f'W:<path d="{quad(L * 0.5, L * 0.62, 7, 8)}"/>', f'Y:<path d="{tip}"/>']


def _ring(cx, cy, r1, r2):
    """(cx, cy) を中心に、真上から右までの四分の一の帯。"""
    return (f'W:<path d="M{cx} {cy - r2} A{r2} {r2} 0 0 1 {cx + r2} {cy} L{cx + r1} {cy} '
            f'A{r1} {r1} 0 0 0 {cx} {cy - r1} Z"/>')


_WIN_DOTS = ['K:<circle cx="17" cy="20" r="3"/>', 'K:<circle cx="28" cy="20" r="3"/>']

ICONS = {
    # HTML：山括弧（</>）を入れた折り目付きのページ
    "web_html": ['W:<path d="M30 10 H66 L82 26 V90 H30 Z"/>', 'N:<path d="M66 10 V26 H82"/>',
                 'Y:<rect x="12" y="42" width="64" height="38" rx="3"/>',
                 'N:<path d="M30 50 L20 61 L30 72 M58 50 L68 61 L58 72 M48 48 L40 74"/>'],
    # CSS：ページと絵筆
    "web_css": ['W:<path d="M12 10 H50 L66 26 V90 H12 Z"/>', 'N:<path d="M50 10 V26 H66 M22 44 H48 M22 58 H42 M22 72 H36"/>']
               + _brush(88, 12, 50, 88),
    # JavaScript：JS の文字を入れたコード画面
    "web_javascript": ['W:<rect x="8" y="12" width="84" height="76" rx="5"/>', 'N:<path d="M8 28 H92"/>', *_WIN_DOTS,
                       'Y:<rect x="18" y="36" width="64" height="44" rx="3"/>',
                       'N:<path d="M44 44 V64 C44 75 28 75 28 66"/>',
                       'N:<path d="M72 47 C68 41 56 42 56 50 C56 58 72 55 72 64 C72 73 58 74 55 67"/>'],
    # レスポンシブ表示：PC とスマホ
    "web_responsive": ['W:<rect x="8" y="14" width="64" height="48" rx="4"/>', 'N:<path d="M36 62 V76 M24 78 H48"/>',
                       'Y:<rect x="58" y="34" width="34" height="56" rx="5"/>', 'W:<rect x="64" y="42" width="22" height="34" rx="2"/>',
                       'K:<circle cx="75" cy="83" r="2.5"/>'],
    # アクセシビリティ：両腕を広げた人物（丸の中）
    "web_accessibility": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<circle cx="50" cy="27" r="9"/>',
                          'N:<path d="M24 41 L50 46 L76 41 M50 46 V62 L38 80 M50 62 L62 80"/>'],
    # 多言語対応：地球と二種類の文字（A と 文）
    "web_multilingual": ['W:<circle cx="50" cy="30" r="22"/>', 'Y:<ellipse cx="50" cy="30" rx="9" ry="22"/>', 'N:<path d="M28 30 H72"/>',
                         'W:<rect x="8" y="58" width="36" height="32" rx="4"/>', 'N:<path d="M16 85 L26 63 L36 85 M20 77 H32"/>',
                         'Y:<rect x="56" y="58" width="36" height="32" rx="4"/>',
                         'N:<path d="M74 61 V65 M63 67 H85 M68 67 C70 77 77 83 85 86 M80 67 C78 77 71 83 63 86"/>'],
    # RSS：点と二本の円弧
    "web_rss": ['Y:<rect x="12" y="12" width="76" height="76" rx="14"/>', 'W:<circle cx="28" cy="72" r="8"/>',
                _ring(26, 74, 20, 30), _ring(26, 74, 40, 50)],
    # SEO：検索結果と上向き矢印
    "web_seo": ['W:<rect x="8" y="10" width="58" height="80" rx="5"/>', 'N:<rect x="16" y="18" width="40" height="12" rx="6"/>',
                'K:<circle cx="19" cy="46" r="3"/>', 'K:<circle cx="19" cy="62" r="3"/>', 'K:<circle cx="19" cy="78" r="3"/>',
                'N:<path d="M28 46 H54 M28 62 H50 M28 78 H52"/>',
                'Y:<path d="M76 12 L92 36 H82 V88 H70 V36 H60 Z"/>'],
    # アクセス解析：ブラウザと棒グラフ
    "web_analytics": ['W:<rect x="8" y="12" width="84" height="76" rx="5"/>', 'N:<path d="M8 28 H92"/>', *_WIN_DOTS,
                      'W:<rect x="22" y="58" width="13" height="22"/>', 'Y:<rect x="44" y="40" width="13" height="40"/>',
                      'W:<rect x="66" y="50" width="13" height="30"/>', 'N:<path d="M16 80 H84"/>'],
    # サイト公開：ページとロケット
    "web_publish": ['W:<path d="M8 30 H30 L40 40 V90 H8 Z"/>', 'N:<path d="M30 30 V40 H40 M16 54 H32 M16 66 H32 M16 78 H27"/>',
                    'W:<path d="M58 46 L46 60 V72 L58 64 Z"/>', 'W:<path d="M80 46 L92 60 V72 L80 64 Z"/>',
                    'Y:<path d="M63 62 L69 82 L75 62 Z"/>', 'W:<path d="M69 8 C82 18 85 38 80 62 H58 C53 38 56 18 69 8 Z"/>',
                    'Y:<circle cx="69" cy="32" r="7"/>'],
}

LABELS = {"web_html": "HTML", "web_css": "CSS", "web_javascript": "JavaScript", "web_responsive": "レスポンシブ表示",
          "web_accessibility": "アクセシビリティ", "web_multilingual": "多言語対応", "web_rss": "RSS", "web_seo": "SEO",
          "web_analytics": "アクセス解析", "web_publish": "サイト公開"}

ALIASES = {}
