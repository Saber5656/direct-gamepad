# 出荷時の状態 · Wii U本体なし：PCから実GamePadへ直接接続

基準日: 2026-09-12。実機完成率のような根拠のない割合は使わない。

## 実装したもの

- 生RGB24テスト画像とSHA-256の生成
- 入力の検証・単調sequence・停止時350msでの解放
- 必要条件の確認票と非破壊診断

## 未実装または未検証

- libdrcのC++アダプター
- TSF対応カーネル/Wi-Fiドライバーとペアリング
- 実GamePadへの映像/音声と実入力の送受信

## 検証した環境

Linux / Node v22.16.0 / Python 3.13.5。ホストCがあるものはGCC/Clang、WASMはclangのwasm32を使用。ランタイム第三者パッケージは取得していない。devkitPro SDK、Wii U、GamePad、XD-Y4800、Text Loader、実LLMモデルはこの環境にはない。

Node/Python/ホストCの結果は`verification/`のログを参照。完全な集計は一括パッケージの`VERIFICATION.md`。各個別ZIPはテストを単独実行できる。

ブラウザE2Eは成功を確認していない。プロジェクト01〜04で実ブラウザを起動して試したが、ページ遷移が`net::ERR_BLOCKED_BY_ADMINISTRATOR`で拒否された。05/06/08では同じ制約があるためブラウザE2Eを繰り返さなかった。管理設定を迂回していない。したがってUI操作・WebRTC映像・モバイル動作を検証済みとは呼ばない。

## 続きの記録

Codexは出荷時ログを残したまま、ローカルの実行結果を`LOCAL_RESULTS.md`と`verification/local-*`へ追加する。失敗は原因別に記録し、未検証部分をチェックリストのチェックだけで完成にしない。

## 最終出荷テストの集計

| 層 | 件数 | 結果 |
|---|---:|---|
| node | 12 | PASS |
| python-frames | 3 | PASS |

`verification/cloud-summary.json`と各ログに記録。Cのassert数をNode/Pythonのテスト件数へ足していない。


## ローカル確認の追記（2026-09-12）

番号を外した独立リポジトリへ取り込み、既存のローカルテストを実行して合格。出荷時記録は維持した。詳細は[LOCAL_RESULTS.md](LOCAL_RESULTS.md)と[機械可読な結果](verification/local-summary.json)。ブラウザE2E・実機はNOT_RUN。

## ローカル確認の追記（2026-09-13）

libdrc/pc2drcの一次資料（README、GitHub API）を再取得しSOURCES.mdの記述と一致を確認。ホスト診断はmacOSでLinux用sysfsが存在せず列挙結果0件、`iw`未導入でUNVERIFIED（無線機器が物理的に0台という意味ではない）。libdrcが要求するLinux＋TSFパッチ＋既存ペアリングの前提を本ホストは満たさず、コード変更なし（node 12件・python 3件PASS、退行なし）。詳細と再開条件は[LOCAL_RESULTS.md](LOCAL_RESULTS.md)。


## 今回の最終到達点（2026-09-13）

Node 12件PASS, Python 3件PASS。今回はPCの自動検証・資料照合まで。Wii U/GamePad/XD-Y4800を使った実機動作はNOT_RUN。詳細と最終ログはLOCAL_RESULTS.md。
