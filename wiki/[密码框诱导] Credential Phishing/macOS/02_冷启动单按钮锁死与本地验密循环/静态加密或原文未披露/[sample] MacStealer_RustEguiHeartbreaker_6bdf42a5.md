# [sample] MacStealer_RustEguiHeartbreaker_6bdf42a5（7.53 MB ARM64 Rust+egui 自绘界面 macOS 窃密器 heartbreaker）

* **攻击类型**：密码框诱导 · 基于 Rust + `egui` 自绘无边框界面模拟系统密码弹窗与无障碍角色映射的 macOS 窃密攻击
* **活跃时间与地区**：2025–2026 年 · 跨地区在野分发（MalwareBazaar 收录样本；原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Heartbreaker-RustStealer`
  * **载荷形态与体积**：`Mach-O arm64` 单架构（Apple Silicon，魔数 `cffaedfe0c000001`，`7,531,952` 字节）
  * **签名与开发痕迹**：Ad-Hoc 临时签名（`adhoc=true`，`signing_id=heartbreaker-e2c97a640967e3f6`，无证书链与 Entitlements）；内置开发者构建路径 `/Users/saaaarwar/.cargo/registry/.../egui` 及 `emilk/egui`、`rerun-io`、`winit`、`accesskit` 依赖痕迹
  * **核心载荷 SHA-256**：`6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18`
  * **外层归档 SHA-256**：`60e0b8317583fa5700ed3fd4940e5827f493fb4259c68677c07f32f31052872d`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Heartbreaker-RustStealer_6bdf42a575d2_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip`；解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Heartbreaker-RustStealer_6bdf42a575d2daee.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ARM64 原生应用伪装投递

* **行为序列与强迫交互**：
  1. 攻击者面向 Apple Silicon（`arm64`）Mac 设备打包并投递 `7,531,952` 字节的 Rust 编译可执行载荷（外层 ZIP 归档 SHA-256 `60e0b831...2872d`）。
  2. 二进制携带 Ad-Hoc 临时签名标识 `heartbreaker-e2c97a640967e3f6`，无任何 Apple Developer ID 签名链与沙箱授权声明，依赖社会工程引导用户运行该伪装应用或更新包。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术（外层投递网页或 DMG 诱导文案未随单包 Mach-O 留存）。

#### 阶段 2：规避原生系统对话框监控的 GPU 自绘窗口初始化

* **行为序列与强迫交互**：
  1. 载荷未采用传统 `osascript display dialog` 或原生 `NSAlert` 调用系统弹窗，而是静态链接 Rust 即时模式 GUI 框架 `egui` / `winit` 与 `OpenGL` / `CoreGraphics` / `CoreVideo` 渲染栈自行绘制窗口像素。
  2. 窗口虽然由 GPU 自绘渲染，但同时导入了 `34` 个 `_NSAccessibility*` 符号（包括 `_NSAccessibilitySecureTextFieldSubrole`、`_NSAccessibilityDialogSubrole`、`_NSAccessibilityPostNotification`）并通过 `accesskit` 将自绘控件映射进 macOS 无障碍控件树，同时读取 `accessibilityChildren`、`accessibilityHitTest:` 与 `accessibilityFocusedUIElement`。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

#### 阶段 3：自绘仿系统无退路模态密码框死循环索密（同序列参照）

* **行为序列与强迫交互**：
  1. 载荷通过自绘对话框渲染高仿 macOS `System Preferences` 样式的密码输入窗体（含隐藏回显的 `SecureTextField` 安全输入子角色与对话框 `Dialog` 子角色），在视觉上伪装系统级授权请求，诱导用户输入本机登录密码。
  2. 在同家族无退路单按钮模态索密序列中，弹窗往往仅保留单一 `Continue` 或 `OK` 确认按钮并剥离 `Cancel` 取消按钮；一旦超时、关闭或输入校验未通过，立即原位重弹同款窗口直至获取真实口令。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的逐字弹窗文案（按钮与提示语未以明文形式出现在静态高价值字符串表中，同序列常见单按钮无退路弹窗样式见下方参照截图）。

![阶段 3 实景 1（同序列行为参照 · 剥离取消键的单按钮 `System Preferences` 死循环索密框）：灰色系统弹窗带有橙色挂锁图标及“Required Application Helper. Please enter password for continue.”提示，下方为蓝框密码输入框与单一蓝色 Continue 按钮（无 Cancel 键）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 3 实景 2（同序列行为参照 · 单 `OK` 按钮无退路模态密码框对照）：同属剥离取消按钮的仿 System Preferences 弹窗，橙色挂锁下提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与单一 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：剪贴板嗅探、子进程派生与窃密持久化

* **行为序列与强迫交互**：
  1. 静态导入符号显示二进制引用了 `_NSPasteboardTypeString` 用于读取系统剪贴板文本内容（可用于捕获口令、助记词或钱包地址），并导入 `_posix_spawn_file_actions_destroy` 表明具备通过 `posix_spawn` 拉起子进程的能力。
  2. 根据归档情报及静态特征分析，该类载荷进一步针对浏览器凭据与加密货币钱包目录实施采集，并结合 `LaunchAgents` 持久化与远端阶段拉取完成外传（注：本样本静态字符串表中 C2 URL 与具体弹窗文本不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 形态与符号规模**：
  * `7,531,952` 字节瘦 `ARM64` Mach-O（魔数 `cffaedfe0c000001`），共含 `15,835` 个符号；Ad-Hoc 临时签名 `signing_id=heartbreaker-e2c97a640967e3f6`（`adhoc=true`，`certs` 与 `entitlements` 均为空）。
* **Rust + `egui` / `winit` 自绘渲染栈实证**：
  * 二进制内残留 Cargo 构建路径 `/Users/saaaarwar/.cargo/registry/.../egui` 及 `emilk/egui`、`rerun-io` 等库标识，链接 `AppKit`、`Carbon`、`OpenGL`、`CoreGraphics`、`ColorSync`、`CoreVideo` 框架。
  * 由于交互控件完全通过 GPU 像素渲染而非标准 `AppKit` `NSButton`/`NSTextField` 实例构建，常规基于原生控件树的文本抓取容易遭遇“空文本”对抗。
* **无障碍与剪贴板敏感 API 锚点**：
  * 导入 `34` 个 `_NSAccessibility*` 符号，包含 `_NSAccessibilitySecureTextFieldSubrole`、`_NSAccessibilityDialogSubrole`、`_NSAccessibilityPostNotification` 及 `_NSAccessibilityPostNotificationWithUserInfo`。
  * 字符串中出现 `accessibilityChildren`、`accessibilityHitTest:`、`accessibilityFocusedUIElement`，用于控件树枚举与交互辅助映射。
  * 导入 `_NSPasteboardTypeString`（剪贴板文本读取）及 `_posix_spawn_file_actions_destroy`（子进程拉起路径）。
* **静态与动态边界说明**：
  * 本地静态字节已确证其 `arm64` Mach-O 形态、`heartbreaker` 符号/路径线索、`egui` 图形渲染栈、`34` 项无障碍对话框/安全输入框角色导入及剪贴板读取接口；但具体逐字诱骗话术、完整外传协议及 C2 域名均未在静态明文字符串表中暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `Banshee macOS窃密器复用Apple XProtect加密算法规避检测` 逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本检索：[6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18](https://bazaar.abuse.ch/sample/6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18/)
  * 核心载荷 SHA-256：`6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18`（外层归档 SHA-256：`60e0b8317583fa5700ed3fd4940e5827f493fb4259c68677c07f32f31052872d`）
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Heartbreaker-RustStealer_6bdf42a575d2_6bdf42a575d2daee3de2530161cb5b1fef6ca78b4abfa74f329d6b6c72890d18.zip`
  * 本地解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Heartbreaker-RustStealer_6bdf42a575d2daee.macho`
