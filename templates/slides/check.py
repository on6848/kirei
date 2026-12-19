"""python3 check.py — 各ページを1920×1080の画像にして .check/ に保存する（表示の崩れを目で確かめるため）。
python3 check.py themes で、配色10種を同じページで並べて確かめる。"""
import os, subprocess, sys
import build as B

H = os.path.dirname(os.path.abspath(__file__))
OUT = f'{H}/.check'
CHROME = 'chromium-browser'

def shot(name, html):
    p = f'{H}/{name}.html'
    open(p, 'w', encoding='utf-8').write(html)
    subprocess.run([CHROME, '--headless', '--no-sandbox', '--hide-scrollbars', '--disable-gpu',
                    '--window-size=1920,1080', f'--screenshot={OUT}/{name}.png', p],
                   check=True, capture_output=True)
    os.remove(p)

def page(pid, theme='soken'):
    s = next(p for p in B.PAGES if p[0] == pid)
    return B.HEAD.replace(f'deckpage" data-theme="{B.DEFAULT_THEME}"', f'deckpage" data-theme="{theme}"').replace('<div class="deck">', '') + B.render(*s) + B.TAIL.replace('</div>', '', 1)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:2] == ['theme']:
        t = sys.argv[2]
        for p in B.PAGES:
            shot(f'{t}-{p[0]}', page(p[0], t))
    elif sys.argv[1:2] == ['themes']:
        for i, _, *_ in B.PALETTES:
            shot(f'theme-{i}', page('question', i))
            shot(f'theme-{i}-fig', page('threshold', i))
    else:
        for p in B.PAGES:
            shot(p[0], page(p[0]))
    print('保存先:', OUT)
