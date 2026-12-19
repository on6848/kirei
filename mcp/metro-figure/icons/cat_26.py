"""カテゴリ 26：特徴量エンジニアリング"""
CATEGORY = "特徴量エンジニアリング"

AX = 'N:<path d="M14 14 V86 H90"/>'  # 棒グラフ（chart）と同じ縦軸と横軸


def _onehot():
    """左：カテゴリ（形の違う印）の列。右：各行に 1 か所だけ黄（1）のある 0・1 の格子"""
    out = ['W:<rect x="8" y="20" width="22" height="60" rx="2"/>', 'N:<path d="M8 40 H30 M8 60 H30"/>',
           'K:<circle cx="19" cy="30" r="4.5"/>', 'K:<path d="M19 45 L24.5 55 H13.5 Z"/>', 'K:<rect x="14.5" y="65.5" width="9" height="9"/>',
           'N:<path d="M35 50 H45 M40 45 L45 50 L40 55"/>']
    for r, hot in enumerate((0, 2, 1)):
        for c in range(3):
            out.append(f'{"Y" if c == hot else "W"}:<rect x="{50 + 14 * c}" y="{20 + 20 * r}" width="14" height="20"/>')
    return out


ICONS = {
    # 特徴量作成：表に新しい列（黄）を足す
    "ds_feature_create": ['W:<rect x="8" y="34" width="46" height="56" rx="2"/>', 'N:<path d="M31 34 V90 M8 52 H54 M8 71 H54"/>',
                          'Y:<rect x="62" y="34" width="24" height="56" rx="2"/>', 'N:<path d="M62 52 H86 M62 71 H86"/>',
                          'N:<path d="M74 8 V26 M65 17 H83"/>'],
    # 特徴量選択：並んだ列のうち選ばれた 2 列（黄とチェック）
    "ds_feature_select": ['W:<rect x="8" y="34" width="16" height="56" rx="2"/>', 'Y:<rect x="30" y="34" width="16" height="56" rx="2"/>',
                          'W:<rect x="52" y="34" width="16" height="56" rx="2"/>', 'Y:<rect x="74" y="34" width="16" height="56" rx="2"/>',
                          'N:<path d="M31 20 L36 26 L45 14 M75 20 L80 26 L89 14"/>'],
    # ワンホットエンコーディング：カテゴリの列から 0・1 の格子へ
    "ds_onehot": _onehot(),
    # 順序エンコーディング：階段の段ごとに 1・2・3 個の点
    "ds_ordinal": ['W:<rect x="10" y="64" width="26" height="24"/>', 'W:<rect x="36" y="42" width="26" height="46"/>',
                   'Y:<rect x="62" y="20" width="28" height="68"/>',
                   'K:<circle cx="23" cy="76" r="4"/>', 'K:<circle cx="49" cy="56" r="4"/>', 'K:<circle cx="49" cy="72" r="4"/>',
                   'K:<circle cx="76" cy="36" r="4"/>', 'K:<circle cx="76" cy="52" r="4"/>', 'K:<circle cx="76" cy="68" r="4"/>'],
    # ビニング：数直線を境界で区切り、区間ごとにまとめる
    "ds_binning": ['W:<rect x="10" y="22" width="26" height="24"/>', 'Y:<rect x="36" y="22" width="28" height="24"/>',
                   'W:<rect x="64" y="22" width="26" height="24"/>',
                   'N:<path d="M8 72 H92 M36 14 V82 M64 14 V82"/>',
                   'K:<circle cx="16" cy="72" r="3.5"/>', 'K:<circle cx="27" cy="72" r="3.5"/>', 'K:<circle cx="44" cy="72" r="3.5"/>',
                   'K:<circle cx="55" cy="72" r="3.5"/>', 'K:<circle cx="73" cy="72" r="3.5"/>', 'K:<circle cx="84" cy="72" r="3.5"/>'],
    # 対数変換：log の文字と、上に凸の対数曲線
    "ds_log_transform": [AX, 'Y:<path d="M18 86 C20 58 40 42 88 36 V86 Z"/>',
                         'N:<path d="M24 10 V34 M58 26 V38 C58 46 46 46 44 42"/>',
                         'N:<circle cx="37" cy="27" r="6.5"/>', 'N:<circle cx="52" cy="26" r="6"/>'],
    # 交互作用特徴量：交差する二つの列、交わりを黄
    "ds_interaction": ['W:<rect x="39" y="8" width="22" height="84" rx="2" transform="rotate(-35 50 50)"/>',
                       'W:<rect x="39" y="8" width="22" height="84" rx="2" transform="rotate(35 50 50)"/>',
                       'Y:<path d="M50 30.8 L63.4 50 L50 69.2 L36.6 50 Z"/>'],
    # ラグ特徴量：時間軸上の点列を一つ右へずらす
    "ds_lag": ['N:<path d="M16 28 L36 64 M36 28 L56 64 M56 28 L76 64 M8 86 H92 M16 82 V90 M36 82 V90 M56 82 V90 M76 82 V90"/>',
               'W:<circle cx="16" cy="28" r="7"/>', 'W:<circle cx="36" cy="28" r="7"/>', 'W:<circle cx="56" cy="28" r="7"/>',
               'W:<circle cx="76" cy="28" r="7"/>',
               'Y:<circle cx="36" cy="64" r="7"/>', 'Y:<circle cx="56" cy="64" r="7"/>', 'Y:<circle cx="76" cy="64" r="7"/>'],
    # 移動平均：点列の上を動く窓（黄）と滑らかな線
    "ds_moving_avg": [AX, 'Y:<rect x="38" y="20" width="26" height="60" rx="3"/>',
                      'N:<path d="M20 66 C36 60 44 46 58 44 S76 34 88 26"/>',
                      'K:<circle cx="22" cy="58" r="4"/>', 'K:<circle cx="32" cy="74" r="4"/>', 'K:<circle cx="44" cy="40" r="4"/>',
                      'K:<circle cx="56" cy="60" r="4"/>', 'K:<circle cx="68" cy="30" r="4"/>', 'K:<circle cx="80" cy="44" r="4"/>'],
    # 特徴量重要度：名前の線と、長い順に並ぶ横棒
    "ds_feature_importance": ['N:<path d="M28 10 V90 M8 20 H20 M8 40 H20 M8 60 H20 M8 80 H20"/>',
                              'Y:<rect x="28" y="12" width="62" height="16" rx="2"/>', 'W:<rect x="28" y="32" width="46" height="16" rx="2"/>',
                              'W:<rect x="28" y="52" width="32" height="16" rx="2"/>', 'W:<rect x="28" y="72" width="18" height="16" rx="2"/>'],
}
LABELS = {"ds_feature_create": "特徴量作成", "ds_feature_select": "特徴量選択", "ds_onehot": "ワンホットエンコーディング",
          "ds_ordinal": "順序エンコーディング", "ds_binning": "ビニング", "ds_log_transform": "対数変換", "ds_interaction": "交互作用特徴量",
          "ds_lag": "ラグ特徴量", "ds_moving_avg": "移動平均", "ds_feature_importance": "特徴量重要度"}
ALIASES = {}
