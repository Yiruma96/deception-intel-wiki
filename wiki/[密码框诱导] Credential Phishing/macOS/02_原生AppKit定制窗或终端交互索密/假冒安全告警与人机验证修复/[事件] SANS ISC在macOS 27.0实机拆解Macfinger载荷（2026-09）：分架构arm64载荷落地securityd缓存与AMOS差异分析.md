# [事件] SANS ISC 在 macOS 27.0 实机拆解 Macfinger 载荷（2026-09）：分架构 arm64 载荷落地 securityd 缓存与 AMOS 差异分析

* **攻击类型**：社会工程命令执行（ClickFix 剪贴板劫持） · 权限与凭据诱导窃密（macOS 信息窃取木马）
* **活跃时间与地区**：2026 年 9 月 24 日实机捕获，9 月 25 日披露（SANS ISC Diary 33368） · 面向全球 macOS 用户（于 macOS 27.0 Golden Gate 物理机实测复现） · 单次实机链捕获 5 个独立恶意样本哈希与 3 个回传接口
* **涉事软件与样本**：
  * **恶意活动与家族**：Macfinger ClickFix 活动投递的独立 macOS 信息窃取木马（研究员明确其并非 Atomic macOS / AMOS 变种，在架构分发、WebSocket 外传及持久化上均不同）
  * **假验证诱饵域名**：`hollow-badger-moasfraum[.]life`
  * **载荷托管与 C2 地址**：
    * Shell 加载器：`hxxp[:]//45.131.215[.]56/8031e818c7a46?force=1`
    * arm64 载荷：`hxxp[:]//45.131.215[.]56/a7a11f95?force=1`
    * x86_64 载荷：`hxxp[:]//45.131.215[.]56/4e04813226b1b93?force=1`
    * C2 回传接口：`hxxp[:]//95.163.153[.]80:8133/api/t`、`/api/shell/agent`、`/api/credentials`
  * **伪装落盘与持久化路径**：`/Users/[username]/Library/Caches/com.apple.securityd/com.apple.periodic`、`/Users/[username]/Library/Caches/com.apple.softwareupdate/SoftwareUpdate`、`/Users/[username]/Library/LaunchAgents/com.apple.softwareupdated.plist`
  * **高危权限目标**：自动化控制 `Notes.app`、`Documents` / `Desktop` / `Downloads` 目录读取、Apple Music 媒体库与照片图库读取、管理员密码及 macOS 钥匙串（Keychain）密码
  * **样本 SHA-256 哈希**：
    * Shell 加载器：`c6da028e0a8a25a35efa28ba508a556d1b53d1e61113c0aaebf31a49a5668912`
    * x86_64 Mach-O 载荷：`457ed02b0a63ccf872e8459c91e2d1d6844a75414358849333f518cc538055b7`
    * arm64 初始下载载荷（33,492,336 字节）：`5a2242b862ef52fe7a08af596198412a7676c948bcd64a25ce5d2e6d4b35c6fb`
    * 首次落盘载荷 `com.apple.periodic`（33,297,728 字节）：`3e26e006210ed398f98c090e9f1c982e76b3b73f1ce3e04ee1bf8d45c56e1a89`
    * 持久化载荷 `SoftwareUpdate.bin`（33,297,760 字节）：`4a5952849232691849ed900609d7ff271ce296fe3cee4a81b58c28f2839fb5b6`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假人机验证页拦截与剪贴板静默注入

* **行为序列与强迫交互**：
  1. 2026 年 9 月 24 日，受害者在 macOS 27.0（Golden Gate）主机访问被引导至 Macfinger 域名 `hollow-badger-moasfraum[.]life` 的网页时，页面展示仿冒 reCAPTCHA 的“Bot Protection”全屏遮罩。
  2. 用户勾选“I'm not a robot”复选框后，页面静默将恶意终端指令写入系统剪贴板，并弹出“Verification Steps”蓝色指引卡片，要求受害者使用快捷键打开 Spotlight 搜索并启动 Terminal 粘贴执行。
* **真实诱骗原话 / 界面文案**：

> **【假人机验证遮罩与 ClickFix 分步指引文案】**
> * `"Bot Protection"`（机器人防护）
> * `"One second for site security"`（请稍候一秒以完成站点安全检测）
> * `"I'm not a robot"`（我不是机器人）
> * `"Complete these Verification Steps"`（完成以下验证步骤）
> * `"1. Press ⌘ Command + Space to open Spotlight Search."`（1. 按下 Command + Space 打开聚焦搜索。）
> * `"2. Type \"Terminal\" and press ↵ Return."`（2. 输入“Terminal”并按回车键。）
> * `"3. In opened Terminal, paste the command ( ⌘ Command + V ) and press ↵ Return."`（3. 在打开的终端中粘贴命令（Command + V）并按回车键。）
> * `"You will observe and agree:"`（您将看到并同意：）
> * `"I am not a robot - reCAPTCHA Verification ID: 576126*"`（我不是机器人 - reCAPTCHA 验证编号：576126*）
> * `"Press the verify button to proceed."` / `"VERIFY"`（按下验证按钮继续 / 验证）

![阶段 1 实景（报告原图）：Macfinger ClickFix 假 Bot Protection 复选框及引导打开终端粘贴命令的 Verification Steps 弹窗](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-cb31334ed6_66414064.png)

#### 阶段 2：终端粘贴执行与伪造验证成功回显

* **行为序列与强迫交互**：
  1. 受害者在 macOS Terminal 中粘贴剪贴板内容并回车执行。命令前半段输出与页面一致的验证编号以麻痹用户，后半段经 Base64 解码并交由 Bash 执行远端加载器（拉取自 `hxxp[:]//45.131.215[.]56/8031e818c7a46?force=1`）。
  2. 执行完成后，终端清空或隐藏执行细节，仅回显绿色的验证通过提示，使受害者误以为验证流程正常结束。
* **真实诱骗原话 / 界面文案**：

> **【终端伪装回显文案】**
> * `"I am not a robot - reCAPTCHA Verification ID: 576126"`（我不是机器人 - reCAPTCHA 验证编号：576126）
> * `"✓ Verification successful"`（✓ 验证成功）

![阶段 2 实景（报告原图）：macOS 终端中粘贴的 ClickFix 伪装校验前缀与 Base64 编码命令](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-cb31334ed6_eacc9394.png)

![阶段 2 实景（报告原图）：恶意指令执行后终端输出的绿色“✓ Verification successful”欺骗性回显](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-cb31334ed6_59e3d371.png)

#### 阶段 3：分架构载荷落盘与端内高频权限/密码诱骗

* **行为序列与强迫交互**：
  1. Shell 加载器检测目标进程并终止已有同名 `com.apple.periodic` 实例，随后按主机 CPU 架构（Apple Silicon 为 `arm64`，Intel 为 `x86_64`）分别下载对应的独立单架构 Mach-O 二进制，伪装保存至用户缓存目录 `/Users/[username]/Library/Caches/com.apple.securityd/com.apple.periodic`。
  2. 载荷运行并向 C2 回报下载及执行状态（`exec_start`、`exec_ok`）后，连续触发 6 项 macOS 隐私访问授权弹窗，索取 `bash` 控制 `Notes.app` 权限，以及 `Terminal.app` 访问 `Documents`、`Desktop`、`Downloads`、Apple Music 媒体库与照片图库的权限。
  3. 紧接着弹出伪造的系统错误框及钥匙串密码框，诱导受害者输入管理员密码与独立的 macOS Keychain 密码（实测中钥匙串弹窗拒绝接受管理员密码）。
* **真实诱骗原话 / 界面文案**：

> **【恶意伪造系统弹窗 / 凭据诱导文案】**
> * `"macOS Keychain requires a separate password to protect your saved credentials."`（macOS 钥匙串需要一个独立密码来保护您已保存的凭据。）
>
> **【原文转述话术】**
> * 恶意程序弹出伪造的“System Error”（系统错误）对话框，要求受害者输入管理员密码。

#### 阶段 4：WebSocket 控端、凭据批量外传与 LaunchAgents 持久化

* **行为序列与强迫交互**：
  1. 恶意进程以 `Go-http-client/1.1` 为 User-Agent，向 `95.163.153[.]80:8133` 的 `/api/t` 上报主机与状态遥测，并升级建立 WebSocket 信道用于远程交互。
  2. 通过同一 TCP 流中的多轮 HTTP POST 请求向 `/api/credentials` 批量外传窃取的敏感数据，并在上传完成后回报 `upload_session_ok`。
  3. 木马在 `/Users/[username]/Library/LaunchAgents/com.apple.softwareupdated.plist` 写入自启动配置，指向另一份伪装二进制副本 `/Users/[username]/Library/Caches/com.apple.softwareupdate/SoftwareUpdate` 实现重启驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分架构单二进制下发（区别于 AMOS）**：与 AMOS 采用 `arm64/x86_64` 通用胖二进制安装器不同，Macfinger 一阶段 Shell 加载器调用 `uname -m` 识别芯片架构后，分别请求独立的 `arm64` 或 `x86_64` Mach-O 载荷（基于 Go 编译，HTTP 流量携带 `Go-http-client/1.1` 标识）。
* **C2 配置隐藏与多协议回传**：加载脚本内嵌 Base64 编码的 C2 地址（解码为 `hxxp[:]//95.163.153[.]80:8133/api/t`）；感染后除 `/api/t` 与 `/api/credentials` 的 HTTP POST 外传外，还使用 WebSocket 协议切换维持长连接控制。
* **落盘副本自变异哈希**：初始下载的 arm64 载荷（33,492,336 字节）、首次落盘的 `com.apple.periodic`（33,297,728 字节）以及持久化副本 `SoftwareUpdate`（33,297,760 字节）虽属同源程序，但文件体积与 SHA-256 哈希均存在微小差异，用于规避基于静态哈希的终端查杀。
* **系统组件命名伪装**：落盘目录与自启动项均仿冒苹果原生服务命名（`com.apple.securityd`、`com.apple.periodic`、`com.apple.softwareupdate`、`com.apple.softwareupdated.plist`），且写入当前用户目录而无需提前提权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A Closer Look at Malware From the Macfinger ClickFix Campaign - SANS ISC](https://isc.sans.edu/diary/33368)
* [Macfinger ClickFix Campaign: macOS Information Stealer Analysis 2026 - Aviatrix](https://aviatrix.ai/threat-research-center/macfinger-clickfix-campaign-malware-analysis-2026-sans-33368)
