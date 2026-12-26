# NEXUSWAVE 使用与安装手册

[English](MANUAL.md) | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | **简体中文** | [Português](MANUAL_por.md)

## 开始之前

* 本手册描述各仓库 `main` 分支在 0.0.2 版本之后的内容。**其中很多功能尚未包含在任何已发布版本中**：0.0.2 的软件包较旧（0.0.2 的服务器包无法用于安装脚本），因此需要从源代码构建。
* **在真实硬件上试验过的内容很少**：在测试台上，屏幕固件能启动并显示页面，服务器和 Studio 运行于 Raspberry Pi Compute Module 5；节点电路板和发射机均未试验。目前看到的无线电数据是模拟的。
* NEXUSWAVE 处理的是 MPX 基带信号，不产生也不放大射频。关键保护由物理方式或独立控制器实现，任何角色或命令都不能绕过。

## 目前可用的部分

| 组成部分 | 目前的功能 |
|---|---|
| NEXUSWAVE-SERVER | 保存节点、告警、命令和账户；HTTP API 与 WebSocket |
| NEXUSWAVE-STUDIO | 网页控制台：节点、告警、音频链、账户、更新、系统 |
| NEXUSWAVE-MONITORING | 根据节点读数产生告警的程序 |
| 节点固件（ESP32-P4-ETH） | 网络、串口设置和签名更新；各节点自身的功能尚未在电路板上运行（NODE-IP-MPX 计算音频链后直接丢弃结果） |
| NEXUSWAVE-HMI-LOCAL | 7 英寸屏幕显示状态和告警，启用后支持操作员操作；未在电路板上运行 |
| NEXUSWAVE-HMI-NETWORK | 通过网络连接的独立 10.1 英寸面板上提供相同功能；未在电路板上运行 |
| NEXUSWAVE-ANDROID | 手机应用：状态、告警、链路和需确认的命令；没有发布版本，需自行构建 |
| NEXUSWAVE-IOS | iPhone 应用，移植自手机应用：状态、告警、链路和需确认的命令；需自行构建，尚未在 iPhone 上试用 |
| NEXUSWAVE-WATCH-ANDROID | 状态、告警、链路和 RDS；可在确认后确认告警；没有发布版本，需从源码构建 |
| NEXUSWAVE-AUDIO-DSP | 函数库：MPX、RDS 和广播音频处理器；没有自己的界面 |

## 在一台电脑上试用

需要 git 和 Node.js 22 或更高版本。把 NEXUSWAVE-SERVER 和 NEXUSWAVE-STUDIO 并排克隆。

1. 用虚构的音频链数据启动服务器。两个令牌由你自定，各至少 24 个字符且互不相同。Linux 或 macOS：

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<你的管理员令牌> NEXUSWAVE_INGEST_TOKEN=<你的上报令牌> npm start
   ```

   在 Windows PowerShell 中先逐个设置变量（如 `$env:NEXUSWAVE_SIMULATE_CHAIN="1"`），再运行 `npm start`。服务器在 `http://127.0.0.1:18190` 响应，仅限本机。它从环境变量读取设置，全部设置列在 `.env.example` 中。

2. 在第二个终端启动 Studio，并打开 `http://127.0.0.1:5188`：

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. 要在列表中看到节点，克隆 NEXUSWAVE-TEST（Python 3.11 或更高版本），在 `NEXUSWAVE_INGEST_TOKEN` 中填同一个上报令牌，发送模拟心跳：

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## 安装到 Linux 机器

适用于长期开机、使用 systemd 的机器。仅在 GitHub Actions 的一次性机器上试验过，未在真实 arm64 硬件上试验。需要带 npm 的 Node.js 22 或更高版本、`openssl`、`tar`，并能访问 npm 仓库。

1. 从 `main` 构建两个软件包，版本号取自 `nexuswave.project.json`（此处为 0.0.2）：

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. 先查看安装脚本将做什么，此步不做任何更改：

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. 用同一行命令安装：去掉 `--plan`，并在前面加 `sudo`。由于软件包是你自己构建的，脚本会提示缺少 `SHA256SUMS`。

不加 `--lan` 时，Studio 只能在本机访问。安装脚本不修改防火墙：如有防火墙，请自行开放 TCP 18543。结束时会显示访问地址和所生成证书的 SHA-256 指纹；接受证书前请与浏览器显示的指纹核对。

程序位于 `/opt/nexuswave`，数据位于 `/var/lib/nexuswave`，设置位于 `/opt/nexuswave/etc`。服务名为 `nexuswave-server`、`nexuswave-web` 和 `nexuswave-maintenance`。查看运行情况：`journalctl -u nexuswave-server -u nexuswave-web`。卸载方法见服务器的 `docs/DEPLOY.md`。

## 账户与角色

没有默认账户。安装后的系统读取数据也需要登录。

1. 获取管理员令牌：`sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env`（在自己的电脑上试用时就是你设定的值）。
2. 在 Studio 中打开**账户**，在管理员令牌栏中填写令牌并创建首个账户，该账户必须是管理员。密码长度为 12 到 128 个字符。
3. 登录。每个人都可以用身份验证器应用开启**双重验证**（默认关闭），并须保存只显示一次的十个恢复码。

| 角色 | 读取 | 确认告警、发送命令 | 审计日志、系统面板、检查更新 | 账户、安装更新、备份 |
|---|---|---|---|---|
| 管理员 | 是 | 是 | 是 | 是 |
| 技术员 | 是 | 是 | 是 | 否 |
| 操作员 | 是 | 是 | 否 | 否 |
| 观察员 | 是 | 否 | 否 | 否 |

操作员可以发送除 `restart` 以外的所有命令：只有管理员或技术员可以重启节点。此外，服务器对同一地址每分钟最多应答 300 个请求（`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`，`0` 表示不限制）。

会话只保存在页面中：刷新页面即退出。管理员令牌一直有效，丢失密码或双重验证时可凭它重新进入。

## 使用 Studio

在页面顶部选择语言（八种），旁边是配色主题。

* **总览**：服务器知道的所有节点及其在线状态。
* **告警**：当前告警（最严重的在前）、处理建议和历史记录。
* **音频链**：各节点的电平、时钟漂移、收到与丢失的数据包、峰值限幅器和 RDS。标为模拟的数值并非实测。真实节点只能通过 MQTT 代理（`NEXUSWAVE_MQTT_URL`）出现在此视图中，而目前没有节点固件向它发布数据。
* **账户**、**更新**、**系统**以及**帮助与关于**。
* **RDS**：检查电台的 RDS 设置，保存为文件并可重新打开。已登录的操作员、技术员或管理员在选择节点并确认后，还可以通过服务器将设置发送到 RDS 节点；节点的应答显示在节点指令中。尚未在真实节点上试过发送；设置格式见 NEXUSWAVE-NODE-RDS 的 `docs/RDS.md`，副载波尚未在其芯片上生成。

在 Studio 中，已登录的管理员、技术员或操作员可以识别节点和停止发射机（重启仅向管理员和技术员提供）。Studio 从不启动发射机。

## 告警

服务器只保存发给它的告警，本身不做任何测量。**确认告警不会清除它**：在发出者表明告警结束之前一直有效。

告警由 NEXUSWAVE-MONITORING 产生：静音、电平、频偏、立体声导频、RDS 注入量、温度、缓冲区、丢包、时钟漂移和数据丢失。限值在其 `config/service.json` 中，是用于仿真的初始值，未与任何仪器比对。

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<你的上报令牌> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

它从标准输入读取数据（每行一条消息），加上 `--chain` 时还读取服务器的音频链。如果服务器要求读取令牌，还需设置 `NEXUSWAVE_READ_TOKEN`。`--dry-run` 只打印不发送。可用 NEXUSWAVE-NODE-MONITOR 的 `monitor_sim` 制造虚构故障（需要 CMake 和 C++17 编译器）：

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## 向节点发送命令

只能通过 API（`POST /api/v1/nodes/{node_id}/commands`），需要已登录账户或管理员令牌，并配置好 MQTT 代理。命令有 `identify`、`restart`、`transmitter.start` 和 `transmitter.stop`。`transmitter.start` 会开启射频，必须带 `"confirm": true`。服务器从不自行发送命令。

**目前没有节点固件接收命令**，因此对真实电路板发出的命令最终为 `timed_out`。这表示服务器不知道发生了什么，而不是什么都没发生。发射机控制节点的应答逻辑目前只是电脑上的软件，作用于模拟的上电顺序；启动还需要默认关闭的本地许可。

## 备份、更新与诊断

* **备份**（管理员）：账户和节点列表，用至少 12 个字符且不在任何地方保存的口令加密。告警、审计日志和 `server.env` 不在其中，请另行复制。恢复后所有人都会被退出。
* **更新**：来自 GitHub 发布版本或签名文件，两种方式默认**关闭**，需在 `server.env` 和 `maintenance.env` 中开启（见服务器的 `docs/UPDATES.md`）。没有机器上所设密钥有效签名的软件包会被拒绝；新版本无响应时会退回旧版本。
* **系统**（管理员或技术员）：运行状态、服务器日志，以及不含机密和地址的诊断文件（会列出节点名称）。只有设置了 `NEXUSWAVE_RESTART=1` 才显示重启按钮。

## 节点

五个节点（IP-MPX、RDS、AUDIO-PROCESSOR、MONITOR、TRANSMITTER-CONTROL）都有面向 **Waveshare ESP32-P4-ETH** 的固件，但均未在电路板上运行过。步骤见各仓库的 `docs/FLASHING.md`：从 `Firmware build (manual)` 工作流获取镜像，校验 `SHA256SUMS`，用 `esptool` 查明芯片版本，把 `-complete.bin` 镜像写到地址 0，以 115200 波特打开串口，输入 `help`、`set`、`status` 和 `reboot`。未设固定地址时使用 DHCP。网络更新默认关闭。

节点不会向服务器报到，因此不会出现在 Studio 中。NODE-IP-MPX 可以开启 RTP 音频输入（UDP 5004，默认关闭），但电路板不会输出任何音频或射频。

## 屏幕、手机和手表

* **屏幕**（Guition JC1060P470C）：通过未加密的 HTTP 从服务器读取音频链、节点和告警；未启用操作员操作时只读取数据。用 `Firmware check` 工作流构建并按 `docs/SCREEN.md` 操作；请先备份闪存。其设置（含 Wi-Fi 密码和令牌）以明文保存。安装后的服务器只在本机接受未加密 HTTP，因此按默认安装方式，网络上的屏幕无法访问它。 已登录的操作员在 15 分钟未触摸屏幕后会自动退出（可在屏幕上设置；0 表示从不），操作员角色不提供重启节点。
* **手机**（Android 8 或更高版本）：用 `./gradlew assembleDebug`（Android SDK 和 JDK 21）构建并安装 APK。填写 HTTPS 地址（端口 18543）和证书指纹后登录。显示链接、节点、告警、音频与 RDS 以及主备链路；有权限的角色可确认告警、下达命令、检查并安装更新和保存备份。只有在命令页面中允许并确认后才会启动发射。
* **手表**：用 `./gradlew -PnexuswaveWear :wear:assembleDebug` 构建并安装 APK。在核对证书指纹后通过 HTTPS（端口 18543）连接，可登录或接收手机发来的会话，显示节点、音频电平与 RDS、告警和链路；角色允许时可在确认后确认告警。不向节点或链路发送命令。尚未在手表上运行过。

## 更新器与工具

* **NEXUSWAVE-UPDATER** 在电脑上安装和更新各仓库（Python）。先运行一次 `build.bat` 或 `./build.sh`，再运行 `run-gui.vbs` 或 `./run.sh`；在终端中用 `run.bat --cli status`。只更新你指定的内容。
* **NEXUSWAVE-TOOLS**：执行 `python -m pip install .` 后，`python -m nexuswave_tools server` 可查看服务器是否响应以及哪些节点在线。

## 音频处理器

NEXUSWAVE-AUDIO-DSP 包含软件音频处理器：输入增益、自动增益控制、三频段压缩器和前瞻峰值限幅器，带电平表以及 `safe`（默认，仅限幅器）、`speech`、`music` 三个配置。NODE-AUDIO-PROCESSOR 在主用与备用音源选择之后使用它。目前只能在电脑程序中用虚构信号运行：电路板不处理任何音频。设置见 AUDIO-DSP 的 `docs/PROCESSOR.md`。

## 端口与常见问题

| 端口 | 用途 |
|---|---|
| 18190 | 服务器，未加密 HTTP，默认仅限本机 |
| 18543 | 已安装系统的 HTTPS（Studio 和 API） |
| 5188 | 开发模式下的 Studio |

| 现象 | 检查内容 |
|---|---|
| 服务器无法启动 | 某项设置值错误，或数据文件无法读取；最后几行输出会指出 |
| Studio 提示服务器无响应 | 服务器是否在运行、使用哪个端口 |
| Studio 要求令牌或登录 | 服务器读取时需要 |
| 尝试次数过多（429） | 等待一分钟 |
| 服务器拒绝监听网络 | 设置读取令牌；若接受开放读取，可设 `NEXUSWAVE_ALLOW_OPEN_READ=1` |
| 完全没有告警 | 没有程序发送告警：运行 NEXUSWAVE-MONITORING |
| 命令返回 `no_broker` | 设置 `NEXUSWAVE_MQTT_URL` |

没有 HTTPS 时，密码和令牌以明文传输。切勿把它们放进仓库。更多内容（英文）：[安装](INSTALL.md)、[端口与设置](CONFIGURATION.md)、[安全基线](SECURITY_BASELINE.md)。
