"""カテゴリ 54：オンライン会議・共同作業"""
CATEGORY = "オンライン会議・共同作業"

# ビデオカメラ（本体と右のレンズの台形）。静止画のカメラ（camera）と見分けるため横長の本体に台形を付ける
_VCAM = ['W:<rect x="8" y="28" width="58" height="46" rx="6"/>', 'W:<path d="M66 44 L90 30 V72 L66 58 Z"/>']
# マイク（頭と台）
_MIC = ['N:<path d="M24 46 A26 26 0 0 0 76 46 M50 72 V84 M34 88 H66"/>', 'Y:<rect x="34" y="8" width="32" height="54" rx="16"/>']


def _slash():
    """左上から右下への斜線。輪郭付きの白い帯で、下の形を切って見せる。"""
    return ['W:<rect x="6" y="45" width="88" height="10" rx="5" transform="rotate(45 50 50)"/>']


ICONS = {
    # ビデオカメラの前に 2 人
    "web_video_meeting": ['W:<rect x="8" y="8" width="56" height="36" rx="5"/>', 'W:<path d="M64 18 L88 8 V44 L64 34 Z"/>',
                          'Y:<circle cx="62" cy="62" r="10"/>', 'Y:<path d="M44 92 L49 76 H75 L80 92 Z"/>',
                          'W:<circle cx="32" cy="62" r="10"/>', 'W:<path d="M14 92 L19 76 H45 L50 92 Z"/>'],
    # 受話器
    "web_voice_call": ['Y:<path d="M58 8 A34 34 0 0 1 92 42 H80 A22 22 0 0 0 58 20 Z"/>', 'W:<path d="M22 12 L36 12 L42 32 L32 40 C38 54 46 62 60 68 L68 58 L88 64 V78 C88 84 84 88 78 88 '
                       'C44 86 14 56 12 22 C12 16 16 12 22 12 Z"/>'],
    "web_mic": _MIC + ['N:<path d="M42 26 H58 M42 38 H58"/>'],
    "web_mute": _MIC + _slash(),
    "web_camera_off": ['W:<rect x="8" y="28" width="58" height="46" rx="6"/>', 'Y:<path d="M66 44 L90 30 V72 L66 58 Z"/>']
                      + _slash(),
    # 画面と上向きの矢印
    "web_screen_share": ['W:<rect x="8" y="14" width="84" height="58" rx="5"/>', 'N:<path d="M50 72 V84 M32 88 H68"/>',
                         'Y:<path d="M50 22 L70 42 H58 V62 H42 V42 H30 Z"/>'],
    # ビデオカメラと録画の丸
    "web_meeting_record": _VCAM + ['Y:<circle cx="37" cy="51" r="13"/>', 'K:<circle cx="37" cy="51" r="4"/>'],
    # 文書と、交差する 2 本の鉛筆
    "web_co_editing": ['W:<path d="M8 8 H44 L58 22 V86 H8 Z"/>', 'N:<path d="M44 8 V22 H58 M18 30 H34 M18 42 H28"/>',
                       'W:<path d="M44 40 L74 10 L84 20 L54 50 Z"/>', 'W:<path d="M40 58 L44 40 L54 50 Z"/>',
                       'Y:<path d="M44 70 L74 40 L84 50 L54 80 Z"/>', 'W:<path d="M40 88 L44 70 L54 80 Z"/>'],
    # 脚付きのボードと、右下のペン
    "web_whiteboard": ['N:<path d="M30 70 L22 90 M70 70 L78 90 M50 70 V86"/>', 'W:<rect x="8" y="10" width="84" height="60" rx="3"/>',
                       'N:<path d="M18 50 C26 30 34 30 40 44 C46 58 54 26 62 34"/>',
                       'Y:<rect x="60" y="54" width="28" height="9" rx="3"/>'],
}

LABELS = {"web_video_meeting": "ビデオ会議", "web_voice_call": "音声通話", "web_mic": "マイク", "web_mute": "ミュート",
          "web_camera_off": "カメラオフ", "web_screen_share": "画面共有", "web_raise_hand": "挙手", "web_meeting_record": "会議録画",
          "web_co_editing": "共同編集", "web_whiteboard": "ホワイトボード"}

ALIASES = {"web_raise_hand": "hand"}
