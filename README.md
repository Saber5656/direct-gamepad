# Wii U本体なし：PCから実GamePadへ直接接続

ローカル管理名：`direct-gamepad`。取り込み元・復元用コミットは[ORIGIN.json](ORIGIN.json)、現在の検証結果は[LOCAL_RESULTS.md](LOCAL_RESULTS.md)を参照。

作成日: 2026-09-12 / 対象: Saberの所有機器 / 状態: **実機MVP未検証**

01と異なりWii U本体を経由しない。直接無線経路の可否を判断し、可なら既存libdrc系の送受信部分へ安全に接続する。

## 今回作ったものと完成条件

| 区分 | 内容 |
|---|---|
| クラウド実装 | RGB24テストフレーム生成、入力スナップショット正規化、350ms無通信時の中立化、ブラウザ入力シミュレーター、Linux/Wi-Fi/TSF/ペアリングの確認票、読み取り型ホスト診断。 |
| 実機MVPの完成条件 | PCのテストパターンを実GamePadに表示し、GamePadのAとタッチをPCのイベントログで観察できる。Wii U本体なしで実施する。 |
| 実行の証跡 | `verification/node-tests.tap`。総合結果は`STATUS.md`と`ACCEPTANCE.md` |

## 最初に動かす

このフォルダをカレントディレクトリにする。Nodeは22系以上、Pythonは3.10以上を想定し、検証した正確な版は`STATUS.md`に記録している。Windowsで`python`がない場合は環境に応じて`py -3`を使う。Cテストには別途GCC/Clangが必要。

```sh
node --version
npm test
npm start
```

ブラウザはターミナルに表示された`http://127.0.0.1:4103/#token=...`を開く。起動コマンドは待機するため、追加テストは別ターミナルで実行する。停止はCtrl+C。

### 補助テスト

```sh
python tests/frame_test.py
python tools/frame_source.py --output .data/one-frame.rgb --frames 1
```

## 読む順番

`AGENTS.md` → `MVP_DESIGN.md` → `CODEX_TASKS.md` → `ACCEPTANCE.md`。`STATUS.md`は検証範囲、`SOURCES.md`は外部根拠、`DECISIONS.md`は採用理由を記録する。

## 共通の実行・セキュリティ条件

初期状態は`127.0.0.1`のみ。`npm start`がランダムなトークン入りURLを印字するので、そのURLを自分のブラウザで開く。`npm install`は不要。Node実装のランタイム外部依存は0件。ポート競合は`.env`のPORTで変更する。サーバー状態はメモリ上だけで、終了すると消える。

LAN公開が必要になるまでHOSTは変更しない。`.env.example`を`.env`へコピーし、`node --env-file=.env src/server.mjs`で起動できる。`LAB_TOKEN`は`node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`で生成する。16文字以上をサーバーが要求するが、実用ではこのランダム64桁を使う。トークン付きURL・`.env`・`native/config.h`・私的なログを公開しない。

同一オリジン、Bearer認証、本文64KiB上限、一定のリクエスト上限、静的ファイルのパス制限を実装している。OS全体を守るセキュリティ境界の保証ではない。複数利用者・Internet公開・本番運用は対象外。TLS_CERTとTLS_KEYを両方指定するとHTTPSで起動するが、証明書の作成/信頼設定は自動で行わない。スマホからの画面取得等には信頼できるHTTPSを前提とする。

実機ファーム更新、NAND/bootへの書込み、カーネル/ドライバー変更、ファイアウォール無効化、SD上書き、秘密情報の送信を自動実行しない。必要な場合は対象・差分・復旧方法を示して人間の承認を得る。
