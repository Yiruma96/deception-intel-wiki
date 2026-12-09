# [sample] Bahamut APT 重打包 OpenVPN 与 MasterAccessibilityService 间谍样本（SecureVPN / b65a8edc）

* **攻击类型**：APT 定向安卓间谍软件攻击（功能完整 OpenVPN 客户端重打包掩护 + 无障碍服务稳定性借口诱导 + `MasterAccessibilityService` 聊天与系统情报窃取）
* **活跃时间与地区**：2025–2026 年捕获（`live_malwarebazaar`） · 南亚雇佣兵式 APT 组织 **Bahamut** 定向间谍行动 · 原档案未披露具体发案起数、感染总量或涉案金额。
* **涉事软件与样本**：
  * **恶意家族**：`Bahamut`
  * **伪装应用名与包名**：`SecureVPN` / `com.openvpn.secure`（`minSdk=21 -> targetSdk=31`，实测 `33,214,409` 字节，与 `767744f4` 同属 `com.openvpn.secure` 包簇的不同变体）
  * **合法功能掩护底座**：真实 `OpenVPNService`、多语言 OpenVPN 诊断文案及双架构（`armeabi-v7a`、`x86`）`14` 个原生库（含 `libopenvpn.so`、`libovpn3.so`、`libjbcrypto.so`、`libovpnexec.so`）
  * **恶意植入服务**：`com.example.monitoring.system.services.MasterAccessibilityService`
  * **签名证书**：APK 内含 `META-INF/GOOGLE.RSA`；元数据记录为 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain`（AOSP 常见测试密钥）
  * **高危权限与敏感 API**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`
  * **样本哈希**：SHA-256 `b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_b65a8edc06bb_b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_b65a8edc06bbeb59.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/b65a8edc06bbeb59/b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：完整可用 OpenVPN 客户端重打包掩护接触

* **行为序列与强迫交互**：
  1. 攻击者将开源 OpenVPN 客户端进行重打包，保留完整可用的 `OpenVPNService`、多语言诊断界面及全套原生库，伪装为正常翻墙工具 `SecureVPN`（`com.openvpn.secure`）投递给目标。
  2. 受害者安装并连接 VPN 后可正常使用网络代理功能，从而显著降低对应用额外权限请求的戒备心理。
* **真实诱骗原话 / 界面文案**：原文未披露安装前渠道推广话术；应用显示名称为 `"SecureVPN"`。

#### 阶段 2：以“稳定 VPN”为由诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 在提供基础 VPN 服务的同时，应用内弹窗以保障 VPN 稳定运行为借口，诱导用户在系统设置中开启全局无障碍服务 `com.example.monitoring.system.services.MasterAccessibilityService`（`BIND_ACCESSIBILITY_SERVICE`）。
  2. 同步请求或声明悬浮窗（`SYSTEM_ALERT_WINDOW`）、短信读取（`READ_SMS`）、通讯录读取（`READ_CONTACTS`）与已安装应用查询（`QUERY_ALL_PACKAGES`）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以“为稳定 VPN 开启无障碍”为理由在应用内弹出授权引导，诱导受害者开启全局无障碍服务。

#### 阶段 3：锁屏状态探测、悬浮覆盖与安装会话能力就绪

* **行为序列与强迫交互**：
  1. 驻留后，木马调用 `vpn_service_prepare` 维持 VPN 隧道表象，并借助 `type_accessibility_overlay` 结合 `keyguard_pin_check` 具备无障碍覆盖界面及锁屏 PIN 状态检查能力。
  2. 内置 `package_installer_session` 与 `webview_js_interface` 接口，为扩展组件投递与网页脚本交互预留通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：定向采集加密聊天软件与本地敏感数据

* **行为序列与强迫交互**：
  1. `MasterAccessibilityService` 依托 `a11y_window_content`、`a11y_find_by_text` 与 `a11y_find_by_id` 持续监听并读取前台屏幕节点树；据原档案披露，该机制主要针对 WhatsApp、Telegram、Signal 等加密即时通讯应用窃取聊天记录。
  2. 结合 `READ_SMS` 与 `READ_CONTACTS` 权限同步收集受害设备上的短信及联系人资料。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与原生库实证结构**：
  * 本地实测 APK 体积为 `33,214,409` 字节（约 33.2 MB），包含 `1,183` 个 ZIP 条目、`16` 个未加壳 DEX 文件（`packer_hits` 为空），并携带涵盖 `armeabi-v7a` 与 `x86` 双架构的 `14` 个 `.so` 动态库（包括 `libopenvpn.so`、`libovpn3.so`、`libjbcrypto.so`、`libovpnexec.so`）。
  * 签名文件包含 `META-INF/GOOGLE.RSA`；元数据记录签名证书为 `Common Name: Android` 等 AOSP 通用测试密钥。
* **Manifest 权限与核心植入组件**：
  * 权限与字符串特征明文命中：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`（原档案记录约 `19` 项精简权限配置；静态节选未对 `packageName`/`versionCode` 做单独二次抽取）。
  * 核心恶意服务组件：`com.example.monitoring.system.services.MasterAccessibilityService`（与 `a40c7cab` AnchorFree 底座变体使用完全相同的包类路径，印证同一套工业化植入模块）。
* **DEX 敏感 API 命中清单（8 项）**：
  * `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`。
* **静态分析边界说明**：当前核验基于 ZIP/DEX 元数据与权限字符串静态提取，证实了完整 OpenVPN 原生库外壳、无障碍/短信/联系人权限及 8 项 DEX 敏感能力；DEX 方法级反编译与具体 C2 服务器域名尚未在本轮静态取证中展开。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 `MalwareBazaar` 实样与本地静态元数据取证整理；关联母事件档案见 `[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：SHA-256 `b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_b65a8edc06bb_b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_b65a8edc06bbeb59.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/b65a8edc06bbeb59/b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk`）
