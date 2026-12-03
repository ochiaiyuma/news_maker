# Research Log & State Tracking

**1. 最終目標 (Goal)**
- 個人の知的労働向けニュース探索エージェント
- 人気ニュース＋最新技術定点（Thoughtworks Radar / Gartner）を組み合わせ、一覧→詳細の号を出す
- 将来は Cursor Automations で毎日自動実行（GitHub 接続後）

**2. 現在のベストスコア (Current Best State)**
- 日次号UI: `issues/issue-2026-12-04.html`＋詳細9件（`python3 scripts/validate_issue.py 2026-12-04` は PASS）
- 直前の号: `issues/issue-2026-11-30.html`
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
- [2026/12/04] JST当日号を作成
  - Radar `update_radar.py`: 追加0 / 移動0 / 削除0 / 変化なし117（調査キューの中身は前日までのVol.35一覧のまま、当日差分は空）
  - はてな人気ITと日経クロステックITを取得。ブックマーク件数は bookmark.hatenaapis.com
  - 軍事・純セキュリティ単体・ハード単体（耐量子暗号、不正アクセス、ヒューマノイド、Wi-Fi等）は除外
  - 日経のAWSエージェント記事（コンテキスト／ID、ハーネス外の自動推論）とNTTデータのCOBOLリビルドは確認。はてな件数は0、0、7で、選定9件より下
  - 採用9件の件数: 組版282 / SmartHR 131 / Muse 47 / Zero-App OS 328 / ハーネス講演151 / Lean 4 144 / JR東日本120 / 生産性117 / Qiita文章102

**4. 考察と反省 (Reflection & Fact Check)**
- **Fact**: iOS アプリは実行結果の確認用。スケジュール設定は Web Automations
- **Fact**: Cloud Automation はリポジトリ必須のため、GitHub 準備がブロッカー
- **仮説**: `validate_issue.py` を Automation 手順に入れれば、欠落 HTML／index 未更新の PR を減らせる
- **Fact**: 2026-12-04 の Radar 差分は追加0・移動0・削除0。はてな件数のある記事が、日経クロステックITのエージェント記事（件数0）より上になった
- **Fact**: `validate_issue.py 2026-12-04` は PASS。一覧の配色切替は `knowledge-work-news-theme` に dark を保存し、幅390pxで横はみ出しはなかった

**5. 次の計画 (Next Steps)**
- [x] 2026-12-04号を作成し、検証してPRにする
- [ ] Radar 新規差分（New / Moved）が出たら調査キューから知的労働向けを次号へ
- [ ] Gartner 記事の更新日が 2026-11-05 から動いたらスナップショットを再取得
- [ ] 同一URLの再掲を避ける（12/4採用URLを次号の除外リストにする）
