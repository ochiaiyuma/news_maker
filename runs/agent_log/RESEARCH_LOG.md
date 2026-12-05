# Research Log & State Tracking

**1. 最終目標 (Goal)**
- 個人の知的労働向けニュース探索エージェント
- 人気ニュース＋最新技術定点（Thoughtworks Radar / Gartner）を組み合わせ、一覧→詳細の号を出す
- Cursor Automations で毎日自動実行し、スマホから完成ページを読めるようにする

**2. 現在のベストスコア (Current Best State)**
- 公開サイト: https://ochiaiyuma.github.io/news_maker/ （GitHub Pages・built 確認済み）
- 公開済み最新号: https://ochiaiyuma.github.io/news_maker/issues/issue-2026-12-06.html （Pages build `built`、一覧・詳細 01・12 は HTTP 200）
- 2026-12-06号: `issues/issue-2026-12-06.html`（12件。`validate_issue.py` PASS。PR #2 を main にマージ、commit 5dbdd7d）
- リポジトリ: https://github.com/ochiaiyuma/news_maker （公開・`main`）
- Automation プロンプト: `ops/AUTOMATION_PROMPT.md`（PR 後に main マージまで指示）

**3. これまでの実験記録 (Completed Steps & Observations)**
- [2026/11/29–30] 号UI・Radar/Gartner・検証スクリプト
- [2026/12/04] Automation が 12/4 号をブランチに作成 → `main` にマージ
- [2026/12/06] JST 2026-12-06 号を作成。Radar 差分は追加0・移動0・削除0。Gartner ページは 2026年11月5日更新のまま（10トレンド一致）。前9件ははてな6・日経3。気になるキーワードは OCR（はてな 433 / 301）と図面読み取り（Qiita 4 LGTM）
- [2026/12/04] GitHub Pages 有効化
  - 初回 Jekyll で Page build failed → `.nojekyll` 追加後 `built`
  - 無料 Pages のためリポジトリを **private → public** に変更
  - アーカイブ／12/4 一覧が HTTP 200 で取得できることを実測

**4. 考察と反省 (Reflection & Fact Check)**
- **Fact**: 完成ページのスマホ閲覧は Cursor アプリではなく GitHub Pages URL
- **Fact**: Automation が PR のみだと Pages に出ない。`main` マージが必要
- **Fact**: レガシー Pages は Jekyll が噛むと失敗しやすい。静的 HTML は `.nojekyll` 必須

**5. 次の計画 (Next Steps)**
- [x] 情報源の使い方を変更（日次は系統別・偏り防止、定点は変化重点＋Qiitaいいね探索）
- [x] 気になるキーワード欄を追加（`interest`・3件、語は `sources/interest-keywords.md`、初期: OCR）
- [ ] Automations の Instructions を新しい `ops/AUTOMATION_PROMPT.md` に差し替え
- [x] 2026-12-06 号で 12件・はてな6／日経3・OCR＋図面読み取りを構成（`validate_issue.py` PASS）
- [ ] 同一 URL の再掲を避ける（12/4 の9 URL は 12/6 で未使用）
- [x] main マージ後に Pages の 12/6 号が HTTP 200 か確認（2026-12-05T22:12:54Z built）
