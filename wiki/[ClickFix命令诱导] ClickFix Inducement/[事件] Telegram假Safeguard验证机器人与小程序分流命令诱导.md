# [事件] Telegram 假 Safeguard 验证机器人与小程序分流命令诱导

* **攻击类型**：ClickFix 命令诱导（Telegram 假 Safeguard 人机验证机器人、Mini-App WebView UA 分流、剪贴板静默注入及 QR 登录劫持）
* **活跃时间与地区**：2024 年 11 月至 2026 年 7 月 · 全球（重点针对加密货币社区及 X / Telegram Windows、macOS 与移动端用户） · 公开披露指标：SlowMist MistTrack 追踪的 3 个 Solana 归集地址合计获利超 120 万美元（含 SOL 与 SPL 代币，其中 `HVJGvGZpREPQZBTScZMBMmVzwiaVNN2MfSWLgeP6CrzV` 仍留存 1,169.73 SOL 及价值超 1 万美元代币），关联以太坊地址 `0x21b681c98ebc32a9c6696003fc4050f63bc8b2c6` 于 2025 年 1 月起跨链转移后仍余约 13 万美元；原汇总亦记录 Scam Sniffer 统计同类手法单季激增 2000%
* **涉事软件与样本**：
  * **仿冒验证机器人与渠道**：`OfficiaISafeguardRobot`（以大写 `I` 替换小写 `l`）、`SafeguardsAuthenticationBot`、`Safeguardsauthbot`、`SafeguardOfficiaIRobot`、`Safeguard_Officialbot`；关联假空投频道如 `JUPuary Airdrop Checker`（via `@PostBot`）、`Velvet Uniform` 等；关联分发框架 `ErrTraffic` / `ClearFake`
  * **恶意家族与加载器**：Lumma Stealer、Remcos RAT、Atomic Stealer（AMOS）、Infiniti Stealer（早期追踪名 NukeChain，MacSync/SHub 同源模板）、ClickLock Stealer、IDAT Loader（Hijack Loader）、Emmenthal Loader、疑似 Cobalt Strike 加载器
  * **涉案 C2 与钓鱼基础设施**：`truecoders[.]cyou`、`byteguard[.]cyou`、`rainstorm[.]cyou`、`codecrafters[.]cyou`、`stem-clasping[.]kliplaxupoi[.]shop`、`92p1ka158tr2[.]com`、`cloudewahsj[.]shop`、`rabidcowse[.]shop`、`noisycuttej[.]shop`、`latechilderni[.]cyou`、`meow182[.]com`、`update-check[.]com`（C2 URL：`https://update-check[.]com/m/7d8df27d95d9`）、`Infiniti-stealer[.]com`（控制面板）
  * **链上收款与洗钱归集地址**：Solana 地址 `HVJGvGZpREPQZBTScZMBMmVzwiaVNN2MfSWLgeP6CrzV`、`2v1DUcjyNBerUcYcmjrDZNpxfFuQ2Nj28kZ9mea3T36W`、`D8TnJAXML7gEzUdGhY5T7aNfQQXxfr8k5huC6s11ea5R`；Ethereum 地址 `0x21b681c98ebc32a9c6696003fc4050f63bc8b2c6`（经 Binance、Huobi、FixedFloat、ChangeNOW、eXch、Cryptomus.com 等流转）
  * **样本哈希**：
    * Lumma Stealer（原汇总关联哈希）：`2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`（SHA-256）
    * Atomic Stealer（原汇总关联哈希）：`42d51feea16eac568989ab73906bbfdd41641ee3752596393a875f85ecf06417`（SHA-256）
    * Infiniti Stealer Dropper：`da73e42d1f9746065f061a6e85e28f0c`（MD5）
    * Infiniti Stealer Stage-3（`UpdateHelper[.]bin`）：`1e63be724bf651bb17bcf181d11bacfabef6a6360dcdfda945d6389e80f2b958`（SHA-256）
    * Hijack Loader ZIP（SHA-1）：`4bf9b71414d8b06a02687ebe4caf61ad558bb9c2`、`44f448e150266cde73808a2b4226314358d4a8f5`、`c17a7a559a47ab7e835eef840c55c490fdb93729`
    * Emmenthal Loader HTA（SHA-1）：`a3f3d7f6704ccb0d8ba4431ad5f5bfa088c93dbd`、`f34e950726b4a4ba9efcb34e5317971e5a60866b`、`a50f2940e15b68c60d688dd3ce725a6ccf3d0831`、`dd062bdcb616def4ff69f0e3816eb161fe0f537e`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（X 热点劫持与空投/联系人诱饵导流）

* **行为序列与强迫交互**：
  1. **X（原 Twitter）热门加密帖劫持**：攻击者注册高仿加密 KOL（如 `@BTW0205`）、以太坊基金会（`@ethereumfndn`）、特朗普（Trump）或 Ross Ulbricht（2025 年 1 月获赦免热点）的虚假账号，模仿原帖语气在热门加密讨论串评论区批量回复，嵌入所谓“独家投资群”“空投检查器”或“官方 Telegram 频道”链接（如 `JUPuary Airdrop Checker`、`Velvet Uniform` 等），利用 FOMO 情绪诱导用户点击入群。
  2. **独立外部网页与熟人社交扩散变体**：在关联的 macOS ClickFix 与 Telegram 账号劫持变体中，用户或通过伪造人机验证落地页（如 `update-check[.]com`）直接进入引导界面，或收到已被盗号的熟人联系人的私信，以“儿童绘画投票”“校园竞赛支持”或“项目投票”为由点击外部网页链接。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 空投频道引导文案（SlowMist 报告案例 1）】**
> * `"JUPuary Airdrop Checker is being protected by @Safeguard."`（「JUPuary 空投检查器正受 @Safeguard 保护。」）
> * `"Click below to verify you're a human."`（「点击下方按钮以验证您是人类。」）
> * 按钮文案：`"Tap to verify"` / `"Tap to Verify"`（「点击验证」）
>
> **【原文转述话术（Morphisec / Bitdefender 报告）】**
> * X 评论区仿冒账号伪装为原帖作者或关联人士，声称提供“独家投资机会”或假冒 Ross Ulbricht 官方 Telegram 频道入口；熟人账号劫持变体则请求收信人为“儿童画作投票”“支持学校竞赛”或“协助赢取奖品”。

![阶段 1 实景（报告原图）：Telegram 虚假空投频道 JUPuary Airdrop Checker 置顶的仿冒 @Safeguard 验证卡片与 Tap to verify 按钮](../assets/report_screenshots/p4_cf/slowmist-medium-com-1f936ebc8d_14301aa5.png)

#### 阶段 2：设备指纹分流与故意报错 / QR 授权伪装

* **行为序列与强迫交互**：
  1. **拉起仿冒机器人与 Mini-App WebView**：用户点击 `"Tap to verify"` 后进入由 `OfficiaISafeguardRobot`、`SafeguardsAuthenticationBot`、`Safeguardsauthbot` 等形近字仿冒机器人托管的 Telegram Mini-App 内置网页视图，页面呈现紧迫倒计时或伪造 Cloudflare 人机核验界面。
  2. **按设备操作系统智能分流**：
     * **移动端分支**：部分机器人直接提示不支持手机验证，迫使用户切换至电脑端中招；另有针对手机端的变体将页面导向高仿 Telegram 登录界面，或诱导用户打开“设置 → 设备”扫描外部网页二维码。该二维码实为攻击者生成的桌面端登录会话令牌（所谓 `"QR proof"` / `"anti-bot check"`），一旦扫码即无需密码与短信验证码直接授权攻击者新设备登录。
     * **Windows / macOS 桌面端分支**：展示无论用户输入何种结果都会必定失败的假 CAPTCHA 核验框，随即弹出“常规验证失败，请改用手动备选验证步骤”的界面（Step 1 / Step 2 / Step 3），制造必须由用户亲手执行命令才能入群或通过核验的强迫交互。
* **真实诱骗原话 / 界面文案**：

> **【假人机核验与分步引导界面文案（基于报告与原档案核验记录）】**
> * `"Verify you are human"`（「验证您是人类」）
> * `"Complete these Verification Steps"`（「完成以下验证步骤」）
> * `"Verification ID: 4963"`（「验证编号：4963」）
>
> **【原文转述话术（Morphisec / Bitdefender / SlowMist 报告）】**
> * 移动端变体提示“移动设备不支持验证”（verification is not supported on mobile devices），或以 `"QR proof"`（二维码证明）、`"verification"`（验证）、`"anti-bot check"`（反机器人检查）名义引导用户在 Telegram 内扫描登录二维码；桌面端则在假 CAPTCHA 失败后提供“备选验证方式”（alternative verification method）。

#### 阶段 3：端内强迫交互（剪贴板静默注入与终端/运行框诱导）

* **行为序列与强迫交互**：
  1. **剪贴板静默覆写**：在假验证页面加载或用户点击按钮瞬间，前端脚本静默将混淆后的恶意命令行写入系统剪贴板；部分 Windows 样本在命令前缀或尾部拼接 `"Telegram"` 字样及验证编号注释，导致粘贴进 Narrow/短小的 `Win+R` 运行框时左侧仅显示无害的 `"Telegram"` 开头，掩盖后续恶意下载逻辑。
  2. **跨平台强迫按键指引**：
     * **Windows 路径**：界面给出图文/动画三步指引（Step 1：按 `Win + R` 打开运行对话框；Step 2：按 `Ctrl + V` 粘贴；Step 3：按 `Enter` 回车执行），分别触发 `powershell` 下载二阶段脚本或 `mshta.exe` 拉取远程 HTA 文件。
     * **macOS 路径**：指引用户按 `Command + Space` 打开 Spotlight 搜索并启动 `Terminal`（终端），粘贴以 `bash <(curl ... | base64 --decode)` 形式混淆的 Shell 命令并回车（如 Infiniti Stealer 变种引导解码访问 `https://update-check[.]com/m/7d8df27d95d9`）；ClickLock 等变种还在终端打印伪造 Cloudflare 进度条及“验证通过”提示以消除用户疑虑，并以高频轮询（原档案记录 200ms 间隔）强杀桌面进程逼迫输入系统开机密码。
* **真实诱骗原话 / 界面文案**：

> **【终端伪装通过提示（原档案核验记录）】**
> * `"CLOUDFLARE CAPTCHA ACCESS CONTROL"`（「CLOUDFLARE CAPTCHA 访问控制」）
> * `"Verifying you are not a bot"`（「正在验证您不是机器人」）
> * `"Access granted. Verification complete. You can now go back to your browser and reload."`（「访问已授权。验证完成。您现在可以返回浏览器并刷新页面。」）
>
> **【原文转述话术（Malwarebytes / Morphisec 报告）】**
> * macOS 假 Cloudflare 页面指示访客按 `Command + Space > open Terminal > paste the command` 并按 Return；Windows 假 Safeguard 页面分 `Step 1`、`Step 2`、`Step 3` 引导在 `Windows Run` 中粘贴以 `"Telegram"` 字样起头遮掩的命令并回车。

#### 阶段 4：载荷投递、窃密与链上资产洗钱收割

* **行为序列与强迫交互**：
  1. **多阶段载荷落地执行**：
     * **Windows 线**：二阶段 PowerShell 先向 C2 接口 `/sendNotification.php` 发送 `POST` 回传 `"PowerShell script executed successfully."`，随后下载压缩包释放 Hijack Loader（IDAT Loader）或通过 Emmenthal Loader 解析 HTA 内嵌脚本解密运行内存 PowerShell，最终投递 **Lumma Stealer**、**Remcos RAT** 或疑似 **Cobalt Strike** 加载器。
     * **macOS 线**：Stage-1 Bash 脚本拉取并解密二阶段二进制文件写入 `/tmp`，移除隔离属性后后台运行并将 C2 地址与认证令牌通过环境变量传入，随后自删并通过 AppleScript 关闭终端窗口掩盖痕迹，最终投递 **Atomic Stealer（AMOS）**、**Infiniti Stealer** 或 **ClickLock Stealer**。
  2. **全量凭据、钱包与会话收割**：窃密木马采集 Chromium/Firefox 浏览器保存密码与 Cookie、macOS Keychain 钥匙串条目、桌面与浏览器扩展加密钱包、助记词、私钥、开发者 `.env` 明文密钥、Telegram 本地 `tdata` 会话数据以及执行期屏幕截图；Infiniti Stealer 完成后通过 `upload_complete()` 向操作员发送 Telegram 通知并将密文提交服务端进行口令破解。
  3. **账号劫持蔓延与链上洗钱**：若手机端通过验证码/2FA 或 QR 登录被接管，攻击者立即向受害者联系人扩散同类投票钓鱼或直接索要钱财；窃取的加密资产经 MistTrack 追踪流向多个 Solana 与 Ethereum 中转地址，将 SPL 代币兑换为 SOL 后分散转入 Binance、Huobi、FixedFloat、ChangeNOW、eXch、Cryptomus.com 等平台套现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的新增诱骗话术（移动端盗号后向联系人二次群发的索款/投票欺诈话术归属阶段 1 循环触发）。

---

### 真实样本静态逆向与代码对抗特征

* **Emmenthal Loader（HTA 多层混淆加载链）**：`mshta.exe` 获取远程 HTA 文件后，文件主体包含大块二进制数据，其 `<script>` 标签内填充大量垃圾代码（junk code），实际执行体仅为嵌套其中的 6 行 JavaScript 逻辑；该脚本读取并解码 HTA 文件头部的混淆字符串块，直接在内存中拉起强混淆 PowerShell 载荷投递 Lumma Stealer。
* **IDAT / Hijack Loader（回传探针 + ZIP 释放）**：二阶段 PowerShell 优先向 C2 的 `/sendNotification.php` 上报执行成功回执，再下载含 Hijack Loader 的 ZIP 包落地执行以逃避早期静态查杀。
* **Infiniti Stealer（Bash Dropper + Nuitka 原生编译对抗）**：
  * **Stage-1 Bash 投递模板**：与 MacSync / SHub 共享构建模板，负责解密负载写入 `/tmp/.2835b1b5098587a9XXXXXX`（固定前缀加随机后缀，调试日志 `/tmp/.bs_debug.log`），执行 `xattr -dr com.apple.quarantine` 剥离 macOS Gatekeeper 隔离标记，以 `nohup` 脱离终端运行并将 C2 及认证参数写入环境变量，最后自删除并调用 AppleScript 关闭终端窗体。
  * **Stage-2 / Stage-3 Nuitka Onefile 封装**：采用 Python 3.11 编写并经 **Nuitka** 单文件模式（onefile）编译为约 8.6 MB 的 Apple Silicon 原生 Mach-O 二进制（`UpdateHelper[.]bin`），文件头特征字节为 `4b 41 59 28 b5 2f fd`（对应 `KAY (` 魔数及 `zstd` 压缩归档），运行时解压约 35 MB 内嵌数据；虽转为原生 C 编译形态对抗传统 PyInstaller 解包分析，但二进制仍保留数千个具名符号（如 `upload_complete()`）。
  * **沙箱与虚拟机反制**：采集前检测是否处于 `any.run`、`Joe Sandbox`、`Hybrid Analysis`、`VMware` 或 `VirtualBox` 环境，并注入随机化执行延迟以规避自动化沙箱超时分析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: New Scam Technique — Fake Safeguard Scam on Telegram (2025-01)](https://slowmist.medium.com/new-scam-technique-fake-safeguard-scam-on-telegram-bb4803bad521)
  * [Morphisec: CAPTCHA Chaos — From X Threads to Telegram (Lumma Stealer) (2025-01)](https://www.morphisec.com/blog/captcha-chaos-lumma-stealer)
  * [Bitdefender: Criminals Exploit Telegram Captcha to Trick Victims into Installing Malware (2025-01)](https://www.bitdefender.com/en-gb/blog/hotforsecurity/criminals-exploit-telegram-captcha-to-trick-victims-into-installing-malware)
  * [Bitdefender: Telegram QR Code Scam Leads to Account Takeover (2026-04)](https://www.bitdefender.com/en-us/blog/hotforsecurity/telegram-qr-code-scam-account-takeover)
  * [Malwarebytes: Infiniti Stealer — New macOS Infostealer Using ClickFix (2026-03)](https://www.malwarebytes.com/blog/threat-intel/2026/03/infiniti-stealer-a-new-macos-infostealer-using-clickfix-and-python-nuitka)
  * [Group-IB: ClickLock Stealer — Paste Once, Lose Everything (2026-07)](https://www.group-ib.com/blog/clicklock-stealer-macos-malware)
