# kirei

kirei は、AI に日本語の技術文書・研究資料を書かせるときの規則集である。規則は以下の3つから構成されている。

| 規則 | 内容 |
| --- | --- |
| writing-ja（文章の規則） | 比喩を使わず、主語と対象を明示し、専門用語で言い切る。書き言葉への統一、課題 → 原因 → 対策の順序、数値の母数と出典、比較の前提、式・指標の定義・役割・妥当性などを定める |
| master-schedule（マスタースケジュール） | 研究・プロジェクトの月単位のガントチャートを、締切からの逆算、作業の種類ごとのレーン、マイルストーン、完了・進行中・予定の状態で作る手順と表示の規則。描画用の `template.html` を含む |
| visual-ja（図と可視化の規則） | アイコンと図の使い方、知覚のまとまりの法則（近接・共通領域）に基づく塊の境界の示し方、Munzner の視覚チャネルの有効性に基づく可視化手法の選び方、IEEE 形式の出典と図表番号などを定める |

規則のほかに、図を作る MCP サーバー metro-figure を同梱している。metro-figure は、路線図風の図（手順の流れ・路線図・比較・概念図）と、自作のアイコン 638 種（717 名）を SVG で書き出す。

## 適用前後の違い

kirei を適用すると、同じ内容の文章でも、主語の明示、正式な用語への統一、課題 → 原因の順序、比喩の排除などが変わる。以下の図は、架空の映画レビューサイト「シネメモ」の処理の説明を、適用前（素の AI の出力）と適用後（kirei の規則に従った出力）で比べたものである。

![kirei 適用前後の文章の比較](docs/comparison.png)

## 図の規則の適用前後の違い

visual-ja を適用すると、同じ数値でも、可視化の手法、色の使い方、結論と母数の書き方が変わる。以下の図は、「シネメモ」のあらすじの文字数の集計を、適用前と適用後で比べたものである。

![kirei 適用前後の図の比較](docs/visual.png)

## マスタースケジュールの表示例

master-schedule の描画テンプレート `template.html` を、初期のデータのまま表示した画面である。作業の種類ごとのレーン、マイルストーン、完了・進行中・予定の状態、今日の位置を1枚に表示する。

![マスタースケジュールの表示例](docs/schedule.png)

## MCP サーバー metro-figure（路線図風の図とアイコン）

metro-figure は、白地・黒の線・黄の強調・網点の影で統一した図とアイコンを、SVG で書き出す MCP サーバーである。Claude Code でプラグイン kirei を導入すると、自動で登録される。標準ライブラリのみで動作する（Python 3）。PNG の確認画像の描画には Chromium を要する（環境変数 `CHROME` で場所を指定できる）。

| 道具 | 内容 |
| --- | --- |
| `figure_flow` | 手順の流れの図。各段にアイコンと名前を付ける |
| `figure_metro` | 路線図の形の工程図。駅に名前と補足を付ける |
| `figure_compare` | 2〜3 列の比較図 |
| `figure_concept` | 中心の概念と関連する概念を、アイコン入りの丸と線で結ぶ図 |
| `icon_search` | 日本語名・英語名からアイコンを探す |
| `icon_svg` | アイコンを単独の SVG ファイルに書き出す。`["all"]` で全アイコン |

![metro-figure の概念図の例](docs/metro-concept.png)

アイコンは、理系・IT、データサイエンス、インターネット、可視化研究（Storyline 図・VLM による図の評価など）の 69 分類である。全アイコンの一覧は `mcp/metro-figure/samples/icons.png`、単独の SVG ファイルは `mcp/metro-figure/icons/svg/`、描き方の約束は `mcp/metro-figure/icons/README.md` にある。

![アイコンの一覧（一部）](docs/metro-icons.png)

Claude Code 以外の MCP クライアントでは、`python3 mcp/metro-figure/metro_mcp.py` を stdio の MCP サーバーとして登録する。`python3 mcp/metro-figure/metro_mcp.py --selftest` で動作を確かめられる。

## ファイル構成

規則の正本は `skills/*/SKILL.md` の3ファイルのみである。ほかの形式は、正本から生成するか、正本を要約したものである。

| ファイル | 用途 |
| --- | --- |
| `skills/writing-ja/SKILL.md`、`skills/visual-ja/SKILL.md`、`skills/master-schedule/SKILL.md` | 規則の正本。SKILL.md 形式に対応した AI エージェントがそのまま読み込む |
| `dist/kirei-full.md` | 3つの規則を1ファイルにまとめた全文版（約4万2千文字）。`python3 scripts/build.py` で正本から生成する |
| `skills/visual-ja/methods.md` | 基本的な可視化手法の一覧（タスク別の第一候補・チャネル・注意点）。visual-ja の規則4から参照する |
| `skills/master-schedule/template.html` | マスタースケジュールの描画テンプレート。複製して PLAN のみを書き換える |
| `prompts/kirei-short.md` | 要点のみの短縮版（約2,100文字）。文字数の上限が小さい入力欄に使う |
| `docs/comparison.png`、`docs/visual.png` | 文章と図の適用前後の比較図。`docs/comparison.html` と `docs/visual.html` を正本とし、HTML 内に記載した Chromium のコマンドで描画する |
| `docs/schedule.png` | マスタースケジュールの表示例。`skills/master-schedule/template.html` を Chromium で描画する |
| `mcp/metro-figure/`、`.mcp.json` | MCP サーバー metro-figure と、プラグインへの登録の設定。`python3 scripts/sync_metro.py` で作業用のフォルダから写す |
| `docs/metro-concept.png`、`docs/metro-icons.png` | metro-figure の図の例とアイコンの一覧（一部） |

## 導入方法

| AI・ツール | 導入方法 |
| --- | --- |
| Claude Code | `/plugin marketplace add on6848/kirei` の後に `/plugin install kirei@kirei` を実行する |
| OpenAI Codex CLI | `skills/` の3つのフォルダを `~/.codex/skills/` に複製する |
| SKILL.md 形式に対応したその他のエージェント | 各ツールのスキル用フォルダに、`skills/` の3つのフォルダを複製する |
| Cursor | `dist/kirei-full.md` を、プロジェクトの `.cursor/rules/kirei.mdc` として保存する |
| GitHub Copilot | `dist/kirei-full.md` の内容を、プロジェクトの `.github/copilot-instructions.md` に追記する |
| AGENTS.md を読むエージェント（Codex、Gemini CLI など） | `dist/kirei-full.md` の内容を、プロジェクトの `AGENTS.md`（Gemini CLI では `GEMINI.md` も可）に追記する |
| ChatGPT の GPTs、Gemini の Gem、Claude の Projects | `dist/kirei-full.md` を知識ファイルとしてアップロードし、指示欄に「日本語の文章と資料は、知識ファイル kirei-full.md の規則に従って作る」と書く |
| ChatGPT のカスタム指示など、文字数の上限が小さい欄 | `prompts/kirei-short.md` の内容を貼り付ける |

Codex CLI の導入例：

```
git clone https://github.com/on6848/kirei.git
mkdir -p ~/.codex/skills && cp -r kirei/skills/* ~/.codex/skills/
```

どの AI でも、作業のたびに規則を必ず適用させたい場合は、各ツールの常時適用の指示（Claude Code の `~/.claude/CLAUDE.md`、Codex の `~/.codex/AGENTS.md` など）に、以下の1行を加える。

```
- 日本語の文章や資料を作る作業では、書く前に必ず writing-ja と visual-ja の規則を読み、その規則に従う。
```

## 例文について

規則の例文は、架空の映画レビューサイト「シネメモ」を題材にしている。実在のサービスやデータとは関係がない。

## ライセンス

MIT License
