"""カテゴリ 48：サーバー・配信基盤"""
import math

CATEGORY = "サーバー・配信基盤"


def _wrench(x0, y0, x1, y1, r=12, w=10):
    """スパナ（cat_06 と同じ作り）：柄（白）と口の開いた頭（黄）。頭の中心 (x0, y0)、柄の端 (x1, y1)。"""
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


def _unit(x, y, w, h, fill="W"):
    """サーバー 1 台（cat_08 と同じ作り）：箱、ランプ（黒い点）、差し込み口（線）。"""
    cy = y + h / 2
    return [f'{fill}:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>', f'K:<circle cx="{x + 8}" cy="{cy}" r="3"/>',
            f'N:<path d="M{x + w * 0.5:.0f} {cy} H{x + w - 8}"/>']


def _rack(x, fill):
    return [f'{fill}:<rect x="{x}" y="12" width="22" height="78" rx="3"/>',
            f'N:<path d="M{x} 31 H{x + 22} M{x} 50 H{x + 22} M{x} 69 H{x + 22}"/>',
            f'K:<circle cx="{x + 7}" cy="21.5" r="3"/>', f'K:<circle cx="{x + 7}" cy="40.5" r="3"/>']


def _pin(cx, cy):
    return [f'W:<path d="M{cx - 10} {cy} A10 10 0 1 1 {cx + 10} {cy} L{cx} {cy + 17} Z"/>', f'K:<circle cx="{cx}" cy="{cy}" r="3"/>']


def _tower(x):
    return [f'W:<rect x="{x}" y="12" width="30" height="76" rx="3"/>', f'Y:<rect x="{x + 6}" y="18" width="18" height="20" rx="2"/>',
            f'N:<path d="M{x + 10} 28 H{x + 20} M{x + 6} 58 H{x + 24} M{x + 6} 70 H{x + 24}"/>']


ICONS = {
    # Webサーバー：地球の前にサーバー 2 台
    "web_server": ['Y:<circle cx="62" cy="36" r="26"/>', 'N:<ellipse cx="62" cy="36" rx="10" ry="26"/>', 'N:<path d="M36 36 H88"/>']
                  + _unit(8, 50, 62, 18) + _unit(8, 72, 62, 18),
    # データセンター：サーバーラックが 3 本並ぶ
    "web_datacenter": _rack(9, "W") + _rack(39, "Y") + _rack(69, "W"),
    # ホスティング：サーバーの箱の中に Web ページ
    "web_hosting": ['W:<rect x="10" y="10" width="80" height="80" rx="5"/>', 'Y:<rect x="20" y="20" width="60" height="44" rx="3"/>',
                    'N:<path d="M20 31 H80 M28 43 H62 M28 53 H50"/>', 'K:<circle cx="22" cy="77" r="3"/>', 'N:<path d="M52 77 H78"/>'],
    # CDN：中央の配信元から各地の拠点（位置ピン）へ
    "web_cdn": ['N:<path d="M50 50 L19 35 M50 50 L81 35 M50 50 L19 83 M50 50 L81 83"/>'] + _pin(19, 18) + _pin(81, 18) + _pin(19, 66)
               + _pin(81, 66) + ['Y:<rect x="34" y="38" width="32" height="24" rx="3"/>', 'K:<circle cx="42" cy="50" r="3"/>',
                'N:<path d="M50 50 H58"/>'],
    # エッジサーバー：端末（スマホ）のすぐ隣の小型サーバー
    "web_edge_server": ['W:<rect x="10" y="14" width="34" height="72" rx="6"/>', 'N:<path d="M21 74 H33"/>',
                        'N:<path d="M44 50 H58"/>'] + _unit(58, 36, 32, 28, "Y"),
    # ミラーサイト：同じ画面を持つ二台のサーバー
    "web_mirror_site": _tower(8) + _tower(62) + ['N:<path d="M43 44 H57 M43 56 H57"/>'],
    # サーバーメンテナンス：サーバーとスパナ
    "web_server_maintenance": _unit(8, 12, 66, 26) + _unit(8, 44, 66, 26) + _wrench(76, 60, 46, 90),
}

LABELS = {"web_server": "Webサーバー", "web_datacenter": "データセンター", "web_cloud": "クラウド", "web_hosting": "ホスティング",
          "web_cdn": "CDN", "web_edge_server": "エッジサーバー", "web_load_balancer": "ロードバランサー",
          "web_mirror_site": "ミラーサイト", "web_backup": "バックアップ", "web_server_maintenance": "サーバーメンテナンス"}

ALIASES = {"web_cloud": "cloud", "web_load_balancer": "load_balancer", "web_backup": "backup"}
