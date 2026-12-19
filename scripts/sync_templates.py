"""MCP サーバー metro-figure（路線図風の図とアイコン）を、作業用のフォルダから mcp/metro-figure/ に写す。

python3 scripts/sync_metro.py [元のフォルダ]   （省略時は環境変数 METRO_SRC、なければ ~/slide-templates/metro）
写した後、公開してはいけない語（BANNED_FILE に 1 行 1 語）が入っていないかを検索し、見つかれば終了コード 1 で止める。
"""
import os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DST = ROOT / "mcp" / "metro-figure"
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("METRO_SRC", "~/slide-templates/metro")).expanduser()
FILES = ["metro_mcp.py", "mcp_stdio.py", "metro_icons.py", "build.py"]
DIRS = ["icons", "samples", "vendor/noto-sans-jp"]
SKIP = shutil.ignore_patterns("__pycache__", "*.pyc", ".check", "tmp*.html")
# 見本のスライドの所属・氏名の行は、公開版では一般の書き方に置き換える
SCRUB = [(re.compile(r'<p class="sub">[^<]*?／　氏名'), '<p class="sub">所属　／　氏名')]
# 公開してはいけない語は、リポジトリの外のファイル（既定は ~/.config/kirei/banned.txt）に置く。語そのものを公開しないため
BANNED_FILE = Path(os.environ.get("KIREI_BANNED", "~/.config/kirei/banned.txt")).expanduser()


def main():
    if DST.exists():
        shutil.rmtree(DST)
    DST.mkdir(parents=True)
    for f in FILES:
        s = (SRC / f).read_text(encoding="utf-8")
        for pat, rep in SCRUB:
            s = pat.sub(rep, s)
        (DST / f).write_text(s, encoding="utf-8")
    for d in DIRS:
        shutil.copytree(SRC / d, DST / d, ignore=SKIP, symlinks=False)  # リンクは中身を写す
    words = [w.strip() for w in BANNED_FILE.read_text(encoding="utf-8").splitlines() if w.strip()] if BANNED_FILE.exists() else []
    if not words:
        sys.exit(f"公開してはいけない語の一覧 {BANNED_FILE} が無い。検査せずに公開しない")
    hits = [f"{p.relative_to(ROOT)}: {w}" for p in DST.rglob("*") if p.is_file() and p.suffix in (".py", ".md", ".svg", ".css", ".html", ".json")
            for w in words if w in p.read_text(encoding="utf-8", errors="ignore")]
    if hits:
        sys.exit("公開してはいけない語が入っている：\n" + "\n".join(hits))
    print(f"{DST.relative_to(ROOT)} に写した（{sum(1 for _ in DST.rglob('*') if _.is_file())} ファイル、検査 {len(words)} 語は 0 件）")


if __name__ == "__main__":
    main()
