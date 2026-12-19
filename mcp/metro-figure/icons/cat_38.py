"""カテゴリ 38：時系列分析"""
import math

CATEGORY = "時系列分析"

AX = 'N:<path d="M14 14 V86 H90"/>'  # 棒グラフ（chart）と同じ縦軸と横軸


def _dash(x0, y0, x1, y1, n):
    """直線を n 本の線分の破線にする（stroke-dasharray は拡大・縮小で間隔が変わるため使わない）。"""
    segs = []
    for k in range(n):
        a, b = (2 * k) / (2 * n - 1), (2 * k + 1) / (2 * n - 1)
        segs.append(f"M{x0 + (x1 - x0) * a:.1f} {y0 + (y1 - y0) * a:.1f} L{x0 + (x1 - x0) * b:.1f} {y0 + (y1 - y0) * b:.1f}")
    return f'N:<path d="{" ".join(segs)}"/>'


def _arrow_band(x0, y0, x1, y1, h=5, head=11):
    """(x0, y0) から (x1, y1) へ向かう幅 2h の太い矢印（閉じた形）。"""
    L = math.dist((x0, y0), (x1, y1))
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    bx, by = x1 - ux * head * 1.2, y1 - uy * head * 1.2
    pts = [(x0 + nx * h, y0 + ny * h), (bx + nx * h, by + ny * h), (bx + nx * head, by + ny * head), (x1, y1),
           (bx - nx * head, by - ny * head), (bx - nx * h, by - ny * h), (x0 - nx * h, y0 - ny * h)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def _wave(x0, x1, yc, amp, periods, n=80):
    pts = [(x0 + (x1 - x0) * i / n, yc - amp * math.sin(2 * math.pi * periods * i / n)) for i in range(n + 1)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


ICONS = {
    # トレンド：上下に揺れながら上がる系列と、長期の向きを示す黄の矢印
    "ds_trend": [AX, f'Y:<path d="{_arrow_band(24, 74, 86, 22)}"/>',
                 'N:<path d="M22 66 L32 52 L40 62 L50 42 L60 54 L70 32 L78 42 L88 20"/>'],
    # 季節性：同じ周期で繰り返す山と谷。山の頂点（黄）と、1 周期の幅の両矢印
    "ds_seasonality": [AX, f'N:<path d="{_wave(20, 86, 54, 18, 2)}"/>',
                       'Y:<circle cx="28.3" cy="36" r="7"/>', 'Y:<circle cx="61.3" cy="36" r="7"/>',
                       'N:<path d="M28 18 H61 M28 18 L34 13 M28 18 L34 23 M61 18 L55 13 M61 18 L55 23"/>'],
    # 自己相関：時間差（ラグ）ごとの相関の棒。ラグ 0 が最も高く、だんだん小さく、負にもなる
    "ds_autocorrelation": ['N:<path d="M10 10 V88 M10 60 H92"/>', 'Y:<rect x="16" y="14" width="9" height="46"/>',
                           'W:<rect x="31" y="28" width="9" height="32"/>', 'W:<rect x="46" y="42" width="9" height="18"/>',
                           'W:<rect x="61" y="52" width="9" height="8"/>', 'W:<rect x="76" y="60" width="9" height="16"/>'],
    # 定常性：一定の幅（黄の帯）の中で揺れる波形。両端の両矢印で幅が同じことを示す
    "ds_stationarity": ['Y:<rect x="22" y="28" width="56" height="44"/>',
                        'N:<path d="M22 50 L28 36 L34 62 L40 40 L46 64 L52 34 L58 58 L64 38 L70 62 L78 48"/>',
                        'N:<path d="M12 28 V72 M8 34 L12 28 L16 34 M8 66 L12 72 L16 66"/>',
                        'N:<path d="M88 28 V72 M84 34 L88 28 L92 34 M84 66 L88 72 L92 66"/>'],
    # 差分：上の系列の隣り合う時点の差を、下に正（黄）と負（白）の棒で並べる
    "ds_ts_difference": ['N:<path d="M12 36 L32 28 L52 40 L72 18 L90 24"/>',
                         'W:<circle cx="12" cy="36" r="5"/>', 'W:<circle cx="32" cy="28" r="5"/>', 'W:<circle cx="52" cy="40" r="5"/>',
                         'W:<circle cx="72" cy="18" r="5"/>', 'W:<circle cx="90" cy="24" r="5"/>',
                         'N:<path d="M8 72 H92"/>',
                         'Y:<rect x="17" y="64" width="10" height="8"/>', 'W:<rect x="37" y="72" width="10" height="12"/>',
                         'Y:<rect x="57" y="52" width="10" height="20"/>', 'W:<rect x="76" y="72" width="10" height="6"/>'],
    # 時系列分解：一本の系列（左）から、トレンド（黄）・季節・残差の 3 成分（右）へ分かれる
    "ds_ts_decomposition": ['W:<rect x="8" y="32" width="30" height="36" rx="3"/>', 'N:<path d="M12 58 L18 44 L24 54 L30 38 L35 46"/>',
                            'N:<path d="M38 50 H48 M48 20 V80 M48 20 H60 M48 50 H60 M48 80 H60"/>',
                            'Y:<rect x="60" y="8" width="32" height="24" rx="3"/>', 'N:<path d="M65 26 L87 14"/>',
                            'W:<rect x="60" y="38" width="32" height="24" rx="3"/>', f'N:<path d="{_wave(65, 87, 50, 6, 1.5, 30)}"/>',
                            'W:<rect x="60" y="68" width="32" height="24" rx="3"/>',
                            'K:<circle cx="66" cy="78" r="2.5"/>', 'K:<circle cx="74" cy="84" r="2.5"/>', 'K:<circle cx="80" cy="76" r="2.5"/>',
                            'K:<circle cx="87" cy="82" r="2.5"/>'],
    # 将来予測：過去の区間（白）の実線から、現在以降へ点線が伸び、予測点（黄）に至る
    "ds_forecast": ['W:<rect x="14" y="14" width="40" height="72"/>', AX,
                    'N:<path d="M18 66 L28 56 L38 62 L54 44"/>', _dash(54, 44, 78, 28, 3), 'Y:<circle cx="82" cy="26" r="8"/>'],
    # 変化点検知：平らな系列が上がり始める点（黄）と、そこに引いた縦線。変化後の区間は白
    "ds_change_point": ['W:<rect x="50" y="10" width="42" height="76"/>', 'N:<path d="M50 8 V92"/>',
                        'N:<path d="M8 64 L18 58 L28 66 L38 60 L50 64 L60 46 L70 34 L80 38 L90 20"/>',
                        'Y:<circle cx="50" cy="64" r="9"/>'],
    # 時系列異常検知：通常の幅（白の帯）の中の波形と、そこから突き出る点（黄）
    "ds_ts_anomaly": ['W:<rect x="8" y="48" width="84" height="32"/>',
                      'N:<path d="M10 66 L18 58 L26 70 L34 60 L42 68 L50 62 L58 24 L66 64 L74 58 L82 70 L90 62"/>',
                      'Y:<circle cx="58" cy="22" r="10"/>'],
    # バックテスト：過去の検証区間（黄）で、実線の実績と点線の予測を比べる。右上から過去へ戻る矢印
    "ds_backtest": ['Y:<rect x="44" y="34" width="28" height="52"/>', AX,
                    'N:<path d="M18 70 L30 60 L44 64 L58 52 L72 56 L88 42"/>', _dash(44, 64, 72, 74, 3),
                    'N:<path d="M86 32 C86 14 58 12 58 26 M52 20 L58 27 L64 20"/>'],
}

LABELS = {"ds_trend": "トレンド", "ds_seasonality": "季節性", "ds_autocorrelation": "自己相関", "ds_stationarity": "定常性",
          "ds_ts_difference": "差分", "ds_ts_decomposition": "時系列分解", "ds_forecast": "将来予測", "ds_change_point": "変化点検知",
          "ds_ts_anomaly": "時系列異常検知", "ds_backtest": "バックテスト"}
ALIASES = {}
