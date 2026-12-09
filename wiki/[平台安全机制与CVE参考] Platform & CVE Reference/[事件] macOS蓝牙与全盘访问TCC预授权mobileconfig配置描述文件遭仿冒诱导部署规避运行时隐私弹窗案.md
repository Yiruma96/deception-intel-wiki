# [事件] macOS蓝牙与全盘访问TCC预授权mobileconfig配置描述文件遭仿冒诱导部署规避运行时隐私弹窗案

* **攻击类型**：高危权限诱导 · 伪造 MDM 配置描述文件（`.mobileconfig`）滥用 PPPC 与系统扩展预授权规避运行时 TCC 隐私弹窗
* **活跃时间与地区**：覆盖 macOS 11 Big Sur 至 macOS 15 Sequoia、macOS 26 Tahoe 及 macOS 27 Golden Gate 架构演进（SentinelOne / Guardz 与 ThreatDown 官方 MDM 部署规范更新至 2025 年 9 月） · 全球企业与个人 macOS 终端
* **涉事软件与样本**：机制分析参照的正规企业安全配置规范涉及 SentinelOne macOS Agent（官方 Team ID `4AYE5J54KN`，包含 `com.sentinelone.sentineld`、`com.sentinelone.sentineld-helper`、`com.sentinelone.sentineld-shell`、`com.sentinelone.sentinel-helper`、`com.sentinelone.network-monitoring`、`com.sentinelone.extensions-wrapper` 等组件）及 Malwarebytes / ThreatDown Nebula（`Malwarebytes_Protection_profile_general.mobileconfig` 与 `Threatdown Protection - Malicious Web Access Control (MWAC).mobileconfig`）；核心配置载荷涵盖 `com.apple.TCC.configuration-profile-policy`（`SystemPolicyAllFiles`、`BluetoothAlways`）、`com.apple.system-extension-policy`（含 `NonRemovableFromUISystemExtensions`、`NonRemovableSystemExtensions`）、`com.apple.webcontent-filter`、DNS 代理配置及根证书载荷。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒企业安全代理配置描述文件与策略伪装

* **行为序列与强迫交互**：
  1. macOS 允许企业借助 Jamf、Workspace ONE、Kandji 等 MDM 平台预先下发 `.mobileconfig` 配置描述文件，在安装端点安全软件前代用户批量批准完全磁盘访问（FDA）、常驻蓝牙（macOS 14+）、系统扩展、Web 内容过滤与 DNS 代理权限，从而消除终端运行时的授权弹窗。
  2. 攻击者利用企业 IT 人员和终端用户对安全代理部署流程的熟悉，伪造显示名称与说明仿冒知名安全厂商（如 `SentinelOne - Privacy Control` 等）的 `.mobileconfig` 文件，但将策略底层绑定的 `Identifier` 与 `CodeRequirement` 中的开发者证书组织标识（`subject.OU`）篡改为攻击者控制的签名证书。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 档案背景指出，攻击者常冒充企业 IT 部门或安全厂商升级通知，将伪造的 `.mobileconfig` 描述文件包装为“安全合规组件或远程运维白名单配置”，诱导管理员或员工在安装配套软件前先行部署。

#### 阶段 2：诱导导入配置描述文件并触发系统级策略生效

* **行为序列与强迫交互**：
  1. 受害管理员或用户按部署文档在 MDM 控制台上传并下发该描述文件，或在终端设备管理中批准安装，使 `PayloadScope: System` 与禁止移除策略（`PayloadRemovalDisallowed`）在目标 Mac 生效。
  2. 在 macOS Sequoia 15 及更高版本中，系统将扩展管理集中至 **System Settings → General → Login Items & Extensions → Network Extensions**，未经 MDM 预授权的扩展会在此处弹出提示要求用户手动启用，而预授权描述文件则可直接绕过用户交互静默放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：macOS Sequoia 15 系统设置「General → Login Items & Extensions」中的 Network Extensions 管理入口](../assets/report_screenshots/p1_perm/support-guardz-com-6ac92dce2f_bfb3a79a.png)

#### 阶段 3：静默授予高危隐私权限并锁定界面撤权开关

* **行为序列与强迫交互**：
  1. 描述文件内的 PPPC 载荷（`com.apple.TCC.configuration-profile-policy`）生效后，匹配对应 `Bundle ID` 与 `CodeRequirement` 的程序无需触发运行时 TCC 弹窗即可自动获得完全磁盘访问（`SystemPolicyAllFiles`）与常驻蓝牙（`BluetoothAlways`）权限。
  2. 同时，`com.apple.system-extension-policy` 与 `com.apple.webcontent-filter` 载荷可自动批准网络监控扩展和套接字过滤；在 macOS Sequoia 15+ 上，若结合 `NonRemovableFromUISystemExtensions` 或 `NonRemovableSystemExtensions` 选项，用户虽能在系统设置中查看扩展详情，但开关将被锁定而无法在界面上直接停用或移除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：macOS Sequoia 15 网络扩展详情弹窗，启用 NonRemovableFromUISystemExtensions 后扩展开关被锁定不可在界面关闭](../assets/report_screenshots/p1_perm/support-guardz-com-6ac92dce2f_f508311c.png)

#### 阶段 4：配套载荷零弹窗启动并接管全盘与网络数据

* **行为序列与强迫交互**：
  1. 配套植入的恶意守护进程或网络扩展随后落地启动，凭借已生效的预授权策略直接命中系统白名单。
  2. 整个运行过程中不会向用户弹出任何 TCC 隐私授权或网络过滤确认提示，使攻击者得以静默遍历全盘敏感文件、访问蓝牙资源或监控过滤整机网络流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危预授权载荷体系**：依据 Guardz 与 ThreatDown 官方 MDM 规范，能够完全规避运行时弹窗的核心描述文件载荷包括四类——PPPC 隐私控制（`com.apple.TCC.configuration-profile-policy`，通过 `SystemPolicyAllFiles` 与 macOS 14+ 新增的 `BluetoothAlways` 放行磁盘与蓝牙访问）、系统扩展策略（`com.apple.system-extension-policy`，借助 `AllowedSystemExtensions` 及 macOS 15+ 的 `NonRemovableFromUISystemExtensions` / `NonRemovableSystemExtensions` 实现静默加载与防界面卸载）、Web 内容过滤（`com.apple.webcontent-filter`，可启用套接字级过滤）以及 DNS 代理与受信任证书配置。
* **代码签名绑定与品牌冒用核验边界**：macOS 在执行 PPPC 与过滤策略时并非依据可读显示名称（`PayloadDisplayName` / `PayloadOrganization`）鉴权，而是严格校验 `Identifier` 与 `CodeRequirement` 中的 `certificate leaf[subject.OU]`（例如 SentinelOne 官方 Team ID 为 `4AYE5J54KN`）。因此端侧防御与 MDM 审计的核心在于交叉核验描述文件宣称的厂商身份与实际 `CodeRequirement` 签发 Team ID 是否一致，阻断“换壳签名”的仿冒描述文件部署。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS TCC Full Disk Access & BluetoothAlways mobileconfig CodeRequirement Architecture - Guardz Security Docs](https://support.guardz.com/en/articles/10324412-installing-sentinelone-macos-agents-with-mdm-tools)
  * [macOS MDM Configuration Files: Allowed System Extensions, DNS Proxy & Certificates - ThreatDown Docs](https://support.threatdown.com/hc/en-us/articles/15240796292627-MDM-configuration-files-for-macOS-in-Nebula)
