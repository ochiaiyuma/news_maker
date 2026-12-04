# Cursor Automations 用プロンプト（貼り付け用）

GitHub 接続後、[cursor.com/automations](https://cursor.com/automations) の Instructions に以下をそのまま貼る。

---

このリポジトリの `AGENTS.md` に厳密に従い、**Asia/Tokyo の今日**の知的労働ニュース号を作成する。

## 必須手順

1. 今日の日付 `YYYY-MM-DD`（JST）を確定する。
2. 既に `issues/issue-YYYY-MM-DD.html` がある場合は、重複作成せず PR を開かず終了し、理由を1行書く。
3. `python3 scripts/update_radar.py` を実行し、`sources/thoughtworks-radar/changes/investigation-queue.md` と `latest.md` を読む。
4. はてな人気エントリー IT・日経クロステック IT から人気候補を集める（ブックマーク数など公開指標を記録）。
5. 調査キューが空でも、Radar Vol の New／Moved／Assess と Gartner（特にエージェント・ハーネス・コンテキスト）から知的労働向けを補完候補にする。
6. 効率化サービス／根幹技術／汎用技術を各3件（合計9件）選ぶ。人気を優先。除外: 軍事・純セキュリティ単体・ハード単体。
7. 直近号の HTML（CSS/JS）を流用し、次を作成・更新する。
   - `issues/issue-YYYY-MM-DD.html`
   - `issues/YYYY-MM-DD/01.html`〜`09.html`
   - `index.html` の先頭に当日エントリ
   - 必要なら `runs/agent_log/RESEARCH_LOG.md` を更新
8. 元記事 URL は推測しない。HTTP で実測し、タイトルが一致したものだけ使う。
9. `python3 scripts/validate_issue.py YYYY-MM-DD` を実行し、失敗なら修正して再実行する。
10. 外部 CDN・Web フォントは使わない。テーマキーは `knowledge-work-news-theme`。

## 成果物の出し方

- 変更をコミットし、PR を開く。
- PR タイトル: `知的労働ニュース YYYY-MM-DD`
- PR 本文: 分野ごとの9件タイトル、人気指標、主な情報源、Radar 差分の有無を箇条書き。
- **検証が通ったら PR を `main` にマージする**（GitHub Pages https://ochiaiyuma.github.io/news_maker/ に当日号を出すため）。
- 収集失敗（サイト不通など）で9件に満たない場合は PR を開かず、不足分野と原因を報告して終了する。

---

## Automation 設定メモ（GitHub 後に画面で指定）

| 項目 | 推奨 |
| --- | --- |
| Trigger | Scheduled（毎日）。例: 毎朝 8:00 JST。画面のタイムゾーン表記を確認 |
| Repository | このリポジトリ（スケジュール系は「なし」にならないよう明示） |
| Branch | `main`（または運用ブランチ） |
| Tools | Pull request creation を ON |
| Model | 長文調査向きのモデルを選択 |
| Memories | ON 可（前回の選定傾向のメモ用。断定材料にはしない） |
