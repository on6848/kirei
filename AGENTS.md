# このリポジトリを編集する AI エージェントへの指示

- 規則の正本は `skills/writing-ja/SKILL.md`、`skills/visual-ja/SKILL.md`、`skills/master-schedule/SKILL.md` の3ファイルのみである。規則の追加・変更は、この3ファイルに対して行う。
- 正本を変更したら、`python3 scripts/build.py` を実行して `dist/kirei-full.md` を作り直す。`python3 scripts/build.py --check` で、生成物が正本と一致していることを確かめる。
- `prompts/kirei-short.md` は正本の要約であり、自動では生成されない。正本に重要な規則を加えたときは、短縮版にも要点を1行で加える。
- 規則の文章は、writing-ja の規則に従って書く。
- 例文の題材は、架空の映画レビューサイト「シネメモ」に統一する。個人名・社内文書名・実在のサービス名・機密のデータを書かない。
- README の比較図は `docs/comparison.html`（文章）と `docs/visual.html`（図）が正本である。変更したら、各 HTML の冒頭に記載した Chromium のコマンドで `docs/comparison.png`、`docs/visual.png` を描画し直す。`skills/master-schedule/template.html` を変更したら、`docs/schedule.png` も描画し直す。
- 利用者の文法・表現の指摘から規則を加えるときは、指摘を一般化した規則案（適用の条件、書き方、悪い例と良い例）を先に利用者に示し、「こういうことか」と確認を得てから正本に加える。確認の前に正本を変更しない。
- `templates/slides/` と `mcp/metro-figure/` は生成物である。直接編集せず、作業用のフォルダで直してから `python3 scripts/sync_templates.py` で写す。このスクリプトは、公開してはいけない語の一覧（リポジトリの外、既定は `~/.config/kirei/banned.txt`）で写した中身を検索し、1 件でも見つかれば止まる。
