"""カテゴリ 56：セキュリティ"""
import math

CATEGORY = "セキュリティ"


def _bug(cx, cy, k):
    """虫（cat_06 の bug と同じ作り）：胴（白）、頭（黄）、触角と脚（線）。"""
    p = lambda x, y: f"{cx + x * k:.1f} {cy + y * k:.1f}"
    legs = " ".join(f"M{p(*a)} L{p(*b)}" for a, b in (((-22, -10), (-36, -10)), ((-22, 4), (-38, 4)), ((-20, 18), (-34, 28)),
                                                       ((22, -10), (36, -10)), ((22, 4), (38, 4)), ((20, 18), (34, 28)),
                                                       ((-6, -39), (-14, -48)), ((6, -39), (14, -48))))
    return [f'N:<path d="{legs}"/>',
            f'W:<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{22 * k:.1f}" ry="{28 * k:.1f}"/>',
            f'N:<path d="M{p(0, -16)} L{p(0, 28)}"/>',
            f'Y:<circle cx="{cx:.1f}" cy="{cy - 30 * k:.1f}" r="{11 * k:.1f}"/>']


def _arrows(pairs):
    """始点 (x, y) から終点 (ex, ey) への矢印（線だけの矢じり）。"""
    d = ""
    for (x, y), (ex, ey) in pairs:
        L = math.hypot(ex - x, ey - y)
        ux, uy = (ex - x) / L, (ey - y) / L
        d += f"M{x} {y} L{ex} {ey} "
        for w in (2.5, -2.5):
            wx, wy = ux * math.cos(w) - uy * math.sin(w), ux * math.sin(w) + uy * math.cos(w)
            d += f"M{ex:.1f} {ey:.1f} l{wx * 9:.1f} {wy * 9:.1f} "
    return f'N:<path d="{d}"/>'


ICONS = {
    # 白い盾の中の黄の南京錠
    "web_secure_connection": ['W:<path d="M50 8 L86 20 V46 C86 68 70 82 50 92 C30 82 14 68 14 46 V20 Z"/>',
                              'N:<path d="M38 48 V40 A12 12 0 0 1 62 40 V48"/>', 'Y:<rect x="32" y="48" width="36" height="28" rx="4"/>',
                              'K:<circle cx="50" cy="59" r="3.5"/>', 'N:<path d="M50 62 V69"/>'],
    # 横長の証書と、リボン付きの印章
    "web_certificate": ['W:<rect x="8" y="12" width="80" height="58" rx="3"/>', 'N:<path d="M20 28 H76 M20 40 H64 M20 52 H44"/>',
                        'W:<path d="M58 70 L52 90 L60 86 L64 92 L68 74 Z"/>', 'W:<path d="M78 70 L84 90 L76 86 L72 92 L68 74 Z"/>',
                        'Y:<circle cx="68" cy="62" r="15"/>', 'N:<circle cx="68" cy="62" r="7"/>'],
    # 封筒と、上から垂れて封筒に掛かった釣り針
    "web_phishing": ['W:<rect x="8" y="38" width="68" height="50" rx="3"/>', 'N:<path d="M8 40 L42 66 L76 40"/>',
                     'N:<path d="M86 8 V62 A12 12 0 0 1 62 62 V52 M62 52 L69 59"/>', 'Y:<circle cx="86" cy="20" r="7"/>'],
    # 画面の中の虫
    "web_malware": ['W:<rect x="8" y="10" width="84" height="60" rx="5"/>', 'Y:<rect x="17" y="19" width="66" height="42" rx="2"/>',
                    'N:<path d="M42 70 L38 84 H62 L58 70 M28 88 H72"/>'] + _bug(50, 44, 0.5),
    # 人物と、注意の三角の付いた扉
    "web_unauthorized_access": ['W:<rect x="48" y="10" width="40" height="80" rx="3"/>', 'K:<circle cx="80" cy="76" r="3.5"/>',
                                'Y:<path d="M68 26 L88 62 H48 Z"/>', 'N:<path d="M68 38 V50"/>', 'K:<circle cx="68" cy="56" r="3"/>',
                                'W:<circle cx="22" cy="34" r="12"/>', 'W:<path d="M6 88 L11 58 H33 L38 88 Z"/>'],
    # サーバーへ扇状に集まる 5 本の矢印
    "web_ddos": [_arrows([((8, 8), (50, 24)), ((8, 29), (50, 37)), ((8, 50), (50, 50)), ((8, 71), (50, 63)), ((8, 92), (50, 76))]),
                 'W:<rect x="58" y="24" width="34" height="22" rx="3"/>', 'Y:<circle cx="67" cy="35" r="4"/>', 'N:<path d="M76 35 H85"/>',
                 'W:<rect x="58" y="54" width="34" height="22" rx="3"/>', 'Y:<circle cx="67" cy="65" r="4"/>', 'N:<path d="M76 65 H85"/>'],
    # 盾と虫眼鏡
    "web_security_scan": ['W:<path d="M42 8 L74 19 V44 C74 64 60 78 42 88 C24 78 10 64 10 44 V19 Z"/>',
                          'N:<path d="M74 74 L90 90"/>', 'Y:<circle cx="62" cy="62" r="17"/>', 'N:<path d="M54 58 A9 9 0 0 1 60 52"/>'],
}

LABELS = {"web_secure_connection": "安全な接続", "web_encryption": "暗号化", "web_certificate": "電子証明書", "web_firewall": "ファイアウォール",
          "web_phishing": "フィッシング", "web_malware": "マルウェア", "web_unauthorized_access": "不正アクセス", "web_ddos": "DDoS攻撃",
          "web_vulnerability": "脆弱性", "web_security_scan": "セキュリティスキャン"}
ALIASES = {"web_encryption": "encryption", "web_firewall": "firewall", "web_vulnerability": "vulnerability"}
