"""カテゴリ 46：通信状態・性能"""
import math

CATEGORY = "通信状態・性能"


def _band(cx, cy, r1, r2, a0=-45, a1=45):
    """中心 (cx, cy)、半径 r1〜r2、真上から a0〜a1 度の扇形の帯（r1=0 なら扇形）。cat_45 と同じ作り。"""
    P = lambda r, a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = P(r2, a0), P(r2, a1)
    o = f"M{x0:.1f} {y0:.1f} A{r2} {r2} 0 0 1 {x1:.1f} {y1:.1f} "
    if r1 == 0:
        return o + f"L{cx} {cy} Z"
    (x2, y2), (x3, y3) = P(r1, a1), P(r1, a0)
    return o + f"L{x2:.1f} {y2:.1f} A{r1} {r1} 0 0 0 {x3:.1f} {y3:.1f} Z"


ICONS = {
    # 電波強度：右へ高くなる 4 本のアンテナバー（3 本が点灯）
    "web_signal_strength": ['Y:<rect x="10" y="68" width="14" height="20" rx="2"/>', 'Y:<rect x="31" y="52" width="14" height="36" rx="2"/>',
                            'Y:<rect x="52" y="34" width="14" height="54" rx="2"/>', 'W:<rect x="73" y="12" width="14" height="76" rx="2"/>'],
    # 通信速度：速度計（針は高速側）と電波
    "web_speed": ['W:<path d="M8 88 A36 36 0 1 1 80 88 Z"/>', 'N:<path d="M16 74 H23 M44 45 V52 M65 74 H72"/>',
                  'N:<path d="M44 80 L64 58"/>', 'Y:<circle cx="44" cy="80" r="7"/>',
                  f'Y:<path d="{_band(72, 40, 0, 11)}"/>', f'W:<path d="{_band(72, 40, 17, 28)}"/>'],
    # パケット損失：線の上を進む小箱の列から 1 つが落ちる
    "web_packet_loss": ['N:<path d="M8 50 H90 M80 40 L90 50 L80 60"/>',
                        'W:<rect x="10" y="26" width="20" height="20" rx="2"/>', 'W:<rect x="36" y="26" width="20" height="20" rx="2"/>',
                        'W:<rect x="62" y="26" width="20" height="20" rx="2"/>',
                        'N:<path d="M46 56 V64 M40 59 L46 65 L52 59"/>',
                        'Y:<rect x="36" y="68" width="20" height="20" rx="2" transform="rotate(20 46 78)"/>'],
    # 通信量：上下の矢印と容量メーター
    "web_data_usage": ['W:<path d="M28 10 L44 28 H35 V54 H21 V28 H12 Z"/>', 'W:<path d="M65 54 L81 36 H72 V10 H58 V36 H49 Z"/>',
                       'W:<rect x="10" y="64" width="80" height="24" rx="5"/>', 'Y:<rect x="10" y="64" width="52" height="24" rx="5"/>',
                       'N:<path d="M62 64 V88"/>'],
    # 接続中：端末とサーバーの間で点滅する点の列
    "web_connecting": ['W:<rect x="8" y="22" width="28" height="56" rx="4"/>', 'N:<path d="M15 34 H29"/>',
                       'W:<rect x="64" y="22" width="28" height="56" rx="4"/>', 'N:<path d="M71 34 H85 M71 46 H85"/>',
                       'K:<circle cx="42" cy="50" r="3"/>', 'Y:<circle cx="50" cy="50" r="6"/>', 'K:<circle cx="58" cy="50" r="3"/>'],
    # 接続不安定：外側の帯が途切れた電波
    "web_unstable": [f'Y:<path d="{_band(50, 84, 0, 18)}"/>', f'W:<path d="{_band(50, 84, 28, 40)}"/>',
                     f'W:<path d="{_band(50, 84, 50, 62, -45, -12)}"/>', f'W:<path d="{_band(50, 84, 50, 62, 12, 45)}"/>'],
    # 通信障害：電波と警告の三角
    "web_outage": [f'W:<path d="{_band(34, 66, 0, 14)}"/>', f'W:<path d="{_band(34, 66, 22, 32)}"/>',
                   f'W:<path d="{_band(34, 66, 40, 50)}"/>',
                   'Y:<path d="M70 44 L92 86 H48 Z"/>', 'N:<path d="M70 58 V72"/>', 'K:<circle cx="70" cy="79" r="3"/>'],
    # 稼働状況：サーバーと心電図
    "web_uptime": ['W:<rect x="14" y="10" width="72" height="22" rx="4"/>', 'K:<circle cx="24" cy="21" r="3"/>', 'N:<path d="M54 21 H76"/>',
                   'W:<rect x="14" y="38" width="72" height="22" rx="4"/>', 'K:<circle cx="24" cy="49" r="3"/>', 'N:<path d="M54 49 H76"/>',
                   'Y:<rect x="8" y="66" width="84" height="24" rx="5"/>', 'N:<path d="M14 78 H34 L40 70 L48 86 L56 70 L62 78 H86"/>'],
}

LABELS = {"web_signal_strength": "電波強度", "web_speed": "通信速度", "web_bandwidth": "帯域幅", "web_latency": "遅延",
          "web_packet_loss": "パケット損失", "web_data_usage": "通信量", "web_connecting": "接続中", "web_unstable": "接続不安定",
          "web_outage": "通信障害", "web_uptime": "稼働状況"}

ALIASES = {"web_bandwidth": "bandwidth", "web_latency": "latency"}
