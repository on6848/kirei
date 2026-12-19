"""カテゴリ 12：統計・分析"""
CATEGORY = "統計・分析"

ICONS = {
    # x̄：太い x を面で描き、上の横棒を黄にする
    "stat_mean": ['Y:<rect x="22" y="12" width="56" height="11" rx="3"/>',
                  'W:<path d="M24 34 H36 L50 51 L64 34 H76 L57 59 L76 84 H64 L50 67 L36 84 H24 L43 59 Z"/>'],
    "stat_median": ['N:<path d="M8 60 H92"/>', 'K:<path d="M42 18 H58 L50 30 Z"/>',
                    'K:<circle cx="12" cy="60" r="5"/>', 'K:<circle cx="28" cy="60" r="5"/>',
                    'Y:<circle cx="50" cy="60" r="11"/>',
                    'K:<circle cx="72" cy="60" r="5"/>', 'K:<circle cx="88" cy="60" r="5"/>'],
    "stat_variance": ['W:<ellipse cx="50" cy="42" rx="40" ry="28"/>',
                      'K:<circle cx="24" cy="34" r="4"/>', 'K:<circle cx="76" cy="50" r="4"/>', 'K:<circle cx="30" cy="56" r="4"/>',
                      'K:<circle cx="70" cy="28" r="4"/>', 'K:<circle cx="50" cy="60" r="4"/>', 'K:<circle cx="52" cy="23" r="4"/>',
                      'Y:<circle cx="50" cy="42" r="7"/>',
                      'N:<path d="M12 84 H88 M12 84 L20 78 M12 84 L20 90 M88 84 L80 78 M88 84 L80 90"/>'],
    "normal_dist": ['Y:<path d="M8 80 C28 80 34 16 50 16 C66 16 72 80 92 80 Z"/>',
                    'N:<path d="M50 16 V80 M8 88 H92"/>'],
    "correlation": ['N:<path d="M12 10 V88 H90"/>',
                    'W:<ellipse cx="53" cy="47" rx="36" ry="15" transform="rotate(-40 53 47)"/>',
                    'K:<circle cx="31" cy="68" r="4"/>', 'K:<circle cx="43" cy="53" r="4"/>', 'K:<circle cx="51" cy="44" r="4"/>',
                    'K:<circle cx="61" cy="43" r="4"/>', 'K:<circle cx="64" cy="31" r="4"/>', 'K:<circle cx="76" cy="25" r="4"/>',
                    'K:<circle cx="40" cy="64" r="4"/>'],
    "regression": ['N:<path d="M12 10 V88 H90"/>',
                   'Y:<rect x="16" y="44" width="76" height="9" rx="4.5" transform="rotate(-34 54 48)"/>',
                   'K:<circle cx="28" cy="58" r="4"/>', 'K:<circle cx="36" cy="78" r="4"/>', 'K:<circle cx="50" cy="44" r="4"/>',
                   'K:<circle cx="58" cy="62" r="4"/>', 'K:<circle cx="72" cy="28" r="4"/>', 'K:<circle cx="82" cy="46" r="4"/>'],
    # H₀：H を面で描き、下付きの 0 は線の楕円。右下に検定の合格を表す丸付きチェック
    "hypothesis_test": ['W:<path d="M8 12 H20 V30 H38 V12 H50 V60 H38 V42 H20 V60 H8 Z"/>',
                        'N:<ellipse cx="60" cy="50" rx="5.5" ry="9"/>',
                        'Y:<circle cx="72" cy="73" r="18"/>', 'N:<path d="M63 73 L69 79 L81 66"/>'],
    "confidence_interval": ['N:<path d="M12 50 H88 M12 34 V66 M88 34 V66"/>',
                            'Y:<circle cx="50" cy="50" r="13"/>',
                            'N:<path d="M8 84 H92 M30 84 V78 M50 84 V78 M70 84 V78"/>'],
    "outlier": ['W:<circle cx="34" cy="64" r="25"/>',
                'K:<circle cx="24" cy="56" r="4"/>', 'K:<circle cx="38" cy="50" r="4"/>', 'K:<circle cx="30" cy="72" r="4"/>',
                'K:<circle cx="44" cy="66" r="4"/>', 'K:<circle cx="20" cy="70" r="3.5"/>',
                'Y:<circle cx="77" cy="22" r="10"/>'],
    "sampling": ['W:<circle cx="30" cy="50" r="24"/>',
                 'K:<circle cx="22" cy="40" r="3.5"/>', 'K:<circle cx="36" cy="34" r="3.5"/>', 'K:<circle cx="20" cy="56" r="3.5"/>',
                 'K:<circle cx="34" cy="64" r="3.5"/>', 'K:<circle cx="42" cy="50" r="3.5"/>', 'K:<circle cx="30" cy="49" r="3.5"/>',
                 'N:<path d="M62 50 H73 M67 44 L73 50 L67 56"/>',
                 'Y:<circle cx="84" cy="30" r="6"/>', 'Y:<circle cx="84" cy="50" r="6"/>', 'Y:<circle cx="84" cy="70" r="6"/>'],
}
LABELS = {"stat_mean": "平均", "stat_median": "中央値", "stat_variance": "分散", "normal_dist": "正規分布", "correlation": "相関",
          "regression": "回帰", "hypothesis_test": "仮説検定", "confidence_interval": "信頼区間", "outlier": "外れ値",
          "sampling": "サンプリング"}
ALIASES = {}
