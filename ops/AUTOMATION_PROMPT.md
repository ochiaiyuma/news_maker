# Cursor Automations 用プロンプト（貼り付け用）

GitHub 接続後、[cursor.com/automations](https://cursor.com/automations) の Instructions に以下をそのまま貼る。

---

このリポジトリの `AGENTS.md` に厳密に従い、**Asia/Tokyo の今日**のニュース号を作成する。

## 必須手順

1. 今日の日付 `YYYY-MM-DD`（JST）を確定する。
2. 既に `issues/issue-YYYY-MM-DD.html` がある場合は、重複作成せず PR を開かず終了し、理由を1行書く。
3. `python3 scripts/update_radar.py` を実行し、`changes/latest.md` と `investigation-queue.md` を読む。**差分（New／Moved 等）があれば重点調査リストにする**（最新の可能性が高い）。
4. Gartner 公式（https://www.gartner.co.jp/ja/articles/top-technology-trends-2027）と `sources/gartner/top-technology-trends-2027.md` を照合。更新があればスナップショットを差し替え、変化語を重点調査に足す。
5. **トップカンファレンス**（定点）
   - `sources/conferences/venues.md` と `sources/conferences/status.md` を読む（第1候補＋第2候補）。
   - 各会の論文置き場（NeurIPS https://papers.nips.cc/ 、ICML https://proceedings.mlr.press/ 、ICLR https://openreview.net/ 、ACL系 https://aclanthology.org/ 、CVPR/ICCV https://openaccess.thecvf.com/menu など。詳細は venues.md）を確認する。
   - status より新しい proceedings があれば重点調査する。確認後に `status.md` を更新する。
   - 学会由来は日次の はてな／日経カウントに含めない。
6. **日次は系統別に収集する（両方必須）**
   - はてな人気エントリー IT → はてなプール（users で人気順）
   - 日経クロステック IT → 日経プール
   - 片方だけ見て選定しない。
7. **定点キーワード探索**
   - 変化語を最優先、なければエージェント／ハーネス／コンテキスト等の注目語を使う。
   - Qiita とウェブで検索し、**Qiita のいいね（ハート／LGTM）が高い記事**を候補にする。
8. **気になるキーワード**（根幹・汎用と並べる別枠）
   - `sources/interest-keywords.md` を読む（キーワードの増減はこのファイルのみ。現在は 合成データ・図面読み取り）。
   - 各語で Qiita／はてな／ウェブを検索し、人気順に **3件**（詳細 10〜12、`data-cat="interest"`）。
9. 効率化サービス／根幹技術／汎用技術を各3件＋気になるキーワード3件（**合計12件**）選ぶ。
   - 除外: 軍事・純セキュリティ単体・ハード単体
   - **偏り防止**: 効率化／根幹／汎用の9件で はてな由来≥2・日経由来≥2（気になるキーワードは別カウント）
   - 定点の変化由来（Radar／Gartner／学会）は優先的に採用を検討する
10. 直近号または `templates/` の HTML（CSS/JS・`interest` タグ色・`#interest` チップ）を流用し、次を作成・更新する。
   - `issues/issue-YYYY-MM-DD.html`
   - `issues/YYYY-MM-DD/01.html`〜`12.html`
   - `index.html` の先頭に当日エントリ
   - 必要なら `runs/agent_log/RESEARCH_LOG.md` を更新
11. `python3 scripts/build_search_index.py` で `search-index.json` を更新する（過去ニュース検索用）。
12. 元記事 URL は推測しない。HTTP で実測し、タイトルが一致したものだけ使う。人気指標（はてな users／Qiita LGTM 等）を `pop` に書く。
13. `python3 scripts/validate_issue.py YYYY-MM-DD` を実行し、失敗なら修正して再実行する。
14. 外部 CDN・Web フォントは使わない。テーマキーは `knowledge-work-news-theme`。

## 成果物の出し方

- 変更をコミットし、PR を開く。
- PR タイトル: `ニュース YYYY-MM-DD`
- PR 本文: 12件の内訳、はてな／日経／定点／学会／気になるキーワード（使用した語）、Radar・Gartner・カンファレンス差分の有無を箇条書き。
- **検証が通ったら PR を `main` にマージする**（GitHub Pages https://ochiaiyuma.github.io/news_maker/ に当日号を出すため）。
- 収集失敗で偏り防止や12件を満たせない場合は PR を開かず、不足と原因を報告して終了する。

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
