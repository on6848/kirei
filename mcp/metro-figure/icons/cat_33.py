"""カテゴリ 33：教師なし学習"""
CATEGORY = "教師なし学習"


def _dots(*pts):
    return [f'K:<circle cx="{x}" cy="{y}" r="3.5"/>' for x, y in pts]


ICONS = {
    # k-means：三つに区切った領域と、各領域の中心点（黄）
    "ds_kmeans": ['W:<rect x="10" y="10" width="80" height="80" rx="4"/>', 'N:<path d="M50 54 L50 10 M50 54 L10 78 M50 54 L90 78"/>',
                  'Y:<circle cx="28" cy="34" r="7"/>', 'Y:<circle cx="72" cy="34" r="7"/>', 'W:<circle cx="50" cy="76" r="7"/>']
                 + _dots((18, 20), (38, 22), (20, 52), (62, 20), (82, 22), (80, 52), (34, 82), (66, 82), (50, 64)),
    # 階層クラスタリング：下の三つの点群を、上の枝が段階的にまとめる
    "ds_hierarchical_clustering": ['N:<path d="M22 60 V40 H50 V60 M36 40 V20 H78 V60 M57 20 V10"/>',
                                   'W:<circle cx="22" cy="74" r="14"/>', 'W:<circle cx="50" cy="74" r="14"/>', 'Y:<circle cx="78" cy="74" r="14"/>']
                                  + _dots((17, 71), (27, 71), (22, 80), (45, 71), (55, 71), (50, 80), (73, 71), (83, 71), (78, 80)),
    # DBSCAN：不規則な形の点群（三日月形と小さな塊）と、どこにも属さない孤立点（×）
    "ds_dbscan": ['W:<path d="M10 46 C10 16 52 6 70 18 C76 22 72 32 64 30 C48 22 26 30 28 48 C30 66 54 68 62 60 C68 54 78 58 74 66 C62 86 10 80 10 46 Z"/>',
                  'Y:<circle cx="50" cy="46" r="9"/>',
                  'N:<path d="M78 38 L90 50 M90 38 L78 50 M78 78 L90 90 M90 78 L78 90"/>']
                 + _dots((18, 36), (34, 18), (54, 16), (18, 56), (30, 70), (48, 72)),
    # 次元削減：立方体（三次元）から正方形（二次元）への矢印
    "ds_dim_reduction": ['W:<path d="M8 24 L20 12 H54 L42 24 Z"/>', 'W:<path d="M42 24 L54 12 V46 L42 58 Z"/>',
                         'W:<rect x="8" y="24" width="34" height="34"/>',
                         'N:<path d="M25 66 V80 H48 M42 74 L48 80 L42 86"/>',
                         'Y:<rect x="56" y="50" width="36" height="36"/>'],
    # 主成分分析：傾いた楕円の点群と、長い主軸（黄の矢じり）と短い第二軸
    "ds_pca": ['W:<ellipse cx="50" cy="50" rx="40" ry="20" transform="rotate(-35 50 50)"/>',
               'N:<path d="M26 67 L74 33 M42 38 L58 62"/>', 'Y:<path d="M90 22 L68 25 L79 41 Z"/>']
              + _dots((34, 52), (46, 60), (60, 44), (64, 54), (40, 44)),
    # t-SNE：離れて並ぶ小さな塊が五つ（クラスタリングの三つの大きな塊と数と大きさで分ける）
    "ds_tsne": [f'{f}:<circle cx="{x}" cy="{y}" r="11"/>' for x, y, f in ((22, 22, "W"), (74, 18, "W"), (50, 50, "Y"), (20, 76, "W"), (78, 74, "W"))]
               + _dots(*[(x + dx, y + dy) for x, y in ((22, 22), (74, 18), (50, 50), (20, 76), (78, 74)) for dx, dy in ((-4, 2), (4, -2))]),
    # UMAP：曲がった帯の上の点と、近傍どうしを結ぶ線
    "ds_umap": ['W:<path d="M10 72 C10 30 40 12 60 20 C84 28 94 52 86 76 L68 72 C74 54 70 42 58 38 C42 32 28 46 28 76 Z"/>',
                'N:<path d="M19 74 L20 52 L30 34 L48 25 L66 29 L80 46 L78 74"/>',
                'Y:<circle cx="48" cy="25" r="6"/>']
               + _dots((19, 74), (20, 52), (30, 34), (66, 29), (80, 46), (78, 74)),
    # 異常検知：点群の外側にある警告の三角
    "ds_anomaly_detection": ['W:<circle cx="34" cy="60" r="26"/>', 'Y:<path d="M72 8 L92 44 H52 Z"/>', 'N:<path d="M72 21 V32"/>',
                             'K:<circle cx="72" cy="38" r="2.5"/>']
                            + _dots((24, 52), (38, 46), (30, 68), (44, 62), (20, 70), (40, 76)),
    # トピックモデル：文書から二つの単語群（話題）へ分かれる
    "ds_topic_model": ['W:<path d="M8 20 H32 L42 30 V80 H8 Z"/>', 'N:<path d="M32 20 V30 H42 M15 42 H34 M15 52 H34 M15 62 H28"/>',
                       'N:<path d="M42 40 L54 28 M42 64 L54 72"/>',
                       'Y:<rect x="54" y="12" width="38" height="32" rx="4"/>', 'N:<path d="M61 23 H85 M61 33 H77"/>',
                       'W:<rect x="54" y="56" width="38" height="32" rx="4"/>', 'N:<path d="M61 67 H85 M61 77 H77"/>'],
}
LABELS = {"ds_clustering": "クラスタリング", "ds_kmeans": "k-means", "ds_hierarchical_clustering": "階層クラスタリング", "ds_dbscan": "DBSCAN",
          "ds_dim_reduction": "次元削減", "ds_pca": "主成分分析", "ds_tsne": "t-SNE", "ds_umap": "UMAP",
          "ds_anomaly_detection": "異常検知", "ds_topic_model": "トピックモデル"}
ALIASES = {"ds_clustering": "clustering"}
