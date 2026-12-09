# [APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案

* **攻击类型**：仿冒会议与深度伪造社工诱骗 / ClickFix 命令诱导与跨平台窃密远控
* **活跃时间与地区**：2025 年 6 月 – 2026 年 4 月（基础设施可追溯至 2025 年 9 月，峰值在 2026 年 3 月）· 覆盖北美、东亚、欧洲、中东与大洋洲 20+ 个国家（重点针对 Web3、加密货币与风险投资机构，覆盖 macOS 与 Windows）· 定量指标：Arctic Wolf 披露单起北美 Web3 机构入侵从点击链接到全链沦陷不足 5 分钟、潜伏持久化达 66 天；攻击者媒体服务器共留存 950+ 个素材文件（涉及 100 名具体个人，其中美国占 41%、新加坡 11%、英国 7%、中国香港 5%，80% 属加密/金融投资界，CEO 与创始人占 45%，高管合计占比 76%）；2025 年底至 2026 年 3 月注册超 80 个仿冒 Zoom/Teams 域名（单张自签名证书 `WIN-33SPJA5NN31` 关联 621 个 IP），2026 年 1–3 月单月监测事件分别达 116、101、121 起；Huntress 在单台 macOS 受害机恢复 8 个恶意载荷。
* **涉事软件与样本**：归因组织为朝鲜 Lazarus 下属分支 BlueNoroff（TA444 / APT38 / Sapphire Sleet / Stardust Chollima / CageyChameleon / Nickel Gladstone / SnatchCrypto 行动）；仿冒会议域与 C2 包括 `support[.]us05web-zoom[.]biz`、`uu03webzoom[.]us`、`uu01webzoom[.]us`、`zoom[.]ue01web[.]us`、`zoom[.]un01web[.]us`、`pd[.]uc05web[.]us`、`web01zoom[.]com`、`teams[.]livesmeet[.]us`、`teams[.]livesmeets[.]us`、`teams-live[.]org`、`teams-live[.]us`、`ms-live[.]com`、`gmeet[.]cam`、`smart-meeting[.]online`、`thriddata[.]com`、`safeupload[.]online`、`metamask[.]awaitingfor[.]site`、`productnews[.]online`、`firstfromsep[.]online`、`safefor[.]xyz`、`readysafe[.]xyz`、`check02id[.]com:7365`、`83[.]136[.]208[.]246:6783`、`83[.]136[.]209[.]22:8444`、`104[.]145[.]210[.]107:8444`（多托管于 AS400897 Petrosky Cloud LLC）及 Telegram Bot 接口（`@window_manager_bot`）；恶意载荷家族包括 macOS 链 `zoom_sdk_support.scpt`、`Telegram 2`（Nim 持久化）、`Root Troy V4` / `remoted`（Go 后门）、`InjectWithDyld` / `a`（C++ 注入加载器）、`cloudkit` / `baseApp`（Swift 宿主程序）、`payload` / `trojan1.nim`（Nim 远控）、`XScreen` / `keyboardd`（Obj-C 键击/截屏/剪贴板窃密）、`CryptoBot` / `airmond`（Go 钱包窃密）、`NetChk`，以及 Windows 链 `chromechip.log`（无文件 PowerShell 后门，关联 DownTroy 框架）、`chrome-debug-data001.log`、`Chrome Update - Certificated.lnk`、Donut Shellcode 与 Chromium 凭据窃密器、`comBypassUacDLL.x64.dll`；核心 SHA-256：`1ddef717bf82e61bf79b24570ab68bf899f420a62ebd4715c2ae0c036da5ce05`（`zoom_sdk_support.scpt`）、`14e9bb6df4906691fc7754cf7906c3470a54475c663bd2514446afad41fa1527`（`Telegram 2`）、`ad01beb19f5b8c7155ee5415781761d4c7d85a31bb90b618c3f5d9f737f2d320`（`remoted`）、`4cd5df82e1d4f93361e71624730fbd1dd2f8ccaec7fc7cbdfa87497fb5cb438c`（`a`）、`ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff`（`airmond`）、`432c720a9ada40785d77cd7e5798de8d43793f6da31c5e7b3b22ee0a451bb249`（`keyboardd`）、`2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d`（`cloudkit`）、`080a52b99d997e1ac60bd096a626b4d7c9253f0c7b7c4fc8523c9d47a71122af`（`payload`）、`17158cd6490a2b3c672d087f3d69107643d6a6f7c67345461b10ae18f27e28d1`（x86 Shellcode）、`db446f0e1d18b43805bfefe1af934ae4b0879e376904635cc7e14eae2d7fc682`（Chromium 窃密 PE64）、`dd1c72823f933952619cbb86aaeaea43057a259e9a0c9e3b11c82225ec3faaa1`（`comBypassUacDLL.x64.dll`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被窃账号触达、超长周期约会铺垫与日历篡改

* **行为序列与强迫交互**：
  1. **劫持高信任身份发起 Telegram 私信**：攻击者利用先前攻破的行业高管、投资人或受害者本人 Telegram 账号（Arctic Wolf 证实已有受害者在 LinkedIn 公开揭露自身 Telegram 账号被盗并被用于向人脉发送“叙旧”邀约），联系目标加密货币基金会或 Web3 机构员工。
  2. **Calendly 预约与长线沉潜**：攻击者发送真实 Calendly 预约链接安排数周甚至五个月后的线上会议（如 Arctic Wolf 案例中提前五个月预约至 2026-01-23 17:00 UTC，Huntress 案例亦在数周前发送邀请），借超长等待周期麻痹警惕心。
  3. **篡改 `.ics` / Google Meet 会议链接**：受害者确认预约生成日历邀请后，攻击者暗中将原定 Google Meet 会议描述内的链接替换为高度仿冒的域名（如 `uu03webzoom[.]us/j/8969791763?pwd=...` 或跳转至 `support[.]us05web-zoom[.]biz`）。Arctic Wolf 遥测显示目标用户在 4 分钟内连续点击该链接 3 次。
* **真实诱骗原话 / 界面文案**：

> **【Calendly 生成的 `.ics` 日历邀请伪装文本（Huntress）】**
> * `"Location: This is a Google Meet web conference. You can join this meeting from your computer, tablet, or smartphone."`（会议地点：这是一场 Google Meet 网络会议。您可以通过电脑、平板或智能手机加入此次会议。）
>
> **【原文转述话术（Huntress / Arctic Wolf）】**
> * 攻击者冒充金融科技法律主管或行业熟人，通过 Telegram 发送 Calendly 链接邀约 30 分钟线上沟通；其中一名曾被劫持账号的受害者在披露截图中显示，施害方以其本人名义在 Telegram 联系新目标并发送 Calendly 链接提议“叙旧会面”。

![阶段 1 实景（报告原图）：Calendly 生成的伪装 Google Meet 日历邀请 .ics 文件内容](../assets/report_screenshots/p4_cf/www-huntress-com-a5cedef4b0_bfc6d3b3.png)

---

#### 阶段 2：全真仿冒会议室、“深度伪造+窃取实拍”混编演戏与实时偷拍

* **行为序列与强迫交互**：
  1. **前端无后端独立会议室渲染**：点击仿冒链接后，浏览器加载约 900KB 的自包含 HTML/JS 单页应用，界面按真实 Zoom 或 Microsoft Teams 大厅 1:1 复刻（并从官网 CDN 拉取加载动画），先让用户输入姓名并点击“Join”。
  2. **双路 `getUserMedia` 劫持摄像头实时偷录**：页面以“入会检测”为由请求摄像头与麦克风权限；同意后，后台独立 `getUserMedia` 流立即以 1 秒 `video/webm` 分片（Zoom/Teams HTTP POST 至 `/upload` 或 `thriddata[.]com/upload`）或 10 秒 `1280×720` 带音频 `video/mp4` 分片（Teams WSS 信道）将受害者实时画面回传攻击者服务器。
  3. **三类虚假参会者营造“熟人局”假象**：页面按目标人脉关系从服务器读取预先准备的三类参会画面循环播放，并每 3–5 秒切换“当前发言者（active speaker）”绿框：
     * **窃取的真实录像**：来自前序受害者的 `getUserMedia` 摄像头录像（部分经 Clipchamp 剪辑）；
     * **AI 静态头像**：经 ChatGPT/GPT-4o 生成、带有 C2PA 签名清单的 `1024×1024` PNG 头像（充当关闭摄像头的参会框）；
     * **深度伪造合成视频**：将 AI 生成的人脸贴合至运营商人员在 Windows 虚拟机内使用 Game DVR 录制的点头、微笑等会议动作上，在 Adobe Premiere Pro 2021（`target.prproj`）合成。
  4. **制造麦克风静音假故障**：受害者入会后发现自身麦克风无法出声，画面中的“熟人/公司高管”随即示意其需更新 Zoom SDK 或安装会议扩展方可恢复通话。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Huntress）】**
> * 在 Huntress 处置的加密基金会事件中，受害者进入多人 Zoom 会议并看到多名疑似公司高级领导层与外部联系人的深度伪造画面；当受害者发现麦克风无法使用时，画面中的“高管”告知其需要下载一个 Zoom 扩展程序以解决故障。

---

#### 阶段 3：SDK 过期故障弹窗、ClickFix 剪贴板劫持与终端强迫交互

* **行为序列与强迫交互**：
  1. **8 秒延迟触发“SDK 已弃用”遮罩**：受害者进入假会议 8 秒后，页面弹出持久化遮罩提示 `SDK is deprecated` 并附 `Update Now` 按钮，同时依据 `navigator.userAgent` 分平台投递载荷：
     * **macOS 路径（Huntress 案）**：经 Telegram 发送链接 `support[.]us05web-zoom[.]biz/troubleshoot-issue-727318`（或页面直接下载），诱导运行 AppleScript 文件 `zoom_sdk_support.scpt`。脚本顶部利用大段注释展示“Zoom SDK 过期需点击运行按钮更新”引导语，打开官方 SDK 文档作掩护后在 10,500+ 空行之后静默拉取二阶段脚本；二阶段脚本关闭 bash 历史记录、按需静默安装 Rosetta 2（以运行 x86_64 载荷），并循环通过 `sudo` 弹窗逼迫输入开机密码直至校验通过。
     * **Windows 路径（Arctic Wolf 案）**：弹窗展示看似无害的 Zoom SDK 诊断环境变量配置命令（包含 `ZOOM_API_KEY`、`pnputil` 枚举音频设备、打开官方 Zoom SDK 文档页），诱导受害者点击 `Copy` 或 `Ctrl+C` 并粘贴到“运行”框（`Win+R`）或终端/PowerShell 执行；点击复制瞬间网页劫持剪贴板，在诊断命令中隐蔽混入隐藏执行的 PowerShell 远控拉取器。
     * **Linux 路径（Teams 变体）**：直接嵌入远程脚本管道下载命令诱导执行。
* **真实诱骗原话 / 界面文案**：

> **【假会议页面遮罩与 `zoom_sdk_support.scpt` 引导文案（Arctic Wolf / Huntress）】**
> * `"SDK is deprecated"` / `"Update Now"`（SDK 已过期 / 立即更新）
> * `"Update Zoom SDKs to newer versions"`（将 Zoom SDK 更新至最新版本）
> * `"Your current Zoom SDK version is deprecated. Zoom SDK allows developers to integrate Zoom's video conferencing applications for enhanced communication and collaboration. To ensure optimal performance, security, and access to new features, please update to the latest version by pressing the start button."`（您当前的 Zoom SDK 版本已弃用。Zoom SDK 允许开发者集成 Zoom 视频会议应用以增强沟通协作。为确保最佳性能、安全性及获取新功能，请点击播放/开始按钮更新至最新版本。）
>
> **【Windows ClickFix 假诊断环境变量诱饵文案（Arctic Wolf）】**
> * `set ZOOM_API_KEY="BOtlweWKewotkWQKEWODNXCSK"` / `set ZOOM_SDK_UTILITY="normal"` / `set ZOOM_SDK_LEVEL="High"` / `set ZOOM_LANGUAGE="en-US"`（伪装成普通会议 SDK 诊断变量设置与音频设备枚举指令，实则在末尾悄然夹带远程加载指令）

![阶段 3 实景（报告原图）：恶意 AppleScript 脚本 zoom_sdk_support.scpt 伪装 Zoom SDK 更新提示与空行隐藏加载结构](../assets/report_screenshots/p4_cf/www-huntress-com-a5cedef4b0_3a7f04de.png)

---

#### 阶段 4：假更新收尾、五分钟极速多维窃密与长效潜伏反哺

* **行为序列与强迫交互**：
  1. **假更新完成弹窗闭环安抚**：Windows 链路落地执行 `chromechip.log` 无文件 PowerShell 载荷后，主动弹出标准 Windows 消息框 `"Zoom was updated successfully."`（标题 `"Zoom Update Complete"`），消除受害者疑虑。
  2. **Windows 2 分钟自动化全盘收割与 66 天驻留（Arctic Wolf 案）**：
     * **C2 心跳与环境指纹**：无文件载荷 `chromechip.log` 以 5 秒周期向 `83[.]136[.]208[.]246:6783` 上报主机名、系统版本、进程列表及虚拟机检测结果；
     * **Telegram 会话接管**：优先打包复制桌面版及微软商店版 Telegram `tdata` 目录与解密密钥文件 `key_datas` 至 `%TEMP%\tel_<username>.zip` 外传，直接用于接管受害者账号向其商业人脉发起下一轮钓鱼；
     * **Chromium 内存注入突破应用绑定加密**：先直接打包浏览器文件，35 秒后通过运行时编译 C# 注入器将 Donut Shellcode 与 PE64 窃密器注入 `chrome.exe` / `msedge.exe` / `brave.exe` 网络服务进程（`network.mojom`），借 COM `IElevator` 接口绕过 Chrome 127+ 应用绑定加密（App-Bound Encryption）解密全部密码与 Cookie，同时生成扩展指纹 `fingerprint.json` 重点锁定加密钱包扩展；
     * **COM 提权、屏幕窃视与持久化**：在用户启动目录写入伪装成 Chrome 图标的 `Chrome Update - Certificated.lnk` 启动 `%USERPROFILE%\chrome-debug-data001.log` 实现 66 天驻留；入侵第 4 天下发 `comBypassUacDLL.x64.dll` 借 COM 提权命名对象绕过 UAC；约 1 个月后（2026-02-25）新增无落盘内存 JPEG 截屏模块直传 Telegram Bot 接口，配合前序窃取的摄像头录像持续反哺后续社工骗局。
  3. **macOS 8 组件协同驻留与加密货币窃密（Huntress 案）**：通过 `LaunchDaemon`（`/Library/LaunchDaemons/com.telegram2.update.agent.plist`）每小时唤醒 Nim 植入物 `Telegram 2` 启动 Go 后门 `Root Troy V4`（`remoted`）；仅在检测到屏幕休眠时通过 `osascript`/`zsh` 分发任务，部署 C++ 注入器 `InjectWithDyld`（`a`）向合规 Swift 宿主 `cloudkit` 注入 Nim 交互后门 `trojan1.nim`，同时运行 Objective-C 全能窃密器 `XScreen`（`keyboardd`，监听前台窗口键击、剪贴板与屏幕截图）与 Go 加密钱包窃密器 `CryptoBot`（`airmond`，专门针对 MetaMask、Phantom、Rabby、OKX、Trust、Keplr、Sui、Ton 等 23 款加密货币钱包插件提取地址与凭据）。
* **真实诱骗原话 / 界面文案**：

> **【Windows 二阶段假更新完成安抚弹窗（Arctic Wolf）】**
> * `"Zoom was updated successfully."` / `"Zoom Update Complete"`（Zoom 已成功更新。 / Zoom 更新完成）

![阶段 4 实景（报告原图）：Huntress 剖析的 BlueNoroff macOS 8 组件完整攻击链路架构图](../assets/report_screenshots/p4_cf/www-huntress-com-a5cedef4b0_561dfa5b.png)

---

### 真实样本静态逆向与代码对抗特征

* **Windows 无文件与加密对抗（Arctic Wolf / DownTroy 分支）**：
  * **统一轻量混淆层**：Stage 2 下载器、Stage 3 主后门 `chromechip.log` 与启动引导文件 `chrome-debug-data001.log` 均采用一致的 Base64 结合单字节 `0x43` 异或解码结构，配合 `.log` 伪装后缀与隐藏窗口参数执行。
  * **运行时编译与无权限加密绕过**：浏览器窃密加载器利用 PowerShell `Add-Type` 调用 `csc.exe` 在内存即时编译 C# 委托解析句柄，向带有 `network.mojom` 命令行特征的浏览器网络进程注入 Donut Shellcode（`17158cd6...`），进而加载自包含 SQLite 与 ChaCha20 引擎的 PE64 窃密器（`db446f0e...`）；后者无需 `SYSTEM` 权限即通过 `CoCreateInstance(..., CLSCTX_LOCAL_SERVER)` 调用浏览器 `IElevator` COM 服务解密 `Local State` 中的 `app_bound_encrypted_key`，再结合 `BCryptDecrypt`（AES-256-GCM）与 `?nolock=1` 只读查询 `Login Data` 规避文件锁告警。
  * **内联提权与运维失误痕迹**：提权模块以 PBKDF2-HMAC-SHA256（100,000 次迭代）派生密钥在内存解密包含 `.vtt` 节区的反射 DLL（`comBypassUacDLL.x64.dll`），借助 `Elevation:Administrator!new` COM 提权命名对象完成提权。此外，脚本清理逻辑存在语法拼写缺陷（如 `$ppath-Force` 漏写空格、压缩包删除语句被注释），在 `%TEMP%` 遗留明文应用清单与取证线索。
* **macOS 跨语言工具链与进程注入特征（Huntress）**：
  * **AppleScript 视觉隐蔽与历史抹除**：`zoom_sdk_support.scpt` 先以合法 `open -g` 调用官方 Zoom SDK 页面分散注意力，在逾 10,500 个空行之后执行远程加载与脚本求值；后续阶段清除 shell 历史记录文件隐藏操作痕迹。
  * **macOS 内存注入与防沙箱/反取证**：`InjectWithDyld`（`a`）在二进制签名中携带 `com.apple.security.cs.debugger` 与 `com.apple.security.get-task-allow` 调试授权，使用 PBKDF 与改进型 AES-CFB（`./cloudkit` + 口令）解密双载荷后，创建休眠状态的 Swift 宿主进程 `cloudkit`，调用 `task_for_pid` 获取 Mach 任务端口并通过 `mach_vm_protect` 调整段权限后写入 Nim 载荷 `trojan1.nim` 恢复执行；任务完成后还支持 `--d` 参数触发 `ZeroWrite` 以全零覆写当前目录清场。`remoted` 则通过 `system_profiler SPDisplaysDataType` 查询 `Online` 状态仅在显示器休眠期执行载荷，并采用硬编码 32 字节 RC4 密钥加密 `.cfg`/`.version` 配置。
* **防御与检测要点（原则性缓解）**：
  * **会议与日历流程隔离**：严禁仅凭 Telegram 私信或日历邀请切换非官方域名的视频会议链接；建立对会议平台域名仿冒及 `.ics` 中链接目的地与声明平台（Google Meet vs Zoom/Teams）不一致的邮件/日历网关审计；向员工明确**任何正规视频会议软件均不会要求用户在终端粘贴命令行或下载 `.scpt` 修复音视频故障**。
  * **终端与浏览器行为阻断**：启用 PowerShell 脚本块日志监控 `csc.exe` 子进程派生及跨进程注入浏览器网络服务进程行为；限制非受信任站点调用浏览器 `getUserMedia` 与剪贴板API；定期排查用户启动目录异常 `.lnk`、macOS `/Library/LaunchDaemons` 临时签名组件、Telegram `tdata` 异常访问及未授权调用浏览器 `IElevator` COM 接口的非浏览器进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress: Inside the BlueNoroff Web3 macOS Intrusion Analysis (2025-06-18)](https://www.huntress.com/blog/inside-bluenoroff-web3-intrusion-analysis)
  * [Arctic Wolf Labs: BlueNoroff Uses ClickFix & AI-Generated Fake Zoom Meetings (2026-04-27)](https://arcticwolf.com/resources/blog/bluenoroff-uses-clickfix-fileless-powershell-and-ai-generated-zoom-meetings-to-target-web3-sector)
