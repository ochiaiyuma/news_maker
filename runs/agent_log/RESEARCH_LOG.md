# Research Log & State Tracking

**1. 最終目標 (Goal)**
- 個人向けニュース探索エージェント
- 人気ニュース＋最新技術定点（Thoughtworks Radar / Gartner / トップカンファレンス）を組み合わせ、一覧→詳細の号を出す
- Cursor Automations で毎日自動実行し、スマホから完成ページを読めるようにする

**2. 現在のベストスコア (Current Best State)**
- 公開サイト: https://ochiaiyuma.github.io/news_maker/ （GitHub Pages・built 確認済み）
- 公開済み最新号: https://ochiaiyuma.github.io/news_maker/issues/issue-2026-12-19.html （Pages status `built`、commit 538bec6、2026-12-18T22:15:18Z。一覧・詳細 01・12 とアーカイブは HTTP 200）
- 2026-12-19号: `issues/issue-2026-12-19.html`（12件。`validate_issue.py` PASS。PR #15 を main にマージ、commit 538bec6。前9件ははてな6・日経3。気になるキーワードは OCR（新聞検索 はてな 20、ドキュメント解析 Zenn 12 いいね / はてな 5）と図面読み取り（業務システム.com はてな 0、2026-12-18更新）。Radar差分は追加0・移動0・削除0（比較先 snapshot-20261218、blip 117）。Gartnerは2026年11月5日更新のまま）
- 2026-12-18号: `issues/issue-2026-12-18.html`（12件。`validate_issue.py` PASS。PR #14 を main にマージ、commit b787d75。前9件ははてな6・日経3。気になるキーワードは OCR（Ollama OCR、Qiita 2 LGTM）と図面読み取り（KKG ONE はてな 2、DNP はてな 1）。Radar差分は追加0・移動0・削除0（比較先 snapshot-20261217、blip 117）。Gartnerは2026年11月5日更新のまま）
- 2026-12-17号: `issues/issue-2026-12-17.html`（12件。`validate_issue.py` PASS。PR #13 を main にマージ、commit fea29da。前9件ははてな6・日経2・定点1。気になるキーワードは OCR（新聞OCR はてな 73、Orono Tiny はてな 2）と図面読み取り（VibeBB Qiita 1 LGTM）。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま）
- 2026-12-16号: `issues/issue-2026-12-16.html`（12件。`validate_issue.py` PASS。PR #12 を main にマージ、commit 4e3857b。前9件ははてな5・日経3・定点1。気になるキーワードは OCR（Sans AI はてな 24、Textract Qiita 30 LGTM）と図面読み取り（CAD図面PDF Qiita 4 LGTM）。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま）
- 2026-12-15号: `issues/issue-2026-12-15.html`（12件。`validate_issue.py` PASS。PR #11 を main にマージ、commit 950d39d。前9件ははてな6・日経2・定点1。気になるキーワードは OCR（短歌の文字起こし Qiita 16 LGTM、AI-OCRの夢と現実 Qiita 15 LGTM）と図面読み取り（エクサテック、はてな 0）。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま）
- 2026-12-14号: `issues/issue-2026-12-14.html`（12件。`validate_issue.py` PASS。PR #10 を main にマージ、commit 62f5abb。前9件ははてな6・日経2・定点1。気になるキーワードは OCR（手書き26モデル比較 はてな 237、iPhoneショートカット はてな 408）と図面読み取り（Graph RAG はてな 3）。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま）
- 2026-12-13号: `issues/issue-2026-12-13.html`（12件。`validate_issue.py` PASS。PR #9 を main にマージ、commit 9392a17。前9件ははてな6・日経2・定点1。気になるキーワードは OCR（Unlimited OCR 2 はてな 183、sonoba はてな 27）と図面読み取り（CAD図面検索 Qiita 2 LGTM））。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま
- 2026-12-12号: `issues/issue-2026-12-12.html`（12件。`validate_issue.py` PASS。PR #8 を main にマージ、commit 58986af。前9件ははてな6・日経3。気になるキーワードは OCR（NDLOCR-Liteの背景 はてな 10、日本語RAG比較 Qiita 24 LGTM）と図面読み取り（野良DXF はてな 45 / Qiita 22 LGTM））。Radar差分は追加0・移動0・削除0。Gartnerは2026年11月5日更新のまま
- 2026-12-11号: `issues/issue-2026-12-11.html`（12件。`validate_issue.py` PASS。PR #7 を main にマージ、commit 69e119e。前9件ははてな5・日経3・定点1。気になるキーワードは OCR（Zennオフライン拡張 はてな 257、DocumentExtractionClient はてな 36）と図面読み取り（GPT-4oから3D はてな 176））
- 2026-12-10号: `issues/issue-2026-12-10.html`（12件。`validate_issue.py` PASS。PR #6 を main にマージ、commit 67eb618。前9件ははてな7・日経2。気になるキーワードは OCR（Windows標準OCR Qiita 160 LGTM / はてな 27、PDF MARIN はてな 53）と図面読み取り（Qiita 0 LGTM））
- 2026-12-09号: `issues/issue-2026-12-09.html`（12件。`validate_issue.py` PASS。PR #5 を main にマージ、commit 4ad2307。前9件ははてな6・日経3。気になるキーワードは OCR（NDLOCR-Lite v2 はてな 87、経費申請 Qiita 130 LGTM / はてな 39）と図面読み取り（Qiita 1 LGTM））
- 2026-12-08号: `issues/issue-2026-12-08.html`（12件。`validate_issue.py` PASS。PR #4 を main にマージ、commit 48858a0。前9件ははてな6・日経3。気になるキーワードは OCR（Qiita 620 / はてな 541、Zenn 169 / はてな 306）と図面読み取り（Qiita 1 LGTM））
- 2026-12-07号: `issues/issue-2026-12-07.html`（12件。`validate_issue.py` PASS。PR #3 を main にマージ、commit 4fcce0d）
- 2026-12-06号: `issues/issue-2026-12-06.html`（12件。`validate_issue.py` PASS。PR #2 を main にマージ、commit 5dbdd7d）
- リポジトリ: https://github.com/ochiaiyuma/news_maker （公開・`main`）
- Automation プロンプト: `ops/AUTOMATION_PROMPT.md`（PR 後に main マージまで指示）

**3. これまでの実験記録 (Completed Steps & Observations)**
- [2026/12/19] JST 2026-12-19 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261218、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（Claude Code Projects 34、認知負荷 30、デザインハーネス 33、DDIA第2版 106、Gemini Helium 8、ローカルLLMまとめ 245）・日経3（京都市の基幹系係争、AIクローラー、三菱UFJのBizMO。はてなはいずれも 0。冒頭以外は会員向け）。デザインハーネスは当日のはてなプールと Gartner No.5 が一致。Qiitaの未使用ハーネス記事はいいね6で、当日のはてな記事（33 users）より低かった。気になるキーワードは OCR（マイクロフィッシュの新聞検索 はてな 20、ドキュメント解析 Zenn 12 いいね / はてな 5）と図面読み取り（自作図面20枚、はてな 0。ページはプロモーションを含むと明記）。不正アクセス、情報漏えい、証明書失効、脆弱性、5G、ドローン、ハード単体、生物学仮説の速報は除外。`validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キーの切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01と詳細12の元記事リンク、幅390pxと1280pxで横あふれなし、アーカイブ検索の「OCR」で当日2件、クリアで先頭が当日号、該当なしの文言を確認した
- [2026/12/18] JST 2026-12-18 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261217、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（デジタル庁ガイドブック 316、朝の改善PR 82、Claude Codeのセットアップ 81、Software Factoryへの疑問 53、Rex 106、ローカルLLM 102 / Qiita 14 LGTM）・日経3（森永製菓の要員計画、ループ型Transformer、現場AIの23兆円。はてなはいずれも 0。冒頭以外は有料会員限定）。ハーネスとローカルモデルは当日のはてなプールと一致。Qiitaの未使用ハーネス記事はいいね6や3で、当日のはてな記事より低かった。気になるキーワードは OCR（Ollama + ollama-ocr、Qiita 2 LGTM / はてな 0）と図面読み取り（KKG ONE はてな 2、DNP はてな 1）。不正アクセス、脆弱性、半導体盗難、SSD値下げ、5G、ドローン、攻撃記事は除外。`validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キーの切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01と詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- [2026/12/17] JST 2026-12-17 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261216、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（記帳ツールの保守 275、まつもとの開発ループ 428、Gemini Decision 2 13、E2Eの整備 45、今すぐLean 140、MuseのWindows版 169）・日経2（病院の現場AI、SaaSの死。はてなはいずれも 0。冒頭以外は有料会員限定）・定点1（PromptからHarnessへ Qiita 32 LGTM。今日のホットエントリー外）。Decision models は当日のはてなプールと Radar の Assess 項目が一致。気になるキーワードは OCR（過去新聞のOCR はてな 73、Orono Tiny はてな 2）と図面読み取り（VibeBB Qiita 1 LGTM / はてな 0）。給湯器、不正アクセス、脆弱性、個人情報漏洩、証明書失効、ドローン、攻撃記事は除外。Software Factory の Speaker Deck はスライド本文が取れず不採用
- [2026/12/16] JST 2026-12-16 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261215、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな5（Gmailの他社AI接続 70、Sakana Code 14、Software Factory 133、Leanをやめる 65、形式的意味論 69）・日経3（Excelのスキル、伊賀市の黒塗り、AIO第3回。はてなはいずれも 0。手順や3つの工夫の中身は会員向け）・定点1（コンテキスト腐敗、はてな 24。今日のホットエントリー外）。ハーネスとファクトリーは当日のはてなプールと一致。気になるキーワードは OCR（Sans AI はてな 24、Textract Qiita 30 LGTM / はてな 2）と図面読み取り（CAD図面のPDF、Qiita 4 LGTM / はてな 0）。情報漏えい、脆弱性、不正アクセス、証明書失効、スマートディスプレイ、改札、QUOカードは除外。`validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キーの切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01と詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- [2026/12/15] JST 2026-12-15 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261214、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（GoogleドライブのHTML公開 180、Paco 21、フロントエンドの専門性 51、速く届ける 32、GPT-6.3 Astra 518、アンソロピックCEO 233）・日経2（AIO第2回、アクセンチュアの伸ばす調査。はてなはいずれも 0。冒頭以外は会員向け）・定点1（ハーネスの定義 Qiita 108 LGTM / はてな 26）。気になるキーワードは OCR（短歌 Qiita 16 LGTM / はてな 2、AI-OCRの夢と現実 Qiita 15 LGTM）と図面読み取り（エクサテック、はてな 0）。不正アクセス、証明書失効、脆弱性、5G、スマートグラス、量子、ロボット、サイバー攻撃は除外。`validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キーの切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- [2026/12/14] JST 2026-12-14 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261213、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（Claudeの使い方 352、AIキャッチアップ会 169、リグレッション自動化 66、Alloy/TLA+/Dafny/Lean 92、Obsidian Linter 132、.web 56）・日経2（AIO入門、データ移行の手切れ金。はてなはいずれも 0。冒頭以外は会員向け）・定点1（データとコンテキスト Qiita 17 LGTM）。気になるキーワードは OCR（手書き26モデル はてな 237、iPhoneショートカット はてな 408）と図面読み取り（アーキテクチャ図の Graph RAG はてな 3）。証明書失効・不正アクセス・PQC・Wantedly・情報漏洩・ドローン・量子・工作機械は除外。ローカルで一覧12件、`#interest`、配色キーの切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- [2026/12/13] JST 2026-12-13 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261212、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（大量PRレビュー 151、Claude Duet 131、Skills over MCP 32、Clef 2 はてな 4、Nano Banana 3 はてな 248、tsuzuri 13）・日経2（Power Apps第4回、SaaSの転生。はてなはいずれも 0）・定点1（Harness Engineering 2026年まとめ Qiita 20 LGTM）。気になるキーワードは OCR（Unlimited OCR 2 はてな 183、sonoba はてな 27）と図面読み取り（CAD図面検索 Qiita 2 LGTM）。証明書失効・情報流出・UFORCE・Wi-Fi・iPhoneは除外
- [2026/11/29–30] 号UI・Radar/Gartner・検証スクリプト
- [2026/12/04] Automation が 12/4 号をブランチに作成 → `main` にマージ
- [2026/12/06] JST 2026-12-06 号を作成。Radar 差分は追加0・移動0・削除0。Gartner ページは 2026年11月5日更新のまま（10トレンド一致）。前9件ははてな6・日経3。気になるキーワードは OCR（はてな 433 / 301）と図面読み取り（Qiita 4 LGTM）
- [2026/12/07] JST 2026-12-07 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261206、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件は日次はてな6（imozuru 291、Speee 226、仕様書 61、大型機能 17、文章 25、デザインスキル 19）・日経2（日本生命営業DX、ネットワーク図）・定点1（Qiitaハーネス 91 LGTM / はてな 202）。気になるキーワードは OCR（YomiToku 1433、NDLOCR-Lite 992）と図面読み取り（Qiita 3 LGTM）
- [2026/12/08] JST 2026-12-08 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261207、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（Gemini Notebook 12、富士通PHOTON 160、ファクトリー 39、mutation testing 6、ドクセル基礎 156、MySQL 8.4 20）・日経3（日本生命営業AI、Power Apps、ネットワーク図第2回、いずれもはてな 0）。mutation testing は Radar の Adopt 移動と当日のはてな記事が一致。気になるキーワードは OCR（NDLOCR Qiita 620 LGTM / はてな 541、OnnxOCR Zenn 169 / はてな 306）と図面読み取り（Qiita 1 LGTM）
- [2026/12/12] JST 2026-12-12 号を作成。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261211、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（中島聡 26、Rex 22、非決定論ハーネス 118、Lean API 55、sbxサンドボックス 14、Cloudflare教科書 103）・日経3（フリーソフトちょい足し、ネットワーク図第5回、国産フロンティアAI。はてなは 0 / 1 / 1）。気になるキーワードは OCR（カレントアウェアネス-E E2891 はてな 10、Qiita日本語RAG比較 24 LGTM）と図面読み取り（野良DXFのHTML1枚、はてな 45 / Qiita 22 LGTM）。はてなプールの CodeZine ISUCON記事（110 users）は元ページが 403 でタイトルを実測できず不採用
- [2026/12/11] JST 2026-12-11 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261210、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな5（シゴデキ 39、Claude探索 25、輸血ファクトリー 20、Lean SQL 19、useEffect 14）・日経3（マークダウンプロンプト、AWS AI Factories、三菱UFJのエージェンティックコマース、いずれもはてな 0）・定点1（PublickeyのGartner SDLC、はてな 195）。気になるキーワードは OCR（オフラインChrome拡張 はてな 257、DocumentExtractionClient はてな 36）と図面読み取り（GPT-4oの2Dから3D、はてな 176）
- [2026/12/10] JST 2026-12-10 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261209、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな7（マニュアル 165、仕様書 80 / Qiita 12、Neuralese 123、ファクトリー 20、Muse 125、SQLite 111、トークン 12）・日経2（日本生命保険事務、データアーキテクチャ、いずれもはてな 0）。ソフトウェアファクトリー記事は当日のはてなプールと定点キーワードが一致。気になるキーワードは OCR（Windows標準OCR Qiita 160 LGTM / はてな 27、PDF MARIN はてな 53）と図面の注記（Qiita 0 LGTM）
- [2026/12/09] JST 2026-12-09 号を作成。`validate_issue.py` PASS。Radar 差分は追加0・移動0・削除0（比較先 snapshot-20261208、blip 117）。Gartner ページは 2026年11月5日更新のまま、10トレンドは保存と一致。前9件ははてな6（RIKU 217、MonotaRO責任 128、ハーネス 11、落合エージェント 17、動画編集 44、Copilot差分 16）・日経3（日本生命全社DX、富士通階層型LLM、ローカルLLM、いずれもはてな 0）。ハーネス記事は当日のはてなプールと定点キーワードが一致。気になるキーワードは OCR（NDLOCR-Lite v2 はてな 87、経費申請 Qiita 130 LGTM / はてな 39）と図面の線の重なり（Qiita 1 LGTM）
- [2026/12/04] GitHub Pages 有効化
  - 初回 Jekyll で Page build failed → `.nojekyll` 追加後 `built`
  - 無料 Pages のためリポジトリを **private → public** に変更
  - アーカイブ／12/4 一覧が HTTP 200 で取得できることを実測

**4. 考察と反省 (Reflection & Fact Check)**
- **Fact**: 完成ページのスマホ閲覧は Cursor アプリではなく GitHub Pages URL
- **Fact**: Automation が PR のみだと Pages に出ない。`main` マージが必要
- **Fact**: レガシー Pages は Jekyll が噛むと失敗しやすい。静的 HTML は `.nojekyll` 必須
- **Fact**: 2026-12-08 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替え、詳細10の元記事リンク、一覧へ戻る、幅390pxで横あふれなしを確認した
- **Fact**: 2026-12-09 の日経3本は、取得時点で冒頭以外が会員向けだった。ローカルLLM記事の「3つの工夫」の中身は本文に書けていない
- **Fact**: 2026-12-09 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細ページまで残り、詳細01の元記事リンク、一覧へ戻る、幅390pxで横あふれなしを確認した。Pages は commit 4ad2307 が `built` で、一覧・詳細01・詳細12は HTTP 200
- **Fact**: 2026-12-10 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替え、詳細01への遷移と一覧へ戻る、詳細01・12の元記事リンク、幅390pxで横あふれなしを確認した。日経2本（日本生命の保険事務、データアーキテクチャ）は取得時点で冒頭以外が有料会員向けだった
- **Fact**: 2026-12-10 号は commit 67eb618 が Pages `built`（2026-12-09T22:14:22Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-11 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxで横あふれなしを確認した。日経3本（マークダウンのプロンプト、AWS AI Factories、三菱UFJのエージェンティックコマース）は取得時点で冒頭以外が有料会員向けだった
- **Fact**: 2026-12-11 号は commit 69e119e が Pages `built`（2026-12-10T22:11:58Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-12 号は `validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した。日経3本（フリーソフト、ネットワーク図第5回、国産フロンティアAI）は取得時点で冒頭以外が会員向けだった。CodeZineのISUCON記事は元ページが403で不採用
- **Fact**: 2026-12-12 号は commit 58986af が Pages `built`（2026-12-11T22:11:15Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-13 号は `validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した。日経2本（Power Apps第4回、SaaSの転生）は取得時点で冒頭以外が会員向けだった
- **Fact**: 2026-12-13 号は commit 9392a17 が Pages `built`（2026-12-12T22:12:34Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-14 号は `validate_issue.py` PASS。ローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、詳細01の元記事リンク、一覧へ戻る、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した。日経2本（AI検索対策、データ移行の手切れ金）は取得時点で冒頭以外が会員向けだった。手切れ金の「2つの要因」と、AIOの4施策の列挙は無料範囲になかった
- **Fact**: 2026-12-14 号は commit 62f5abb が Pages `built`（2026-12-13T22:14:55Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-15 の日経2本（AIO第2回、アクセンチュアの成長企業調査）は、取得時点で冒頭以外が会員向けだった。AIO第2回の無料範囲は、キーワードだけ決めて書き始める例まで。Genta氏のAI-OCR記事は、企業・数値を架空の例と注記している
- **Fact**: 2026-12-15 号は commit 950d39d が Pages `built`（2026-12-14T22:16:34Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-16 の日経3本（Excelのスキル、伊賀市の黒塗り、AIO第3回）は、取得時点で冒頭以外が会員向けだった。Excelはスキル保存の手順、伊賀市は有料会員限定の続き、AIO第3回は3つの工夫の列挙が無料範囲になかった。伊賀市の冒頭は、作業時間の半減を見込む一方、人の判断が欠かせず定量化は難しい、と書いている
- **Fact**: 2026-12-16 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01の元記事リンク、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- **Fact**: 2026-12-16 号は commit 4e3857b が Pages `built`（2026-12-15T22:12:42Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: 2026-12-17 の日経2本（病院の現場AI、SaaSの死）は、取得時点で冒頭以外が有料会員限定だった。病院はバーティカルAIの導入例まで、SaaSの死は2026年2月に話題化した経緯と、大手が当初から否定していたところまでが無料範囲だった
- **Fact**: 2026-12-17 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01の元記事リンク、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した
- **Fact**: 2026-12-17 号は commit fea29da が Pages `built`（2026-12-16T22:10:16Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200
- **Fact**: Orono Tiny の記事は、全27モデル比較で Orono Tiny と GPT-6.1 Terra が速度とコストのパレート最適だった、と筆者が書いている。47MB、MIT、Mac M2 CPU で 1.83頁/秒は同記事の記載
- **Fact**: 2026-12-18 の日経3本（森永製菓の要員計画、ループ型Transformer、現場AIの23兆円）は、取得時点で冒頭以外が有料会員限定だった。ループ型はサーベイの本数、Hugging Faceの件数、GLM-5.4とInkling 2 Miniの構造までが無料範囲。現場AIの3つの強みの列挙と、森永製菓の整備の中身は無料範囲になかった
- **Fact**: 2026-12-18 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01の元記事リンク、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した。404は favicon.ico のみ
- **Fact**: 2026-12-18 号は commit b787d75 が Pages `built`（2026-12-17T22:14:06Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200。アーカイブ先頭は 2026-12-18
- **Fact**: 2026-12-19 の日経3本（京都市の基幹系係争、AIクローラー、三菱UFJのBizMO）は、取得時点で冒頭以外が会員向けだった。京都市は責任割合と賠償減額まで、AIクローラーは定義まで、BizMOは提供開始日と更新系APIを視野に入れるところまでが無料範囲だった
- **Fact**: 2026-12-19 号はローカルで一覧12件、`#interest`、配色キー `knowledge-work-news-theme` の切り替えが詳細01まで残り、一覧へ戻るとダークのまま、詳細01の元記事リンク、詳細12の元記事リンク、幅390pxと1280pxで横あふれなしを確認した。アーカイブの「OCR」検索は29件で当日分が2件、クリアで一覧先頭が2026-12-19、存在しない語は0件だった
- **Fact**: 2026-12-19 号は commit 538bec6 が Pages `built`（2026-12-18T22:15:18Z）で、一覧・詳細01・詳細12とアーカイブは HTTP 200。アーカイブに 2026-12-19 のリンクがある

**5. 次の計画 (Next Steps)**
- [x] 情報源の使い方を変更（日次は系統別・偏り防止、定点は変化重点＋Qiitaいいね探索）
- [x] 気になるキーワード欄を追加（`interest`・3件、語は `sources/interest-keywords.md`、初期: OCR）
- [x] トップカンファレンス第1・第2候補を定点情報源に追加（`sources/conferences/`）
- [ ] Automations の Instructions を新しい `ops/AUTOMATION_PROMPT.md` に差し替え（学会確認を含む）
- [x] 2026-12-10 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 67eb618、2026-12-09T22:14:22Z built）
- [x] 2026-12-06 号で 12件・はてな6／日経3・OCR＋図面読み取りを構成（`validate_issue.py` PASS）
- [x] 2026-12-07 号で 12件・はてな6／日経2／定点1・OCR（YomiToku、NDLOCR-Lite）＋図面読み取りを構成
- [x] 2026-12-08 号で 12件・はてな6／日経3・OCR（NDLOCR、OnnxOCR）＋図面の文字pxを構成（`validate_issue.py` PASS）
- [x] 同一 URL の再掲を避ける（12/6 と 12/7 の URL は 12/8 で未使用）
- [x] main マージ後に Pages の 12/6 号が HTTP 200 か確認（2026-12-05T22:12:54Z built）
- [x] main マージ後に Pages の 12/7 号が HTTP 200 か確認（2026-12-06T22:13:37Z built。一覧・詳細 01・12 は HTTP 200）
- [x] main マージ後に Pages の 12/8 号が HTTP 200 か確認（2026-12-07T22:12:13Z built。一覧・詳細 01・12 は HTTP 200）
- [x] 2026-12-09 号で 12件・はてな6／日経3・OCR（NDLOCR-Lite v2、経費申請）＋図面の線の重なりを構成（`validate_issue.py` PASS）
- [x] main マージ後に Pages の 12/9 号が HTTP 200 か確認（commit 4ad2307 が `built`。一覧・詳細 01・12 は HTTP 200）
- [x] 2026-12-11 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 69e119e、2026-12-10T22:11:58Z built）
- [x] 2026-12-12 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 58986af、2026-12-11T22:11:15Z built）
- [x] 2026-12-13 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 9392a17、2026-12-12T22:12:34Z built）
- [x] 2026-12-14 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 62f5abb、2026-12-13T22:14:55Z built）
- [x] 2026-12-15 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 950d39d、2026-12-14T22:16:34Z built）
- [x] 2026-12-16 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 4e3857b、2026-12-15T22:12:42Z built）
- [x] 2026-12-17 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit fea29da、2026-12-16T22:10:16Z built）
- [x] 2026-12-18 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit b787d75、2026-12-17T22:14:06Z built）
- [x] 2026-12-19 号を `validate_issue.py` PASS のあと main にマージし、Pages の一覧・詳細 01・12 が HTTP 200 か確認する（commit 538bec6、2026-12-18T22:15:18Z built）
