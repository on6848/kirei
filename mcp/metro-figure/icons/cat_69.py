"""カテゴリ 69：実験管理（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "実験管理"


def _sliders(x0, x1, ys, ks):
    """横のスライダー：ys の高さに溝の線、ks の位置に取っ手（最初の 1 つは黄）。"""
    out = [f'N:<path d="{" ".join(f"M{x0} {y} H{x1}" for y in ys)}"/>']
    return out + [f'{"Y" if i == 0 else "W"}:<rect x="{k - 4}" y="{y - 6}" width="8" height="12" rx="2"/>' for i, (y, k) in enumerate(zip(ys, ks))]


ICONS = {
    # 実験設定：用紙に、取っ手の位置が違う 3 本のスライダー
    "rs_exp_config": P.sheet(16, 8, 64, 84, 0) + _sliders(26, 68, (36, 56, 76), (56, 36, 48)),
    # 一括実験：重なった複数の図と再生ボタン
    "rs_batch_run": P.band(28, 8, 62, 46, "W", 5) + P.band(18, 16, 62, 46, "W", 5) + P.thumb(8, 24, 62, 46, 2)
                    + ['W:<circle cx="72" cy="72" r="18"/>', 'Y:<path d="M67 62 L81 72 L67 82 Z"/>'],
    # 再現実行：同じ設定（左）から、同じ二つの図（右）へ向かう二本の矢印
    "rs_reproduce": P.sheet(8, 28, 30, 44, 0, ear=False) + _sliders(14, 32, (41, 59), (26, 20))
                    + P.arrow(42, 44, 56, 28) + P.arrow(42, 56, 56, 72) + P.thumb(58, 8, 34, 34, 2) + P.thumb(58, 58, 34, 34, 2),
    # 実験履歴：時間軸の上に図のサムネイルが並ぶ（最新は黄）
    "rs_exp_history": P.thumb(8, 22, 24, 30, 1) + P.thumb(38, 22, 24, 30, 1) + P.thumb(68, 22, 24, 30, 1, "Y")
                      + P.axis(8, 92, 76, ticks=0) + ['N:<path d="M20 52 V82 M50 52 V82 M80 52 V82"/>'],
    # 評価レポート：用紙に、図・評点（黄の丸とチェック）・文章の行
    "rs_eval_report": P.sheet(12, 8, 70, 84, 0) + P.thumb(20, 24, 38, 30, 1) + ['Y:<circle cx="69" cy="44" r="10"/>'] + P.check(69, 44, 0.45)
                      + ['N:<path d="M22 66 H72 M22 80 H58"/>'],
    # 結果の書き出し：棒グラフ付きの用紙と、外へ向かう太い矢印（既存の data_export と同じ矢印）
    "rs_result_export": ['W:<rect x="10" y="10" width="48" height="80" rx="5"/>', 'N:<path d="M18 48 H50 M24 48 V34 M34 48 V22 M44 48 V28"/>',
                         'Y:<path d="M34 64 H64 V52 L90 70 L64 88 V76 H34 Z"/>'],
}

LABELS = {"rs_exp_config": "実験設定", "rs_batch_run": "一括実験", "rs_reproduce": "再現実行", "rs_exp_history": "実験履歴",
          "rs_eval_report": "評価レポート", "rs_result_export": "結果の書き出し"}
ALIASES = {}
