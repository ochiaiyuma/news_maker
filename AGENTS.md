# ニュース探索エージェント

調査・執筆・図解・開発補助などに役立つニュースと技術を探し、一覧→詳細の記事HTMLまで生成する。

詳細スコープは [`要件定義.md`](要件定義.md) を参照。

## ファイル構成

| パス | 役割 |
| --- | --- |
| `index.html` | アーカイブ一覧＋**過去ニュース検索** |
| `search-index.json` | 検索用インデックス（詳細ページから生成） |
| `templates/issue.html` | 号の**一覧**雛形（分野×3件、タイトル＋概要） |
| `templates/detail.html` | **詳細**雛形 |
| `issues/issue-YYYY-MM-DD.html` | 号の一覧ページ |
| `issues/YYYY-MM-DD/NN.html` | 詳細ページ（01〜12） |
| `sources/thoughtworks-radar/` | Radar スナップショット・差分・調査キュー |
| `sources/gartner/` | Gartner トレンドの保存 |
| `sources/conferences/` | トップカンファレンス一覧と確認スナップショット |
| `sources/interest-keywords.md` | **気になるキーワード**一覧（増減はこのファイル） |
| `scripts/update_radar.py` | Radar 取得・保存・差分 |
| `scripts/validate_issue.py` | 号の構成チェック（一覧・詳細12・index） |
| `scripts/build_search_index.py` | `search-index.json` を再生成 |
| `ops/AUTOMATION_PROMPT.md` | 日次 Automation 用プロンプト |
| `ops/AFTER_GITHUB.md` | GitHub 接続後の残手順 |

## 分野（各3件・合計12件）

| `data-cat` | 表示名 | 詳細番号 |
| --- | --- | --- |
| `service` | 効率化サービス | 01〜03 |
| `core` | 根幹技術 | 04〜06 |
| `general` | 汎用技術 | 07〜09 |
| `interest` | 気になるキーワード | 10〜12 |

根幹技術・汎用技術と**並べて**「気になるキーワード」欄を出す。検索語は [`sources/interest-keywords.md`](sources/interest-keywords.md) のみ編集する。

## 選定基準

1. **日次は系統ごとに収集** — はてな・日経を別プールで取り、片方だけに偏らせない
2. **プール内は人気順** — はてな users、日経の扱いやすさ／新規性など公開指標で並べる
3. **定点に変化があれば最優先で深掘り** — Radar／Gartner／カンファレンスの新しい proceedings は「最新の可能性」として重点調査
4. **定点キーワードで人気記事を探す** — 変化語・注目語で検索し、特に Qiita のいいね（ハート／LGTM）が高いものを候補にする
5. **気になるキーワード欄** — `sources/interest-keywords.md` の語で検索し、人気順に3件（Qiita いいねを優先指標の一つにする）
6. 本ニュースの対象に合うものだけ残す（軍事・純セキュリティ単体・ハード単体は除外）
7. 分野（＋キーワード欄）ごとに3件。一覧に人気指標を表示（不明なら「—」）

## 情報源と使い方

### 日次（毎回・系統別に収集）

| # | URL | 使い方 |
| --- | --- | --- |
| 1 | https://b.hatena.ne.jp/hotentry/it | **はてなプール**を作る。ブックマーク数で人気順 |
| 2 | https://xtech.nikkei.com/top/it/?i_cid=nbpnxt_industry_top_it | **日経プール**を作る。ITトップから本ニュース向けを拾う |

**偏り防止（必須）**

- 両プールを毎回取得する（片方だけ見て選定しない）
- **効率化／根幹／汎用の9件**のうち、日次由来は **はてな由来 ≥2・日経由来 ≥2** を目安にする（同一URLの二重計上禁止）
- 「はてな件数が高いから全部はてな」にしない。分野内でも可能な範囲で系統を混ぜる
- 「気になるキーワード」3件は上記カウントに含めない（別枠）

### 気になるキーワード（個人ウォッチ・別枠）

- 定義ファイル: [`sources/interest-keywords.md`](sources/interest-keywords.md)
- 号作成のたびにファイルを読み、各語で Qiita／はてな／ウェブを検索
- 人気（Qiita いいね、はてな users 等）で並べ、欄に3件載せる
- タグ表示名は「気になるキーワード」。`pop` に指標と検索語が分かるとよい（例: `Qiita 120 LGTM · 合成データ`）
- キーワードの追加・削除・変更は **interest-keywords.md だけ**（コードや AGENTS の表は触らない）

### 定点（保存＋キーワード探索）

| # | URL | 使い方 |
| --- | --- | --- |
| 3 | https://www.thoughtworks.com/radar | 保存・差分。変化があれば**重点調査** |
| 4 | https://www.gartner.co.jp/ja/articles/top-technology-trends-2027 | スナップショット更新確認。更新・新規語があれば**重点調査** |
| 5 | [`sources/conferences/venues.md`](sources/conferences/venues.md) | 第1・第2候補のトップカンファレンス。新しい proceedings があれば**重点調査** |

**定点の調査手順**

1. `python3 scripts/update_radar.py` と Gartner ページ確認。続けて `sources/conferences/venues.md` と `status.md` を読む
2. **変化あり**（Radar の New／Moved／削除以外の差分、Gartner 記事更新、カンファレンスの新しい proceedings）→ 変化した技術・用語・論文を最優先で調べ、号の候補にする
3. 変化の有無にかかわらず、Radar／Gartner／直近の学会論文から本ニュース向けキーワードを抜く（エージェント、ハーネス、コンテキスト、ファクトリー等）
4. そのキーワードで **Qiita・ウェブ検索**し、盛り上がっている／人気の記事を候補にする
5. Qiita は**いいね（ハート／LGTM）数**で絞る（高いものを優先。閾値は相対比較でよく、絶対下限は設けない）
6. 人気指標は一覧の `pop` に書く（例: `Qiita 230 LGTM`）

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

差分で出た **New / Moved** は最新候補として**重点的に**調べる（Qiita いいね・公式・解説記事）。公式 PDF があれば `history/` にも置く。

## Gartner

- スナップショット: `sources/gartner/top-technology-trends-2027.md`
- 記事が更新されたらページを再取得し、同ファイルを更新。必要なら `sources/gartner/changes/` に差分メモを残す
- 更新があった語・エージェント／ハーネス／コンテキスト基盤（No.4〜6）をキーワード化し、Qiita 等で人気記事を探す

## トップカンファレンス

- 採用リスト: [`sources/conferences/venues.md`](sources/conferences/venues.md)（第1候補＋第2候補）
- 前回確認: [`sources/conferences/status.md`](sources/conferences/status.md)
- 号作成のたびに各会の論文置き場を確認し、新しい proceedings があれば重点調査する
- 学会由来は定点扱い。日次の はてな／日経カウントには含めない
- 第3の専門会（ICDAR / COLM）は対象外。増やすときは `venues.md` を編集する

## 「今日の号を作って」手順

日付は **Asia/Tokyo（JST）の当日** を使う。

1. 既に `issues/issue-YYYY-MM-DD.html` がある日は重複作成しない（依頼が「上書き」でない限り）。
2. `python3 scripts/update_radar.py` で Radar を最新化。`latest.md`／調査キューを読む。**変化があれば重点調査リストを作る**。
3. Gartner スナップショットと公式ページを照合。更新があれば差し替え＋重点調査。
4. `sources/conferences/venues.md` の会について論文置き場を確認。`status.md` より新しい公開があれば重点調査し、確認後に status を更新する。
5. **はてなプール**と**日経プール**をそれぞれ収集（人気指標を記録）。片方欠かさない。
6. 定点キーワード（変化語を最優先）で Qiita／ウェブを検索し、いいね等で人気の補完候補を作る。
7. `sources/interest-keywords.md` を読み、記載語で検索して **気になるキーワード**候補を作る（現在は 合成データ・図面読み取り）。
8. 効率化／根幹／汎用を各3件＋気になるキーワード3件（合計12件）。日次の偏り防止（はてな≥2・日経≥2は前9件）を満たしつつ、定点変化由来（Radar／Gartner／学会）を優先的に拾う。
9. 直近号または `templates/` の CSS/JS を流用し、`issues/issue-YYYY-MM-DD.html` と `issues/YYYY-MM-DD/01.html`〜`12.html` を作成（`interest` 用のタグ色を含める）。
10. 一覧の各行は詳細ページへのリンク。詳細に元記事リンク（CTA）。ツールバーに `#interest` チップを置く。
11. `index.html` の先頭に当日分を追加。
12. `python3 scripts/build_search_index.py` で `search-index.json` を更新（アーカイブ検索用）。
13. `python3 scripts/validate_issue.py YYYY-MM-DD` で構成チェック。失敗なら直す。
14. 必要なら `runs/agent_log/RESEARCH_LOG.md` を更新。PR 本文に「はてなN／日経N／定点／学会／気になるキーワード（語一覧）・Radar差分」を書く。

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

Automation 実行時の成果物は PR とし、検証通過後は **`main` にマージ**する（タイトル例: `ニュース YYYY-MM-DD`）。スマホ向け公開は GitHub Pages（https://ochiaiyuma.github.io/news_maker/）のため、`main` 反映が必要。9件に満たない・検証失敗のときは PR を開かず理由を報告する。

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
