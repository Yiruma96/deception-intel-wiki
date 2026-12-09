# [sample] macOS_JaskaGO_CapCutIntelM1_DMG_7BehavGoSwift_f38a29d9（JaskaGO 假冒 CapCut 安装器 DMG 诱导绕过 Gatekeeper 与窃密实样）

* **攻击类型**：高危权限诱导与密码框诱骗 · 假冒热门视频剪辑软件 DMG 磁盘映像（诱导右键绕过 Gatekeeper + `osascript` 管理员提权弹窗 + 钥匙串/加密钱包窃密 + Launchd 持久化）
* **活跃时间与地区**：2024–2026 年在野流行（Objective-See 公开恶意软件归档样本，归档日期记录 2026-12-07） · 面向全球 macOS 普通创作者及办公人员（搜索投毒分发） · 原文未披露单样本具体感染量与涉案金额
* **涉事软件与样本**：伪装软件 `CapCut`（文件名 `Capcut_Installer_Intel_M1.dmg`，应用捆绑包名/可执行名 `Capcut Studio`，`CFBundleIdentifier` 为 `com.Capcut Studio`，版本 `1.0.0`，最低系统要求 `10.13.0`）；代码签名状态为无签名、未公证（`signed=false`，证书链为空）；恶意家族 `JaskaGO`（Go 语言编译单架构 `x86_64` Mach-O，未压缩 DMG 体积 `12,031,776` 字节，解包镜像体积 `12,023,296` 字节）；关联外联端点字符串 `hxxps://www[.]web3api[.]com`；目标敏感路径与高危能力涵盖 `login.keychain-db` 钥匙串读取、`osascript` 弹窗与提权、`Library/LaunchAgents/` 与 `Library/LaunchDaemons/` 持久化；主载荷 DMG SHA-256 `f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f`；原始归档 `JaskaGO.zip` SHA-256 `ba72cdf849fbcf7cbf2c1e37c946922e8c285c62732ff4caddda7470a88e52f1`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JaskaGO_f38a29d96eee_JaskaGO.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JaskaGO_f38a29d96eee9655.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索投毒与伪装安装包投递

* **行为序列与强迫交互**：
  1. 攻击者以热门视频剪辑软件 **CapCut（剪映国际版）** 为诱饵，将恶意载荷打包为带有 `Intel_M1` 双架构字样的磁盘映像 `Capcut_Installer_Intel_M1.dmg`（实际内含单个 `x86_64` Mach-O，以此吸引 Intel 与 Apple Silicon 芯片用户搜索下载）。
  2. 受害者通过搜索引擎广告或第三方软件下载站获取该 DMG 映像并双击挂载。
* **真实诱骗原话 / 界面文案**：原文未披露下载投放页面的具体诱导文案。

#### 阶段 2：DMG 挂载与图文引导手动绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. DMG 挂载后自动展示内置安装背景图（`has_bg_image=true`），内部放置无签名、未公证的伪造应用 `Capcut Studio`（`com.Capcut Studio`）。
  2. 由于样本无任何 Apple 开发者签名或公证记录，直接双击会触发 macOS Gatekeeper 拦截告警；DMG 背景图通过 `Step 1`、`Step 2` 图文指引及右键菜单截图，诱导受害者对着图标右键点击并选择「Open（打开）」，从而由用户亲手绕过系统安全校验放行执行。
* **真实诱骗原话 / 界面文案**：

> **【样本 DMG 内嵌背景图操作指引原文】**
> * `"Step 1: Right Click on the Icon above"`（第 1 步：右键点击上方图标）
> * `"Step 2: Click on \"Open\""`（第 2 步：点击「Open（打开）」）

![阶段 2 实景（样本实提原图）：提取自 f38a29d96eee9655 DMG 载荷内嵌背景图，展示 Step 1 右键点击图标与 Step 2 在右键菜单点击 Open 以绕过 macOS Gatekeeper 的引导画面](../../../../assets/samples/macos/f38a29d96eee_dmg_background.png)

#### 阶段 3：伪装系统提权弹窗与高危权限/凭据交互

* **行为序列与强迫交互**：
  1. 受害者手动放行 `Capcut Studio` 后，Go 编译的恶意 Mach-O 二进制开始执行（链接 `CoreFoundation` 与 `Security` 框架）。
  2. 静态字节实证该二进制内嵌 `osascript` 调用字符串；按 JaskaGO 同族行为链，恶意程序在后台静默运行或以安装/更新组件名义拉起 `osascript` 伪造系统授权弹窗，索取用户管理员密码以完成后续提权、守护进程注册及系统/辅助功能权限放行（注：因 Go 二进制模块化编译，弹窗逐字提示文案未在静态明文中直出）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为机制）】**
> * 样本静态包含 `osascript` 字符串，但具体密码框提示语未在静态提取的明文串中出现；按 JaskaGO 同族执行行为，进程以「安装或继续系统组件更新」为名弹出仿系统管理员密码输入框并引导放行系统设置控制权。

![阶段 3 实景（同行为序列参照截图）：macOS 系统管理员授权弹窗示例，冒充 com.apple.* 系统组件名义提示输入当前用户密码以允许更改系统配置](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同行为序列参照截图）：macOS「Security & Privacy → Accessibility」辅助功能授权面板示例，伪装进程获准控制电脑后可借跨窗交互与持久化实现防撤权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：钥匙串与加密钱包窃密及 Launchd 持久化驻留

* **行为序列与强迫交互**：
  1. 二进制静态包含 `login.keychain-db` 路径与大量窃密符号（`GetWallets`、`getWalletData`、`processWallet`、`*grinch.Wallet`、`json:"wallets"`、`json:"keychain"`、`Keychain`），用于定向枚举并结构化采集本地钥匙串凭据与加密货币钱包数据（并结合同族特征采集浏览器配置文件）。
  2. 二进制同时包含 `launchctl`、`Library/LaunchAgents/`、`Library/LaunchDaemons/` 及含 `RunAtLoad` 字样的拼接字符串，通过写入启动项并调用 `launchctl` 注册常驻守护任务，实现重启自启与持久控制。
  3. 样本硬编码关联 `hxxps://www[.]web3api[.]com` 字符串，并内含 gRPC/balancer 运行时通信组件以支撑后续数据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 与包结构元数据**：
  * 挂载载体：`Capcut_Installer_Intel_M1.dmg`（`12,031,776` 字节，解包后 `12,023,296` 字节），含 1 个未签名 `x86_64` Mach-O（`macho_count=1`，`sym_count=19398`，`code_sig.signed=false`，`certs=[]`），内置诱导绕过 Gatekeeper 的 DMG 背景图（`has_bg_image=true`）。
  * `Info.plist` 字段：
    ```text
    CFBundleIdentifier = "com.Capcut Studio"
    CFBundleName       = "Capcut Studio"
    CFBundleExecutable = "Capcut Studio"
    CFBundleVersion    = "1.0.0"
    LSMinimumSystemVersion = "10.13.0"
    LSUIElement        = false
    ```
* **Go 工具链指纹与框架链接**：
  * 链接系统框架：`CoreFoundation`、`Security`。
  * 二进制字符串显露完整 Go 编译器与标准库指纹：`ZgotmplZ`、`x/net/html` 实体表（`DDotrahd;`、`DotEqual;`、`Integral;` 等）、`hxxps://protobuf[.]dev/reference/go/faq`，以及 Go gRPC / `balancer` 运行时符号。
* **窃密、弹窗与持久化关键静态符号/字符串**：
  * 窃密与序列化结构：`GetWallets`、`getWalletData`、`processWallet`、`*grinch[.]Wallet`、`json:"wallets"`、`json:"keychain"`、`Keychain`、`BasePath`、`Profiles`、`login[.]keychain-db`、`hxxps://www[.]web3api[.]com`。
  * 提权与持久化命令/路径：`osascript`、`launchctl`、`Library/LaunchAgents/`、`Library/LaunchDaemons/`、`RunAtLoad`（拼接字符串）。
* **静态与动态分析边界**：DMG 伪装结构、`Info.plist` 品牌冒充、未签名状态、Go 窃密符号及 `osascript` / `launchctl` / `login.keychain-db` 字符串均为本地字节实证；但样本在静态明文串中未出现 Swift 运行时符号、多架构 Fat 切片（文件名标注 `Intel_M1` 实为单架构 `x86_64`），且 `osascript` 弹窗逐字提示文案、实际钱包/浏览器窃密外传报文须依赖动态沙箱执行进一步取证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样静态逆向分析档案，未附外部独立网页报道链接（原始样本源自 Objective-See 公开恶意软件样本归档库）。
* **真实下载样本**：
  * 样本池：Objective-See 公开恶意软件归档（`JaskaGO.zip`）
  * 完整 SHA-256（DMG 主载荷）：`f38a29d96eee9655b537fee8663d78b0c410521e1b88885650a695aad89dbe3f`
  * 原始归档 SHA-256（`JaskaGO.zip`）：`ba72cdf849fbcf7cbf2c1e37c946922e8c285c62732ff4caddda7470a88e52f1`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/JaskaGO_f38a29d96eee_JaskaGO.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/JaskaGO_f38a29d96eee9655.dmg`
    * 本地解包实体路径：[Capcut_Installer_Intel_M1.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f38a29d96eee9655/Capcut_Installer_Intel_M1.dmg)
