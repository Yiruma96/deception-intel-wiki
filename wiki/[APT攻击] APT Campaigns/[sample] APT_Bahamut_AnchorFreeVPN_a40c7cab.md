# [sample] Bahamut APT 重打包 AnchorFree VPN 与无障碍窃密间谍样本（SECURE VPN / a40c7cab）

* **攻击类型**：APT 定向安卓间谍软件攻击（重打包商业 AnchorFree VPN 客户端掩护 + 工业化统一植入无障碍监视服务 + 分步关闭电池优化保活教学 + `FLAG_SECURE` 探测与动态 DEX 加载）
* **活跃时间与地区**：2025–2026 年捕获（`live_malwarebazaar`） · 南亚雇佣兵式 APT 组织 **Bahamut** 定向间谍行动 · 原档案未披露具体发案起数、感染总量或涉案金额。
* **涉事软件与样本**：
  * **恶意家族**：`Bahamut`
  * **伪装应用名与包名**：`SECURE VPN` / `com.secure.vpn`（`minSdk=23 -> targetSdk=29`，约 30.4 MB）
  * **商业 VPN SDK 掩护组件**：AnchorFree SDK（`AFVpnService` + 原生库 `libhydra.so`）
  * **恶意植入服务**：`com.example.monitoring.system.services.MasterAccessibilityService`
  * **签名证书**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain`（AOSP 通用调试/测试签名密钥）
  * **高危权限与敏感 API**：`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`、`vpn_service_prepare`
  * **样本哈希**：SHA-256 `a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_a40c7cabf874_a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_a40c7cabf874517f.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/a40c7cabf874517f/a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业 VPN 重打包伪装与侧载接触

* **行为序列与强迫交互**：
  1. 攻击者使用常见 AOSP 测试证书对 30.4 MB 商业 AnchorFree VPN 应用（`com.secure.vpn` / `SECURE VPN`）进行重打包，完整保留 `AFVpnService` 与 `libhydra.so` 原生库以提供真实可用的 VPN 连接功能，以此降低目标警觉。
  2. 应用通过 Bahamut 定向投递渠道（如仿冒官网或社交私信诱饵）诱导受害者下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露安装前的社交工程推广话术；应用界面显示名称为 `"SECURE VPN"`。

#### 阶段 2：诱导开启无障碍服务与分步电池优化白名单教学

* **行为序列与强迫交互**：
  1. 目标启动应用后，除正常请求 `VpnService` 隧道授权外，木马进一步诱导用户为其启用内置无障碍服务 `MasterAccessibilityService`。
  2. 为防止恶意服务在后台被安卓系统的省电策略查杀，应用内嵌明确的操作教学文案，手把手指导受害者前往系统设置手动关闭该应用的电池优化限制。
* **真实诱骗原话 / 界面文案**：

> **【应用内手动关闭电池优化引导文案】**
> * `"In most Android devices, open Android's Setting-->Battery-->Battery optimization"`（在绝大多数安卓设备上，打开系统的“设置 --> 电池 --> 电池优化”）

#### 阶段 3：系统高危权限获取与防截屏窗口探测

* **行为序列与强迫交互**：
  1. 在获得无障碍绑定（`BIND_ACCESSIBILITY_SERVICE`）、系统悬浮窗（`SYSTEM_ALERT_WINDOW`）、短信读取（`READ_SMS`）与通讯录读取（`READ_CONTACTS`）等高敏权限后，恶意服务常驻后台。
  2. 针对启用了防截屏/防录屏保护的敏感通讯或金融应用，木马调用 `flag_secure_check` 检测目标窗口的 `FLAG_SECURE` 状态，并配合 `type_accessibility_overlay` 与 `keyguard_pin_check` 准备屏幕覆盖与锁屏探测条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗文案。

#### 阶段 4：无障碍节点遍历窃密与动态 DEX 载荷扩展

* **行为序列与强迫交互**：
  1. 木马通过 `AccessibilityNodeInfo` 与 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content` 接口持续遍历前台应用窗口节点树，直接窃取屏幕展示内容、通讯录及短信等高敏情报。
  2. 同时具备 `dynamic_dex_loader`（动态 DEX 加载）与 `package_installer_session` 能力，支持在驻留期按需加载扩展模块或发起后续安装会话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 明文结构**：
  * 本地落盘 APK 约 30.4 MB，未加壳（`packer_hits` 为空），内含 `5` 个未加密 DEX 文件（总计 `16,103,844` 字节）及 `1` 份内嵌 HTML/JS 资产。
  * 签名信息显示使用常见测试/调试证书：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain`。
* **Manifest 权限与重打包载体特征**：
  * `AndroidManifest.xml` 全量声明 `23` 项权限（核心能力覆盖 `19` 项高敏配置），明文包含 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`。
  * 保留商业 AnchorFree VPN 组件 `AFVpnService` 与原生动态库 `libhydra.so`，在此基础上直接植入与 Bahamut 其他 OpenVPN 变体（如 `b65a8edc`）完全同名的组件：`com.example.monitoring.system.services.MasterAccessibilityService`。
* **DEX 敏感 API 实证列表**：
  * 无障碍与窗口操作：`AccessibilityService`、`AccessibilityNodeInfo`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`type_accessibility_overlay`
  * 防护绕过与系统探测：`flag_secure_check`、`keyguard_pin_check`
  * 动态扩展与 VPN 伪装：`dynamic_dex_loader`、`package_installer_session`、`vpn_service_prepare`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 `MalwareBazaar` 实样与本地确定性 APK Manifest+DEX 取证分析整理；关联母事件档案见 `[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：SHA-256 `a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_a40c7cabf874_a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_a40c7cabf874517f.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/a40c7cabf874517f/a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk`）
