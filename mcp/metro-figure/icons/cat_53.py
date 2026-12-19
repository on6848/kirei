"""カテゴリ 53：動画・音楽配信"""
import math

CATEGORY = "動画・音楽配信"


def _arcs(cx, cy, radii, a0, a1):
    """中心 (cx, cy) の同心の弧（電波）。角度は度で、画面の右＝0、下＝90。"""
    d = ""
    for r in radii:
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        d += f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} "
    return f'N:<path d="{d.strip()}"/>'


def _gear(cx, cy, r1, r2, n=8):
    pts = []
    for i in range(n * 4):
        a = math.pi * 2 * i / (n * 4)
        r = r2 if (i % 4) in (0, 1) else r1
        pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    return [f'Y:<path d="M{" L".join(pts)} Z"/>', f'W:<circle cx="{cx}" cy="{cy}" r="{r1 * 0.4:.1f}"/>']


ICONS = {
    # 中央の円と再生の三角、左右に広がる電波
    "web_live_stream": [_arcs(50, 50, (34, 44), 135, 225), _arcs(50, 50, (34, 44), -45, 45),
                        'W:<circle cx="50" cy="50" r="24"/>', 'Y:<path d="M43 38 L62 50 L43 62 Z"/>'],
    # 八分音符と右上の電波
    "web_music_stream": [_arcs(50, 56, (30, 42), -50, 15), 'N:<path d="M42 72 V12"/>',
                         'W:<path d="M42 12 L62 22 V40 L42 30 Z"/>', 'Y:<ellipse cx="28" cy="74" rx="16" ry="13"/>'],
    # マイクと左右の同心円
    "web_podcast": [_arcs(50, 36, (28, 38), 120, 240), _arcs(50, 36, (28, 38), -60, 60), 'N:<path d="M50 62 V82 M38 86 H62"/>',
                    'Y:<rect x="38" y="12" width="24" height="48" rx="12"/>', 'N:<path d="M43 32 H57 M43 42 H57"/>'],
    # 3 本の横棒と再生の三角
    "web_playlist": ['W:<rect x="10" y="16" width="62" height="12" rx="3"/>', 'W:<rect x="10" y="38" width="62" height="12" rx="3"/>',
                     'W:<rect x="10" y="60" width="34" height="12" rx="3"/>', 'Y:<path d="M54 56 L86 72 L54 88 Z"/>'],
    # 画面と、線で描いた CC
    "web_subtitles": ['W:<rect x="8" y="18" width="84" height="64" rx="6"/>', 'Y:<rect x="18" y="38" width="64" height="34" rx="4"/>',
                      'N:<path d="M44 48 A9 9 0 1 0 44 62 M70 48 A9 9 0 1 0 70 62"/>'],
    # 画面と右下の歯車
    "web_quality_setting": ['W:<rect x="8" y="14" width="74" height="56" rx="5"/>', 'N:<path d="M26 84 H46 M36 70 V84"/>'] + _gear(70, 68, 15, 22),
    # 円形の進捗表示（3/4 が塗り、残りは細い輪）
    "web_buffering": ['W:<circle cx="50" cy="50" r="37"/>', 'Y:<path d="M50 13 A37 37 0 1 1 13 50 H27 A23 23 0 1 0 50 27 Z"/>',
                      'W:<circle cx="50" cy="50" r="23"/>', 'K:<circle cx="50" cy="50" r="4"/>'],
    # 大きな画面と右下の小画面
    "web_pip": ['W:<rect x="8" y="16" width="84" height="66" rx="6"/>', 'Y:<rect x="46" y="46" width="36" height="26" rx="3"/>'],
    # 画面と左下の角から出る電波
    "web_cast": ['W:<rect x="8" y="14" width="84" height="70" rx="6"/>', _arcs(18, 74, (26, 40), -90, 0),
                 'Y:<path d="M18 60 A14 14 0 0 1 32 74 H18 Z"/>'],
}

LABELS = {"web_video_play": "動画再生", "web_live_stream": "ライブ配信", "web_music_stream": "音楽配信", "web_podcast": "ポッドキャスト",
          "web_playlist": "プレイリスト", "web_subtitles": "字幕", "web_quality_setting": "画質設定", "web_buffering": "バッファリング",
          "web_pip": "ピクチャーインピクチャー", "web_cast": "キャスト"}

ALIASES = {"web_video_play": "run"}
