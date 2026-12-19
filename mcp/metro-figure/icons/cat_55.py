"""カテゴリ 55：アカウント・認証"""
import math

CATEGORY = "アカウント・認証"


def _arc(cx, cy, r, t0, t1):
    """中心 (cx, cy)・半径 r の弧を角度 t0 から t1 へ（角度が減る向き）。終点に線だけの矢じり（metro_icons._cycle と同じ作り）。"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = P(t0), P(t1)
    a = math.radians(t1)
    dx, dy = math.sin(a), -math.cos(a)
    wing = " ".join(f"M{x1:.1f} {y1:.1f} l{(dx * math.cos(w) - dy * math.sin(w)) * 11:.1f} {(dx * math.sin(w) + dy * math.cos(w)) * 11:.1f}"
                    for w in (2.5, -2.5))
    return f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 0 {x1:.1f} {y1:.1f} {wing}"/>'


ICONS = {
    # 人物の入ったカードと丸付きの＋
    "web_sign_up": ['W:<rect x="8" y="16" width="80" height="58" rx="6"/>', 'W:<circle cx="30" cy="36" r="9"/>',
                    'W:<path d="M16 66 L20 50 H40 L44 66 Z"/>', 'N:<path d="M54 34 H76 M54 46 H68"/>',
                    'Y:<circle cx="72" cy="72" r="17"/>', 'N:<path d="M72 63 V81 M63 72 H81"/>'],
    # 扉と、扉へ入る矢印
    "web_login": ['W:<rect x="48" y="10" width="40" height="80" rx="3"/>', 'K:<circle cx="79" cy="56" r="3.5"/>',
                  'Y:<path d="M8 42 H36 V30 L62 50 L36 70 V58 H8 Z"/>'],
    # 扉と、扉から出る矢印
    "web_logout": ['W:<rect x="10" y="10" width="40" height="80" rx="3"/>', 'K:<circle cx="19" cy="56" r="3.5"/>',
                   'Y:<path d="M36 42 H64 V30 L90 50 L64 70 V58 H36 Z"/>'],
    # 鍵を囲む循環矢印
    "web_password_reset": [_arc(50, 50, 38, -20, -160), _arc(50, 50, 38, 160, 20),
                           'N:<path d="M45 50 H70 M60 50 V60 M70 50 V58"/>', 'Y:<circle cx="36" cy="50" r="12"/>', 'W:<circle cx="36" cy="50" r="4.5"/>'],
    # 数字（1・2）の入ったスマホと時計
    "web_one_time_code": ['W:<rect x="10" y="8" width="46" height="82" rx="6"/>', 'N:<path d="M17 18 H49 V72 H17 Z M29 81 H37"/>',
                          'N:<path d="M21 30 L26 26 V48 M33 31 C33 23 45 23 45 31 C45 37 33 42 33 48 H45"/>',
                          'W:<circle cx="70" cy="66" r="21"/>', 'N:<path d="M70 52 V66 L79 72"/>'],
    # 人物と鍵
    "web_passkey": ['W:<circle cx="34" cy="28" r="15"/>', 'W:<path d="M8 90 L16 58 H52 L60 90 Z"/>',
                    'N:<path d="M74 60 V90 M74 76 H84 M74 86 H82"/>', 'Y:<circle cx="74" cy="46" r="14"/>', 'W:<circle cx="74" cy="46" r="5"/>'],
    # 1 本の鍵から 3 つのサービス（画面）へ分かれる線
    "web_sso": ['N:<path d="M34 50 H52 M44 50 V58 M52 50 L66 22 M52 50 H66 M52 50 L66 78"/>',
                'Y:<circle cx="22" cy="50" r="13"/>', 'W:<circle cx="22" cy="50" r="5"/>',
                'W:<rect x="64" y="12" width="26" height="20" rx="3"/>', 'W:<rect x="64" y="40" width="26" height="20" rx="3"/>',
                'W:<rect x="64" y="68" width="26" height="20" rx="3"/>'],
    # 二人の人物と、間の左右の矢印
    "web_switch_account": ['W:<circle cx="22" cy="34" r="12"/>', 'W:<path d="M6 86 L11 58 H33 L38 86 Z"/>',
                           'Y:<circle cx="76" cy="34" r="12"/>', 'Y:<path d="M60 86 L65 58 H87 L92 86 Z"/>',
                           'N:<path d="M40 40 H58 M58 40 l-7 -7 M58 40 l-7 7 M58 62 H40 M40 62 l7 -7 M40 62 l7 7"/>'],
}

LABELS = {"web_sign_up": "アカウント登録", "web_login": "ログイン", "web_logout": "ログアウト", "web_password": "パスワード",
          "web_password_reset": "パスワード再設定", "web_two_factor": "二要素認証", "web_one_time_code": "ワンタイムコード",
          "web_passkey": "パスキー", "web_sso": "シングルサインオン", "web_switch_account": "アカウント切替"}
ALIASES = {"web_password": "password", "web_two_factor": "two_factor"}
