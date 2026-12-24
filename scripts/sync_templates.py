"""スライドのテンプレートと MCP サーバー metro-figure を、作業用のフォルダから写す。

python3 scripts/sync_templates.py [元のフォルダ]   （省略時は環境変数 SLIDES_SRC、なければ ~/slide-templates）
  元のフォルダ        → templates/slides/      （ページの型14種・配色13種の見本）
  元のフォルダ/metro  → mcp/metro-figure/      （路線図風の見本、図の MCP サーバー、アイコン）
写した後、見本の index.html を build.py で生成し直す。最後に、公開してはいけない語（BANNED_FILE に 1 行 1 語）を
検索し、見つかれば終了コード 1 で止める。
"""
import os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SLIDES_SRC", "~/slide-templates")).expanduser()
SKIP = shutil.ignore_patterns("__pycache__", "*.pyc", ".check", "tmp*.html")
# (元, 先, ファイル, フォルダ)。index.html は写さず、先で生成する
TARGETS = [
    (SRC, ROOT / "templates" / "slides", ["build.py", "check.py", "deck.css", "viewer.css", "viewer.js", "serve.py", "README.md"],
     ["vendor/noto-sans-jp"]),
    (SRC / "metro", ROOT / "mcp" / "metro-figure",
     ["metro_mcp.py", "mcp_stdio.py", "metro_icons.py", "build.py", "check.py", "deck.css", "viewer.css", "viewer.js", "README.md"],
     ["icons", "samples", "vendor/noto-sans-jp", "vendor/fonts"]),
]
EXTRA = [(SRC / "metro" / "vendor" / "fonts.css", ROOT / "mcp" / "metro-figure" / "vendor" / "fonts.css")]
# 個人の所属・社名・自宅の場所の置き換えは、リポジトリの外のファイル（既定は ~/.config/kirei/scrub.tsv、1 行に「正規表現<TAB>置き換え後」）に置く。
# 置き換える前の語そのものを公開しないため。ここには一般の置き換えだけを書く
SCRUB_FILE = Path(os.environ.get("KIREI_SCRUB", "~/.config/kirei/scrub.tsv")).expanduser()
SCRUB = [(re.compile(a), b) for a, _, b in (l.partition("\t") for l in SCRUB_FILE.read_text(encoding="utf-8").splitlines() if l)] if SCRUB_FILE.exists() else []
SCRUB += [
    (re.compile(r"`cp -rL ~/slide-templates ~/発表資料名`"), "`cp -rL templates/slides ~/発表資料名`"),
    (re.compile(r"`python3 \.\./serve.py` で表示できる（http://localhost:8768/metro/）。"), "`python3 -m http.server 8768` を実行し、http://localhost:8768/ で表示できる。"),
    (re.compile(r"\| `serve.py` \| http://localhost:8768 で表示する。スマホからは [^|]*\|"), "| `serve.py` | http://localhost:8768 で表示する |"),
]
BANNED_FILE = Path(os.environ.get("KIREI_BANNED", "~/.config/kirei/banned.txt")).expanduser()


def scrub(s):
    for pat, rep in SCRUB:
        s = pat.sub(rep, s)
    return s


UNSAFE = re.compile(r"[^A-Za-z0-9._-]")  # Windows のファイル名に使えない「?」と、URL でクエリになる「?」「&」を含む
CSS_URL = re.compile(r"url\((fonts/[^)]+)\)")


def safe_font_names(css):
    """Google Fonts から保存したフォントは「font?kit=…&v=v34」の名前になる。この名前は Windows で取得できず、
    ブラウザも「?」以降をクエリとして読むため、英数字と ._- のみの名前に変え、fonts.css の参照も書き換える。"""
    text = css.read_text(encoding="utf-8")
    for ref in set(CSS_URL.findall(text)):
        new = "fonts/" + UNSAFE.sub("_", ref[len("fonts/"):])
        if new != ref:
            if (css.parent / ref).exists():
                (css.parent / ref).rename(css.parent / new)
            text = text.replace(f"url({ref})", f"url({new})")
    css.write_text(text, encoding="utf-8")
    bad = [r for r in set(CSS_URL.findall(text)) if UNSAFE.search(r[len("fonts/"):]) or not (css.parent / r).is_file()]
    if bad:
        sys.exit(f"{css} の参照先が無いか、使えない文字を含む：\n" + "\n".join(sorted(bad)[:5]))


def main():
    words = [w.strip() for w in BANNED_FILE.read_text(encoding="utf-8").splitlines() if w.strip()] if BANNED_FILE.exists() else []
    if not words:
        sys.exit(f"公開してはいけない語の一覧 {BANNED_FILE} が無い。検査せずに公開しない")
    for src, dst, files, dirs in TARGETS:
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True)
        for f in files:
            (dst / f).write_text(scrub((src / f).read_text(encoding="utf-8")), encoding="utf-8")
        for d in dirs:
            shutil.copytree(src / d, dst / d, ignore=SKIP, symlinks=False)  # リンクは中身を写す
    for a, b in EXTRA:
        shutil.copy(a, b)
        safe_font_names(b)
    for _, dst, _, _ in TARGETS:  # 見本の index.html を、置き換えた後の build.py で生成し直す
        subprocess.run([sys.executable, "build.py"], cwd=dst, check=True, stdout=subprocess.DEVNULL)
        shutil.rmtree(dst / "__pycache__", ignore_errors=True)
    hits = [f"{p.relative_to(ROOT)}: {w}" for _, dst, _, _ in TARGETS for p in dst.rglob("*")
            if p.is_file() and p.suffix in (".py", ".md", ".svg", ".css", ".html", ".json", ".js")
            for w in words if w in p.read_text(encoding="utf-8", errors="ignore")]
    if hits:
        sys.exit("公開してはいけない語が入っている：\n" + "\n".join(hits))
    for _, dst, _, _ in TARGETS:
        print(f"{dst.relative_to(ROOT)}：{sum(1 for p in dst.rglob('*') if p.is_file())} ファイル")
    print(f"検査 {len(words)} 語は 0 件")


if __name__ == "__main__":
    main()
