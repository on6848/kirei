# ja-doc-rules

ja-doc-rules は、日本語の技術文書・研究資料を Claude に書かせるときの規則をまとめた Claude Code のプラグインである。以下の2つのスキルから構成されている。

| スキル | 内容 |
| --- | --- |
| writing-ja | 文章の規則。比喩を使わず、主語と対象を明示し、専門用語で言い切る。書き言葉への統一、課題 → 原因 → 対策の順序、数値の母数と出典などを定める |
| visual-ja | 図と可視化の規則。アイコンと図の使い方、Munzner の視覚チャネルの有効性に基づく可視化手法の選び方、IEEE 形式の出典と図表番号などを定める |

## 導入方法

Claude Code で以下を実行する。

```
/plugin marketplace add on6848/ja-doc-rules
/plugin install ja-doc-rules@ja-doc-rules
```

スキルは、文章や資料を書く作業のときに Claude が自動で読み込む。どの作業でも必ず適用したい場合は、`~/.claude/CLAUDE.md` に以下の1行を加える。

```
- 文章や資料を作る作業では、書く前に必ず writing-ja と visual-ja のスキルを読み、その規則に従う。
```

## 例文について

規則の例文は、架空の映画レビューサイト「シネメモ」を題材にしている。実在のサービスやデータとは関係がない。

## ライセンス

MIT License
