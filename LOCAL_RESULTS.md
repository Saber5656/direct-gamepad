# ローカル検証記録

まだローカルCodex/実機では実行していない。ACCEPTANCE.mdの書式で追記する。


## 2026-09-12：ローカル取り込み・名称整理

元ZIPは `03-direct-gamepad.zip`。全35ファイルのSHA-256を展開後および初回コミット内で照合。元の内容は `791261db0d1e7f383ff964dc148d7f5e71bf18d5` に保存した。

フォルダ、README見出し、AGENTS見出し、Nodeパッケージ名から整理用の番号を外した。製品の意味を変えるブランド名は追加していない。

環境：macOS 26.6.2 / arm64 / Node v26.0.0 / Python 3.14.5 / Apple clang 21.0.0。

| 確認 | 結果 | 証跡 |
|---|---|---|
| node | PASS：12件 | [ログ](verification/local-baseline-node.txt) |
| python | PASS：3件 | [ログ](verification/local-baseline-python.txt) |
| ブラウザ確認CLIの起動 | `--help` PASS | [ログ](verification/local-browser-cli-help.txt) |

名称変更により旧フォルダ名の一覧検索がValueErrorになることを実行で確認。新しい一覧へ更新し、Playwrightのimportを引数処理後へ移動して、依存未導入でも`--help`を確認できるようにした。実行前の失敗と修正後の成功を比較済み。ブラウザ本体のテストは別であり、Python Playwright未導入のためNOT_RUN。

実機テストに向けて：libdrcアダプターは未実装。Linuxと対応無線機器・TSF・ペアリングの条件確認が必要。現在のMacで直接接続が成立するとは判定していない。

### レビューと記録

主担当の自己レビューを実施。取り込み範囲、元ファイルの保持、名称・lockfile整合、テスト範囲、個人パス・秘密値を確認した。命名の文書・メタデータ変更は新しい製品動作を追加しないため、TDDの対象外。ブラウザ確認CLIは実際の起動失敗を再現して修正後に再確認した。製品ソース・既存テストのバイト列は変更していないため、今回のベースライン結果を再利用した。

詳細の共有コンテキストは `$AGENTS_VAULT_ROOT/03-Contexts/2026-09-12-device-product-chat/README.md`。環境固有のVault実パスはGitへ記録しない。

## 2026-09-13：上流一次資料の確認とホスト診断（実行者: Claude sonnet, 副担当）

環境：macOS / arm64 / Node v26.0.0（最終確認は下記参照）。

| 確認 | コマンド | 結果 | 証跡 |
|---|---|---|---|
| ベースラインnode | `npm test` | PASS：12件（差分なし） | [ログ](verification/local-20260913-node.txt) |
| ベースラインpython | `python3 tests/frame_test.py` | PASS：3件（差分なし） | [ログ](verification/local-20260913-python.txt) |
| ホスト診断（読み取り専用） | `python tools/diagnose.py` | `hostOS=Darwin`、`interfaces=[]`（無線インターフェースsysfsなし、macOSのため`/sys/class/net`自体が存在しない）、`iw`未導入、`compatibility=UNVERIFIED` | [ログ](verification/local-20260913-diagnose.json) |
| libdrc一次資料取得 | `https://api.github.com/repos/opencma/libdrc`（GitHub REST、2026-09-13取得） | `archived=false`、`default_branch=master`、最新commit `eb53344e4cd68500ca050c14c182ee3173c08848`。READMEを直接取得し確認：「OS support: Linux only」「currently only supports Linux operating systems patched to export the Wi-Fi TSF as a /sys file」「assumes a DRC is already paired」。既存のAGENTS.md/SOURCES.mdの記述と一致し、追加の相違なし。 | 本ファイルに転記（外部ページの生キャッシュは保存していない） |
| pc2drc状態確認 | `https://api.github.com/repos/thefloppydriver/pc2drc` | `archived=true`（`pushed_at=2026-04-05`）。SOURCES.mdの記述と一致。 | 同上 |

### 実装差分

コード変更なし。理由：MVP_DESIGN.mdの「MVPで含めないこと」にlibdrcのC++アダプター・TSF対応カーネル/Wi-Fiドライバー・実GamePad送受信が明記されており、今回のホスト（macOS、無線インターフェースのsysfs自体が存在しない、`iw`未導入）はlibdrcが要求するLinux＋TSFを公開するカーネルパッチの前提を満たさない。方針上「MacでLinux無線ドライバーを入れない」ため、アダプター実装や無線接続の実接続化はこの環境では前進不可と判断した。ローカルの入力正規化・350ms中立化・確認票・診断ツールは既存実装のまま再検証し、退行なしを確認した。

### 診断結果と具体的な再開条件（ハード非対応の理由）

- 不足条件1: Linuxカーネル（TSF-export用パッチ適用版）。現ホストはmacOS Darwin 25.6.0で該当パッチ適用不可。
- 不足条件2: libdrc対応済み無線チップ・ドライバー（`iw`ツール自体が本ホストに存在せず、`/sys/class/net`配下の無線インターフェースも0件）。
- 不足条件3: Wii U GamePadとの既存ペアリング（libdrcは「already paired」を前提とし、ペアリング自体は範囲外）。
- 再開条件: 上記3条件を満たす専用Linux機（またはVMではなく実機Wi-Fiチップを直接制御できる環境）と、ユーザー承認済みのTSFパッチ適用手順が揃った時点で、CODEX_TASKS.mdの2〜5番を継続する。ユーザーが対象機材とOSを用意し、カーネル/ドライバー変更の承認を出すまでは、この境界をNOT_RUNのまま保持する。

### レビュー

自己レビュー実施（実行者と同一）。取得した一次資料のURL・commit・archived状態を照合し、既存SOURCES.md/AGENTS.mdの記述との矛盾がないことを確認した。コード変更がないためTDD対象外。テストログは新規ファイルとして追加し、出荷時ログ（`verification/local-baseline-node.txt`等）は上書きしていない。


### 最終検証・レビュー（2026-09-13）

Node 12件PASS, Python 3件PASS。主担当のホストはmacOS 26.6.2 / arm64、Node v26.0.0、Python 3.14.5。過去の出荷環境の記載は履歴として維持。

主担当が差分・既存仕様・検証範囲・個人パス/秘密値を自己レビューした。Claudeの独立レビューは原報告と採否をVaultへ保存。初回3分担のレビューは出力形式不備によりreview_incompleteであり、自動承認取得済みとは扱わない。文書・検証証跡のみの変更は製品の実行動作を変えないためTDD対象外とし、参照・差分の整合を確認した。
