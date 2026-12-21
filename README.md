# kirei

AI エージェントに日本語の技術文書と図を一定の規則で作らせる、Claude Code のプラグインである。

![kirei 適用前後の文章の比較](docs/comparison.png)

上の図は、架空の映画レビューサイト「シネメモ」の処理の説明を、適用前（素の AI の出力）と適用後（kirei の規則に従った出力）で比べたものである。

## 概要

- **課題**：AI エージェントが書く日本語の技術文書には、比喩、主語の省略、話し言葉の混在、母数のない数値が現れやすい。毎回の指示で直すと、指示の書き方によって出力の品質がばらつく。
- **作ったもの**：文章・図・スケジュールの規則を SKILL.md 形式のスキル3つにまとめ、AI が書く前に読み込む形にした。図とアイコンを SVG で書き出す MCP サーバー metro-figure と、HTML のスライドのテンプレートも同梱している。
- **工夫した点**：規則の正本を `skills/*/SKILL.md` の1か所に置き、Cursor・Copilot・GPTs などに渡す全文版を `scripts/build.py` で生成する（`--check` で正本との一致を検査）。各規則には、悪い例・良い例と、公用文の規範や日本語学の文献などの根拠を付けている。公開前には `scripts/sync_templates.py` が、公開してはいけない語の一覧と照合し、見つかれば止める。
- **規模・成果**：規則は writing-ja 50 項目、visual-ja 43 項目、master-schedule 7 項目である。metro-figure は図の道具5種、アイコン 638 種（717 名、69 分類）を持つ。スライドのテンプレートはページの型14種・配色13種である。

## 使った技術

```mermaid
flowchart TB
  subgraph repo["このリポジトリ"]
    skill["規則の正本<br>SKILL.md"]
    build["build.py<br>Python 3"]
    mcp["MCP サーバー metro-figure<br>Python 3"]
    html["テンプレート・比較図<br>HTML・CSS・JavaScript"]
  end
  subgraph agent["AI エージェント"]
    codex["Codex CLI"]
    cc["Claude Code<br>プラグインで導入"]
  end
  subgraph out["出力"]
    full["全文版の Markdown"]
    svg["図とアイコン<br>SVG"]
    png["PNG"]
  end
  skill --> agent
  skill --> build --> full
  cc <-- "stdio" --> mcp
  mcp --> svg
  svg & html -- "Chromium で描画" --> png
```

| 技術 | 用途 |
| --- | --- |
| Markdown（SKILL.md 形式） | 規則の正本。Claude Code・Codex CLI がスキルとして読み込む |
| Claude Code のプラグイン（`.claude-plugin/`） | `/plugin install` によるスキルと MCP サーバーの一括導入 |
| Python 3（標準ライブラリのみ） | 全文版の生成（`build.py`）、テンプレートの同期と禁止語の検査（`sync_templates.py`）、MCP サーバー metro-figure |
| MCP（Model Context Protocol、stdio） | metro-figure の図とアイコンを AI エージェントから呼び出す |
| SVG | 図とアイコンの出力形式 |
| HTML・CSS・JavaScript | スライドのテンプレート、適用前後の比較図、マスタースケジュールの描画 |
| Chromium（ヘッドレス） | HTML の比較図・スライドを PNG に描画 |

## 規則の一覧

| 規則 | 内容 |
| --- | --- |
| writing-ja（文章の規則） | 比喩を使わず、主語と対象を明示し、専門用語で言い切る。書き言葉への統一、課題 → 原因 → 対策の順序、数値の母数と出典、比較の前提、式・指標の定義・役割・妥当性などを定める |
| master-schedule（マスタースケジュール） | 研究・プロジェクトの月単位のガントチャートを、締切からの逆算、作業の種類ごとのレーン、マイルストーン、完了・進行中・予定の状態で作る手順と表示の規則。描画用の `template.html` を含む |
| visual-ja（図と可視化の規則） | アイコンと図の使い方、知覚のまとまりの法則（近接・共通領域）に基づく塊の境界の示し方、Munzner の視覚チャネルの有効性に基づく可視化手法の選び方、IEEE 形式の出典と図表番号などを定める |

規則のほかに、スライドのテンプレート（templates/slides）と、図を作る MCP サーバー metro-figure を同梱している。metro-figure は、路線図風の図（手順の流れ・路線図・比較・概念図・シーン図）と、自作のアイコン 638 種（717 名）を SVG で書き出す。

## 構成

規則の正本は `skills/*/SKILL.md` の3ファイルである。ほかの形式は正本から生成するか、正本を要約したものである。スライドのテンプレートと metro-figure は、作業用のフォルダから `scripts/sync_templates.py` で写す。

```mermaid
flowchart LR
  subgraph 正本
    S["skills/*/SKILL.md<br>writing-ja・visual-ja・master-schedule"]
  end
  S -- "scripts/build.py" --> D["dist/kirei-full.md<br>全文版"]
  S -. "手で要約" .-> P["prompts/kirei-short.md<br>短縮版"]
  S --> CC["Claude Code・Codex CLI<br>スキルとして読む"]
  D --> O["Cursor・Copilot・AGENTS.md<br>GPTs・Gem・Projects"]
  P --> G["文字数の上限が<br>小さい入力欄"]
  W["作業用のフォルダ"] -- "scripts/sync_templates.py<br>公開してはいけない語を検査" --> T["templates/slides/"]
  W -- "同上" --> M["mcp/metro-figure/"]
  M -- ".mcp.json で登録" --> CC
```

## 図の規則の適用前後の違い

visual-ja を適用すると、同じ数値でも、可視化の手法、色の使い方、結論と母数の書き方が変わる。以下の図は、「シネメモ」のあらすじの文字数の集計を、適用前と適用後で比べたものである。

![kirei 適用前後の図の比較](docs/visual.png)

## マスタースケジュールの表示例

master-schedule の描画テンプレート `template.html` を、初期のデータのまま表示した画面である。作業の種類ごとのレーン、マイルストーン、完了・進行中・予定の状態、今日の位置を1枚に表示する。

![マスタースケジュールの表示例](docs/schedule.png)

## スライドのテンプレート（templates/slides）

1920×1080 のスライドを HTML で作るための見本と部品である。ページの型14種（表紙、目次、問いと答え、課題・原因・対策、比較、しきい値の色分け、手順、ガントチャートなど）と、配色13種を1つの見本にまとめている。見出しの章番号、見出し直下の結論の1文、記号で示す凡例など、visual-ja の規則に従って組んでいる。使い方は `templates/slides/README.md` にある。

![スライドのテンプレートの見本（8ページ）](docs/slides.png)

白地・黒の線・黄の強調で組む路線図風の見本（9ページ）は、`mcp/metro-figure/index.html` にある。図とアイコンは、次の MCP サーバー metro-figure と共通である。

## MCP サーバー metro-figure（路線図風の図とアイコン）

metro-figure は、白地・黒の線・黄の強調・網点の影で統一した図とアイコンを、SVG で書き出す MCP サーバーである。Claude Code でプラグイン kirei を導入すると、自動で登録される。標準ライブラリのみで動作する（Python 3）。PNG の確認画像の描画には Chromium を要する（環境変数 `CHROME` で場所を指定できる）。

路線図風の様式は一例である。metro-figure が書き出す図とアイコンは下書きとして使い、載せるページのデザインに合うイラスト・色味・線の太さ・フォントに描き直す。図を作る5つの道具の説明文にも、同じ注意を記載している。

| 道具 | 内容 |
| --- | --- |
| `figure_flow` | 手順の流れの図。各段にアイコンと名前を付ける |
| `figure_metro` | 路線図の形の工程図。駅に名前と補足を付ける |
| `figure_compare` | 2〜4 列の比較図 |
| `figure_concept` | 中心の概念と関連する概念を、アイコン入りの丸と線で結ぶ図 |
| `figure_scene` | アイコン・枠・矢印・吹き出し・正誤の印（✓／✗）を座標で自由に置くシーン図。何が何を見て、どこで何が起きるか、条件を変えると結果がどう変わるかを絵で見せる |
| `icon_search` | 日本語名・英語名からアイコンを探す |
| `icon_svg` | アイコンを単独の SVG ファイルに書き出す。`["all"]` で全アイコン |

![metro-figure の概念図の例](docs/metro-concept.png)

![metro-figure のシーン図の例：同じ値を表で渡す場合と折れ線グラフで渡す場合の比較](docs/metro-scene.png)

アイコンは、理系・IT、データサイエンス、インターネット、可視化研究（Storyline 図・VLM による図の評価など）の 69 分類である。全アイコンの一覧は `mcp/metro-figure/samples/icons.png`、単独の SVG ファイルは `mcp/metro-figure/icons/svg/`、描き方の約束は `mcp/metro-figure/icons/README.md` にある。

![アイコンの一覧（一部）](docs/metro-icons.png)

Claude Code 以外の MCP クライアントでは、`python3 mcp/metro-figure/metro_mcp.py` を stdio の MCP サーバーとして登録する。`python3 mcp/metro-figure/metro_mcp.py --selftest` で動作を確かめられる。

## ファイル構成

| ファイル | 用途 |
| --- | --- |
| `skills/writing-ja/SKILL.md`、`skills/visual-ja/SKILL.md`、`skills/master-schedule/SKILL.md` | 規則の正本。SKILL.md 形式に対応した AI エージェントがそのまま読み込む |
| `dist/kirei-full.md` | 3つの規則を1ファイルにまとめた全文版（約4万6千文字）。`python3 scripts/build.py` で正本から生成する |
| `skills/visual-ja/methods.md` | 基本的な可視化手法の一覧（タスク別の第一候補・チャネル・注意点）。visual-ja の規則4から参照する |
| `skills/master-schedule/template.html` | マスタースケジュールの描画テンプレート。複製して PLAN のみを書き換える |
| `prompts/kirei-short.md` | 要点のみの短縮版（約2,100文字）。文字数の上限が小さい入力欄に使う |
| `docs/comparison.png`、`docs/visual.png` | 文章と図の適用前後の比較図。`docs/comparison.html` と `docs/visual.html` を正本とし、HTML 内に記載した Chromium のコマンドで描画する |
| `docs/schedule.png` | マスタースケジュールの表示例。`skills/master-schedule/template.html` を Chromium で描画する |
| `templates/slides/` | スライドのテンプレート（ページの型14種・配色13種）。`python3 build.py` で見本の `index.html` を生成し、`python3 check.py` で各ページを画像にする |
| `mcp/metro-figure/`、`.mcp.json` | 路線図風のスライドの見本、MCP サーバー metro-figure、プラグインへの登録の設定 |
| `scripts/sync_templates.py` | `templates/slides/` と `mcp/metro-figure/` を作業用のフォルダから写し、公開してはいけない語を検索する |
| `docs/slides.png`、`docs/metro-concept.png`、`docs/metro-scene.png`、`docs/metro-icons.png` | スライドの見本、metro-figure の図の例（概念図・シーン図）とアイコンの一覧（一部） |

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
