# [sample] APT_Bahamut_SecureVPN_OpenVPNRepack_1cf59c44（重打包 OpenVPN 伪装应用 SecureVPN：AOSP 测试密钥与无障碍、悬浮窗能力并存）

* **攻击类型**：Android 伪装 VPN 重打包间谍应用 · 滥用无障碍服务与悬浮窗权限实施界面监控与本地数据读取（旧档案归属 Bahamut APT 行动系列；离线字节取证注记：仅凭本包静态字节尚不能独立确认 APT 组织归因或具体假密码弹窗资源）
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar_Live）；关联档案参考南亚定向移动监控基线（单包实样档案，原文未披露具体发案数与受害人数）
* **涉事软件与样本**：
  * **伪装应用**：`SecureVPN`（包名 `com.openvpn.secure`，SDK `31`，体积 `33,239,381` 字节，含 16 个 DEX、14 个 OpenVPN 相关 `.so` 动态库及 `assets/full_licenses.html`）
  * **签名证书**：泄露的 AOSP 测试密钥（`META-INF/GOOGLE.RSA`，Subject：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
  * **恶意家族**：`Bahamut-APT`（旧档案归类）
  * **高危权限与敏感能力**：AndroidManifest 实测声明 19 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 与 `VpnService`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`type_accessibility_overlay`（旧档案另记录 `package_installer_session`，离线字节取证未发现对应安装器组件或字符串佐证）
  * **SHA-256**：`1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_1cf59c44c209_1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_1cf59c44c2094ed0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源 VPN 客户端重打包与分发

* **行为序列与强迫交互**：
  1. 攻击者以开源 OpenVPN 客户端为外层壳重打包构建 `SecureVPN`（包名 `com.openvpn.secure`），保留 14 个 OpenVPN 原生 `.so` 库与 `assets/full_licenses.html` 许可文档以维持正常 VPN 功能表象。
  2. 安装包使用公开泄露的 AOSP 测试密钥（`META-INF/GOOGLE.RSA`）签名，借助免费安全 VPN 的隐私保护噱头诱导目标侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：端内运行与高危权限授权

* **行为序列与强迫交互**：
  1. 应用启动后围绕 VPN 连接建立 `VpnService` 通道以实现长期后台留存。
  2. 同时应用注册 `AccessibilityService` 无障碍服务并申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，构筑窗口内容读取与界面覆盖的权限基础（包内未发现真实假密码弹窗 UI 资源）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体引导或弹窗话术。

#### 阶段 3：界面覆盖、锁屏探测与信息窃取

* **行为序列与强迫交互**：
  1. 获权后利用 `a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text` 与 `type_accessibility_overlay` 能力监听屏幕内容与用户输入，并检测 `keyguard_pin_check` 锁屏状态。
  2. 协同 `READ_SMS`、`READ_CONTACTS` 与 `QUERY_ALL_PACKAGES` 读取设备短信、联系人及已安装应用清单。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **重打包体积掩护与签名特征**：APK 体积达 `33,239,381` 字节，未加壳（`badpack=False`），内含 16 个 DEX、14 个 OpenVPN 相关 `.so` 文件及 `assets/full_licenses.html`，签名文件为 `META-INF/GOOGLE.RSA`（AOSP 测试公钥）。
* **权限与能力组合**：Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 等高敏权限，与 `VpnService` 并发共存；DEX 静态命中 `type_accessibility_overlay`、`a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text` 与 `keyguard_pin_check`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为本地单包实样剖析，关联母事件档案：`[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md`）
* **真实下载样本**：
  * **来源池**：`MalwareBazaar_Live`
  * **SHA-256**：`1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_1cf59c44c209_1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.zip`
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_1cf59c44c2094ed0.apk`
  * **本地归档实测路径**：[1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1cf59c44c2094ed0/1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b.apk)
