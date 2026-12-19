"""カテゴリ 28：記述統計"""
CATEGORY = "記述統計"

ICONS = {
    # 山形に並ぶ棒の最も高い棒を黄にし、上に印
    "ds_mode": ['N:<path d="M12 12 V86 H90"/>',
                'W:<rect x="18" y="64" width="11" height="22"/>', 'W:<rect x="33" y="46" width="11" height="40"/>',
                'Y:<rect x="48" y="24" width="11" height="62"/>', 'W:<rect x="63" y="52" width="11" height="34"/>',
                'W:<rect x="78" y="70" width="11" height="16"/>', 'K:<path d="M47.5 8 H59.5 L53.5 17 Z"/>'],
    # σ（黄の輪と右へ伸びる横棒）と、±σ の幅を示す釣鐘の分布
    "ds_std_dev": ['W:<path d="M8 88 C30 88 36 50 52 50 C68 50 74 88 92 88 Z"/>',
                   'N:<path d="M38 76 H66 M43 71 L38 76 L43 81 M61 71 L66 76 L61 81"/>',
                   'Y:<path d="M30 14 H70 V23 H44.4 A16 16 0 1 1 30 14 Z"/>', 'W:<circle cx="30" cy="30" r="6.5"/>'],
    # 幅の違う 4 区画に分けた帯（第 3 区画を黄）と、境界に目盛りのある数直線
    "ds_quartile": ['W:<rect x="10" y="22" width="16" height="34"/>', 'W:<rect x="26" y="22" width="18" height="34"/>',
                    'Y:<rect x="44" y="22" width="14" height="34"/>', 'W:<rect x="58" y="22" width="32" height="34"/>',
                    'N:<path d="M8 76 H92 M10 68 V84 M26 70 V82 M44 70 V82 M58 70 V82 M90 68 V84"/>'],
    # ％と、上位の位置に印を付けた数直線
    "ds_percentile": ['Y:<path d="M64 10 H76 L36 64 H24 Z"/>', 'W:<circle cx="27" cy="22" r="11"/>', 'W:<circle cx="73" cy="52" r="11"/>',
                      'K:<path d="M70 68 H82 L76 76 Z"/>', 'N:<path d="M8 82 H92 M8 76 V88 M92 76 V88"/>'],
    # 右に裾を引く分布と、裾の向きを示す黄の矢印
    "ds_skewness": ['W:<path d="M8 84 C18 84 22 22 34 22 C48 22 56 72 92 82 V84 Z"/>', 'N:<path d="M34 22 V84"/>',
                    'Y:<path d="M58 30 H74 V22 L90 36 L74 50 V42 H58 Z"/>'],
    # 平たい分布（白）の前に鋭い分布（黄）を重ねる
    "ds_kurtosis": ['W:<path d="M8 84 C26 84 30 50 50 50 C70 50 74 84 92 84 Z"/>',
                    'Y:<path d="M24 84 C40 84 44 12 50 12 C56 12 60 84 76 84 Z"/>',
                    'N:<path d="M8 84 H92"/>'],
    # 点群（白い円の中の点）と、太い n（黄）
    "ds_sample_size": ['W:<circle cx="28" cy="52" r="23"/>',
                       'K:<circle cx="22" cy="42" r="3.5"/>', 'K:<circle cx="36" cy="38" r="3.5"/>', 'K:<circle cx="20" cy="58" r="3.5"/>',
                       'K:<circle cx="34" cy="64" r="3.5"/>', 'K:<circle cx="42" cy="51" r="3.5"/>', 'K:<circle cx="30" cy="51" r="3.5"/>',
                       'Y:<path d="M58 86 V36 H69 V42 C74 34 90 34 90 52 V86 H79 V56 C79 48 69 48 69 58 V86 Z"/>'],
}
LABELS = {"ds_mean": "平均", "ds_median": "中央値", "ds_mode": "最頻値", "ds_variance": "分散", "ds_std_dev": "標準偏差",
          "ds_quartile": "四分位数", "ds_percentile": "パーセンタイル", "ds_skewness": "歪度", "ds_kurtosis": "尖度", "ds_sample_size": "標本数"}
ALIASES = {"ds_mean": "stat_mean", "ds_median": "stat_median", "ds_variance": "stat_variance"}
