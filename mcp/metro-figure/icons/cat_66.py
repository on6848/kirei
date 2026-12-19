"""カテゴリ 66：VLM評価（研究用。部品は rs_parts、形の約束は README）"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rs_parts as P

CATEGORY = "VLM評価"

Q = 'N:<path d="M{0} {1} a7 7 0 1 1 7 7 v5"/>'  # 「?」の曲線（左上の端 (x, y) から。下の点は K で足す）


def qmark(x, y):
    """「?」：左上の端 (x, y)、幅 14・高さ 24。"""
    return [Q.format(x, y), f'K:<circle cx="{x + 7}" cy="{y + 22}" r="3"/>']


ICONS = {
    # VLM：左上の画像（図）と右上の吹き出しを、下のチップが結ぶ
    "rs_vlm": P.thumb(8, 8, 38, 30, 1) + P.bubble(56, 8, 36, 28, 64, 46) + ['N:<path d="M70 18 H84 M70 27 H78"/>']
              + P.arrow(27, 42, 38, 54, 6) + P.chip(50, 68, 30, 1),
    # VLM-as-a-judge：図のサムネイルの上に、採点用紙が重なる
    "rs_vlm_judge": P.thumb(8, 10, 58, 48, 2) + P.sheet(52, 36, 40, 54, 2, (0,)),
    # 評価画像：枠の中の小さな Storyline 図（1 枚を大きく）
    "rs_eval_image": P.thumb(10, 16, 80, 66),
    # 領域切り出し：図の一部分をクロップの L 字が囲み、切り出した部分を黄で示す
    "rs_crop": P.thumb(8, 8, 58, 50, 2, hi=False) + P.band(44, 38, 34, 34, "Y", 2) + ['N:<path d="M51 50 H71 M51 61 H64"/>']
               + ['N:<path d="M38 24 V78 H90 M30 32 H84 V88"/>'],
    # 評価設問：図に向けた「?」の吹き出し
    "rs_eval_question": P.thumb(8, 40, 58, 50, 2) + P.bubble(50, 8, 42, 36, 58, 54, "Y") + qmark(64, 14),
    # 評価基準：チェック欄の並ぶ採点表（1 枚を大きく）
    "rs_rubric": P.sheet(20, 8, 60, 84, 3, (0, 1)) + P.check(32, 31, 0.35) + P.check(32, 56, 0.35),
    # 正解データ：回答用紙と鍵
    "rs_ground_truth": P.sheet(10, 8, 52, 76, 3, (0, 1, 2))
                       + ['Y:<circle cx="62" cy="72" r="13"/>', 'W:<circle cx="62" cy="72" r="5"/>', 'N:<path d="M75 72 H92 M86 72 V82 M92 72 V80"/>'],
    # モデルの回答：チップから出る回答の吹き出し
    "rs_model_answer": P.chip(28, 70, 28, 1) + P.bubble(40, 10, 52, 38, 36, 56) + ['N:<path d="M50 24 H82 M50 35 H70"/>'],
    # 正誤判定：回答用紙の横に ○ と ×
    "rs_judgement": P.sheet(8, 12, 48, 74, 2)
                    + ['Y:<circle cx="76" cy="30" r="15"/>', 'W:<circle cx="76" cy="30" r="7"/>', 'N:<path d="M66 60 L86 80 M86 60 L66 80"/>'],
    # 回答の根拠：回答の吹き出しから、図の中の領域（黄）へ伸びる指示線
    "rs_answer_grounding": P.thumb(8, 38, 66, 52, 2) + P.bubble(50, 8, 42, 24, 80, 42) + ['N:<path d="M60 20 H82"/>']
                           + ['N:<path d="M80 42 L64 56"/>', 'K:<circle cx="64" cy="56" r="3.5"/>'],
    # 判定保留：採点用紙に「?」の丸
    "rs_judge_pending": P.sheet(12, 8, 52, 76, 3, ()) + ['Y:<circle cx="70" cy="68" r="20"/>'] + qmark(63, 56),
    # 人による確認：評価者が、虫眼鏡で評価画像を見る
    "rs_human_check": P.thumb(38, 8, 54, 46, 2, hi=False) + P.person(24, 42, 0.56)
                      + ['N:<path d="M74 74 L88 88"/>', 'Y:<circle cx="64" cy="64" r="13"/>'],
}

LABELS = {"rs_vlm": "VLM", "rs_vlm_judge": "VLM-as-a-judge", "rs_eval_image": "評価画像", "rs_crop": "領域切り出し",
          "rs_eval_question": "評価設問", "rs_rubric": "評価基準", "rs_ground_truth": "正解データ", "rs_model_answer": "モデルの回答",
          "rs_judgement": "正誤判定", "rs_answer_grounding": "回答の根拠", "rs_judge_pending": "判定保留", "rs_human_check": "人による確認"}
ALIASES = {}
