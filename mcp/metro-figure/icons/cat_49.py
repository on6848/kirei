"""カテゴリ 49：送受信・ファイル共有"""
CATEGORY = "送受信・ファイル共有"


def _paper(x, y, w, h, fold=12, fill="W"):
    """右上を折った紙。折り目は線だけ。"""
    return [f'{fill}:<path d="M{x} {y} H{x + w - fold} L{x + w} {y + fold} V{y + h} H{x} Z"/>',
            f'N:<path d="M{x + w - fold} {y} V{y + fold} H{x + w}"/>']


ICONS = {
    "web_attach": _paper(36, 22, 50, 66) + ['Y:<path d="M74 22 V34 H86 Z"/>', 'N:<path d="M68 52 H78 M68 64 H78 M48 76 H78"/>',
                   'N:<path d="M44 56 V24 A9 9 0 0 1 62 24 V62 A15 15 0 0 1 32 62 V30"/>'],
    "web_file_share": ['N:<path d="M46 50 L74 20 M46 50 H76 M46 50 L74 80"/>'] + _paper(10, 22, 40, 56)
                      + ['W:<circle cx="76" cy="20" r="11"/>', 'Y:<circle cx="80" cy="50" r="11"/>', 'W:<circle cx="76" cy="80" r="11"/>'],
    "web_share_link": _paper(12, 8, 52, 70) + ['N:<path d="M22 32 H48 M22 44 H42"/>',
        'Y:<rect x="34" y="62" width="34" height="18" rx="9" transform="rotate(-45 51 71)"/>',
        'W:<rect x="42" y="68" width="18" height="6" rx="3" transform="rotate(-45 51 71)"/>',
        'Y:<rect x="54" y="42" width="34" height="18" rx="9" transform="rotate(-45 71 51)"/>',
        'W:<rect x="62" y="48" width="18" height="6" rx="3" transform="rotate(-45 71 51)"/>'],
    "web_cloud_save": ['W:<path d="M24 82 H76 C94 82 96 56 80 52 C80 32 58 24 50 38 C42 26 20 30 22 50 C6 52 6 82 24 82 Z"/>',
                       'Y:<path d="M36 48 H58 L64 54 V76 H36 Z"/>', 'W:<rect x="42" y="48" width="14" height="9"/>',
                       'W:<rect x="42" y="64" width="16" height="12"/>'],
    "web_transfer_progress": _paper(28, 8, 44, 54) + ['N:<path d="M36 30 H60 M36 42 H56"/>',
                              'Y:<rect x="10" y="70" width="48" height="18" rx="4"/>', 'N:<rect x="10" y="70" width="80" height="18" rx="4"/>'],
    "web_transfer_done": _paper(14, 8, 52, 70) + ['N:<path d="M24 32 H50 M24 44 H44"/>',
                          'Y:<circle cx="68" cy="68" r="22"/>', 'N:<path d="M57 68 L65 76 L80 60"/>'],
    "web_download_wait": ['Y:<path d="M18 10 H36 V38 H48 L27 62 L6 38 H18 Z"/>',
                          'W:<circle cx="64" cy="62" r="27"/>', 'N:<path d="M64 46 V62 L76 70"/>', 'K:<circle cx="64" cy="62" r="3"/>'],
}

LABELS = {"web_upload": "アップロード", "web_download": "ダウンロード", "web_attach": "ファイル添付", "web_file_share": "ファイル共有",
          "web_share_link": "共有リンク", "web_cloud_save": "クラウド保存", "web_sync": "同期", "web_transfer_progress": "転送中",
          "web_transfer_done": "転送完了", "web_download_wait": "ダウンロード待ち"}

ALIASES = {"web_upload": "upload", "web_download": "download", "web_sync": "cycle"}
