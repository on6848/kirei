"""カテゴリ 34：深層学習・生成AI"""
CATEGORY = "深層学習・生成AI"


def _band(y, w):
    """左の点（20, 50）から右の点（74, y）へ、幅 w に広がる帯。注意の重みの大きさを幅で表す"""
    return f'<path d="M26 50 L74 {y - w / 2} V{y + w / 2} Z"/>'


ICONS = {
    # 畳み込み：格子の上の 2×2 の窓（黄）と、窓が動く向きの矢印
    "ds_convolution": ['W:<rect x="10" y="10" width="72" height="72"/>',
                       'N:<path d="M28 10 V82 M46 10 V82 M64 10 V82 M10 28 H82 M10 46 H82 M10 64 H82"/>',
                       'Y:<rect x="10" y="10" width="36" height="36"/>', 'N:<path d="M54 28 H72 M66 22 L72 28 L66 34 M28 54 V72 M22 66 L28 72 L34 66"/>'],
    # 再帰型ネットワーク：入力と出力の間のセルと、自分へ戻る接続
    "ds_rnn": ['N:<path d="M36 92 V72 M30 79 L36 72 L42 79 M36 28 V8 M30 15 L36 8 L42 15"/>',
               'N:<path d="M58 38 H72 C94 38 94 62 72 62 H64 M71 55 L64 62 L71 69"/>',
               'Y:<rect x="12" y="28" width="48" height="44" rx="6"/>'],
    # Transformer：上下二つの系列（並んだ箱）を、すべての組み合わせで結ぶ
    "ds_transformer": ['N:<path d="' + " ".join(f"M{a} 30 L{b} 70" for a in (20, 50, 80) for b in (20, 50, 80)) + '"/>']
                      + [f'{"Y" if (x, y) == (50, 10) else "W"}:<rect x="{x - 10}" y="{y}" width="20" height="20" rx="3"/>'
                         for y in (10, 70) for x in (20, 50, 80)],
    # Attention：一つの点から右の点々へ、重みに応じた太さの帯（最も太い帯の先を黄）
    "ds_attention": ['N:<path d="M26 50 L74 14 M26 50 L74 86"/>', 'W:' + _band(38, 8), 'W:' + _band(62, 20),
                     'Y:<circle cx="18" cy="50" r="10"/>', 'W:<circle cx="80" cy="14" r="6"/>', 'W:<circle cx="80" cy="38" r="7"/>',
                     'Y:<circle cx="80" cy="62" r="10"/>', 'W:<circle cx="80" cy="86" r="6"/>'],
    # オートエンコーダ：広い入力から中央の細い符号（黄）を通って、広い出力へ戻る
    "ds_autoencoder": ['W:<path d="M10 12 L40 36 V64 L10 88 Z"/>', 'Y:<rect x="40" y="36" width="20" height="28"/>',
                       'W:<path d="M90 12 L60 36 V64 L90 88 Z"/>'],
    # 拡散モデル：点の散らばるノイズの枠から、山と太陽の画像の枠への矢印
    "ds_diffusion": ['W:<rect x="8" y="24" width="36" height="52" rx="3"/>',
                     'K:<circle cx="17" cy="33" r="3"/>', 'K:<circle cx="33" cy="36" r="3"/>', 'K:<circle cx="22" cy="48" r="3"/>',
                     'K:<circle cx="36" cy="53" r="3"/>', 'K:<circle cx="16" cy="64" r="3"/>', 'K:<circle cx="30" cy="67" r="3"/>',
                     'N:<path d="M47 50 H53 M49 45 L54 50 L49 55"/>',
                     'W:<rect x="56" y="24" width="36" height="52" rx="3"/>', 'Y:<circle cx="68" cy="37" r="6"/>',
                     'N:<path d="M56 68 L70 54 L79 62 L84 57 L92 65"/>'],
    # ファインチューニング：モデル（箱）と、調整つまみ（二本のスライダー）
    "ds_fine_tuning": ['W:<path d="M8 40 L18 30 H52 L42 40 Z"/>', 'W:<path d="M42 40 L52 30 V70 L42 80 Z"/>',
                       'W:<rect x="8" y="40" width="34" height="40"/>',
                       'N:<path d="M68 12 V88 M84 12 V88"/>', 'Y:<rect x="61" y="56" width="14" height="10" rx="2"/>',
                       'W:<rect x="77" y="26" width="14" height="10" rx="2"/>'],
    # RAG：文書を検索して（虫眼鏡）、生成（きらめき付きの吹き出し）へ渡す
    "ds_rag": ['W:<path d="M8 8 H32 L42 18 V58 H8 Z"/>', 'N:<path d="M32 8 V18 H42 M15 28 H32 M15 38 H30"/>',
               'N:<path d="M34 50 L42 58"/>', 'W:<circle cx="27" cy="43" r="10"/>',
               'N:<path d="M46 30 C62 30 70 36 70 46 M64 40 L70 47 L76 40"/>',
               'W:<path d="M40 52 H92 V82 H62 L50 92 V82 H40 Z"/>',
               'Y:<path d="M66 56 C67 63 69 65 76 66 C69 67 67 69 66 76 C65 69 63 67 56 66 C63 65 65 63 66 56 Z"/>'],
}
LABELS = {"ds_neural_network": "ニューラルネットワーク", "ds_convolution": "畳み込み", "ds_rnn": "再帰型ネットワーク", "ds_transformer": "Transformer",
          "ds_attention": "Attention", "ds_autoencoder": "オートエンコーダ", "ds_diffusion": "拡散モデル", "ds_embedding": "埋め込み",
          "ds_fine_tuning": "ファインチューニング", "ds_rag": "RAG"}
ALIASES = {"ds_neural_network": "network", "ds_embedding": "embedding"}
