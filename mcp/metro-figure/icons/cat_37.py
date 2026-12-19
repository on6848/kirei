"""カテゴリ 37：解釈・信頼性"""
CATEGORY = "解釈・信頼性"

AX = 'N:<path d="M14 14 V86 H90"/>'  # 棒グラフ（chart）と同じ縦軸と横軸


def _dash(x0, y0, x1, y1, n):
    """直線を n 本の線分の破線にする（stroke-dasharray は拡大・縮小で間隔が変わるため使わない）。"""
    segs = []
    for k in range(n):
        a, b = (2 * k) / (2 * n - 1), (2 * k + 1) / (2 * n - 1)
        segs.append(f"M{x0 + (x1 - x0) * a:.1f} {y0 + (y1 - y0) * a:.1f} L{x0 + (x1 - x0) * b:.1f} {y0 + (y1 - y0) * b:.1f}")
    return f'N:<path d="{" ".join(segs)}"/>'


ICONS = {
    # SHAP：基準線から右（正、黄）と左（負、白）へ伸びる寄与の棒
    "ds_shap": ['Y:<rect x="46" y="12" width="44" height="13"/>', 'W:<rect x="14" y="32" width="32" height="13"/>',
                'Y:<rect x="46" y="52" width="26" height="13"/>', 'W:<rect x="28" y="72" width="18" height="13"/>',
                'N:<path d="M46 8 V92"/>'],
    # 部分依存プロット：軸、特徴量の分布を示す目盛り（ラグ）、上がって下がる平均予測の曲線（黄の帯）
    "ds_partial_dependence": [AX, 'N:<path d="M24 86 V78 M32 86 V78 M38 86 V78 M50 86 V78 M64 86 V78 M80 86 V78"/>',
                              'Y:<path d="M20 64 C34 64 40 26 56 26 C66 26 70 40 88 40 V50 C70 50 64 36 56 36 C46 36 42 74 20 74 Z"/>'],
    # 局所説明：一つの予測（黄の点）と、寄与の棒が入った吹き出し
    "ds_local_explanation": ['W:<path d="M34 10 H92 V62 H52 L34 76 V62 Z"/>', 'N:<path d="M62 18 V54"/>',
                             'Y:<rect x="62" y="20" width="22" height="12" rx="1"/>', 'W:<rect x="42" y="40" width="20" height="12" rx="1"/>',
                             'Y:<circle cx="20" cy="80" r="11"/>'],
    # 反実仮想説明：境界（破線）の手前の点（白）を動かすと、向こう側の点（黄）になる
    "ds_counterfactual": [AX, _dash(54, 12, 54, 82, 5), 'W:<circle cx="32" cy="56" r="10"/>', 'Y:<circle cx="76" cy="40" r="10"/>',
                          'N:<path d="M43 52 L64 44 M56 41 L64 44 L59 51"/>'],
    # 予測不確実性：右へ広がる帯（黄）と、その中の予測線
    "ds_prediction_uncertainty": [AX, 'Y:<path d="M22 58 L88 18 V56 L22 70 Z"/>', 'N:<path d="M22 64 L88 37"/>',
                                  'W:<circle cx="22" cy="64" r="6"/>'],
    # 確率校正：理想の対角線（破線）と、その周りを通る校正曲線の点
    "ds_calibration": [AX, _dash(14, 86, 90, 10, 6), 'N:<path d="M24 80 L42 74 L58 62 L72 44 L84 24"/>',
                       'W:<circle cx="24" cy="80" r="6"/>', 'W:<circle cx="42" cy="74" r="6"/>', 'Y:<circle cx="58" cy="62" r="7"/>',
                       'W:<circle cx="72" cy="44" r="6"/>', 'W:<circle cx="84" cy="24" r="6"/>'],
    # 公平性：天秤の両方の皿に人物が乗り、釣り合う
    "ds_fairness": ['N:<path d="M50 20 V82 M16 22 H84 M22 22 L11 72 M22 22 L33 72 M78 22 L67 72 M78 22 L89 72"/>',
                    'W:<circle cx="22" cy="47" r="7"/>', 'W:<path d="M12 70 A10 12 0 0 1 32 70 Z"/>',
                    'W:<circle cx="78" cy="47" r="7"/>', 'W:<path d="M68 70 A10 12 0 0 1 88 70 Z"/>',
                    'Y:<path d="M9 72 A13 8 0 0 0 35 72 Z"/>', 'Y:<path d="M65 72 A13 8 0 0 0 91 72 Z"/>',
                    'W:<path d="M38 90 L43 82 H57 L62 90 Z"/>', 'K:<circle cx="50" cy="20" r="4"/>'],
    # 頑健性：盾の中にモデル（層状につながる点）
    "ds_robustness": ['W:<path d="M50 8 L84 20 V46 C84 68 70 82 50 92 C30 82 16 68 16 46 V20 Z"/>',
                      'N:<path d="M33 38 L50 30 L67 50 M33 38 L50 70 M33 62 L50 30 M33 62 L50 70 L67 50"/>',
                      'W:<circle cx="33" cy="38" r="6"/>', 'W:<circle cx="33" cy="62" r="6"/>', 'Y:<circle cx="50" cy="30" r="6"/>',
                      'Y:<circle cx="50" cy="70" r="6"/>', 'W:<circle cx="67" cy="50" r="6"/>'],
    # データリーク：評価用の表（左）から学習用の表（右）へ漏れる矢印としずく
    "ds_data_leak": ['W:<rect x="8" y="34" width="32" height="50" rx="3"/>', 'N:<path d="M8 48 H40 M8 62 H40 M24 34 V84"/>',
                     'W:<rect x="60" y="34" width="32" height="50" rx="3"/>', 'N:<path d="M60 48 H92 M60 62 H92 M76 34 V84"/>',
                     'N:<path d="M24 28 C24 8 76 8 76 26 M69 20 L76 28 L83 20"/>',
                     'Y:<path d="M50 44 C54 50 58 56 58 62 A8 8 0 0 1 42 62 C42 56 46 50 50 44 Z"/>'],
    # モデルカード：モデル（つながる点、黄の見出し）と説明の行を載せた用紙
    "ds_model_card": ['W:<rect x="18" y="8" width="64" height="84" rx="5"/>', 'Y:<rect x="26" y="16" width="48" height="32" rx="3"/>',
                      'N:<path d="M38 24 L62 32 L38 40 M38 24 V40"/>',
                      'K:<circle cx="38" cy="24" r="4"/>', 'K:<circle cx="38" cy="40" r="4"/>', 'K:<circle cx="62" cy="32" r="4"/>',
                      'N:<path d="M28 60 H72 M28 71 H72 M28 82 H56"/>'],
}

LABELS = {"ds_shap": "SHAP", "ds_partial_dependence": "部分依存プロット", "ds_local_explanation": "局所説明",
          "ds_counterfactual": "反実仮想説明", "ds_prediction_uncertainty": "予測不確実性", "ds_calibration": "確率校正",
          "ds_fairness": "公平性", "ds_robustness": "頑健性", "ds_data_leak": "データリーク", "ds_model_card": "モデルカード"}
ALIASES = {}
