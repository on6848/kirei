"""カテゴリ 07：実行・自動化"""
import math

CATEGORY = "実行・自動化"


def _arc(cx, cy, r, t0, t1):
    """中心 (cx, cy)・半径 r の弧を角度 t0 から t1 へ（角度が減る向き＝画面で反時計回り）。終点に線だけの矢じり（metro_icons._cycle と同じ作り）。"""
    P = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = P(t0), P(t1)
    a = math.radians(t1)
    dx, dy = math.sin(a), -math.cos(a)
    wing = " ".join(f"M{x1:.1f} {y1:.1f} l{(dx * math.cos(w) - dy * math.sin(w)) * 11:.1f} {(dx * math.sin(w) + dy * math.cos(w)) * 11:.1f}"
                    for w in (2.5, -2.5))
    big = 1 if abs(t0 - t1) > 180 else 0
    return f'N:<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 0 {x1:.1f} {y1:.1f} {wing}"/>'


def _gear(cx, cy, ro, ri, hole, fill):
    pts = []
    for i in range(32):
        a = math.pi * 2 * i / 32
        r = ro if (i % 4) in (0, 1) else ri
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return [f'{fill}:<path d="M{" L".join(pts)} Z"/>', f'W:<circle cx="{cx}" cy="{cy}" r="{hole}"/>']


ICONS = {
    # 実行・一時停止・停止は同じ白い円に黄の記号で、3 つを 1 組に見せる
    "run": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<path d="M40 31 L69 50 L40 69 Z"/>'],
    "pause": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<rect x="35" y="31" width="11" height="38" rx="2"/>',
              'Y:<rect x="54" y="31" width="11" height="38" rx="2"/>'],
    "stop": ['W:<circle cx="50" cy="50" r="38"/>', 'Y:<rect x="33" y="33" width="34" height="34" rx="3"/>'],
    "rerun": [_arc(50, 50, 36, -15, -165), _arc(50, 50, 36, 165, 15), 'Y:<path d="M41 34 L66 50 L41 66 Z"/>'],
    "workflow": ['N:<path d="M38 25 H77 V39 M71 33 L77 39 L83 33 M77 61 V75 H38 M44 69 L38 75 L44 81"/>',
                 'W:<rect x="8" y="14" width="30" height="22" rx="3"/>', 'Y:<rect x="62" y="39" width="30" height="22" rx="3"/>',
                 'W:<rect x="8" y="64" width="30" height="22" rx="3"/>'],
    "batch_gears": _gear(70, 30, 19, 13, 6, "W") + _gear(40, 60, 29, 21, 9, "Y"),
    "scheduled_run": ['W:<circle cx="42" cy="44" r="32"/>', 'N:<path d="M42 22 V44 L56 52"/>', 'K:<circle cx="42" cy="44" r="3"/>',
                      'Y:<circle cx="70" cy="71" r="19"/>', 'K:<path d="M64 61 L80 71 L64 81 Z"/>'],
    "trigger": ['Y:<path d="M60 8 L20 56 H46 L36 92 L80 40 H54 Z"/>'],
    "job_queue": ['W:<rect x="10" y="30" width="20" height="32" rx="3"/>', 'W:<rect x="38" y="30" width="20" height="32" rx="3"/>',
                  'Y:<rect x="66" y="30" width="20" height="32" rx="3"/>', 'N:<path d="M10 78 H86 M78 71 L86 78 L78 85"/>'],
    "deploy": ['Y:<path d="M50 8 L74 32 H60 V50 H40 V32 H26 Z"/>', 'W:<rect x="14" y="58" width="72" height="28" rx="4"/>',
               'K:<circle cx="27" cy="72" r="4"/>', 'N:<path d="M56 72 H74"/>'],
}

LABELS = {"run": "実行", "pause": "一時停止", "stop": "停止", "rerun": "再実行", "workflow": "ワークフロー", "batch_gears": "バッチ処理",
          "scheduled_run": "スケジュール実行", "trigger": "トリガー", "job_queue": "ジョブキュー", "deploy": "デプロイ"}

ALIASES = {}
