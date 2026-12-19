"""カテゴリ 50：メール"""
CATEGORY = "メール"


def _env(x, y, w, h, flap="N"):
    """封筒。flap="Y" ならふたを黄の三角にする（他に黄の強調がない時）。"""
    m = x + w / 2
    out = [f'W:<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>']
    if flap == "Y":
        out.append(f'Y:<path d="M{x + 1} {y + 1} L{m} {y + h * 0.58:.0f} L{x + w - 1} {y + 1} Z"/>')
    else:
        out.append(f'N:<path d="M{x + 2} {y + 2} L{m} {y + h * 0.58:.0f} L{x + w - 2} {y + 2}"/>')
    return out


ICONS = {
    "web_mail": _env(10, 20, 80, 60, "Y"),
    "web_inbox": _env(26, 18, 48, 58, "Y") + ['W:<path d="M10 46 H26 V66 H74 V46 H90 V88 H10 Z"/>'],
    "web_send": ['W:<path d="M8 46 L90 12 L44 58 Z"/>', 'Y:<path d="M44 58 L90 12 L64 88 Z"/>'],
    "web_reply": ['Y:<path d="M10 24 L32 8 V18 H62 V30 H32 V40 Z"/>'] + _env(22, 46, 68, 42),
    "web_reply_all": ['N:<path d="M22 10 L8 24 L22 38"/>', 'Y:<path d="M28 24 L48 8 V18 H74 V30 H48 V40 Z"/>'] + _env(22, 46, 68, 42),
    "web_mail_forward": ['Y:<path d="M90 24 L68 8 V18 H38 V30 H68 V40 Z"/>'] + _env(10, 46, 68, 42),
    "web_draft": _env(8, 16, 68, 50) + ['Y:<path d="M55.6 73.2 L80.8 48 L88 55.2 L62.8 80.4 Z"/>',
                                        'W:<path d="M50.8 85.2 L55.6 73.2 L62.8 80.4 Z"/>'],
    "web_spam": _env(8, 14, 68, 50) + ['Y:<path d="M68 42 L91 86 H45 Z"/>', 'N:<path d="M68 58 V72"/>', 'K:<circle cx="68" cy="79" r="3"/>'],
    "web_read": ['W:<path d="M10 44 L50 14 L90 44 Z"/>', 'Y:<rect x="26" y="26" width="48" height="40" rx="2"/>',
                 'N:<path d="M34 38 H66 M34 48 H58"/>', 'W:<path d="M10 44 L50 70 L90 44 V88 H10 Z"/>'],
    "web_mail_notify": _env(8, 34, 56, 50) + ['Y:<path d="M56 46 C60 40 59 34 59 28 C59 19 65 12 73 12 C81 12 87 19 87 28 C87 34 86 40 90 46 Z"/>',
                                              'K:<circle cx="73" cy="51" r="3.5"/>'],
}

LABELS = {"web_mail": "メール", "web_inbox": "受信トレイ", "web_send": "送信", "web_reply": "返信", "web_reply_all": "全員に返信",
          "web_mail_forward": "転送", "web_draft": "下書き", "web_spam": "迷惑メール", "web_read": "既読", "web_mail_notify": "メール通知"}
