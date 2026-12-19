"""カテゴリ 06：テスト・品質"""
import math

CATEGORY = "テスト・品質"


def _bug(cx, cy, k):
    """虫：胴（白）、頭（黄）、触角と脚（線）。中心 (cx, cy)、倍率 k。"""
    p = lambda x, y: f"{cx + x * k:.1f} {cy + y * k:.1f}"
    legs = " ".join(f"M{p(*a)} L{p(*b)}" for a, b in (((-22, -10), (-36, -10)), ((-22, 4), (-38, 4)), ((-20, 18), (-34, 28)),
                                                       ((22, -10), (36, -10)), ((22, 4), (38, 4)), ((20, 18), (34, 28)),
                                                       ((-6, -39), (-14, -48)), ((6, -39), (14, -48))))
    return [f'N:<path d="{legs}"/>',
            f'W:<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{22 * k:.1f}" ry="{28 * k:.1f}"/>',
            f'N:<path d="M{p(0, -16)} L{p(0, 28)}"/>',
            f'Y:<circle cx="{cx:.1f}" cy="{cy - 30 * k:.1f}" r="{11 * k:.1f}"/>']


def _wrench(x0, y0, x1, y1, r=12, w=10):
    """スパナ：柄（白）と口の開いた頭（黄）。頭の中心 (x0, y0)、柄の端 (x1, y1)。"""
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    P = lambda s, t: f"{x0 + ux * s + vx * t:.1f} {y0 + uy * s + vy * t:.1f}"
    L = math.hypot(x1 - x0, y1 - y0)
    handle = f'W:<path d="M{P(r - 3, -w / 2)} L{P(L, -w / 2)} L{P(L, w / 2)} L{P(r - 3, w / 2)} Z"/>'
    # 頭：柄と反対側に幅 9 の口を開けた円
    g = 4.5
    t0 = math.asin(g / r)
    pts = [P(-r * math.cos(t), r * math.sin(t)) for t in [t0 + (2 * math.pi - 2 * t0) * i / 24 for i in range(25)]]
    head = f'Y:<path d="M{P(-r * math.cos(t0) + 7, g)} L{" L".join(pts)} L{P(-r * math.cos(t0) + 7, -g)} Z"/>'
    return [handle, head]


ICONS = {
    # バグ：虫
    "bug": _bug(50, 58, 1.0),
    # デバッグ：虫とスパナ
    "debug": _bug(34, 54, 0.78) + _wrench(78, 22, 78, 90),
    # 単体テスト：チェックの付いたブロック（立方体）
    "unit_test": ['Y:<path d="M50 10 L84 28 L50 46 L16 28 Z"/>', 'W:<path d="M16 28 L50 46 V90 L16 72 Z"/>',
                  'W:<path d="M50 46 L84 28 V72 L50 90 Z"/>', 'N:<path d="M24 58 L32 68 L43 53"/>'],
    # 結合テスト：つながった二つのブロックとチェック
    "integration_test": ['W:<rect x="8" y="14" width="36" height="36" rx="4"/>', 'Y:<rect x="56" y="14" width="36" height="36" rx="4"/>',
                         'N:<path d="M44 32 H56"/>', 'N:<path d="M32 70 L44 82 L68 58"/>'],
    # E2E テスト：始点と終点を結ぶ経路（駅と路線）
    "e2e_test": ['N:<path d="M22 76 H34 C46 76 42 50 50 50 C58 50 54 24 66 24 H78"/>',
                 'W:<circle cx="18" cy="76" r="12"/>', 'K:<circle cx="18" cy="76" r="3.5"/>', 'W:<circle cx="50" cy="50" r="6"/>',
                 'Y:<circle cx="82" cy="24" r="12"/>', 'K:<circle cx="82" cy="24" r="3.5"/>'],
    # テスト失敗：丸付きの ×
    "test_fail": ['W:<circle cx="50" cy="50" r="38"/>', 'N:<path d="M35 35 L65 65 M65 35 L35 65"/>'],
    # カバレッジ：一部を塗り分けた格子
    # 外枠の白い地は置かない（黄の地では黄の塗りが白になるため、塗っていない升は地の色のまま残して区別を保つ）
    "coverage": ['Y:<path d="M12 12 H88 V31 H69 V50 H50 V69 H12 Z"/>',
                 'N:<path d="M31 12 V88 M50 12 V88 M69 12 V88 M12 31 H88 M12 50 H88 M12 69 H88"/>',
                 'N:<rect x="12" y="12" width="76" height="76" rx="3"/>'],
    # 性能測定：ストップウォッチと棒グラフ
    "benchmark": ['W:<rect x="33" y="10" width="14" height="10" rx="2"/>', 'W:<circle cx="40" cy="50" r="30"/>',
                  'N:<path d="M40 30 V50 L53 59"/>', 'K:<circle cx="40" cy="50" r="3"/>',
                  'W:<rect x="62" y="66" width="10" height="22"/>', 'Y:<rect x="78" y="50" width="10" height="38"/>'],
    # 品質確認：盾とチェック
    "quality_shield": ['W:<path d="M50 8 L84 20 V46 C84 68 70 82 50 92 C30 82 16 68 16 46 V20 Z"/>',
                       'Y:<path d="M50 17 L76 26 V46 C76 63 66 74 50 83 C34 74 24 63 24 46 V26 Z"/>',
                       'N:<path d="M36 50 L46 60 L65 40"/>'],
}
LABELS = {"bug": "バグ", "debug": "デバッグ", "unit_test": "単体テスト", "integration_test": "結合テスト", "e2e_test": "E2Eテスト",
          "test_pass": "テスト成功", "test_fail": "テスト失敗", "coverage": "カバレッジ", "benchmark": "性能測定", "quality_shield": "品質確認"}
ALIASES = {"test_pass": "check"}
