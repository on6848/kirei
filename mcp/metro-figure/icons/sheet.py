"""python3 icons/sheet.py cat_01 [cat_02 ...] — カテゴリのアイコンを確認用の画像にする（.check/sheet-<名前>-60.png と -200.png）。
60px は図で使う大きさで、白・淡い黄・黄の 3 種類の地に文字と並べる。200px は欠陥を探す拡大。引数なしなら全アイコン。"""
import importlib.util, os, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H))
import build as B, metro_icons as I, metro_mcp as m

def names_of(stem):
    spec = importlib.util.spec_from_file_location(stem, H / "icons" / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return list(mod.ICONS) + list(getattr(mod, "ALIASES", {}))

def sheet(tag, names):
    per = 10
    rows = (len(names) + per - 1) // per
    g = ""
    for r, bg in enumerate(["#fff", m.YLL, m.YL]):
        for q in range(rows):
            y0 = 20 + (r * rows + q) * 90
            g += f'<rect x="0" y="{y0}" width="2000" height="88" fill="{bg}"/>'
            for k, n in enumerate(names[q * per:(q + 1) * per]):
                x = 50 + k * 195
                g += I.icon(n, x, y0 + 44, 60, bg) + m.text(x + 40, y0 + 52, [I.LABELS.get(n, n)[:7]], 18, m.INK, 500, "start")
    print(m.save(B.svg(2000, 40 + 3 * rows * 90, g), H / ".check" / f"sheet-{tag}-60", False)["png"])
    g = ""
    for k, n in enumerate(names):
        x, y = 130 + (k % 8) * 260, 130 + (k // 8) * 290
        g += f'<rect x="{x - 110}" y="{y - 110}" width="220" height="220" fill="none" stroke="#dcdcdc"/>' + I.icon(n, x, y, 200)
        g += m.text(x, y + 140, [f"{n}（{I.LABELS.get(n, '')}）"[:16]], 18, m.SUB, 500)
    print(m.save(B.svg(2120, 40 + ((len(names) + 7) // 8) * 290, g), H / ".check" / f"sheet-{tag}-200", False)["png"])

if __name__ == "__main__":
    args = sys.argv[1:]
    if args:
        for a in args:
            sheet(a, names_of(a))
    else:
        sheet("all", sorted(I.ICONS))
