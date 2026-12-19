# 情報源スナップショット

## 使い方の要約

| 種別 | 源 | 運用 |
| --- | --- | --- |
| 日次 | はてな人気 IT／日経クロステック IT | **別プールで毎回両方**収集。効率化／根幹／汎用の9件ではてな≥2・日経≥2 |
| 定点 | Thoughtworks Radar／Gartner 2027／トップカンファレンス | 保存・差分。**変化時は重点調査**。キーワードで Qiita（いいね）等の人気記事を探す |
| 気になる | [`interest-keywords.md`](interest-keywords.md) | 一覧の第4欄（3件）。語の増減はこのファイルのみ |

詳細はリポジトリ直下の `AGENTS.md` を正とする。

## Thoughtworks Technology Radar

- 公式: https://www.thoughtworks.com/radar
- 更新コマンド: `python3 scripts/update_radar.py`
- `current.json` … 最新の保存内容
- `history/` … 過去スナップショット・公式PDF
- `changes/latest.md` … 前回との差分
- `changes/investigation-queue.md` … 変化した技術の調査キュー

差分があるときは最新候補として Qiita／公式／解説を重点的に調べる。変化がなくても New／Assess 等からキーワード抽出してよい。

## Gartner

- 公式記事: https://www.gartner.co.jp/ja/articles/top-technology-trends-2027
- 保存: `gartner/top-technology-trends-2027.md`
- 記事更新を確認したらスナップショットを差し替え、変化語をキーワード探索に回す

## トップカンファレンス

- 採用リスト（第1＋第2候補）: [`conferences/venues.md`](conferences/venues.md)
- 前回確認: [`conferences/status.md`](conferences/status.md)
- 新しい proceedings が出たら重点調査し、status を更新する
- 日次の はてな／日経カウントには含めない
