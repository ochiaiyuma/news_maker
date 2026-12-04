# 知的労働ニュース探索エージェント

個人の知的労働を簡略化するサービスと技術を探し、一覧→詳細の記事HTMLまで生成する。

詳細スコープは [`要件定義.md`](要件定義.md) を参照。

## ファイル構成

| パス | 役割 |
| --- | --- |
| `index.html` | アーカイブ一覧 |
| `templates/issue.html` | 号の**一覧**雛形（分野×3件、タイトル＋概要） |
| `templates/detail.html` | **詳細**雛形 |
| `issues/issue-YYYY-MM-DD.html` | 号の一覧ページ |
| `issues/YYYY-MM-DD/NN.html` | 詳細ページ（01〜09） |
| `sources/thoughtworks-radar/` | Radar スナップショット・差分・調査キュー |
| `sources/gartner/` | Gartner トレンドの保存 |
| `scripts/update_radar.py` | Radar 取得・保存・差分 |
| `scripts/validate_issue.py` | 号の構成チェック（一覧・詳細9・index） |
| `ops/AUTOMATION_PROMPT.md` | 日次 Automation 用プロンプト |
| `ops/AFTER_GITHUB.md` | GitHub 接続後の残手順 |

## 分野（各3件・合計9件）

| `data-cat` | 表示名 |
| --- | --- |
| `service` | 効率化サービス |
| `core` | 根幹技術 |
| `general` | 汎用技術 |

## 選定基準

1. **人気を優先** — はてなブックマーク数など公開指標が高いものを先に採る
2. **Radar／Gartner の変化・注目技術を候補に入れる**
3. 知的労働に効くものだけ残す（軍事・純セキュリティ単体・ハード単体は除外）
4. 分野ごとに人気順で3件
5. 一覧に人気指標を表示する（不明なら「—」）

## 優先情報源

### 日次

1. https://b.hatena.ne.jp/hotentry/it  
2. https://xtech.nikkei.com/top/it/?i_cid=nbpnxt_industry_top_it  

### 最新技術（定点・保存）

3. https://www.thoughtworks.com/radar  
4. https://www.gartner.co.jp/ja/articles/top-technology-trends-2027  

## Thoughtworks Radar（必須運用）

号を作る前、または「Radar を更新して」と依頼されたら:

```bash
python3 scripts/update_radar.py
```

| 成果物 | 意味 |
| --- | --- |
| `sources/thoughtworks-radar/current.json` | 最新 blip 一覧（保存本体） |
| `sources/thoughtworks-radar/history/` | 履歴スナップショット |
| `sources/thoughtworks-radar/changes/latest.md` | 前回との差分 |
| `sources/thoughtworks-radar/changes/investigation-queue.md` | **変化した技術の調査キュー** |

差分で出た **New / Moved** の技術をウェブ検索・はてな／日経で調べ、知的労働に効くものを号の候補にする。公式 PDF があれば `history/` にも置く。

## Gartner

- スナップショット: `sources/gartner/top-technology-trends-2027.md`
- 記事が更新されたらページを再取得し、同ファイルを更新。必要なら `sources/gartner/changes/` に差分メモを残す
- 特にエージェント・ハーネス・コンテキスト基盤（No.4〜6）を号の候補検討に使う

## 「今日の号を作って」手順

日付は **Asia/Tokyo（JST）の当日** を使う。

1. 既に `issues/issue-YYYY-MM-DD.html` がある日は重複作成しない（依頼が「上書き」でない限り）。
2. `python3 scripts/update_radar.py` で Radar を最新化（変化があれば調査キューを確認）。
3. はてな／日経から人気候補を集める（公開の人気指標を記録）。
4. 調査キュー・Gartner スナップショットから関連技術を補完候補にする。差分が空でも、現行 Radar の New／Moved／Assess から知的労働向けを候補にしてよい。
5. 分野ごとに上位から3件選ぶ。
6. 直近号または `templates/` の CSS/JS を流用し、`issues/issue-YYYY-MM-DD.html` と `issues/YYYY-MM-DD/01.html`〜`09.html` を作成。
7. 一覧の各行は詳細ページへのリンク。詳細に元記事リンク（CTA）。
8. `index.html` の先頭に当日分を追加。
9. `python3 scripts/validate_issue.py YYYY-MM-DD` で構成チェック。失敗なら直す。
10. 必要なら `runs/agent_log/RESEARCH_LOG.md` を更新。

### URL・事実の扱い（必須）

- 元記事 URL は**推測しない**。取得・HEAD／ページ取得で実測し、タイトルが一致したものだけ載せる。
- 数値・日付・固有名詞は出典にあるものだけ使う。
- 人気指標が取れない場合は一覧の `pop` に `—` を書く。

## 日次 Automation（Cloud）向け

スケジュール実行時も上記と同じ手順に従う。貼り付け用プロンプトと GitHub 後の手順は:

| パス | 役割 |
| --- | --- |
| [`ops/AUTOMATION_PROMPT.md`](ops/AUTOMATION_PROMPT.md) | Cursor Automations の Instructions に貼る本文 |
| [`ops/AFTER_GITHUB.md`](ops/AFTER_GITHUB.md) | リポジトリ公開後の残チェックリスト |

Automation 実行時の成果物は PR とし、検証通過後は **`main` にマージ**する（タイトル例: `知的労働ニュース YYYY-MM-DD`）。スマホ向け公開は GitHub Pages（https://ochiaiyuma.github.io/news_maker/）のため、`main` 反映が必要。9件に満たない・検証失敗のときは PR を開かず理由を報告する。

## 一覧カード必須形

```html
<a class="item" href="2026-11-29/01.html">
  <div class="item-top">
    <span class="tag" data-cat="service">効率化サービス</span>
    <span class="pop">はてな 414 users</span>
  </div>
  <h3 class="item-title">タイトル</h3>
  <p class="item-summary">短い概要</p>
</a>
```

## 技術的な制約

- 外部ライブラリ・CDN・Webフォントは使わない
- テーマキー: `knowledge-work-news-theme`
- 表示確認: `python3 -m http.server`
