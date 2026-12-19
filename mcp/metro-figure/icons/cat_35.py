"""カテゴリ 35：モデル学習・調整"""
CATEGORY = "モデル学習・調整"


def _cube(x, y, w, h, d, f="W"):
    """正面 (x, y, w, h) と奥行き d の箱。モデルを表す（cat_14 の推論・モデル比較と同じ形）"""
    return [f'{f}:<path d="M{x} {y} L{x + d} {y - d} H{x + w + d} L{x + w} {y} Z"/>',
            f'{f}:<path d="M{x + w} {y} L{x + w + d} {y - d} V{y + h - d} L{x + w} {y + h} Z"/>',
            f'{f}:<rect x="{x}" y="{y}" width="{w}" height="{h}"/>']


AX = 'N:<path d="M14 10 V86 H90"/>'

ICONS = {
    # モデル（箱）と、右下の再生ボタン（黄）
    "ds_train_start": _cube(10, 24, 46, 46, 12) + ['W:<circle cx="68" cy="68" r="22"/>', 'Y:<path d="M61 56 L80 68 L61 80 Z"/>'],
    # 枠の中に、反復とともに下がる損失の曲線 2 本（学習と検証）。最後の点を黄
    "ds_learning_curve": ['W:<rect x="10" y="10" width="80" height="80" rx="6"/>', 'N:<path d="M20 20 V80 H82"/>',
                          'N:<path d="M26 24 C32 54 44 62 76 66"/>', 'N:<path d="M26 34 C34 62 46 70 76 74"/>',
                          'Y:<circle cx="76" cy="66" r="6"/>'],
    # 予測の直線（黄）と、実測の点から直線までの誤差の縦線
    "ds_loss_function": [AX, 'Y:<rect x="16" y="46" width="76" height="9" rx="4.5" transform="rotate(-34 54 50)"/>',
                         'N:<path d="M30 80 V66 M46 34 V55 M62 64 V45 M78 18 V34"/>',
                         'W:<circle cx="30" cy="80" r="6"/>', 'W:<circle cx="46" cy="34" r="6"/>',
                         'W:<circle cx="62" cy="64" r="6"/>', 'W:<circle cx="78" cy="18" r="6"/>'],
    # 谷の斜面に沿って刻みながら下る点と矢印。谷底の点を黄（最適化は真上から落ちる矢印）
    "ds_gradient_descent": ['W:<path d="M8 14 C30 14 34 86 56 86 C72 86 78 50 92 44 V90 H8 Z"/>',
                            'N:<path d="M40 24 L54 60 M46 55 L54 60 L57 51"/>',
                            'K:<circle cx="14" cy="16" r="4"/>', 'K:<circle cx="24" cy="30" r="4"/>', 'K:<circle cx="30" cy="45" r="4"/>',
                            'K:<circle cx="34" cy="56" r="4"/>', 'Y:<circle cx="56" cy="78" r="8"/>'],
    # 斜面と、斜面の上を跳ぶ歩幅の弧。着地点を黄
    "ds_learning_rate": ['W:<path d="M8 40 L92 88 H8 Z"/>',
                         'N:<path d="M12 36 Q30 6 46 52 M46 52 Q62 22 78 72 M40 44 L46 52 L49 42 M72 64 L78 72 L81 62"/>',
                         'K:<circle cx="12" cy="36" r="4"/>', 'Y:<circle cx="46" cy="52" r="6"/>', 'Y:<circle cx="78" cy="72" r="6"/>'],
    # 3 行 4 列の点のうち、左の 2 列を黄の枠でひとまとめに囲む
    "ds_batch_size": ['Y:<rect x="8" y="10" width="44" height="80" rx="10"/>']
                     + [f'W:<circle cx="{x}" cy="{y}" r="6.5"/>' for x in (21, 39, 67, 85) for y in (26, 50, 74)],
    # 係数の空間：座標軸、係数を抑える菱形の枠（黄）と、枠の角に接する誤差の等高線
    "ds_regularization": ['N:<path d="M14 54 H88 M40 90 V16"/>', 'Y:<path d="M40 32 L62 54 L40 76 L18 54 Z"/>',
                          'W:<ellipse cx="62" cy="24" rx="23.4" ry="10" transform="rotate(-20 62 24)"/>',
                          'N:<ellipse cx="64" cy="23" rx="10" ry="4" transform="rotate(-20 64 23)"/>', 'K:<circle cx="40" cy="32" r="4"/>'],
    # 検証損失の曲線（下がって上がる）。最小点の縦線の上に停止の八角形（黄）
    "ds_early_stopping": [AX, 'W:<path d="M18 30 C30 76 40 78 50 78 C62 78 74 66 88 46 V86 H18 Z"/>',
                          'N:<path d="M50 78 V40"/>',
                          'Y:<path d="M44 12 H56 L64 20 V32 L56 40 H44 L36 32 V20 Z"/>', 'N:<path d="M44 26 H56"/>'],
    # 3 本の調整つまみ（1 つを黄）と、右下の虫眼鏡
    "ds_hyperparam_search": ['N:<path d="M16 12 V84 M34 12 V84 M52 12 V44"/>',
                             'W:<rect x="9" y="22" width="14" height="10" rx="3"/>', 'Y:<rect x="27" y="54" width="14" height="10" rx="3"/>',
                             'W:<rect x="45" y="30" width="14" height="10" rx="3"/>',
                             'N:<path d="M79 79 L90 90"/>', 'W:<circle cx="66" cy="66" r="18"/>', 'N:<path d="M57 63 A9 9 0 0 1 63 57"/>'],
    # 4 本の分割帯。検証に使う区画（黄）が 1 行ごとに右へ移る
    "ds_cross_validation": [s for r in range(4) for s in (
        f'W:<rect x="10" y="{12 + r * 20}" width="80" height="14" rx="2"/>',
        f'Y:<rect x="{10 + r * 20}" y="{12 + r * 20}" width="20" height="14"/>',
        f'N:<path d="M30 {12 + r * 20} v14 M50 {12 + r * 20} v14 M70 {12 + r * 20} v14"/>')],
}
LABELS = {"ds_train_start": "学習開始", "ds_learning_curve": "学習曲線", "ds_loss_function": "損失関数",
          "ds_gradient_descent": "勾配降下法", "ds_learning_rate": "学習率", "ds_batch_size": "バッチサイズ",
          "ds_regularization": "正則化", "ds_early_stopping": "早期終了", "ds_hyperparam_search": "ハイパーパラメータ探索",
          "ds_cross_validation": "交差検証"}
ALIASES = {}
