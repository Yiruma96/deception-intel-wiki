# [sample] Vultur 伪装 McAfee Security 与短信回拨社工 VNC 控屏木马（com.wsandroid.suite · 14f8c7b4）

* **攻击类型**：移动银行木马 / 高危权限诱导（短信回拨社工 TOAD + 正版杀软重打包 + 无障碍服务滥用 + 屏幕共享/VNC 远程控屏）
* **活跃时间与地区**：2024 年 · 具体国家/地区、发案数、感染量与涉案金额原文未披露
* **涉事软件与样本**：伪装应用与包名 `McAfee Security`（`com.wsandroid.suite`，`minSdk=24` / `targetSdk=30`）；恶意家族 `Vultur`；签名证书异常为公开 Android AOSP `testkey` 重签名（`Email=android@android.com, CN=Android, O=Android, L=Mountain View, C=US`，签发日期 `2008-02-29`，证书文件 `META-INF/KEY0.RSA`，非 McAfee/Trellix 官方发布证书）；借壳保留原生服务 `com.mcafee.sb.core.SafeBrowsingService`、`com.tunnelbear.vpn.PolarVpnService`；高危权限与 API 涉及 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`BIND_VPN_SERVICE`、`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`MANAGE_EXTERNAL_STORAGE`、`REQUEST_DELETE_PACKAGES`、`USE_FULL_SCREEN_INTENT`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`TYPE_ACCESSIBILITY_OVERLAY` 等；实样 SHA-256 `14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505`（体积 `60,125,339` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_14f8c7b4b5cc_14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_14f8c7b4b5cca8e0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信恐吓与回拨电话社工接触引流（TOAD）

* **行为序列与强迫交互**：
  1. 受害者收到虚假银行告警短信，称其银行账户存在异常或未授权交易，诱使受害者主动回拨短信中预留的假冒反诈客服热线（Telephone-Oriented Attack Delivery, TOAD）。
  2. 在通话过程中，假冒客服以排查风险、开启账户安全防护为由，指导受害者打开钓鱼下载链接，侧载安装一款图标、应用名称（`McAfee Security`）和包名（`com.wsandroid.suite`）与正版一致、实则使用公开 AOSP 测试私钥重签名的木马化 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 短信与回拨通话诱导】**
> * 攻击者发送「银行账户疑似未授权交易」短信诱使受害者回拨假反诈热线，并由客服口头指导从钓鱼页下载安装重打包版 `McAfee Security`。（原文未披露短信与通话逐字全文）

#### 阶段 2：借用正版安全软件“数据泄露预警”与动效实施心理掩护

* **行为序列与强迫交互**：
  1. 受害者启动木马化 `McAfee Security` 后，应用内完整呈现正版安全软件的扫描界面与 Lottie 预警动画（`res/raw/network_attack.json`、`res/raw/vpn_turn_off.json`），以及包含数据泄露恐吓在内的 1,346 条原生安全/预警文案。
  2. 界面展示「个人与银行信息已被泄露」的高危警示，结合通话客服的同步引导，消除受害者对侧载软件的防备，使其点击 `Accept and continue` 进入后续权限授权流程。
* **真实诱骗原话 / 界面文案**：

> **【应用内“数据泄露预警”卡片与操作按钮原文（提取自 APK 资源表）】**
> * `account_breached_card_title`：`"Your info's been stolen but we can help"`（“您的信息已被窃取，但我们可以提供帮助”）｜日文版：`"お客様の情報が盗まれましたが、マカフィーにお任せください"`
> * `account_breached_card_desc`：`"Don't worry, we'll guide you through how to make yourself safer."`（“别担心，我们将引导您完成加固操作，让您的设备更安全。”）
> * `add_bank_account_desc` / `add_credit_card_desc`：`"This lets us check if your bank account's been exposed in any data breaches."`（“此项操作可让我们核查您的银行账户是否在任何数据泄露事件中曝光。”）
> * 引导按钮文案：`"Accept and continue"`（“接受并继续”）

#### 阶段 3：端内引导放行安装未知应用、悬浮窗、VPN 与无障碍权限

* **行为序列与强迫交互**：
  1. 在“您的信息已被窃取，请按我们指引开启安全保护与修复组件”的紧迫语境下，应用与电话客服协同诱导受害者放行 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）、悬浮窗权限（`ACTION_MANAGE_OVERLAY_PERMISSION`）以及本地 VPN 通道（`VpnService.prepare`）。
  2. 当系统跳转到 Android 无障碍设置列表（Accessibility）后，引导流程促使受害者在「已下载的服务」中定位目标安全服务（如 `McAfee`）并点击开启，在系统弹出「允许完全控制您的设备」（`Allow full control of your device`）高危风险确认框时仍按客服指引点击确认授权。

![阶段 3 实景（同品牌安全服务伪装参照）：仿 Android Accessibility Service 列表页，DOWNLOADED SERVICES 列出 Select to speak、McAfee（OFF）、Switch Access、TalkBack 等项，底部箭头提示 Please enable Accessibility for McAfee](../../../../assets/samples/android/a9d1561ed0d2_apk_webview_overlay.png)

![阶段 3 实景（同序列系统权限流转参照）：7 步 Android 真机 UTG 界面流转，展示从 Accessibility 列表进入服务详情开关后，系统弹出「Allow ... to have full control of your device?」含屏幕读取与操作执行警告的授权弹窗](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【同品牌安全服务诱导参照页界面文案】**
> * `"Please enable Accessibility for McAfee"`（“请为 McAfee 开启无障碍服务”）

#### 阶段 4：动态释放二阶段载荷与远程 AlphaVNC 控屏盗刷

* **行为序列与强迫交互**：
  1. 宿主外壳调用 `DexClassLoader` 与 `PackageInstaller$Session` 释放并激活 `Vultur` 二阶段核心恶意载荷。
  2. 攻击者利用已获取的屏幕读取与自动点击能力（`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`performGlobalAction`、`TYPE_ACCESSIBILITY_OVERLAY`），结合 `FLAG_SECURE` 防录屏绕过机制与 `KeyguardManager` 锁屏状态干预，通过远程 AlphaVNC 控屏直接操作受害者设备上的银行应用并转空账户资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本容器与签名证书实证**：
  * 本地磁盘 APK 文件 `14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505` 体积为 `60,125,339` 字节，ZIP 容器内含 `3,165` 个条目与 `classes.dex` 至 `classes7.dex` 共 7 个 DEX 文件。
  * 签名证书 `META-INF/KEY0.RSA` 经实测包含公开 Android AOSP 测试密钥签发信息（`android@android.com`、`Mountain View`、`2008-02-29`），属于典型的重打包非官方签名破绽。
* **AndroidManifest.xml 声明组件与高危权限**：
  * 保留正版组件如 `com.android.mcafee.app.PPSApplication`、`com.mcafee.sb.core.SafeBrowsingService`、`com.tunnelbear.sdk.view.VpnPermissionActivity`、`com.mcafee.vpn_sdk.PermissionActivity` 等。
  * 清单声明的敏感权限包括：`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.BIND_VPN_SERVICE`、`android.permission.ACCESS_BACKGROUND_LOCATION`、`android.permission.ACCESS_FINE_LOCATION`、`android.permission.MANAGE_EXTERNAL_STORAGE`、`android.permission.REQUEST_DELETE_PACKAGES`、`android.permission.USE_FULL_SCREEN_INTENT`、`android.permission.FOREGROUND_SERVICE` 等（注：清单本身未直接声明 `BIND_ACCESSIBILITY_SERVICE`，通过多阶段释放与动态加载机制实现完整控屏链）。
* **DEX 字节码命中的 11 项高危 API**：
  * 载荷释放与动态加载：`DexClassLoader`、`PackageInstaller$Session`
  * 界面覆盖与防录屏/锁屏对抗：`ACTION_MANAGE_OVERLAY_PERMISSION`、`TYPE_ACCESSIBILITY_OVERLAY`、`FLAG_SECURE`、`KeyguardManager`
  * 流量代理与网页桥接：`VpnService`（`VpnService.prepare`）、`WebView.addJavascriptInterface`
  * 无障碍节点遍历与交互注入：`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`performGlobalAction`
* **原生库与资源掩护特征**：
  * `lib/` 目录捆绑 `libovpn3.so`、`libsqlcipher.so`、`libshapeshifter-obfs4.so`、`libmcs6.so`、`libjnihelper.so`、`libnative-lib.so` 等原生库；`res/raw/` 目录保留 `network_attack.json`、`vpn_turn_off.json` 等动画资产，配合 `resources.arsc` 中的账户泄露警示词条形成真伪难辨的正版杀软掩护壳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样深度逆向分析档案，核心事件背景源于 MalwareBazaar 与 ThreatFabric 披露的 Vultur 假冒 McAfee Security 样本情报（未另附独立外部网页报告链接）。
* **真实下载样本**：
  * 家族/标签：`Vultur`（`com.wsandroid.suite` / `McAfee Security`）
  * 实测 SHA-256：`14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_14f8c7b4b5cc_14f8c7b4b5cca8e02598309a1192d51f241ea68192c3cab5fb4ab9399d75f505.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_14f8c7b4b5cca8e0.apk`
