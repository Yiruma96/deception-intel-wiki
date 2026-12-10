# [sample] macOS 2026-12 PamStealer 仿冒开源剪贴板工具 Maccy.dmg（734 KB HFS 压缩镜像实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 热门开源剪贴板工具伪装投递（`Maccy.dmg`）、DMG 背景图诱导绕过 Gatekeeper 启动、双弹窗与本地 `libpam` 实时验密递增报错重弹窃密
* **活跃时间与地区**：2026 年 12 月 4 日（MalwareBazaar 实时捕获，情报标签含 `HUN` / `PamStealer`） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体感染数量与涉案总金额
* **涉事软件与样本**：伪装软件 `Maccy.dmg`（仿冒开源 macOS 剪贴板管理器 `Maccy`，`734,038` 字节 UDIF `zlib` 压缩 `Apple_HFS` 磁盘镜像）；恶意家族 `PamStealer`（`PamStealer-FakeMaccy-DMG`）；SHA-256 `140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PamStealer-FakeMaccy-DMG_140ee28ff537_140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PamStealer-FakeMaccy-DMG_140ee28ff5371a78.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO/克隆站投递仿冒 `Maccy.dmg` 与 DMG 背景图诱导启动

* **行为序列与强迫交互**：
  1. 攻击者利用剪贴板管理工具 `Maccy` 在开发者与重度办公人群中的高频刚需（且该类工具通常需较高系统权限）作为伪装掩护，通过搜索引擎广告或克隆下载站投放伪造的 `Maccy.dmg`。
  2. 受害者下载并挂载 `Maccy.dmg` 后，镜像内嵌定制诱导背景图，明确引导用户先双击图标、再通过快捷键启动（`⌘+R` 或右键运行），借此引导用户主动绕过 macOS Gatekeeper 对未公证应用的首次拦截。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 内嵌诱导背景图实提逐字原话（SHA-256 前缀 `140ee28ff537`，见图 1）】**
> * 顶部品牌伪装：`"Maccy"`（配合羽毛剪贴板图标）
> * 步骤 1 指引：`"STEP 1 Double-click the icon →"`（第 1 步：双击图标 →）
> * 步骤 2 指引：`"STEP 2 Press ⌘+R (or ▶) to get started"`（第 2 步：按 ⌘+R（或 ▶）开始）
> * 底部说明：`"Clipboard manager for macOS"`（macOS 剪贴板管理器）

![阶段 1 实景（本样本实提载荷背景图）：Maccy.dmg 挂载后展示的 STEP 1 双击与 STEP 2 按 ⌘+R 启动诱导界面](../../../../assets/samples/macos/140ee28ff537_dmg_background.png)

#### 阶段 2：伪双按钮高仿系统授权框索密与取消拦截重弹

* **行为序列与强迫交互**：
  1. 据 Jamf 对 `PamStealer` 家族的动态逆向剖析，恶意程序首次启动后在进程内直接利用原生 `NSAlert` 等控件渲染高仿 macOS 系统授权弹窗，并刻意保留 `Cancel`（取消）与 `OK`（好）双按钮，模拟真实系统 `SecurityAgent` 认证界面以降低用户戒心。
  2. 受害者若点击取消，弹窗仍会循环拦截重弹，迫使其在第一弹密码框中输入开机口令。
* **真实诱骗原话 / 界面文案**：本样本 DMG 卷内可执行文件尚未静态解包提取，弹窗逐字文本未在容器层明文出现；同行为序列带 `Cancel / OK` 伪双按钮的高仿系统授权框实景参见下方参照图。

> **【同行为序列伪双按钮授权框参照界面实景文案（见图 2）】**
> * 授权主体提示：`"com.apple.audio.driver2 wants to make changes."`（com.apple.audio.driver2 想要进行更改。）
> * 操作要求：`"Enter your password to allow this."`（请输入您的密码以允许此操作。）
> * 表单与按钮：`"User Name: user"`（用户名：user） / `"Password:"`（密码：） / `"Cancel"`（取消） / `"OK"`（好）

![阶段 2 实景（同行为序列参照）：保留 Cancel 与 OK 双按钮、预填用户名的 macOS 系统授权假密码框](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：`libpam` 本机验密递增报错重弹与双弹窗钥匙串窃密

* **行为序列与强迫交互**：
  1. 在 `PamStealer` 家族流程中，当受害者留空提交或故意输入错误密码时，恶意进程并非直接放行，而是调用系统 `libpam`（类似 `dscl` / `CSIdentity`）在本地核验输入口令的真伪。
  2. 一旦验密失败，弹窗随即切换为带错误计数与重输提示的递增报错状态，迫使用户交出真实 macOS 登录密码；随后再以第二弹窗收集附加应用凭据，并读取和打包钥匙串（Keychain）、浏览器密码库/Cookie 及加密钱包资产上传至 C2，部分变体同时借助 `LaunchAgent` 维持持久化。
* **真实诱骗原话 / 界面文案**：本样本 DMG 内层载荷未在静态阶段提取，以下报错重弹文案源自同行为序列参照实景。

> **【同行为序列验密失败递进报错态参照界面实景文案（见图 3）】**
> * 窗口标题：`"System Preferences"`（系统偏好设置）
> * 错误提示：`"Incorrect password. Please try again. (4/10)"`（密码不正确，请重试。（4/10））
> * 确认按钮：`"Continue"`（继续）

![阶段 3 实景（同行为序列参照）：本地验密失败后展示 Incorrect password. Please try again. (4/10) 的递进重输密码框](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

---

### 真实样本静态逆向与代码对抗特征

* **UDIF `zlib` 压缩 HFS 磁盘镜像实测结构**：
  * 磁盘镜像原始体积 `734,038` 字节，文件头以 `zlib` 流魔数 `78da636018054318` 起始，尾部 Apple Plist 声明为 `disk image (Apple_HFS : 4)`。
  * UDIF 容器解析正常完成，解压缩后总体积 `2,062,336` 字节，已直接提取出内置安装诱导背景图（`140ee28ff537_dmg_background.png`）。
* **静态解包可见性边界**：
  * 在当前解包粒度下，未从该 HFS+ 卷内提取出内层 Mach-O 可执行文件、`Info.plist`、脚本、代码签名证书或明文 C2 URL，因此本样本静态字节仅直接证实了 UDIF/zlib 压缩容器结构及仿冒 `Maccy` 安装引导背景图诱饵。
  * 阶段 2 与阶段 3 中的原生 `NSAlert` 双弹窗诱骗、`libpam` 本机密码校验循环及钥匙串/浏览器窃密外传链路，均系依据 Jamf 公开报告中对 `PamStealer` 家族的动态分析记录进行对照还原，内层 Mach-O 行为尚待 HFS+ 卷深度提取或动态运行补证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Jamf Threat Labs — PamStealer: A Rust-Based macOS Infostealer That Validates Credentials Through PAM](https://www.jamf.com/blog/pamstealer-a-rust-based-macos-infostealer-that-validates-credentials-through-pam)
  * [MalwareBazaar 样本归档（Maccy.dmg）](https://bazaar.abuse.ch/sample/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1](https://bazaar.abuse.ch/sample/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1)
  * SHA-256：`140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PamStealer-FakeMaccy-DMG_140ee28ff537_140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PamStealer-FakeMaccy-DMG_140ee28ff5371a78.dmg`
  * 本地归档实样路径：`corpus/samples/unpacked/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.dmg`、`corpus/samples/raw/140ee28ff5371a78/140ee28ff5371a780cab77a98dd37f9967175d2b000ef37464af5ed71068e5c1.zip`
