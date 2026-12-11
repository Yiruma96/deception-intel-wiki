# [事件] ClickFix 假Google Meet与Zoom麦克风音频故障修复命令窃密

* **攻击类型**：ClickFix 命令诱导 · 高仿视频会议界面、音视频驱动故障弹窗及多平台商业化窃密载荷分发
* **活跃时间与地区**：2024 年 8 月起持续活跃，2025 年末至 2026 年 7 月大规模演进 · 全球范围（重点波及 Web3、DeFi、NFT 持有者、区块链游戏玩家及 Google Workspace 企业用户，观测到波兰、美国等地受害遥测） · 定量指标：Sekoia 披露至少 **7** 个仿冒 Google Meet 域名、**24** 个仿冒 Zoom 域名与 **20** 个 macOS AMOS 分发域名；Malwarebytes 追踪到关联 **SyncTDS / TrafficTDS**（超 **20** 个面板域名），其中 ResiLoader 借助 BYOVD 终止超 **140** 个安全防护进程；关联本地 HTML 实样体积 `111,556` 字节（`2,561` 行）。
* **涉事软件与样本**：
  * **归因团伙与分发套件**：俄语引流团伙 **Slavic Nation Empire（SNE / Slavice Nation Land）**（**Marko Polo** 下属子队，核心成员 `sparkhash`、`Alexmen`、`web3huntereth`，StealC 僵尸网络 `sneprivate24`）与 **Scamquerteo Team**（**CryptoLove** 下属子队）；2026 年波次关联 **IClickFix**、**SyncTDS** 与 **TrafficTDS** 跨端分发套件
  * **伪装平台与载体**：Google Meet（`meet[.]google[.]us-join[.]com`、`meet[.]googie[.]com-join[.]us`、`meet[.]google[.]com-join[.]us`、`meet[.]google[.]web-join[.]com`、`meet[.]google[.]webjoining[.]com`、`meet[.]google[.]cdm-join[.]us`、`meet[.]google[.]us07host[.]com` 及本地实样 `call.html`）、Zoom（`us01web-zoom[.]us` 至 `us555web-zoom[.]us`、`us18web-zoom[.]us`、`webroom-zoom[.]us`）、同基础设施复用的 Google reCAPTCHA / 设备主令牌授权页、Cloudflare Turnstile、My QR Generator 及木马化 Electron 应用 **Franz**（`libEGL.zip`）
  * **恶意家族**：Windows 端为 **HijackLoader** 加壳的 **StealC** 与 **Rhadamanthys**，以及 **ResiLoader**（.NET NativeAOT `msys-crypto-3.dll` + `pcdhost.sys`）、**Deno Loader**、**Amatera Stealer**、**Remus Stealer**、**NetSupport RAT**、**CastleLoader**、**Rust Stealer**；macOS 端为 **AMOS Stealer**（`Launcher_v1.94.dmg`）
  * **C2 与相关基础设施**：`77.221.157[.]170`（`:3004/server.js`、MongoDB 与 Telegram 机器人 `#SNE | GMEET OTSTUK`）、`googiedrivers[.]com`（`/fix-error`）、`webapizmland[.]com`（`/api/cmdruned`）、`carolinejuskus[.]com`（`/kusaka.php?call=launcher`）、StealC C2（`95.182.97[.]58`、`146.19.248[.]120`）、Rhadamanthys C2（`91.103.140[.]200:9078`）、AMOS C2（`85.209.11[.]155/joinsystem`）、`151.240.151[.]126`（Dedik Services Limited ASN `/api/driver-clipboard.php`）、Cloudflare R2 桶、实样主机 `hxxps://driver-issues[.]com` 及 Google Sites 排障页 `sites[.]google[.]com/view/audio-driver-fix/audio-issue-troubleshooting`
  * **样本哈希（SHA-256 / MD5）**：本地实样 `call.html` SHA-256 `293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4`；Sekoia 披露 SHA-256 `92a8cc4e385f170db300de8d423686eeeec72a32475a9356d967bee9e3453138`（`fix-error` HTA）、`a834be6d2bec10f39019606451b507742b7e87ac8d19dc0643ae58df183f773c`（`stealc.exe`）、`2853a61188b4446be57543858adcc704e8534326d4d84ac44a60743b1a44cbfe`（`ram.exe`）、`94379fa0a97cc2ecd8d5514d0b46c65b0d46ff9bb8d5a4a29cf55a473da550d5`（`Launcher_v1.94.dmg`）；Malwarebytes MD5 `72907d0ca3258365838626f6a8d993a6`（ResiLoader）、`0234E3188F2883A438B3F2BEAB7A78B2`（StealC）、`6a9ac6b3fff7b695dbd4df6ff7f6c516`（Remus）、`206ce339febca0c3bcc850f42595fc63`（Amatera）、`eee416efcb1e33f220cdb4b05496a07a`（NetSupport）、`b8d53740024d126cb55f83854335a4ab`（Rust Stealer）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒会议邀请链接精准引流与高拟真会前准备

* **行为序列与强迫交互**：
  1. **地下推广网络分发会议链接**：SNE 与 Scamquerteo 下属推广员（traffers）通过 Telegram bot 一键生成高仿 Google Meet（仿造经典三段式房间号如 `/wmq-qcdn-orj`）或 Zoom 会议 URL，精准投递给 Web3/DeFi 团队与企业 Workspace 用户；2026 年演进波次进一步依托过期重注域名、`.pages.dev` 与 SyncTDS/TrafficTDS 分发。
  2. **加载全真会前等待体验（293addd9 实样核验）**：受害者访问伪造会议页面后，站点展示官方字体与徽标，主动申请麦克风、摄像头与桌面通知权限，并要求输入参会姓名点击加入；随即通过 2 秒准备页与 4 秒等候室过渡至看似正常的会议主界面。
* **真实诱骗原话 / 界面文案**：

> **【会前权限申请与等候室界面文案（293addd9 实样核验）】**
> * `"Allow microphone and camera"`（英语：“允许使用麦克风和摄像头”）
> * `"Receive desktop notifications from Meet"` / `"Allowing notifications lets Meet alert you about incoming calls and updates that occur while you're in another tab"`（英语：“接收 Meet 桌面通知” / “允许通知可让 Meet 在您切换至其他标签页时提醒来电与更新”）
> * `"What's your name?"` / `"Ask to join"`（英语：“您叫什么名字？” / “请求加入”）
> * `"Getting ready..."` / `"Please wait until a meeting host brings you into the call."`（英语：“正在准备……” / “请等待会议主持人将您拉入通话。”）

![阶段 1 实景（报告原图）：Sekoia 统计的 ClickFix 野生战役演进时间线（含 2024 年 8 月仿冒 Google Meet 集群）](../assets/report_screenshots/p4_cf/www-sekoia-com-5a467647d9_e72551b4.png)

#### 阶段 2：人为断流制造麦克风/耳机与驱动异常假象

* **行为序列与强迫交互**：
  1. **主动中断媒体轨道制造故障**：在标准会议加载流程中，假 Meet 页面故意显示「未检测到摄像头（No camera found）」，本地实样更在用户点击入会后显式停止全部已获取的音视频轨道，并在底栏麦克风与摄像头图标上叠加醒目的 `!` 警示角标。
  2. **弹出故障提示框阻断通话**：页面中央随即弹出故障模态框，谎称检测到麦克风与耳机/驱动问题导致无法接入会议，引导受害者点击 `Fix It` 或驱动更新链接以恢复通话。
* **真实诱骗原话 / 界面文案**：

> **【Sekoia 披露假 Google Meet 首次故障弹窗文案（图 3）】**
> * `"Problems detected"`（英语：“检测到问题”）
> * `"Problems have been detected with your microphone and headset. Click Fix it button and follow steps."`（英语：“检测到您的麦克风和耳机存在问题。请点击 Fix it 按钮并按步骤操作。”）
>
> **【本地实样 293addd9 驱动异常模态框标题】**
> * `"Meet is unable to access your camera or your microphone"` / `"Follow the guide below to update your audio & video drivers"`（英语：“Meet 无法访问您的摄像头或麦克风” / “请按照下方指南更新您的音频和视频驱动程序”）

#### 阶段 3：点击 `Fix It` 劫持剪贴板并诱导 `Win+R` / 终端粘贴执行

* **行为序列与强迫交互**：
  1. **按操作系统动态下发命令**：受害者点击 `Fix It` 或带 `!` 的音视频按钮时，页面前端（或 2026 年波次后端接口 `/api/driver-clipboard.php`）静默向系统剪贴板写入与受害者终端匹配的远程下载执行指令，同时后台借助 `server.js` 等脚本向攻击者 Telegram 机器人上报访问与下载遥测。
  2. **跨平台诱导脱离浏览器执行**：
     * **Windows 路径**：弹窗切换为按键指引，诱导用户按下 `Windows + R` 调出「运行」框、`Ctrl + V` 粘贴剪贴板指令并按 `Enter`（2024 年版本调用系统脚本宿主请求 `googiedrivers[.]com/fix-error`；2026 年版本转向 PowerShell 内存拉取；本地实样 `call.html` 则指向 `driver-issues[.]com`，并附带托管于合法 `sites[.]google[.]com` 的排障指南链接打消用户疑虑）。
     * **macOS 路径**：点击 `Try Fix` 后经两段式 `/kusaka.php?call=launcher` 重定向触发下载 `Launcher_v1.94.dmg`，2026 年变体则按提示要求 macOS 用户在终端粘贴 `curl` 转 `zsh` 的编码命令行。
* **真实诱骗原话 / 界面文案**：

> **【Sekoia 披露假 Google Meet 二次按键指引弹窗（图 3）】**
> * `"Problems detected"` / `"Press the key [Win] and then CTRL + V, then press Enter."` / `"Try Fix"` / `"Try again"`（英语：“检测到问题” / “请按下 [Win] 键，再按 CTRL + V，然后按 Enter。” / “尝试修复” / “重试”）
>
> **【本地实样 293addd9 详细四步引导与背书链接文案】**
> * `"1. Press Windows + R to open the Run dialog"`（英语：“1. 按 Windows + R 打开‘运行’对话框”）
> * `"2. Press Ctrl + V to paste the fix command"`（英语：“2. 按 Ctrl + V 粘贴修复命令”）
> * `"3. Press Enter and allow any prompts"`（英语：“3. 按 Enter 并允许所有提示框”）
> * `"4. Restart your browser and rejoin the meeting"`（英语：“4. 重启浏览器并重新加入会议”）
> * `"Detailed Guide on how to fix known issues"`（英语：“关于如何修复已知问题的详细指南”）

![阶段 3 实景（报告原图）：仿冒 Google Meet 页面弹出麦克风与耳机故障提示并分步诱导 Win+R 粘贴执行](../assets/report_screenshots/p4_cf/www-sekoia-com-5a467647d9_546a1b72.png)

#### 阶段 4：多载荷落地、安全防护绕过与跨平台凭据收割

* **行为序列与强迫交互**：
  1. **Sekoia 2024 链路收割**：Windows 端通过 HTA 内嵌混淆 VBScript 终止父进程后利用 `bitsadmin` 拉取受 **HijackLoader** 保护的 `stealc.exe`（StealC）与 `ram.exe`（Rhadamanthys），同时查询公网 IP 回传执行状态至 `webapizmland[.]com`；macOS 端通过 `Launcher_v1.94.dmg` 部署 **AMOS Stealer**，分别向对应 C2 回传浏览器凭证与加密资产数据。
  2. **Malwarebytes 2026 链路扩张**：运行框执行的 PowerShell 将二阶段脚本落地至临时目录并创建 `C:\ProgramData\Zooms` 目录从 Cloudflare R2 桶或直连 IP 下载后续载荷。若投递木马化 Electron 应用 **Franz**，其内嵌 JS 从 C2 获取恶意组件触发 `ssh-add.exe` DLL 劫持加载 **ResiLoader**——后者解密并释放自带驱动 `pcdhost.sys` 强行终止超 140 个杀毒与 EDR 进程、利用 COM 接口提权绕过 UAC、写入注册表自启，最终注入系统进程释放 StealC 窃密器；同源设施亦分发 Deno 加载器、Amatera、Remus、NetSupport RAT、CastleLoader 与 Rust Stealer。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高拟真会议交互伪装（本地实样 `293addd9` 核验）**：单页 HTML 完整复刻参会人员网格、聊天抽屉与 Google STUN/WebSocket 信令配置，却在进入会议状态后刻意释放并停止本地媒体流以合理化「无法访问音视频设备」弹窗；`showDecoy()` 同时实现现代剪贴板 API 与隐藏 `<textarea>` 双重注入机制，并借助 `sites[.]google[.]com` 页面作合法性背书。
* **模块化套件与跨端防分析机制（Sekoia & Malwarebytes 剖析）**：
  * **套件化运维**：前端呈现由 `CustomCaptcha`、`SECURITY GATEWAY`（含 `GatewayRuntime`、`RemoteVault`、`Clipboard` 等组件）及 `IClickFix`/`TrafficTDS` 统一驱动，后端结合 MongoDB、Telegram 机器人（`#SNE | GMEET OTSTUK`）与 `/kusaka.php` 跳转防扫描过滤，并附带人工审批门控（approval gate）控制下发载荷类型。
  * **BYOVD 与进程镂空**：2026 年链路中的 **ResiLoader**（.NET NativeAOT）通过定位标记 `AtLorenBase` 解密 `pcdhost.sys` 驱逐安全软件进程，结合 `ICMLuaUtil` COM 接口绕过 UAC 并以进程镂空（Process Hollowing）隐蔽托管 StealC。
* **原则性防御缓解**：在浏览器策略与页面检测层面识别「非官方会议域渲染音视频界面 + 监听点击并静默向剪贴板写入系统解释器调用」的异常特征；在终端侧严格审计 `explorer`/运行框派生 `mshta`、`powershell` 写盘 `C:\ProgramData\Zooms` 与异常驱动加载行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix tactic: The Phantom Meet Infostealer Campaign - Sekoia](https://www.sekoia.com/blog/clickfix-tactic-the-phantom-meet)
  * [Fake Google and Cloudflare verification pages spread multiple malware families - Malwarebytes (2026)](https://www.malwarebytes.com/blog/threat-intel/2026/07/fake-google-and-cloudflare-verification-pages-spread-multiple-malware-families)
  * 报道披露恶意 HTA 载荷投递地址：[https://googIedrivers.com/fix-error](https://googIedrivers.com/fix-error)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4`）：[bazaar.abuse.ch/sample/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4/](https://bazaar.abuse.ch/sample/293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4/)
  * 本地实样档案：[ClickFix_GoogleMeetWebRTC_293addd9.md](./%5Bsample%5D%20ClickFix_GoogleMeetWebRTC_293addd9.md)（本地样本总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-GoogleMeetWebRTC_293addd95ca1_293addd95ca1a334d29be0732ea85f5a1c6dfcea9ac6fec3df3357438f682fa4.zip` 与 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-GoogleMeetWebRTC_293addd95ca1a334.html`）
