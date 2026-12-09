# [sample] SharkBot 假文件管理器 FileVoyager 一阶段 Dropper 同构铺货与未知来源安装诱权分析（com.potsepko9.FileManagerApp / 900fe34d）

* **攻击类型**：高危权限诱导 · Android 官方商店伪装文件管理器 Dropper 与两阶段未知来源安装诱权
* **活跃时间与地区**：2025–2026 年在野捕获（MalwareBazaar 收录样本） · 目标平台 Android · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：SharkBot
  * 伪装应用名与包名：`FileVoyager`（`com.potsepko9.FileManagerApp`，`minSdk=21 -> targetSdk=32`）
  * 伪造签名证书：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif`
  * 内联外链：`https://play.google.com/store`
  * 高危权限（Manifest 零无障碍服务声明，实测列有 16 项权限）：`REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`MANAGE_ACCOUNTS`、`GET_ACCOUNTS` 等
  * 样本哈希与总库路径：SHA-256 `900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_900fe34d5394_900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_900fe34d5394689c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店同构换壳上架与零无障碍伪装投递

* **行为序列与强迫交互**：
  1. 攻击者以批量更换个人开发者包名与图标的方式，将与 `X-File Manager`（`25e2a148`）高度同源的文件管理器释放器 `FileVoyager`（`com.potsepko9.FileManagerApp`）上架官方应用商店（Google Play）或相关分发渠道。
  2. 作为一阶段 Dropper，该包在 `AndroidManifest.xml` 中刻意不声明任何无障碍服务（零无障碍声明），且包内不含 `.html` 诱导网页或 `.so` 原生库，借此绕过商店上架静态无障碍审查，同时在代码内嵌入 `https://play.google.com/store` 链接维持合法工具假象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体应用内诱骗话术（同序列安全告警前置诱导参照画面展示以 `RISKY`、`IN DANGER` 扫描告警配合 `ENABLE NOW` / `GRANT` 按钮制造紧迫感的诱导形态）。

![阶段 1 实景（同序列真实诱导流转参照）：8 步真机 UTG 参照序列，展示安全扫描告警页以 RISKY / IN DANGER 提示制造风险紧迫感并引导点击 ENABLE NOW 前往授权的典型前置诱导逻辑](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：触发安装器会话并诱导放行「允许安装未知应用」

* **行为序列与强迫交互**：
  1. 样本启动后依托清单持有的 `REQUEST_INSTALL_PACKAGES` 与 DEX 内的 `package_installer_session` 能力，在后台准备或拉起二阶段恶意 APK 安装会话。
  2. 当 Android 系统弹出未知来源安装安全拦截提示时，应用借助 `"Additional Settings"` / `"Advance settings"` 等设置引导路径指示用户点击进入系统「Install unknown apps」页，手动勾选开启 `"Allow from this source"`（允许来自此来源）开关。
  3. 放行未知来源后，系统弹出二次安装确认框（`"Do you want to install this application?"`），诱导用户点击 `Install` 完成二阶段载荷落地。
* **真实诱骗原话 / 界面文案**：

> **【DEX 拆盾引导关键字（样本静态实证）】**
> * `"Additional Settings"` / `"Advance settings"`（更多设置 / 高级设置）
>
> **【同序列系统未知来源安装界面参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（为了您的安全，您的手机不允许安装来自此来源的未知应用。）
> * `"Allow from this source"`（允许来自此来源）
> * `"Do you want to install this application?"`（您想安装此应用吗？）

![阶段 2 实景（同序列真实系统权限界面参照）：8 步两阶段释放器 UTG 参照序列，展示从未知来源拦截弹窗、系统「Allow from this source」开关放行到确认安装二阶段应用及后续无障碍诱权页的完整拆盾流程](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：二阶段核心载荷释放与 ATS 窃密能力衔接

* **行为序列与强迫交互**：
  1. 二阶段安装完成后，样本利用 DEX 内嵌入的 `dynamic_dex_loader` 与 `PackageInstaller.Session` 完成核心 SharkBot 银行木马载荷的释放与激活。
  2. 样本 DEX 中同时命中 `a11y_find_by_text`（无障碍文本节点定位）、`keyguard_pin_check`（锁屏 PIN 校验感知）与 `webview_js_interface`（WebView JS 交互接口），用于衔接二阶段木马的无障碍诱权、自动转账（ATS）及银行凭据覆盖层窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制封装与同构特征**：未加壳 APK，压缩包共 `1,151` 个条目，内含 2 个未加壳 DEX（`total_dex_bytes = 9,886,288`，无 `.so` 或 `.html` 资产）。与 `X-File Manager`（`25e2a148`）相比，两者具有高度一致的权限组合、DEX 敏感 API 集合、`"Additional Settings"` / `"Advance settings"` 字符串及伪造 `Google Inc.` 调试签名，仅更换包名（`com.potsepko9.FileManagerApp`）与应用图标进行多账号批量投放。
* **签名证书**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif`。
* **清单权限与敏感 API**：
  * `AndroidManifest.xml` 实测列有 16 项权限（原档案摘要另注 17 项口径），含 `REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`MANAGE_ACCOUNTS`、`GET_ACCOUNTS`，且无无障碍服务声明。
  * DEX 敏感 API 命中：`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`。
  * 静态提取外链：`https://play.google.com/store`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样单包逆向分析档案，未关联独立外部网页报告（归属事件可参阅本地维基 `[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马`）。
* **真实下载样本**：
  * MalwareBazaar 收录样本（`SharkBot`），完整 SHA-256：`900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_900fe34d5394_900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_900fe34d5394689c.apk`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\900fe34d5394689c\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk`）
