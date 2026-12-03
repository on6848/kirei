#!/usr/bin/env python3
"""skills/*/SKILL.md（規則の正本）から、Claude 以外の AI に渡すための1ファイル版を生成する。

    python3 scripts/build.py          # dist/kirei-full.md を作り直す
    python3 scripts/build.py --check  # dist が正本と一致しているかのみ確認する（CI 用）

dist/kirei-full.md は、ChatGPT の GPTs や Gemini の Gem の指示・知識ファイル、
Cursor の .cursor/rules、GitHub Copilot の .github/copilot-instructions.md、
各ツールの AGENTS.md などに、そのまま貼り付けて使う。
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ORDER = ["writing-ja", "visual-ja", "master-schedule"]
OUT = ROOT / "dist" / "kirei-full.md"

HEADER = """# kirei：日本語の技術文書・研究資料の作成規則

この文書は、AI が日本語の文章と資料を作るときに従う規則である。文章・ドキュメント・スライド・HTML ページ・レポートを作る前に読み、すべての規則に従う。規則は「文章の規則」「図と可視化の規則」「マスタースケジュールの作り方」から構成されている。

"""


def strip_front_matter(text: str) -> str:
    """先頭の YAML（--- で囲まれた部分）を除く。SKILL.md 以外の形式では不要なため。"""
    return re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S).lstrip()


def build() -> str:
    parts = [HEADER]
    for name in ORDER:
        body = strip_front_matter((ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8"))
        # 見出しを1段下げ、1ファイルの中で章として並べる
        body = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)
        parts.append(body.rstrip() + "\n\n")
        extra = ROOT / "skills" / name / "methods.md"
        if extra.exists():  # 規則本体から参照する付録（可視化手法の一覧）も全文版に含める
            ext = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", extra.read_text(encoding="utf-8"), flags=re.M)
            parts.append(ext.rstrip() + "\n\n")
    return "".join(parts).rstrip() + "\n"


def main() -> int:
    text = build()
    # 生成物の自己点検：front matter が残っていない、両方の規則が含まれている
    assert not text.startswith("---"), "front matter が残っている"
    assert "## 文章の書き方" in text and "## 資料の図と可視化の規則" in text and "## 基本的な可視化手法の一覧" in text and "## マスタースケジュールの作り方" in text, "規則が欠けている"
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("dist は最新" if ok else "dist が古い：python3 scripts/build.py を実行する")
        return 0 if ok else 1
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)} を生成した（{len(text):,} 文字）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
