# [sample] MacStealer_SafeguardLoader_6e4b8438（12.2 MB Universal Fat 冒充 Telegram Safeguard 验证机器人窃密载荷）

* **攻击类型**：密码框诱导 · 伪造 Telegram Safeguard 入群验证生态投递结合假系统密码框窃取 Web3 钱包与系统凭据
* **活跃时间与地区**：2025–2026 年 · 跨地区 Web3 社群在野分发（MalwareBazaar 收录样本；原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Safeguard-MacStealer`
  * **载荷形态与体积**：`Mach-O Universal Fat` 双架构（`x86_64` + `arm64`，魔数 `cafebabe00000002`，`12,265,952` 字节，`LC_SYMTAB` 含 `9,834` 个导入符号）；原始记录文件名 `loader_agent_6e4b84389afb.bin`
  * **签名与伪装关联**：完全未签名或无证书链（`code_sig.signed=false`，无 Team ID、无 Entitlements、无有效签名证书；早期情报曾关联 Ad-Hoc 标识 `Safeguard.loader`）
  * **内嵌加密库指纹**：静态链接 OpenSSL / CRYPTOGAMS 加密库（含 `GF(2^m)`、Montgomery、Camellia、X25519 汇编注释及原作者署名链接 `https://github.com/dot-asm`）
  * **核心载荷 SHA-256**：`6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0`
  * **外层归档 SHA-256**：`5f149735edfdeb58ec969f6850c7f934fbb9073ab44d479e1df1aa067d71fd91`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Safeguard-MacStealer_6e4b84389afb_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip`；解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Safeguard-MacStealer_6e4b84389afb4683.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web3 社群假 Safeguard 验证引流与双架构载荷投递

* **行为序列与强迫交互**：
  1. 在 2025–2026 年针对加密资产用户的跨端攻击活动中，攻击者常在 Telegram 群组内冒充主流人机验证机器人 Safeguard，诱导受害者通过桌面端验证流程下载并运行所谓防护或验证代理工具。
  2. 落盘实体为 `12,265,952` 字节的 `Universal Fat` 双架构 Mach-O（同时覆盖 `x86_64` 与 `arm64`，原始记录文件名 `loader_agent_6e4b84389afb.bin`）。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术（Telegram 社群外层诱导页面未随二进制归档）。

#### 阶段 2：未签名二进制启动与动态模块加载

* **行为序列与强迫交互**：
  1. 实测二进制未携带任何 Apple 开发者签名证书与 Entitlements（`code_sig.signed=false`），在 macOS 上运行需借助前置脚本清除隔离属性或诱导用户右键手动绕过 Gatekeeper 拦截。
  2. 程序静态导入 `_sysctlbyname` 用于读取 `hw.model`、`kern.osversion` 等硬件与系统版本指纹，并导入 `_dlopen`、` _system` 与 `_popen` 以动态加载内嵌模块及执行系统命令。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

#### 阶段 3：前置冷启动报错与模态假密码框索密（同家族序列参照）

* **行为序列与强迫交互**：
  1. 根据同家族 Safeguard-MacStealer / AMOS 交互序列与样本档案特征信号（`ERROR_GATE`），载荷在运行时先以伪造错误提示或系统安全校验名义将用户导向验证流程，随后通过 `_system` / `_popen` 调起 `osascript display dialog` 或原生模态框。
  2. 弹窗在展示任何真实应用界面之前先行冒充 macOS `System Preferences` 索要本机登录密码，以完成“系统或钱包环境验证”。由于该二进制对业务字符串做了编译期加密，具体弹窗文案静态不可见。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的逐字弹窗文案（静态字节 `high_value_strings` 与 `urls` 均为空；同序列前置模态密码框标准参照界面见下方实景图）。

![阶段 3 实景（同家族行为序列参照 · 启动/安装前置 `System Preferences` 模态密码框）：灰色系统弹窗配有橙色挂锁图标与“System Preferences wants to make changes. Type your password to allow this.”提示，下方仅设密码输入框与 OK 按钮，借前置系统授权名义套取开机密码](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：加密库通道外传与假损坏报错退场掩护（同家族序列参照）

* **行为序列与强迫交互**：
  1. 二进制静态链接 OpenSSL 库（导入 `_ssl_ctx_system_config` 并含 CRYPTOGAMS 汇编指纹），具备自主构建加密通信通道的能力；同家族在取得登录口令后，即后台读取钥匙串、浏览器凭据及 Web3 钱包扩展数据并加密外传。
  2. 同家族收割结束后常主动弹出伪造的“应用已损坏、建议推出磁盘映像”系统警告框，诱导用户点击推出镜像并误以为软件损坏无法运行，从而掩盖后台已完成的静默窃密事实。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的退场提示原话（同序列常见假损坏警告弹窗参照见下方实景图）。

![阶段 4 实景（同家族行为序列参照 · 窃密完成后的假“应用已损坏建议推出映像”退场掩护弹窗）：深色系统警告弹窗带有黄色感叹号三角图标，提示“TinkaOTP”已损坏且无法打开、建议推出磁盘映像（Eject Disk Image / Cancel），借此掩盖后台静默窃密事实](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 体积与符号特征**：
  * `12,265,952` 字节 `Universal Fat` Mach-O（`x86_64` + `arm64`，魔数 `cafebabe00000002`），`LC_SYMTAB` 共包含 `9,834` 个符号；`objc_classes` 与 `objc_methods` 为空，非标准 Objective-C 界面代码或类名已被剥离。
  * 代码签名状态为空（`code_sig.signed=false`、无证书链、无 Entitlements）。
* **关键导入符号与行为能力锚点**：
  * 命令执行与动态加载：`_system`、`_popen`、`_dlopen`。
  * 硬件与系统指纹采集：`_sysctlbyname`。
  * 加密通信栈：`_ssl_ctx_system_config` 及 OpenSSL/CRYPTOGAMS 汇编注释（`GF(2^m)` 乘法、Montgomery 乘法、Camellia、X25519，并附汇编作者署名 `https://github.com/dot-asm`——该 URL 为静态链接第三方加密库指纹，非恶意 C2）。
* **静态与动态边界说明**：
  * 本地字节直接证实双架构膨胀体积、未签名状态、OpenSSL 加密库内嵌以及 `_system` / `_popen` / `_dlopen` / `_sysctlbyname` 导入能力；但 `high_value_strings`、业务明文 URL 及弹窗逐字文案均受编译期字符串加密影响而在静态层面不可见，相关 UI 诱骗与 Telegram Safeguard 投递链依据关联情报与同家族动态行为进行归档。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `Telegram小程序盲签Drainer及Discord邀请码与书签劫持` 逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本检索：[6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0](https://bazaar.abuse.ch/sample/6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0/)
  * 核心载荷 SHA-256：`6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0`（外层归档 SHA-256：`5f149735edfdeb58ec969f6850c7f934fbb9073ab44d479e1df1aa067d71fd91`）
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Safeguard-MacStealer_6e4b84389afb_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip`
  * 本地解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Safeguard-MacStealer_6e4b84389afb4683.macho`
