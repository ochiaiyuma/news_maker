# Research Log & State Tracking

**1. 最終目標 (Goal)**
- 個人の知的労働向けニュース探索エージェント
- 人気ニュース＋最新技術定点（Thoughtworks Radar / Gartner）を組み合わせ、一覧→詳細の号を出す
- 将来は Cursor Automations で毎日自動実行（GitHub 接続後）

**2. 現在のベストスコア (Current Best State)**
- 日次号UI: `issues/issue-2026-11-30.html`＋詳細9件
- Automation 準備（GitHub 以外）:
  - `ops/AUTOMATION_PROMPT.md` … Automations 貼り付け用
  - `ops/AFTER_GITHUB.md` … 公開後チェックリスト
  - `scripts/validate_issue.py` … 号構成検証（11-29／11-30 で PASS 確認済み）
  - `AGENTS.md` に JST・URL実測・重複防止・Automation 節を追加
- Radar / Gartner スナップショットは従来どおり `sources/` 配下

**3. これまでの実験記録 (Completed Steps & Observations)**
- [2026/11/29] 一覧→詳細・分野×3・人気優先を実装
- [2026/11/30] Thoughtworks Radar / Gartner を情報源追加、本日号作成
- [2026/12/01] 日次自動実行の GitHub 以外準備
  - 貼り付けプロンプト・残作業リスト・検証スクリプト・`.gitignore`
  - GitHub remote / 初回コミットはユーザー待ち（依頼どおり未実施）

**4. 考察と反省 (Reflection & Fact Check)**
- **Fact**: iOS アプリは実行結果の確認用。スケジュール設定は Web Automations
- **Fact**: Cloud Automation はリポジトリ必須のため、GitHub 準備がブロッカー
- **仮説**: `validate_issue.py` を Automation 手順に入れれば、欠落 HTML／index 未更新の PR を減らせる

**5. 次の計画 (Next Steps)**
- [ ] ユーザーが GitHub に push したら `ops/AFTER_GITHUB.md` に沿って Automation を有効化
- [ ] 初回は手動 Run で PR 品質を確認
- [ ] Radar 新規差分が出たら調査キューから1〜2件を次号へ
- [ ] Gartner 記事の再取得タイミングを決める
