# GitHub 準備後の残作業（このリポジトリ側は完了済み前提）

GitHub 以外の準備（`AGENTS.md`・貼り付け用プロンプト・検証スクリプト）は済んでいる。リポジトリ公開後は次だけ行う。

## 1. リポジトリ

1. このフォルダを GitHub に push（初回コミットに `AGENTS.md`・`ops/`・`scripts/`・`issues/`・`templates/`・`sources/` を含める）。
2. Cursor Dashboard で Cloud Agents 用に GitHub 連携する。
3. iOS の Cursor アプリで同じアカウントにサインインし、当該リポジトリを選べることを確認する。

## 2. Automation

1. [cursor.com/automations](https://cursor.com/automations) を開く。
2. Scheduled（毎日）を選ぶ。
3. Repository にこのリポジトリを指定する。
4. Instructions に [`AUTOMATION_PROMPT.md`](AUTOMATION_PROMPT.md) の貼り付け用本文を入れる。
5. Pull request creation を有効化して保存・有効化。

## 3. 初回確認

1. 「Run now」相当で1回手動実行する（または翌朝の自動実行を待つ）。
2. PR が開いたら iOS アプリの通知・差分を確認する。
3. `python3 scripts/validate_issue.py YYYY-MM-DD` 相当のチェックが PR 内で通っているか見る。

## やらないこと

- スマホアプリだけでスケジュールを組もうとしない（設定は Web）。
- GitHub 未接続のまま Cloud Automation を本番運用しない。
