# NEXUSWAVE 利用・導入マニュアル

[English](MANUAL.md) | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | **日本語** | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## はじめに

* このマニュアルは、バージョン 0.0.2 より後の各リポジトリの `main` ブランチを説明します。**内容の多くは公開済みのリリースに含まれていません**。0.0.2 のパッケージは古く（サーバーの 0.0.2 パッケージはインストーラーで使えません）、ソースからビルドします。
* **実機で試した内容はわずかです**。ベンチでは画面のファームウェアが起動してページを表示し、サーバーと Studio は Raspberry Pi Compute Module 5 上で動作します。ノード基板と送信機は試していません。現時点で表示される無線データは模擬データです。
* NEXUSWAVE が扱うのは MPX ベースバンド信号です。RF の生成や増幅は行いません。重要な保護は物理的なもの、または独立した制御装置にあり、どの権限や命令もそれを無効にできません。

## 現在使えるもの

| 構成要素 | 現在できること |
|---|---|
| NEXUSWAVE-SERVER | ノード、アラーム、命令、アカウントを保持。HTTP API と WebSocket |
| NEXUSWAVE-STUDIO | Web コンソール: ノード、アラーム、オーディオチェーン、アカウント、更新、システム |
| NEXUSWAVE-MONITORING | ノードの測定値からアラームを出すプログラム |
| ノードのファームウェア（ESP32-P4-ETH） | ネットワーク、シリアルポートからの設定、署名付き更新。各ノード固有の機能は基板上で動いていません（NODE-IP-MPX はオーディオチェーンを計算して破棄します） |
| NEXUSWAVE-HMI-LOCAL | 7 インチ画面で状態とアラーム、有効にすれば操作者の操作も可能。基板では未実行 |
| NEXUSWAVE-HMI-NETWORK | 同じ内容をネットワーク接続の独立型 10.1 インチパネルで。基板では未実行 |
| NEXUSWAVE-ANDROID | スマートフォンアプリ: 状態、アラーム、チェーン、確認付きの命令。リリースはなくビルドが必要 |
| NEXUSWAVE-IOS | 電話アプリを移植した iPhone アプリ: 状態、アラーム、チェーン、確認付きの命令。ソースからビルドします。iPhone の実機では未確認です |
| NEXUSWAVE-WATCH-ANDROID | 状態、アラーム、チェーン、RDS を表示し、確認のうえでアラームを確認済みにします。リリースはなく、ソースからビルドします |
| NEXUSWAVE-AUDIO-DSP | ライブラリ: MPX、RDS、放送用オーディオプロセッサー。専用画面はありません |

## 1 台のパソコンで試す

git と Node.js 22 以降が必要です。NEXUSWAVE-SERVER と NEXUSWAVE-STUDIO を隣り合わせにクローンします。

1. 模擬のチェーンデータを使ってサーバーを起動します。2 つのトークンは、互いに異なる 24 文字以上の任意の文字列です。Linux または macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<管理者トークン> NEXUSWAVE_INGEST_TOKEN=<送信トークン> npm start
   ```

   Windows PowerShell では先に各変数を設定し（`$env:NEXUSWAVE_SIMULATE_CHAIN="1"` など）、その後 `npm start` を実行します。サーバーは `http://127.0.0.1:18190` で、このパソコンからのみ応答します。設定は環境変数から読み込み、一覧は `.env.example` にあります。

2. 2 つ目の端末で Studio を起動し、`http://127.0.0.1:5188` を開きます。

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. 一覧にノードを表示するには、NEXUSWAVE-TEST（Python 3.11 以降）をクローンし、同じ送信トークンを `NEXUSWAVE_INGEST_TOKEN` に設定して模擬ハートビートを送ります。

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Linux マシンへの導入

常時稼働する systemd 搭載マシン向けです。GitHub Actions の使い捨てマシンでは試しましたが、実際の arm64 ハードウェアでは試していません。npm 付きの Node.js 22 以降、`openssl`、`tar`、npm レジストリへの接続が必要です。

1. `main` から 2 つのパッケージを作ります。バージョンは `nexuswave.project.json` の値（ここでは 0.0.2）を使います。

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. インストーラーが行う内容を確認します。何も変更しません。

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. 同じ行から `--plan` を外し、先頭に `sudo` を付けて導入します。自分でパッケージを作ったため、`SHA256SUMS` がないという警告が出ます。

`--lan` を付けないと、Studio はそのマシン上でのみ応答します。インストーラーはファイアウォールを変更しません。使っている場合は TCP 18543 を自分で開けてください。最後にアドレスと、作成した証明書の SHA-256 フィンガープリントが表示されます。承認する前に、ブラウザーの表示と照合してください。

プログラムは `/opt/nexuswave`、データは `/var/lib/nexuswave`、設定は `/opt/nexuswave/etc` に置かれます。サービスは `nexuswave-server`、`nexuswave-web`、`nexuswave-maintenance` です。状況の確認は `journalctl -u nexuswave-server -u nexuswave-web`、削除方法はサーバーの `docs/DEPLOY.md` にあります。

## アカウントと権限

既定のアカウントはありません。導入した環境では、読み取りにもサインインが必要です。

1. 管理者トークンを確認します: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env`（自分のパソコンでは自分で決めた値です）。
2. Studio で **アカウント** を開き、管理者トークンの欄を使って最初のアカウントを作ります。これは管理者でなければなりません。パスワードは 12 文字以上 128 文字以下です。
3. サインインします。各利用者は認証アプリによる **二要素認証**（初期状態はオフ）を有効にできます。一度だけ表示される 10 個の復旧コードを保管してください。

| 権限 | 読み取り | アラーム確認、命令送信 | 監査ログ、システム画面、更新の確認 | アカウント、更新の導入、バックアップ |
|---|---|---|---|---|
| 管理者 | 可 | 可 | 可 | 可 |
| 技術者 | 可 | 可 | 可 | 不可 |
| オペレーター | 可 | 可 | 不可 | 不可 |
| 閲覧者 | 可 | 不可 | 不可 | 不可 |

オペレーターは `restart` 以外のすべての命令を送れます。ノードを再起動できるのは管理者と技術者だけです。また、サーバーが 1 つのアドレスに応答するリクエストは 1 分あたり最大 300 件です（`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`、`0` は無制限）。

セッションはページ内にのみ存在し、再読み込みするとサインアウトします。管理者トークンはその後も有効で、パスワードや二要素認証を失ったときの復帰手段です。

## Studio の使い方

言語（8 言語）は画面上部の配色テーマの横で選びます。

* **概要**: サーバーが把握しているすべてのノードと、そのオンライン状態。
* **アラーム**: 発生中のもの（重大な順）と対処方法、および履歴。
* **オーディオチェーン**: 各ノードのレベル、クロックのずれ、受信・損失パケット、ピークリミッター、RDS。「模擬」と表示された値は測定値ではありません。実際のノードがこの画面に現れるのは MQTT ブローカー（`NEXUSWAVE_MQTT_URL`）経由だけで、現在これに送信するノードファームウェアはありません。
* **アカウント**、**更新**、**システム**、**ヘルプと情報**。
* **RDS**：放送局のRDS設定を検査し、ファイルに保存して再び開けます。サインインした操作者、技術者、管理者は、ノードを選んで確認したうえで、サーバー経由でRDSノードへ送ることもできます。ノードの応答は「ノードへの指示」に表示されます。実際のノードでの送信は試していません。設定の形式はNEXUSWAVE-NODE-RDSの`docs/RDS.md`にあり、副搬送波はまだチップ上で生成していません。

Studio では、サインインした管理者、技術者、オペレーターがノードの識別と送信機の停止を行えます（再起動は管理者と技術者にのみ表示されます）。Studio が送信機を起動することはありません。

## アラーム

サーバーは送られてきたアラームを保持するだけで、自分では何も測定しません。**確認してもアラームは消えません**。発報した側が終了を通知するまで残ります。

NEXUSWAVE-MONITORING がアラームを出します: 無音、レベル、周波数偏移、ステレオパイロット、RDS 注入量、温度、バッファ、パケット損失、クロックのずれ、データ途絶。しきい値は同リポジトリの `config/service.json` にあります。シミュレーション用の初期値で、測定器との照合はしていません。

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<送信トークン> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

測定値は標準入力（1 行に 1 メッセージ）から読み、`--chain` を付けるとサーバーのオーディオチェーンからも読みます。読み取りトークンを要求するサーバーでは `NEXUSWAVE_READ_TOKEN` も設定します。`--dry-run` は表示だけを行います。模擬の異常は NEXUSWAVE-NODE-MONITOR の `monitor_sim` で作れます（CMake と C++17 コンパイラーが必要）。

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## ノードへの命令

API（`POST /api/v1/nodes/{node_id}/commands`）からのみ送れます。サインイン済みのアカウントか管理者トークン、および MQTT ブローカーの設定が必要です。命令は `identify`、`restart`、`transmitter.start`、`transmitter.stop` です。`transmitter.start` は RF をオンにするため `"confirm": true` が必須です。サーバーが自分から命令を送ることはありません。

**命令を受け取るノードファームウェアはまだありません**。そのため実際の基板では命令は `timed_out` になります。これは「サーバーは何が起きたか分からない」という意味で、「何も起きていない」という意味ではありません。送信機制御ノードの応答ロジックはパソコン上のソフトウェアとしてのみ存在し、模擬の電源投入手順を操作します。起動には、初期状態がオフのローカル許可も必要です。

## バックアップ、更新、診断

* **バックアップ**（管理者）: アカウントとノード一覧を、どこにも保存されない 12 文字以上のパスフレーズで暗号化します。アラーム、監査ログ、`server.env` は含まれないので別途コピーしてください。復元すると全員がサインアウトされます。
* **更新**: GitHub のリリース、または署名付きファイルから行います。どちらも `server.env` と `maintenance.env` で有効にするまで **オフ** です（サーバーの `docs/UPDATES.md`）。マシンに設定した鍵の有効な署名がないパッケージは拒否され、新しい版が応答しない場合は元に戻ります。
* **システム**（管理者または技術者）: 状態、サーバーログ、秘密情報とアドレスを含まない診断ファイル（ノード名は含まれます）。再起動ボタンは `NEXUSWAVE_RESTART=1` の場合のみ表示されます。

## ノード

5 つのノード（IP-MPX、RDS、AUDIO-PROCESSOR、MONITOR、TRANSMITTER-CONTROL）には **Waveshare ESP32-P4-ETH** 用のファームウェアがあります。いずれも基板上では実行していません。手順は各リポジトリの `docs/FLASHING.md` にあります: ワークフロー `Firmware build (manual)` からイメージを取得し、`SHA256SUMS` を確認し、`esptool` でチップのリビジョンを調べ、`-complete.bin` をアドレス 0 に書き込み、シリアルポートを 115200 ボーで開いて `help`、`set`、`status`、`reboot` を入力します。固定アドレスを設定しなければ DHCP を使います。ネットワーク経由の更新は初期状態でオフです。

ノードはサーバーに自分を通知しないため、Studio には表示されません。NODE-IP-MPX は RTP 音声入力（UDP 5004、初期状態はオフ）を開けますが、基板から音声や RF は出力されません。

## 画面、スマートフォン、時計

* **画面**（Guition JC1060P470C）: 暗号化なしの HTTP でサーバーからオーディオチェーン、ノード、アラームを読み取ります。操作者の操作を有効にしない限り、読み取るだけです。ワークフロー `Firmware check` でビルドし、`docs/SCREEN.md` に従ってください。先にフラッシュのコピーを保存してください。Wi-Fi パスワードとトークンを含む設定は暗号化されずに保存されます。導入したサーバーが暗号化なし HTTP を受け付けるのは自分のマシンからだけなので、導入したままではネットワーク上の画面から接続できません。 サインインした操作者は、15 分間画面に触れないとサインアウトされます（画面で設定、0 は無効）。オペレーター権限にはノードの再起動は表示されません。
* **スマートフォン**（Android 8 以降）: `./gradlew assembleDebug`（Android SDK と JDK 21）でビルドして APK を入れます。HTTPS アドレス（ポート 18543）と証明書のフィンガープリントを入力してサインインします。接続、ノード、アラーム、オーディオと RDS、主系・予備系チェーンを表示します。権限のある利用者はアラームの確認、命令、更新の確認とインストール、バックアップの保存ができます。送信は、命令ページで許可して確認した場合にのみ開始します。
* **時計**: `./gradlew -PnexuswaveWear :wear:assembleDebug` でビルドして APK をインストールします。証明書のフィンガープリントを比較したあと HTTPS（ポート 18543）で接続し、サインインするかスマートフォンから送られたセッションを使い、ノード、オーディオレベルと RDS、アラーム、チェーンを表示し、権限があれば確認のうえでアラームを確認済みにします。ノードやチェーンへの命令は送りません。実際の時計では動かしていません。

## アップデーターとツール

* **NEXUSWAVE-UPDATER** はパソコン上の各リポジトリを導入・更新します（Python）。`build.bat` または `./build.sh` を一度実行し、`run-gui.vbs` または `./run.sh` を起動します。端末では `run.bat --cli status`。指示したものだけを更新します。
* **NEXUSWAVE-TOOLS**: `python -m pip install .` の後、`python -m nexuswave_tools server` でサーバーの応答とオンラインのノードを確認できます。

## オーディオプロセッサー

NEXUSWAVE-AUDIO-DSP にはソフトウェアのオーディオプロセッサーがあります: 入力ゲイン、自動ゲイン制御、3 バンドコンプレッサー、先読みピークリミッター、各種メーター、プロファイル `safe`（既定、リミッターのみ）、`speech`、`music`。NODE-AUDIO-PROCESSOR は主系と予備系の音源を選んだ後にこれを適用します。現在はパソコン上のプログラムで模擬信号に対してのみ動き、基板は音声を処理しません。設定は AUDIO-DSP の `docs/PROCESSOR.md` を参照してください。

## ポートと困ったとき

| ポート | 用途 |
|---|---|
| 18190 | サーバー。暗号化なし HTTP。初期状態では自分のマシンのみ |
| 18543 | 導入環境の HTTPS（Studio と API） |
| 5188 | 開発時の Studio |

| 症状 | 確認すること |
|---|---|
| サーバーが起動しない | 値が誤った設定、または読めないデータファイル。最後の出力行に示されます |
| Studio に「サーバーが応答しない」と出る | サーバーが動いているか、どのポートか |
| Studio がトークンやサインインを求める | サーバーが読み取りに要求しています |
| 試行回数超過（429） | 1 分待つ |
| サーバーがネットワークで待ち受けない | 読み取りトークンを設定する。誰でも読めてよいなら `NEXUSWAVE_ALLOW_OPEN_READ=1` |
| アラームがまったく出ない | 送る側がいません。NEXUSWAVE-MONITORING を実行する |
| 命令の応答が `no_broker` | `NEXUSWAVE_MQTT_URL` を設定する |

HTTPS がないと、パスワードとトークンは暗号化されずに送られます。これらをリポジトリに入れないでください。詳細（英語）: [導入](INSTALL.md)、[ポートと設定](CONFIGURATION.md)、[セキュリティ基準](SECURITY_BASELINE.md)。
