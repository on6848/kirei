"""カテゴリ 08：サーバー・クラウド"""
import math

CATEGORY = "サーバー・クラウド"


def _arc(cx, cy, r, t0, t1):
    """角度 t0 から t1 へ（角度が減る向き）の弧と、終点の線だけの矢じり（cat_07 と同じ作り）。"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = P(t0), P(t1)
    a = math.radians(t1)
    dx, dy = math.sin(a), -math.cos(a)
    wing = " ".join(f"M{x1:.1f} {y1:.1f} l{(dx * math.cos(w) - dy * math.sin(w)) * 11:.1f} {(dx * math.sin(w) + dy * math.cos(w)) * 11:.1f}"
                    for w in (2.5, -2.5))
    big = 1 if abs(t0 - t1) > 180 else 0
    return f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 0 {x1:.1f} {y1:.1f} {wing}"/>'


def _unit(x, y, w, h, fill="W"):
    """サーバー 1 台：箱、ランプ（黒い点）、差し込み口（線）。"""
    cy = y + h / 2
    return [f'{fill}:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>', f'K:<circle cx="{x + 8}" cy="{cy}" r="3"/>',
            f'N:<path d="M{x + w * 0.5:.0f} {cy} H{x + w - 8}"/>']


def _disc(y, fill):
    return [f'{fill}:<path d="M12 {y} V{y + 6} A38 7 0 0 0 88 {y + 6} V{y} Z"/>', f'{fill}:<ellipse cx="50" cy="{y}" rx="38" ry="7"/>']


_TRAY = 'W:<path d="M12 58 H24 V76 H76 V58 H88 V88 H12 Z"/>'

ICONS = {
    "server": ['W:<rect x="14" y="16" width="72" height="30" rx="4"/>', 'Y:<circle cx="28" cy="31" r="5"/>', 'N:<path d="M54 31 H74"/>',
               'W:<rect x="14" y="54" width="72" height="30" rx="4"/>', 'Y:<circle cx="28" cy="69" r="5"/>', 'N:<path d="M54 69 H74"/>'],
    "upload": [_TRAY, 'Y:<path d="M50 10 L72 34 H59 V64 H41 V34 H28 Z"/>'],
    "download": [_TRAY, 'Y:<path d="M41 10 H59 V40 H72 L50 64 L28 40 H41 Z"/>'],
    "container": ['W:<rect x="10" y="52" width="38" height="34" rx="2"/>', 'W:<rect x="52" y="52" width="38" height="34" rx="2"/>',
                  'Y:<rect x="31" y="12" width="38" height="34" rx="2"/>',
                  'N:<path d="M23 60 V78 M35 60 V78 M65 60 V78 M77 60 V78 M44 20 V38 M56 20 V38"/>'],
    "virtual_machine": ['W:<rect x="8" y="10" width="84" height="60" rx="5"/>', 'Y:<rect x="18" y="19" width="64" height="42" rx="2"/>',
                        'W:<rect x="31" y="26" width="38" height="22" rx="2"/>', 'N:<path d="M50 48 V54 M41 54 H59"/>',
                        'N:<path d="M43 70 L39 84 H61 L57 70 M28 86 H72"/>'],
    "server_cluster": ['N:<path d="M50 20 L26 76 M50 20 L74 76 M26 76 H74"/>'] + _unit(32, 8, 36, 24, "Y") + _unit(8, 64, 36, 24)
                      + _unit(56, 64, 36, 24),
    "load_balancer": ['N:<path d="M34 50 H60 M38 50 L46 20 H60 M38 50 L46 80 H60 M53 13 L60 20 L53 27 M53 43 L60 50 L53 57 M53 73 L60 80 L53 87"/>',
                      'Y:<circle cx="22" cy="50" r="14"/>', 'W:<rect x="66" y="10" width="24" height="20" rx="3"/>',
                      'W:<rect x="66" y="40" width="24" height="20" rx="3"/>', 'W:<rect x="66" y="70" width="24" height="20" rx="3"/>'],
    "backup": [_arc(50, 50, 38, -45, -330)] + _unit(28, 37, 44, 26, "Y"),
    "storage": _disc(68, "W") + _disc(42, "W") + _disc(16, "Y"),
}

LABELS = {"server": "サーバー", "cloud_service": "クラウド", "upload": "アップロード", "download": "ダウンロード", "container": "コンテナ",
          "virtual_machine": "仮想マシン", "server_cluster": "クラスタ", "load_balancer": "ロードバランサー", "backup": "バックアップ",
          "storage": "ストレージ"}

ALIASES = {"cloud_service": "cloud"}
