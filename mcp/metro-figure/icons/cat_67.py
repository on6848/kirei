"""カテゴリ 67：評価分析（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "評価分析"

ICONS = {
    # 正答率：正解の部分（約 7 割）を黄に塗った円と「%」
    "rs_accuracy": ['W:<circle cx="40" cy="52" r="30"/>', 'Y:<path d="M40 52 V22 A30 30 0 1 1 11.5 42.7 Z"/>']
                   + ['N:<path d="M90 22 L72 82"/>', 'W:<circle cx="76" cy="30" r="6"/>', 'W:<circle cx="86" cy="74" r="6"/>'],
    # 課題別成績：設問の種類（左の欄）ごとの横棒
    "rs_task_scores": P.band(10, 14, 14, 14, "W", 2) + P.band(30, 14, 56, 14, "W", 2)
                      + P.band(10, 43, 14, 14, "W", 2) + P.band(30, 43, 36, 14, "Y", 2)
                      + P.band(10, 72, 14, 14, "W", 2) + P.band(30, 72, 48, 14, "W", 2) + ['N:<path d="M30 8 V92"/>'],
    # 読み取り誤り：図の中の対象（黄）から外れた所を指す指示線と ×
    "rs_misread": P.thumb(8, 8, 66, 58, 3, hi=False) + ['Y:<circle cx="54" cy="37" r="7"/>']
                  + ['N:<path d="M74 80 L40 52"/>', 'K:<circle cx="40" cy="52" r="3.5"/>', 'N:<path d="M78 76 L90 88 M90 76 L78 88"/>'],
    # モデル間比較：二つのチップの評点を一枚の採点表に並べる
    "rs_model_compare": P.chip(24, 28, 26, 1) + P.chip(24, 72, 26, 1, "Y", "W") + P.sheet(52, 10, 40, 80, 2, (1,)),
    # 人と VLM の一致：評価者とチップの間にチェック
    "rs_human_vlm_agree": P.person(22, 38, 0.52) + P.chip(76, 64, 28, 1) + ['Y:<circle cx="50" cy="26" r="16"/>'] + P.check(50, 26, 0.75),
    # 判定のばらつき：同じ図から分かれる 3 つの評点（長さの違う棒）
    "rs_judge_variance": P.thumb(8, 30, 36, 40, 2) + P.arrow(46, 44, 58, 22, 6) + P.arrow(48, 50, 60, 50, 6) + P.arrow(46, 56, 58, 78, 6)
                         + P.band(64, 12, 28, 14, "W", 2) + P.band(64, 43, 16, 14, "Y", 2) + P.band(64, 74, 24, 14, "W", 2),
    # 評価の偏り：右に傾いた天秤。重い側の皿に採点用紙
    "rs_eval_bias": ['N:<path d="M50 20 V84 M16 30 L84 46 M16 30 L8 56 M16 30 L24 56 M84 46 L76 72 M84 46 L92 72"/>',
                     'Y:<path d="M34 90 L50 76 L66 90 Z"/>', 'K:<circle cx="50" cy="38" r="3.5"/>',
                     'W:<path d="M8 56 H24 A8 6 0 0 1 8 56 Z"/>']
                    + P.sheet(72, 44, 20, 28, 0, (), "Y", False) + ['W:<path d="M76 72 H92 A8 6 0 0 1 76 72 Z"/>'],
    # 頑健性確認：大きさの違う同じ図と、チェック
    "rs_robustness": P.thumb(8, 10, 52, 44, 1) + P.thumb(8, 62, 32, 28, 1) + ['Y:<circle cx="72" cy="72" r="18"/>'] + P.check(72, 72, 0.8),
}

LABELS = {"rs_accuracy": "正答率", "rs_task_scores": "課題別成績", "rs_misread": "読み取り誤り", "rs_model_compare": "モデル間比較",
          "rs_human_vlm_agree": "人とVLMの一致", "rs_judge_variance": "判定のばらつき", "rs_eval_bias": "評価の偏り", "rs_robustness": "頑健性確認"}
ALIASES = {}
