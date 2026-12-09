# [sample] MacSync 伪造 Trezor Suite 硬件钱包客户端直连 C2 窃取冷钱包助记词样本剖析

* **攻击类型**：macOS 密码框诱导 · 假冒硬件钱包桌面客户端结合前置系统模态密码框与 WebKit 助记词钓鱼页
* **活跃时间与地区**：2025–2026 年在野活跃 · 面向 macOS 加密货币硬件钱包用户群体（样本归档自 MalwareBazaar 实样池，未披露具体受害区域与定量统计）
* **涉事软件与样本**：
  * **伪装应用与签名标识**：伪装官方硬件钱包客户端 `Trezor Suite`，Mach-O `CodeDirectory` 填报 `signing_id = io.trezor.TrezorSuite`，但仅为 `Ad-Hoc` 临时签名（`signed=true`、`adhoc=true`、`certs=[]`、`entitlements=[]`），无 SatoshiLabs 官方 Developer ID 证书链
  * **恶意家族**：`MacSync-TrezorTrojan`（`MacSync` 家族）
  * **C2 基础设施**：`hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf16d203da41a9418b8f09dfa8e2e54592009b01bc9610d4df`（与同家族一阶段 AppleScript `81b40952` 的下载端点 `jmpbowl[.]space/trezor/...` 同源）
  * **样本哈希与体积**：核心载荷 SHA-256 `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c`（`139,120` 字节 Universal Fat Mach-O，双架构 `x86_64` + `arm64`）；关联归档 SHA-256 `838cfbe38060c0f7936fc265f8de6f3071839747f3004a22a1c2128699ade680`
  * **本地样本路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-TrezorTrojan_3dafc00c3c65_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-TrezorTrojan_3dafc00c3c65b1ab.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（数据泄露通知诱饵与前置调包）

* **行为序列与强迫交互**：
  1. 攻击者以假冒 Trezor 硬件钱包官方数据泄露通知邮件或钓鱼网页为诱饵，诱导受害者下载并打开伪装的「Trezor Suite」安装包或更新程序。
  2. 在同源多阶段攻击链中，一阶段 AppleScript（`81b40952`）先从 `jmpbowl[.]space/trezor/...` 拉取本二阶段木马化二进制文件，用于替换或冒充本机正版硬件钱包桌面客户端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装落盘与签名身份绕过

* **行为序列与强迫交互**：
  1. 本样本为 `139,120` 字节的 `Mach-O Universal Fat` 可执行文件，同时包含 `x86_64` 与 `arm64` 双架构切片，兼容 Intel 与 Apple Silicon 机型。
  2. 其 `CodeDirectory` 主动填报官方包标识 `io.trezor.TrezorSuite` 以冒充正版组件，但实际仅为 `Ad-Hoc` 临时签名，未携带任何 SatoshiLabs 官方签名证书与授权列表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与密码 / 助记词诱导

* **行为序列与强迫交互**：
  1. 按 `MacSync` 硬件钱包木马家族通用行为模式，应用启动后先借助原生 `AppKit` / `Cocoa` 窗口在展示任何真实主界面之前弹出模态系统密码框，借初始化或安全组件校验名义诱导用户输入 macOS 开机密码。
  2. 随后依托内嵌 `WebKit` 视图连接远端 C2 启动端点 `hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf...`，渲染高仿硬件钱包解锁或恢复界面，诱导受害者输入 24 词冷钱包助记词或钱包密码并点击解锁按钮。
  3. 需要说明的静态边界：本 139 KB 二进制静态字符串表中未明文硬编码弹窗与助记词表单的逐字文案，相关界面文案主要通过 WebKit 远程加载或由同族克隆站模板还原。
* **真实诱骗原话 / 界面文案**：

> **【同族模态密码框参考文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。请输入您的密码以允许此操作。）
>
> **【同族硬件钱包解锁与助记词恢复页参考文案】**
> * `"Your Trezor device is locked. Enter your recovery phrase to unlock."`（您的 Trezor 设备已锁定。请输入您的恢复短语以解锁。）
> * `"Enter your recovery phrase"`（输入您的恢复短语）
> * `"Your recovery phrase is the secret list of words that you backed up when you first set up your Ledger device. Ledger does not keep a copy of your recovery phrase."`（您的恢复短语是您在首次设置 Ledger 设备时备份的秘密词组列表。Ledger 不会保留您恢复短语的副本。）
> * 交互按钮：`"Unlock"`（解锁） / `"Continue"`（继续） / `"Recover"`（恢复）

![阶段 3 实景（同序列系统模态框参照）：高仿 System Preferences 单按钮密码弹窗，橙色挂锁图标搭配 System Preferences wants to make changes. Type your password to allow this. 提示与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

![阶段 3 实景（同家族助记词钓鱼页参照）：浏览器/WebKit 内高仿硬件钱包恢复短语页面，标题为 Enter your recovery phrase，含 24 格助记词输入框与 Recover 按钮](../../../../assets/samples/macos/ref_lab_huntress_macsync_ledger_seed.png)

#### 阶段 4：凭据回传与假损坏报错退场掩护

* **行为序列与强迫交互**：
  1. 受害者输入的冷钱包 24 词助记词及系统口令被回传至同源 C2 `hxxps://jmpbowl[.]space/trezor/start/a754c907...`，攻击者据此接管硬件钱包资产；本 Mach-O 符号表未检出驻留持久化特征，呈一次性凭据收割形态。
  2. 在同家族标准退场序列中，窃密完成后程序会主动弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」系统警告窗口，诱导用户自行点击推出 DMG，从而掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同序列退场掩护假报错弹窗参考文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）
> * 按钮：`"Eject Disk Image"`（推出磁盘映像） / `"Cancel"`（取消）

![阶段 4 实景（同序列退场掩护态参照）：窃密完成后弹出黄色三角警告图标的假应用损坏报错窗，诱导点击 Eject Disk Image 掩盖窃密行为](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与架构特征**：
  * 文件头魔数：`cafebabe00000002`（Universal Fat Mach-O，双架构 `x86_64` + `arm64`），总计 `139,120` 字节，`ncmds = 22`，`sym_count = 62`。
  * 依赖系统框架：`AppKit`、`Cocoa`、`CoreFoundation`、`Foundation`、`WebKit`、`libobjc.A`。
* **代码签名伪冒特征**：
  * `code_sig.signing_id = "io.trezor.TrezorSuite"`、`signed = true`、`adhoc = true`、`certs = []`、`entitlements = []`，属典型的无证书链 Ad-Hoc 自签冒充官方 Bundle ID。
* **Objective-C 方法与 C2 通信锚点**：
  * 符号表检出核心 WebKit 认证挑战与用户活动代理方法：
    * `webView:didReceiveAuthenticationChallenge:completionHandler:`
    * `webView:authenticationChallenge:shouldAllowDeprecatedTLS:`
    * `application:didUpdateUserActivity:`
  * 二进制字符串内嵌唯一硬编码 C2 端点：
    * `hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf16d203da41a9418b8f09dfa8e2e54592009b01bc9610d4df`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样独立逆向档案，暂无外部权威网页报告链接（关联事件档案见同目录 `[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案.md`）。
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（本地实测在野样本归档）
  * **核心载荷 SHA-256**：`3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-TrezorTrojan_3dafc00c3c65_3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-TrezorTrojan_3dafc00c3c65b1ab.macho`
