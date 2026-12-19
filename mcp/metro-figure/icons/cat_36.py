"""カテゴリ 36：モデル評価"""
CATEGORY = "モデル評価"

AX = 'N:<path d="M14 10 V86 H90"/>'
EO = 'fill-rule="evenodd" '  # 文字の穴（P・R の丸の内側）を抜く

ICONS = {
    # 2 行 2 列の格子。対角（正解）を黄、見出しの帯を左と上に
    "ds_confusion_matrix": ['W:<rect x="26" y="8" width="66" height="12" rx="2"/>', 'W:<rect x="8" y="26" width="12" height="66" rx="2"/>',
                            'Y:<rect x="26" y="26" width="33" height="33"/>', 'W:<rect x="59" y="26" width="33" height="33"/>',
                            'W:<rect x="26" y="59" width="33" height="33"/>', 'Y:<rect x="59" y="59" width="33" height="33"/>'],
    # 枠の中の全部の点と、右下の丸付きチェック（黄）
    "ds_accuracy": ['W:<rect x="8" y="8" width="66" height="66" rx="6"/>']
                   + [f'K:<circle cx="{x}" cy="{y}" r="4.5"/>' for x in (24, 41, 58) for y in (24, 41, 58)]
                   + ['Y:<circle cx="72" cy="72" r="19"/>', 'N:<path d="M63 72 L69 78 L81 65"/>'],
    # 予測陽性の四角い枠。中の点は正解（黄）が 3 つ、誤り（白に×）が 1 つ。枠の外にも点
    "ds_precision": ['W:<rect x="8" y="12" width="60" height="60" rx="6"/>',
                     'Y:<circle cx="26" cy="30" r="8"/>', 'Y:<circle cx="50" cy="30" r="8"/>', 'Y:<circle cx="26" cy="54" r="8"/>',
                     'N:<path d="M44 48 L56 60 M56 48 L44 60"/>',
                     'Y:<circle cx="84" cy="30" r="7"/>', 'W:<circle cx="84" cy="62" r="7"/>', 'W:<circle cx="62" cy="86" r="7"/>'],
    # 実際の陽性の丸い枠。中の点は検出済み（黄）が 3 つ、見逃し（白）が 1 つ
    "ds_recall": ['W:<circle cx="50" cy="50" r="38"/>',
                  'Y:<circle cx="36" cy="38" r="8"/>', 'Y:<circle cx="62" cy="36" r="8"/>', 'Y:<circle cx="36" cy="64" r="8"/>',
                  'W:<circle cx="62" cy="62" r="8"/>'],
    # P と R を太く描き、2 本の線が 1 つの点（黄）へ合流する
    "ds_f1_score": [f'W:<path {EO}d="M8 10 H28 C44 10 44 38 28 38 H20 V52 H8 Z M20 20 H27 C32 20 32 28 27 28 H20 Z"/>',
                    f'W:<path {EO}d="M56 10 H76 C92 10 92 38 78 38 L90 52 H76 L66 39 V52 H56 Z M66 20 H75 C80 20 80 28 75 28 H66 Z"/>',
                    'N:<path d="M16 58 L42 76 M80 58 L58 76"/>', 'Y:<circle cx="50" cy="80" r="11"/>'],
    # 正方形の枠、対角線と、左上へ膨らむ曲線の下の面。しきい値の点を黄
    "ds_roc_curve": ['N:<rect x="12" y="12" width="76" height="76" rx="2"/>',
                     'W:<path d="M12 88 C14 40 36 14 88 12 V88 Z"/>', 'N:<path d="M12 88 L88 12"/>', 'Y:<circle cx="31" cy="35" r="7"/>'],
    # 軸と、左上で高く右で落ちる曲線の下の面。動作点を黄
    "ds_pr_curve": [AX, 'W:<path d="M14 18 C50 18 70 26 84 86 H14 Z"/>', 'Y:<circle cx="66" cy="42" r="7"/>'],
    # 絶対値の縦棒 | | の間に、誤差の大きさの棒（全部上向き）
    "ds_mae": ['Y:<rect x="8" y="10" width="9" height="80" rx="3"/>', 'Y:<rect x="83" y="10" width="9" height="80" rx="3"/>',
               'N:<path d="M24 82 H76"/>',
               'W:<rect x="27" y="50" width="10" height="32"/>', 'W:<rect x="45" y="28" width="10" height="54"/>',
               'W:<rect x="63" y="60" width="10" height="22"/>'],
    # 太い √ の下に、誤差を二乗した正方形（大小、1 つを黄）
    "ds_rmse": ['W:<path d="M6 56 L20 48 L32 72 L48 10 H92 V20 H56 L38 90 H30 L16 60 L10 64 Z"/>',
                'W:<rect x="52" y="62" width="18" height="18"/>', 'Y:<rect x="66" y="34" width="22" height="22"/>'],
    # R²：R を太く描き、右上の 2 を黄
    "ds_r_squared": [f'W:<path {EO}d="M10 24 H40 C62 24 62 60 42 60 L60 88 H44 L28 62 V88 H10 Z M28 36 H40 C48 36 48 48 40 48 H28 Z"/>',
                     'Y:<path d="M60 10 H88 V36 H72 V42 H88 V54 H60 V28 H76 V22 H60 Z"/>'],
}
LABELS = {"ds_confusion_matrix": "混同行列", "ds_accuracy": "正解率", "ds_precision": "適合率", "ds_recall": "再現率",
          "ds_f1_score": "F1スコア", "ds_roc_curve": "ROC曲線", "ds_pr_curve": "PR曲線", "ds_mae": "MAE", "ds_rmse": "RMSE",
          "ds_r_squared": "決定係数"}
ALIASES = {}
