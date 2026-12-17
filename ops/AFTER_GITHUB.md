# 公開・スマホ閲覧・Automation

## スマホで完成ページを見る（本番）

公開サイト（GitHub Pages）:

- **アーカイブ（検索あり）**: https://ochiaiyuma.github.io/news_maker/
- **最新号の例**: https://ochiaiyuma.github.io/news_maker/issues/issue-2026-12-18.html

アーカイブ上部の検索欄で、過去号のタイトル・概要を横断検索できます。  
Safari で上記を開き、ホーム画面に追加するとアプリのように使えます。  
`main` にマージされた内容が数分以内に反映されます。

リポジトリ: https://github.com/ochiaiyuma/news_maker  
（Pages 利用のため **公開リポジトリ** にしています）

## セットアップ状況

| 項目 | 状態 |
| --- | --- |
| GitHub `main` | 接続済み・12/4号までマージ済み |
| GitHub Pages | 有効（`main` / ルート、`.nojekyll` あり） |
| サイト URL | https://ochiaiyuma.github.io/news_maker/ |
| Automation 用プロンプト | [`AUTOMATION_PROMPT.md`](AUTOMATION_PROMPT.md) |

## Automation（毎日更新を Pages に載せる）

1. [cursor.com/automations](https://cursor.com/automations) を開く。
2. Scheduled（毎日）・Repository に `ochiaiyuma/news_maker`（`main`）。
3. Instructions に [`AUTOMATION_PROMPT.md`](AUTOMATION_PROMPT.md) の貼り付け本文を入れる（**マージまで含む版**）。
4. Pull request creation を ON → 保存・有効化。
5. 初回は Run now。完了後、上記 Pages URL で当日号が見えるか確認。

## やらないこと

- スマホアプリだけでスケジュールを組もうとしない（設定は Web）。
- Pages を切ったまま「スマホで完成ページ」を期待しない。
