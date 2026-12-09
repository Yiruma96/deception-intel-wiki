# [sample] APT_Bahamut_SecureVPN_FlagSecure_a7129007（Bahamut APT 假 SECURE VPN 样本：AOSP 测试密钥签名与无障碍、VPN 协同监控）

* **攻击类型**：APT 定向移动间谍攻击 · 假冒免费 VPN 客户端重打包并协同滥用 `VpnService` 与无障碍服务监控受保护通讯界面
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar_Live）；关联南亚定向间谍组织 Bahamut APT 移动监控行动（单包实样档案，原文未披露具体发案数与受害人数）
* **涉事软件与样本**：
  * **伪装应用**：`SECURE VPN`（包名 `com.secure.vpn`，TargetSDK `29`，文件大小 `30,473,643` 字节，未加壳含 5 个 DEX 共 `16,127,896` 字节及 1 份内嵌 HTML/JS 资产）
  * **签名证书**：公开泄露的 AOSP 测试密钥（Subject：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
  * **恶意家族**：`Bahamut-APT`
  * **高危权限与敏感能力**：AndroidManifest 声明 23 项权限（旧档案表头摘要记为 19 项核心权限），命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS` 与 `VpnService`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`flag_secure_check`、`keyguard_pin_check`、`dynamic_dex_loader`
  * **SHA-256**：`a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_a71290070f82_a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_a71290070f826292.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装分发

* **行为序列与强迫交互**：
  1. 攻击者将间谍载荷伪装为提供免费隐私代理服务的安卓应用 `SECURE VPN`（包名 `com.secure.vpn`），以泄露的 AOSP 平台测试密钥签名后进行定向分发，借隐私工具名义降低目标戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投放诱饵话术。

#### 阶段 2：端内分步设置引导与双权限申请

* **行为序列与强迫交互**：
  1. 受害者安装并启动 `SECURE VPN` 后，应用内呈现针对不同 Android 机型的分步设置引导文案，指导用户进入系统设置界面。
  2. 样本并发申请 `VpnService` 网络隧道权限与 `AccessibilityService` 无障碍辅助服务权限，借开启 VPN 连接的正常操作预期掩盖高危无障碍权限的授予。
* **真实诱骗原话 / 界面文案**：

> **【应用内分步设置引导文案（原文节选片段）】**
> * `"In most Android devices, open Android's Setting..."`（“在大多数安卓设备上，打开安卓系统设置……”）

#### 阶段 3：屏幕防截屏探测与加密聊天节点窃取

* **行为序列与强迫交互**：
  1. 获得无障碍服务权限后，样本针对通讯与金融等受保护应用界面主动探测 `FLAG_SECURE` 防截屏属性以及 `keyguard_pin_check` 锁屏校验状态。
  2. 在系统禁止直接截屏的场景下，样本绕过截屏限制，通过无障碍窗口内容读取接口（`a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text`）直接抓取前台聊天与敏感界面的明文节点文本。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文案。

#### 阶段 4：本地隐私收割与动态载荷扩展

* **行为序列与强迫交互**：
  1. 除屏幕无障碍监控外，样本同时利用声明的 `READ_CONTACTS`、`READ_SMS` 与 `SYSTEM_ALERT_WINDOW` 权限采集设备联系人与短信内容。
  2. 结合 `dynamic_dex_loader` 动态加载机制扩展运行时行为能力，维持长期静默窃密。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制封装与资产特征**：样本为未加壳标准 APK（`30,473,643` 字节），包含 5 个明文可读 DEX（合计 `16,127,896` 字节）及 1 份内嵌 HTML/JS 资产，使用泄露的 AOSP 测试签名（`android@android.com`）。
* **核心权限与 API 原语**：
  * `AndroidManifest.xml` 声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`VpnService` 等权限并注册 `AccessibilityService`。
  * DEX 明文命中 `AccessibilityNodeInfo`、`a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text`、`flag_secure_check`、`keyguard_pin_check` 与 `dynamic_dex_loader` 能力特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为本地单包实样剖析，关联母事件档案：`[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md`）
* **真实下载样本**：
  * **来源池**：`MalwareBazaar_Live`
  * **SHA-256**：`a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_a71290070f82_a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip`
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_a71290070f826292.apk`
  * **本地归档实测路径**：[a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a71290070f826292/a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk)
