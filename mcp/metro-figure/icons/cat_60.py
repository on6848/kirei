"""カテゴリ 60：エラー・サポート"""
import math

CATEGORY = "エラー・サポート"


def _wrench(x0, y0, x1, y1, r=12, w=10):
    """スパナ：柄（白）と口の開いた頭（黄）。頭の中心 (x0, y0)、柄の端 (x1, y1)（cat_06 と同じ作り）。"""
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    P = lambda s, t: f"{x0 + ux * s + vx * t:.1f} {y0 + uy * s + vy * t:.1f}"
    L = math.hypot(x1 - x0, y1 - y0)
    handle = f'W:<path d="M{P(r - 3, -w / 2)} L{P(L, -w / 2)} L{P(L, w / 2)} L{P(r - 3, w / 2)} Z"/>'
    g = 4.5
    t0 = math.asin(g / r)
    pts = [P(-r * math.cos(t), r * math.sin(t)) for t in [t0 + (2 * math.pi - 2 * t0) * i / 24 for i in range(25)]]
    head = f'Y:<path d="M{P(-r * math.cos(t0) + 7, g)} L{" L".join(pts)} L{P(-r * math.cos(t0) + 7, -g)} Z"/>'
    return [handle, head]


def _link(cx, cy, fill):
    """鎖の輪 1 つ（右上がり 45 度）。"""
    rot = f'transform="rotate(-45 {cx} {cy})"'
    return [f'{fill}:<rect x="{cx - 24}" y="{cy - 13}" width="48" height="26" rx="13" {rot}/>',
            f'W:<rect x="{cx - 14}" y="{cy - 5}" width="28" height="10" rx="5" {rot}/>']


_WIN = ['W:<rect x="8" y="12" width="84" height="76" rx="5"/>', 'N:<path d="M8 28 H92"/>',
        'K:<circle cx="17" cy="20" r="3"/>', 'K:<circle cx="28" cy="20" r="3"/>']
_PAGE = ['W:<path d="M12 10 H50 L66 26 V90 H12 Z"/>', 'N:<path d="M50 10 V26 H66"/>']

ICONS = {
    # ページ未検出：404 を入れたページ
    "web_404": _WIN + ['Y:<rect x="14" y="38" width="72" height="42" rx="3"/>',
                       'N:<path d="M28 45 L19 64 H35 M31 53 V73 M76 45 L67 64 H83 M79 53 V73"/>',
                       'N:<ellipse cx="51" cy="59" rx="8" ry="14"/>'],
    # アクセス拒否：ページと禁止マーク
    "web_access_denied": _PAGE + ['N:<path d="M22 42 H52 M22 54 H44 M22 66 H36"/>',
                                  'Y:<circle cx="66" cy="68" r="22"/>', 'W:<circle cx="66" cy="68" r="13"/>',
                                  'N:<path d="M57 59 L75 77"/>'],
    # サーバーエラー：サーバーと ×
    "web_server_error": ['W:<rect x="8" y="10" width="68" height="28" rx="4"/>', 'K:<circle cx="18" cy="24" r="3"/>',
                         'N:<path d="M42 24 H66"/>',
                         'W:<rect x="8" y="44" width="68" height="28" rx="4"/>', 'K:<circle cx="18" cy="58" r="3"/>',
                         'Y:<circle cx="68" cy="68" r="22"/>', 'N:<path d="M59 59 L77 77 M77 59 L59 77"/>'],
    # タイムアウト：接続線と砂時計
    "web_timeout": ['N:<path d="M19 50 H32 M68 50 H81"/>', 'W:<circle cx="13" cy="50" r="6"/>', 'W:<circle cx="87" cy="50" r="6"/>',
                    'W:<path d="M36 18 H64 C64 38 55 43 55 50 C55 57 64 62 64 82 H36 C36 62 45 57 45 50 C45 43 36 38 36 18 Z"/>',
                    'Y:<path d="M41 26 H59 C58 36 52 40 50 44 C48 40 42 36 41 26 Z"/>',
                    'Y:<path d="M39 82 C40 72 46 67 50 66 C54 67 60 72 61 82 Z"/>',
                    'W:<rect x="30" y="10" width="40" height="8" rx="3"/>', 'W:<rect x="30" y="82" width="40" height="8" rx="3"/>'],
    # リンク切れ：切れた鎖
    "web_broken_link": ['N:<path d="M42 30 L38 19 M30 42 L19 38 M58 70 L62 81 M70 58 L81 62"/>']
                       + _link(30, 70, "Y") + _link(70, 30, "W"),
    # メンテナンス中：ブラウザと工具
    "web_maintenance": ['W:<rect x="8" y="12" width="72" height="62" rx="5"/>', 'N:<path d="M8 28 H80"/>',
                        'K:<circle cx="17" cy="20" r="3"/>', 'K:<circle cx="28" cy="20" r="3"/>',
                        'N:<path d="M18 42 H46 M18 54 H38"/>'] + _wrench(74, 46, 34, 88),
    # FAQ：？の付いた文書一覧
    "web_faq": ['W:<rect x="10" y="10" width="60" height="80" rx="4"/>',
                'W:<circle cx="22" cy="26" r="5"/>', 'W:<circle cx="22" cy="44" r="5"/>', 'W:<circle cx="22" cy="62" r="5"/>',
                'N:<path d="M33 26 H60 M33 44 H58 M33 62 H46"/>',
                'Y:<circle cx="70" cy="68" r="21"/>',
                'N:<path d="M63 63 C63 54 77 54 77 63 C77 69 70 69 70 74"/>', 'K:<circle cx="70" cy="81" r="3"/>'],
    # 問い合わせ：吹き出しと封筒
    "web_contact": ['W:<path d="M8 10 H66 V48 H36 L22 62 V48 H8 Z"/>', 'K:<circle cx="24" cy="29" r="3.5"/>',
                    'K:<circle cx="37" cy="29" r="3.5"/>', 'K:<circle cx="50" cy="29" r="3.5"/>',
                    'Y:<rect x="38" y="48" width="54" height="40" rx="3"/>', 'N:<path d="M38 51 L65 71 L92 51"/>'],
    # 障害復旧：通信線とチェック
    "web_recovery": ['N:<path d="M28 76 H72"/>', 'W:<rect x="8" y="62" width="20" height="28" rx="3"/>',
                     'W:<rect x="72" y="62" width="20" height="28" rx="3"/>', 'K:<circle cx="18" cy="70" r="3"/>',
                     'K:<circle cx="82" cy="70" r="3"/>',
                     'Y:<circle cx="50" cy="36" r="26"/>', 'N:<path d="M37 37 L46 46 L64 27"/>'],
}

LABELS = {"web_404": "ページ未検出", "web_access_denied": "アクセス拒否", "web_server_error": "サーバーエラー",
          "web_timeout": "タイムアウト", "web_broken_link": "リンク切れ", "web_maintenance": "メンテナンス中", "web_help": "ヘルプ",
          "web_faq": "FAQ", "web_contact": "問い合わせ", "web_recovery": "障害復旧"}

ALIASES = {"web_help": "question"}
