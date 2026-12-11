# [sample] Anatsa_QRScannerBlackscreen_ddabe599（NP南京签名假QR扫描插件：零亮度黑屏+录屏+锁屏侦测+无障碍样本）

* **攻击类型**：Android 高危权限诱导 · 假二维码扫描插件伪装、无障碍控屏与黑屏远控木马（Anatsa / TeaBot 家族）
* **活跃时间与地区**：2025–2026 年在野捕获（来源 MalwareBazaar）；签名证书字段含中国江苏南京信息，实际波及地域、感染量与涉案金额原文未单独披露（关联主事件波及 831 家金融机构）
* **涉事软件与样本**：
  * **伪装应用与包名**：`QR Code Scanner: Add-on Recognizer`（包名 `com.rmowa.wpamz`）
  * **恶意家族**：`Anatsa / TeaBot`
  * **SDK 与体量**：`minSdk=24 -> targetSdk=28`，未加壳单 DEX（`7,234,364` 字节）
  * **签名证书**：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`
  * **权限与敏感 API**：核心高危权限集合（原报告记 17 项高危子集，本地清单全量实测声明 `21` 项权限），明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；DEX 命中 `dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`webview_js_interface`；内嵌 HTML/JS 资产 `3` 份
  * **完整 SHA-256**：`ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_ddabe5999dbc_ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_ddabe5999dbc9ffb.apk`

---

### 攻击链路完整还原

#### 阶段 1：二维码识别插件伪装与无功能直接跳转

* **行为序列与强迫交互**：
  1. 样本伪装为 `QR Code Scanner: Add-on Recognizer`（包名 `com.rmowa.wpamz`），以二维码扫描扩展识别器作为诱饵诱导用户安装。
  2. 真机动态运行显示，应用从启动页（`InioawndOIADNwaiond`）切入，页面展示英文「加装识别器」提示，未提供任何实际扫码界面或功能，即直接跳转至系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 真机动态测试记录显示，伪装二维码扫描器加载页展示英文「加装识别器」提示，未展示实际扫码功能即直接跳转系统无障碍设置。

#### 阶段 2：端内强迫交互与无障碍权限诱导

* **行为序列与强迫交互**：
  1. 跳转后界面顶部保留 `QR Code Scanner: Add-on Recognizer` 标题，下方呈现系统 `Accessibility`（辅助功能）列表，包含 `Screen reader`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings` 与 `Installed services (5 services)`。
  2. 屏幕底部弹出红色提示条 `"Tooltip: You need enable Accessibility"`，并叠加灰色右向箭头浮层指向 `Installed services` 区域，催促用户开启该应用的无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【真机实采界面诱导提示文案】**
> * `"Tooltip: You need enable Accessibility"`（提示：你需要启用无障碍服务）

![阶段 2 实景（本机实拍）：QR Code Scanner: Add-on Recognizer 跳转系统无障碍设置页，底部弹出红色提示条「Tooltip: You need enable Accessibility」并配箭头引导进入 Installed services](../../../../assets/samples/android/ddabe5999dbc_utg_storyboard.png)

#### 阶段 3：动态载荷扩展与零亮度黑屏远控窃密

* **行为序列与强迫交互**：
  1. 在精简权限集内同时获得无障碍控屏与录屏（`MediaProjection`）等能力后，样本通过 `dynamic_dex_loader` 动态加载银行注入/覆盖载荷（配合包内 3 份 HTML/JS 资产及 `webview_js_interface`）。
  2. 实施后台操作时，调用 `screen_brightness_zero` 将设备屏幕亮度调零以黑屏掩护后台动作，结合 `keyguard_pin_check` 侦测锁屏密码、利用 `AccessibilityNodeInfo` 与手势控制操作目标应用，并通过 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 窃取短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与清单实测**：APK 未采用商用加壳，含单一 `classes.dex`（`7,234,364` 字节）；`AndroidManifest.xml` 压低 `targetSdk=28`（`minSdk=24`）以降低高版本系统权限管控阻力，全量声明 `21` 项权限，内嵌 `3` 份 HTML/JS 资产。
* **关键权限与 API 组合**：明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`，DEX 命中 `dynamic_dex_loader`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`webview_js_interface`。
* **伪造签名特征**：签名证书固定填写为 `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为 MalwareBazaar 在野捕获单包实样档案，无新增外部网页报告链接；关联父级事件：`[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar
  * **SHA-256**：`ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32`
  * **本地归档路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_ddabe5999dbc_ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip`（密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_ddabe5999dbc9ffb.apk`
