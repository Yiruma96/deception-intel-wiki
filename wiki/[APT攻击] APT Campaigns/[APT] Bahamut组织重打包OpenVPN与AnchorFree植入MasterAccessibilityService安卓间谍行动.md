# [APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动

* **攻击类型**：南亚雇佣兵式 APT 移动端间谍行动（木马化合法开源/商业 VPN 客户端重打包掩护、伪造/泄露 AOSP 测试密钥签名、`MasterAccessibilityService` 无障碍监控、`TYPE_ACCESSIBILITY_OVERLAY` 界面覆盖、`FLAG_SECURE` 防截屏绕过与 `Battery optimization` 保活引导）
* **活跃时间与地区**：2025–2026 年捕获活跃样本（MalwareBazaar 收录） · 主要针对南亚及跨国高敏目标人群（通过伪造官网与社交私信定向投递） · 本地样本库已落盘 5 份关联变体实样，原文与样本档案未披露具体发案总数、总感染终端数或涉案金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：Bahamut（`Bahamut-APT`）
  * **伪装应用、包名、底层 VPN 载体与签名证书**：
    * **OpenVPN 底座变体一（`b65a8edc`）**：应用名 `SecureVPN` | 包名 `com.openvpn.secure` | `minSdk=21 -> targetSdk=31` | 体积 `33,214,409` 字节（`16` 个 DEX、`1,183` 个归档条目、`14` 个双架构 OpenVPN 原生库含 `libopenvpn.so`、`libovpn3.so`、`libjbcrypto.so`、`libovpnexec.so`）| 植入服务 `com.example.monitoring.system.services.MasterAccessibilityService` | 签名证书：`Email=android@android.com, CN=Android, OU=Android, O=Android`（AOSP 测试密钥 / `META-INF/GOOGLE.RSA`）
    * **OpenVPN 底座变体二（`767744f4`）**：应用名 `SecureVPN` | 包名 `com.openvpn.secure` | `SDK 31` | 体积 `33,243,477` 字节（`16` 个 DEX、`1,188` 个归档条目、`14` 个 OpenVPN 原生库含 `libopenvpn.so` 与 `libovpn3.so`）| 签名证书：`Email=android@android.com, CN=Android, OU=Android, O=Android`（`META-INF/GOOGLE.RSA`）
    * **OpenVPN 底座变体三（`1cf59c44`）**：应用名 `SecureVPN` | 包名 `com.openvpn.secure` | `SDK 31` | 体积 `33,239,381` 字节（`16` 个 DEX、`14` 个 OpenVPN `.so` 库及 `assets/full_licenses.html`）| 签名证书：`Email=android@android.com, CN=Android, OU=Android, O=Android`（`META-INF/GOOGLE.RSA`）
    * **AnchorFree 底座变体一（`a40c7cab`）**：应用名 `SECURE VPN` | 包名 `com.secure.vpn` | `minSdk=23 -> targetSdk=29` | 体积约 `30.4 MB`（`5` 个 DEX 共 `16,103,844` 字节）| 底层商业 VPN SDK：AnchorFree（`AFVpnService` + `libhydra.so`）| 植入服务 `com.example.monitoring.system.services.MasterAccessibilityService` | 签名证书：`Email=android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View`
    * **AnchorFree 底座变体二（`a7129007`）**：应用名 `SECURE VPN` | 包名 `com.secure.vpn` | `SDK 29` | 体积 `30,473,643` 字节（`5` 个 DEX 共 `16,127,896` 字节）| 签名证书：`Email=android@android.com, CN=Android, OU=Android, O=Android`
  * **共同高危权限与 API 能力面**：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`、`vpn_service_prepare`、`keyguard_pin_check`、`flag_secure_check`、`dynamic_dex_loader`、`package_installer_session`、`webview_js_interface`
  * **实测样本 SHA-256 与本地样本总库路径**：
    * `Bahamut` AnchorFree 变体（`a40c7cab`）：`a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_a40c7cabf874_a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_a40c7cabf874517f.apk`
    * `Bahamut` OpenVPN 变体（`b65a8edc`）：`b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_b65a8edc06bb_b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_b65a8edc06bbeb59.apk`
    * `Bahamut` OpenVPN 二号变体（`767744f4`）：`767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_767744f41c8f_767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_767744f41c8feb14.apk`
    * `Bahamut` SECURE VPN 变体（`a7129007`）：`a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_a71290070f82_a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_a71290070f826292.apk`
    * `Bahamut` 关联本地 OpenVPN 变体（`1cf59c44`）：`1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造官网/私信投递完整可用 VPN 客户端掩护

* **行为序列与强迫交互**：
  1. **工业化重打包投递**：Bahamut 组织通过伪造应用官网与社交软件私信向定向目标投递名为 `SecureVPN` / `SECURE VPN` 的 30+ MB 大体积安卓安装包。
  2. **真功能掩护降低戒心**：与传统几百 KB 的空壳木马不同，两支系列均完整保留了合法的开源 `ics-openvpn`（`OpenVPNService` + 14 个原生 `.so` 库及多国语言诊断文案、`assets/full_licenses.html`）或商业 `AnchorFree` VPN SDK（`AFVpnService` + `libhydra.so`）。目标安装并登录 VPN 界面后确实可以建立加密隧道正常上网，极大降低其对后续索权的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露社交私信或伪造官网的投放话术；应用内登录界面包含真实 VPN 连接与账号登录元素。

#### 阶段 2：借 VPN 稳定运行与电池白名单话术诱导开启无障碍与悬浮覆盖

* **行为序列与强迫交互**：
  1. **并发申请 `VpnService` 与全局无障碍**：在合法 VPN 连接权限（`vpn_service_prepare`）之外，应用引导受害者前往系统设置开启内置的恶意无障碍服务 `com.example.monitoring.system.services.MasterAccessibilityService`（仅申请 19–23 项精简权限，避免权限列表过度臃肿触发警惕），同时申请 `SYSTEM_ALERT_WINDOW` 悬浮窗权限及短信、联系人、应用列表读取权限。
  2. **分步设置引导关闭电池优化**：在 AnchorFree 底座变体（`a40c7cab` / `a7129007`）中，应用内置分步文字引导，指示受害者手动进入系统“设置 → 电池 → 电池优化”将 `SECURE VPN` 加入白名单，以确保后台间谍服务不被系统休眠清理。
* **真实诱骗原话 / 界面文案**：

> **【AnchorFree 变体电池优化白名单设置指引（`a40c7cab` & `a7129007`）】**
> * `"In most Android devices, open Android's Setting-->Battery-->Battery optimization"`（在大多数安卓设备上，打开安卓系统的“设置 --> 电池 --> 电池优化”）
>
> **【原文转述话术（OpenVPN 变体 `b65a8edc`）】**
> * 应用外层以功能完整的免费/安全 VPN 客户端为外壳，并以「为稳定 VPN 开启无障碍」为由诱导用户前往系统设置开启无障碍授权。

#### 阶段 3：无障碍覆盖、动态加载与 `FLAG_SECURE` 防截屏环境探测

* **行为序列与强迫交互**：
  1. **透明/覆盖窗口注入**：获权后，木马借助 `type_accessibility_overlay` 与 `SYSTEM_ALERT_WINDOW` 配合 `webview_js_interface`（`b65a8edc` 检出）实施交互覆盖或界面内容注入，并在部分变体中保留 `package_installer_session` 静默/会话安装通道能力。
  2. **防截屏状态探测与动态 DEX 加载**：AnchorFree 变体（`a40c7cab` / `a7129007`）内置 1 份内嵌 HTML/JS 资产，并在运行期调用 `dynamic_dex_loader` 加载附加模块，同时通过 `flag_secure_check` 主动探测高敏金融与即时通讯窗口是否设置了 `FLAG_SECURE` 防截屏标记，为后续改用无障碍节点树直接读取屏幕文本做准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨应用聊天窗口节点树窃密与锁屏凭据采集

* **行为序列与强迫交互**：
  1. **无障碍节点遍历窃听加密聊天**：虽更换了 `OpenVPN` 与 `AnchorFree` 两套完全不同的 VPN 外壳，所有变体均植入同一核心服务 `com.example.monitoring.system.services.MasterAccessibilityService`，通过 `a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text` 持续读取 WhatsApp、Telegram、Signal 等加密聊天软件的屏幕窗口内容，绕过端到端传输加密。
  2. **短信/通讯录/锁屏 PIN 采集**：同步调用 `READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 与 `keyguard_pin_check`，收集受害者短信内容、联系人关系、已安装应用清单及锁屏验证信息，利用常驻 VPN 进程在后台持续窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨 VPN SDK 的统一 APT 植入服务与重打包指纹**：
  * **OpenVPN 簇（`b65a8edc` / `767744f4` / `1cf59c44`）**：包名 `com.openvpn.secure`，含 `16` 个未加壳 DEX（无商业加壳特征 `packer_hits` 为空），内置 `14` 个跨 `armeabi-v7a` 与 `x86` 架构的 OpenVPN 原生 `.so` 库（包括 `libopenvpn.so`、`libovpn3.so`、`libjbcrypto.so`、`libovpnexec.so`）。
  * **AnchorFree 簇（`a40c7cab` / `a7129007`）**：包名 `com.secure.vpn`，含 `5` 个未加壳 DEX（总计约 `16.1 MB`），集成 `AFVpnService` 与 `libhydra.so`，并附带 `1` 份内嵌 HTML/JS 资产。
  * **统一核心间谍服务名**：两个完全不同的 VPN 底座均植入了一字不差的恶意服务类名：
    ```text
    com.example.monitoring.system.services.MasterAccessibilityService
    ```
* **泄露/通用 AOSP 测试密钥签名特征**：
  * 多份实测样本均采用 `META-INF/GOOGLE.RSA` 标准测试密钥签名，证书主题明文为：
    ```text
    Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View
    ```
* **DEX 高敏 API 与 Manifest 权限聚合特征**：
  * **Manifest 核心权限**：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`。
  * **DEX 敏感行为锚点**：`a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`type_accessibility_overlay`、`keyguard_pin_check`、`flag_secure_check`、`dynamic_dex_loader`、`package_installer_session`、`vpn_service_prepare`、`webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原文及关联样本档案未收录外部网页报告 URL（样本来源为 MalwareBazaar 2025–2026 年在野捕获）。
* **真实下载样本**：
  * **Bahamut (`com.secure.vpn` / AnchorFree 底座)**：SHA-256: `a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_a40c7cabf874_a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_a40c7cabf874517f.apk`
  * **Bahamut (`com.openvpn.secure` / OpenVPN 底座)**：SHA-256: `b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut_b65a8edc06bb_b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut_b65a8edc06bbeb59.apk`
  * **Bahamut (`com.openvpn.secure` / OpenVPN 二号变体)**：SHA-256: `767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_767744f41c8f_767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_767744f41c8feb14.apk`
  * **Bahamut (`com.secure.vpn` / SECURE VPN 变体)**：SHA-256: `a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_a71290070f82_a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_a71290070f826292.apk`
  * **Bahamut 关联本地变体 (`com.openvpn.secure`)**：SHA-256: `1cf59c44c2094ed061daa79cf0218e56ae1ef00a0dd38b6d3c16cee10b42d03b`
