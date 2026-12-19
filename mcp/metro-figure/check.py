"""python3 check.py — 各ページを 1920×1080 の画像にして .check/ に保存する（崩れの確認用）。"""
import os, subprocess
import build as B

H = os.path.dirname(os.path.abspath(__file__))
OUT = f'{H}/.check'

def shot(name, html):
    p = f'{H}/{name}.html'
    open(p, 'w', encoding='utf-8').write(html)
    subprocess.run(['chromium-browser', '--headless', '--no-sandbox', '--hide-scrollbars', '--disable-gpu',
                    '--window-size=1920,1080', f'--screenshot={OUT}/{name}.png', p], check=True, capture_output=True)
    os.remove(p)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for p in B.PAGES:
        shot(p[0], B.HEAD.replace('<div class="deck">', '') + B.render(*p) + B.TAIL.replace('</div>', '', 1))
    print('保存先:', OUT)
