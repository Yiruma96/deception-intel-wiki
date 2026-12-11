# [事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案

* **攻击类型**：虚假招聘与视频会议软件仿冒钓鱼 / 原生 PAM 密码框诱骗与跨平台信息窃密
* **活跃时间与地区**：2021 年起活跃的俄语犯罪团伙 Crazy Evil；2025 年 3 月披露 GrassCall / VibeCall 虚假招聘行动，2026 年 9 月披露升级版 Sonoma 窃密行动 · 全球（涵盖欧洲、亚洲等地，Sonoma 样本已在西班牙与日本终端检出，并出现 `.mx` 域名目标；GrassCall 行动波及数百名加密货币与 Web3 求职者，多名受害者报告加密钱包被盗空；团伙 Telegram 频道订阅数从 2025 年约 4,000+ 增至 2026 年超 7,100 人）
* **涉事软件与样本**：
  * 团伙与子团伙：Crazy Evil（含子团伙 kevland 及数千名负责引流的 traffers）
  * 伪装企业与伪装软件：虚假公司 `ChainSeeker.io`；2025 年诱导下载 `GrassCall`（`GrassCall_v.6.10.dmg`、`GrassCall.exe`）及更名后的 `VibeCall`（`VibeCall.exe`）；2026 年仿冒会议/流媒体应用 `Zoom`、`StreamYard`、`Brave Talk`、`Toria`、`Waaako`、`Meendo`，文档协作应用 `DocSend`、`Slack`，支付与 Web3 应用 `CavePay`、`Crystal Flip`，以及浏览器 `Cốc Cốc (CocCoc)`
  * 恶意家族：2025 年行动在 macOS 部署 `Atomic macOS Stealer (AMOS)`、在 Windows 部署 `Rhadamanthys` 及 RAT；2026 年升级为基于 Swift 编译的自定义构建加载器与窃密木马 `Sonoma`
  * 钓鱼与分发域名：`grasscall[.]net`、`vibecall[.]app`、`rustaisolutionnorisk[.]com`、`zoom[.]appstore[.]com[.]mx`、`appstore[.]com[.]mx`、`apple03cloudstore[.]com`、`brave[.]apple03cloudstore[.]com`、`crystalflip[.]apple03cloudstore[.]com`，并滥用苹果基础设施 `gateway.icloud.com/caldav/` 托管载荷
  * C2 服务器：`hxxps://45.129.185.24:1896/22c0d31ace677b/digpu6k5.xditc`（Rhadamanthys 2025）、`109[.]94.171.225:443`（Greencloud LLC，Sonoma 2026）
  * 已披露样本 SHA-256 哈希（GrassCall / VibeCall Windows 变体）：
    * `VibeCall.exe`：`b63367bd7da5aad9afef5e7531cac4561c8a671fd2270ade14640cf03849bf52`
    * `contry_solution_vibecall_e.exe`：`4b371777c2c638c97b818057ba4b0a2de246479776eaaacebccf41f467bb93c3`
    * `aisolution_vibecall_a.exe`：`f2e8f1f72abbc42f96c5599b8f27f620d91ae1680aa14b4f0bbf3daabd7bee30`
    * `soundsolution_vibecall_c.exe`：`d23f79f9b7e1872d4671a18aa85b810c0cec2e0f5ce07c2cf99ed39f8936c8fb`
    * `videosolution_vibecall_b.exe`：`386b61ccdd4b785c835a064179d5fa58dc0d5fe34970a04487968e1ee0189ce6`
    * Rhadamanthys 二阶段载荷：`0160c14c3d84dcc5802a329a4d4bedcabd23b3a7761c1cd95d16bd0b7a7bb8eb`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假招聘、社群引流与会议邀约建立信任

* **行为序列与强迫交互**：
  1. **2025 GrassCall / VibeCall 招聘钓鱼链**：Crazy Evil 旗下子团伙 `kevland` 设立虚假公司（如 `ChainSeeker.io`），搭建专业官网并在 X（Twitter）与 LinkedIn 运营活跃账号；随后在 LinkedIn、Well-found 与 Crypto Jobs List 等招聘平台发布高薪 Web3 / 加密货币岗位广告。
  2. 求职者投递后，首先收到邀请与公司“首席营销官（CMO）”或“首席财务官（CFO）”进行面试的电子邮件；随后沟通被转移至 Telegram，冒牌高管引导求职者通过 Calendly 预约面试时间段。
  3. **2026 Sonoma 升级引流链**：除继续沿用虚假招聘与虚假空投/Web3 项目外，Crazy Evil 借助数千名“traffers”在多区域引流，并新增滥用 Apple iCloud 日历（CalDAV）发送日历邀请的手法，利用用户对苹果官方基础设施的天然信任降低戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充企业 CMO 或 CFO 的攻击者先以邮件邀请求职者参加高管面试，再将对话转入 Telegram 要求通过 Calendly 选择面试时段，并在会议开始前提前联系候选人发送一组会议专属通行码（Passcode），指示其前往指定网页下载并运行名为 `GrassCall`（后更名为 `VibeCall`）的视频会议客户端加入面试。

#### 阶段 2：诱导下载未公证安装包并自动剥离隔离属性

* **行为序列与强迫交互**：
  1. 求职者或目标用户按指示访问 `grasscall[.]net`、`vibecall[.]app` 或仿冒 Zoom 等热门会议软件的钓鱼网站（如 `zoom[.]appstore[.]com[.]mx`、`apple03cloudstore[.]com` 子域），在页面输入 Telegram 收到的会议通行码后，网站自动识别访客操作系统并投递对应恶意安装包。
  2. **macOS 路径**：2025 年行动下发 `GrassCall_v.6.10.dmg`（内含 AMOS）；2026 年 Sonoma 行动下发未签名且未公证的 `.dmg` 磁盘映像。用户点击安装后，恶意加载器首先自行清除文件的 `quarantine` 隔离属性，直接绕过系统 Gatekeeper 门禁拦截；随后使用 `curl` 连接 `gateway.icloud.com/caldav/` 等托管在一次性 iCloud 账号上的 CalDAV 基础设施拉取二阶段载荷，解压后再次剥离隔离属性并执行。
  3. **Windows 路径**：下载运行 64 位恶意安装器 `GrassCall.exe` / `VibeCall.exe`，执行后会调用 PowerShell `Add-MpPreference` 命令将整个 `C:` 盘添加至 Microsoft Defender 扫描排除列表，随后从 `rustaisolutionnorisk[.]com` 下载多份伪装为音视频与 AI 组件的 Rhadamanthys 样本落盘至 `C:\Users\user\Documents\` 并运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼下载门户设置会议通行码验证门槛，提示访客输入事先获得的 Passcode 方可加入会议并自动下载对应系统版本的会议客户端安装包（Windows 端或 macOS 端 `.dmg` 安装器）。

#### 阶段 3：调用原生 PAM 弹出循环抖动密码框骗取开机密码

* **行为序列与强迫交互**：
  1. 在 macOS 端运行假冒安装器后，Sonoma 窃密程序会向受害者弹出高度仿真的系统登录密码请求弹窗，诱导受害者输入本机登录密码（旨在获取解锁系统钥匙串 Keychain 与访问敏感目录的凭据）。
  2. 与早期 AMOS 借助 `dscl` 子进程或 AppleScript `display dialog` 校验密码不同，Sonoma 直接调用 macOS 内置的 **PAM（Pluggable Authentication Modules）** 接口进行本地密码核验。
  3. 当受害者输错密码时，PAM 原生机制会触发对话框窗口左右抖动并持续循环要求重新输入，这种与 macOS 原生认证完全一致的交互反馈大幅提升了假密码框的可信度，同时避免产生易被安全软件捕获的可疑命令行子进程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装过程中弹出的高仿系统级身份验证对话框要求受害者输入 Mac 登录密码；一旦密码校验失败，弹窗会原生抖动并不断重复请求输入，直至拿到有效的真实开机密码为止。

#### 阶段 4：解锁钥匙串、克隆浏览器会话与盗空加密资产

* **行为序列与强迫交互**：
  1. 拿到有效登录密码后，macOS 端 Sonoma（以 Swift 编译）在静默状态下收集本机宿主画像（`IOPlatformUUID` 硬件标识、`kern.boottime` 运行时长与 `system_profiler` 快照，既用于资产登记也用于规避短生命周期沙箱虚拟机）。
  2. 木马完整克隆受害者浏览器数据（包括 Cookie 与完整会话目录，使攻击者可直接接管邮箱与即时通讯账号而无需再次输密或触发 2FA/MFA 告警），并提取开发者与云凭据（`~/.aws/`、`~/.kube/`、Azure 配置、`~/.ssh/` 密钥、Shell 历史记录与 Git 配置）。
  3. 重点洗劫加密货币资产：窃取 MetaMask、Phantom、Coinbase Wallet、Binance Chain、OKX、Trust Wallet、Rabby、Ronin 等浏览器扩展钱包数据，以及 Ledger Live、Trezor Suite、Exodus、Electrum、Wasabi、Coinomi、Bitcoin Core 等桌面钱包本地文件。
  4. 采集数据打包后通过 HTTPS 上传至攻击者服务器（如 `109[.]94.171.225:443`），支持重试退避并在回传成功后清理 `/tmp` 暂存文件；Windows 端 Rhadamanthys 则向 `45.129.185.24:1896` 回传登录凭据、金融信息与键盘记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **macOS 原生 PAM 验密与反检测演进（Sonoma）**：相较于 AMOS 依赖 `osascript` 调用 `display dialog` 并派生 `dscl` 命令行子进程校验密码，Sonoma 直接基于 Swift 链接系统原生 PAM 接口实现静默验密与错误窗口抖动循环，大幅减少可疑子进程与命令行遥测噪声。
* **滥用苹果 iCloud CalDAV 充当抗封锁载荷分发通道**：Sonoma 利用 `curl` 从 `gateway.icloud.com/caldav/` 拉取托管在一次性 iCloud 账号下的二阶段载荷；由于企业网络普遍放行 `*.icloud.com` 且 TLS 证书为苹果官方签发，安全网关难以在不中断正常日历同步的情况下实施域名阻断；载荷落地后立即清除 `com.apple.quarantine` 扩展属性以绕过 Gatekeeper 检查。
* **Windows 端 Defender 整盘加白对抗（VibeCall.exe）**：样本启动后即通过 PowerShell 执行 `Add-MpPreference` 将 `C:` 全盘路径加入 Microsoft Defender 排除列表，随后落地 32 位加壳含 shellcode 的 Rhadamanthys 二阶段载荷并读取 C2 配置文件（`hxxps://45.129.185.24:1896/22c0d31ace677b/digpu6k5.xditc`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Zoom and Slack downloads are spreading the new Sonoma stealer - Moonlock](https://moonlock.com/zoom-slack-downloads-spreading-sonoma-stealer)
  * [Unmasking GrassCall Campaign: The Hackers Behind Job Recruitment Cyber Scams - Seqrite](https://www.seqrite.com/blog/unmasking-grasscall-campaign-the-hackers-behind-job-recruitment-cyber-scams)
