# [sample] Android 2026 零无障碍投放器 TikTok18+（四类零宽字符伪装 + 50 别名矩阵 + SVLT 加密载荷实样）

* **攻击类型**：高危权限诱导 · 零无障碍两阶段投放器与未知来源安装诱导（Zero-Accessibility Dropper / 身份伪装与运行时加密载荷释放）
* **活跃时间与地区**：2026 年捕获 · 地区未披露（面向中文与英文受众的仿冒成人短视频客户端）
* **涉事软件与样本**：
  * 伪装应用名称：`TikTok18+`（`app_name` 逐字插入 `U+200B`/`U+200C`/`U+200D`/`U+2060` 四类零宽控制字符：`T​⁠i‍‍k​T⁠‍​o⁠⁠⁠k​1‌⁠⁠8⁠​​+`）
  * 应用包名与目标版本：`store.pandaac.task9d`（Target SDK `36`，Android 16；`<queries>` 声明同源子包 `net.tiktitoks18gh.iceforge`）
  * 签名证书：旧版分析记录曾标注 `Common Name: editor`（本地磁盘静态复核中 `cert_files` 为空）
  * 恶意家族：`SVLT-Dropper-2026`
  * 高危权限与能力：Manifest 未声明任何 `AccessibilityService`（无 `BIND_ACCESSIBILITY_SERVICE`），共声明 62 项权限（含约 60 个形如 `permission.content.checkout.v8` 的伪造自有权限），实测高危权限含 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BIND_JOB_SERVICE`、`DUMP`，代码包含 `VpnService`（`vpn_service_prepare`）、`PackageInstaller$Session` 及 `webview_js_interface`
  * 内置模板与加密载荷：`assets/wel3txgv.zip`（7,826,380 字节，非标准 ZIP，文件头 magic `53 56 4C 54` 即 `"SVLT"` 自定义加密 Vault 容器）；内置 WebView 加载地址 `https://appassets.shelltemplate.internal/upgrade-template/index.html`（静态字符串中另见占位域名 `https://config.example.net`）
  * 样本 SHA-256：`a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SVLT-Dropper-2026_a1416a250bf7219f.apk`（原静态采集库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__a1416a250b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触、冷启动路由与多别名身份伪装

* **行为序列与强迫交互**：
  1. 攻击者将应用桌面显示名伪装为成人短视频诱饵品牌 `TikTok18+`，并在字符串各字符之间嵌入 `U+200B`、`U+200C`、`U+200D`、`U+2060` 四类零宽不可见字符，借此干扰人工核对与常规字符串精确匹配。
  2. Manifest 中同时铺设约 50 个以 `ShortcutAlias`、`QuickActionAlias`、`WidgetConfigAlias`、`SettingsAlias` 等良性名称命名的 `activity-alias`（如 `store.pandaac.task9d.service.recommend.ScannerAlias2024` 指向 `DebugInstallActivity`，`store.pandaac.task9d.biz.growth.MemberPortalAlias762` 指向 `UnknownSourcesPermissionActivity`），分散程序入口并掩盖安装器真实意图。
  3. 用户点击桌面图标后进入冷启动路由入口 `com.shell.template.app.LaunchRouterActivity`；`onCreate()` 启动协程 `d2.d#d`，根据路由分支决定切入伪装更新展示页 `UpgradeActivity`，或在非安装分支下直接跳转至 `DebugInstallActivity` 并调用 `finishAndRemoveTask()`。
* **真实诱骗原话 / 界面文案**：

> **【桌面显示名与零宽字符混淆原文】**
> * `"T​⁠i‍‍k​T⁠‍​o⁠⁠⁠k​1‌⁠⁠8⁠​​+"`（显示为 `TikTok18+`，字符间夹杂零宽不可见字符）

#### 阶段 2：端内仿冒 Google Play 更新页与调试安装工具页诱导

* **行为序列与强迫交互**：
  1. 在安装分支下，应用加载 `UpgradeActivity`（或通过 `g2.e` 从加密 Vault 容器 `assets/wel3txgv.zip` 读取 `upgrade-template/index.html` 并经 WebView 加载 `https://appassets.shelltemplate.internal/upgrade-template/index.html`），向用户展示高仿 Google Play 风格的「Update Available」页面。
  2. 页面显示 `TikTok18+` 图标、`E Everyone` 分级与 `4.4` 评分，并列出「Bug fixes and performance improvements.」与「Critical security vulnerability patch.」，设置 `More info` 与 `Update` 两个按钮诱导用户点击更新。
  3. 在调试安装器工具分支 `com.shell.template.feature.debug.DebugInstallActivity` 中，界面向用户提供「选择 APK」「安装所选 APK」「选择 Activity 启动」及「打开无障碍设置」四个功能按钮，并在状态栏与底部提示引导用户授权安装未知来源应用。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Google Play 更新页英文原话（实采页面）】**
> * `"Google Play"`
> * `"Update Available"`（有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"What's new"` / `"We are always making changes and improvements to this app. To make sure you do not miss a thing, just keep your Updates turned on."`（新增内容 / 我们一直在改进和完善此应用。为确保不错过任何内容，请保持自动更新开启。）
> * `"• Bug fixes and performance improvements."`（• 错误修复与性能改进。）
> * `"• Critical security vulnerability patch."`（• 严重安全漏洞补丁。）
> * `"More info"` / `"Update"`（更多信息 / 更新）
>
> **【应用内工具页中文提示与弹窗文案（源码资源）】**
> * 「选择本地 APK，解析包信息后可直接安装、启动 Activity，或跳转系统无障碍设置。」
> * 「请允许此应用安装未知来源应用」
> * 「APK 已就绪，可安装或启动 Activity」
> * 「在 Activity 列表中可一键启动或复制组件名。安装权限需在系统设置中授予本应用。」
> * 「可启动项排在前面。点「启动」直接打开；点「复制」复制完整组件名。」
> * 「打开无障碍设置」

![阶段 2 实景（本机实拍 · UTG 动态采集序列）：记录 SVLT-Dropper-2026（TikTok18+）运行期 UpgradeActivity 加载高仿 Google Play「Update Available」页面（含 4.4 评分、Critical security vulnerability patch 文案与 Update 按钮）及桌面切换状态](../../../../assets/samples/android/a1416a250bf7_utg_storyboard.png)

#### 阶段 3：诱导放行「允许安装未知应用」权限与跨包拉起准备

* **行为序列与强迫交互**：
  1. 当用户点击「Update」或「安装所选 APK」后，应用通过 `z1.h.b()` 检查是否具备未知来源应用安装权限；若未获权，则进入 `com.shell.template.platform.installer.UnknownSourcesPermissionActivity`。
  2. 该 Activity 在 `onCreate` 中调用 `c()` 发起 `startActivityForResult(new Intent("android.settings.MANAGE_UNKNOWN_APP_SOURCES"), 6101)`，将用户引导至 Android 系统「安装未知应用（Install unknown apps）」授权页面，要求开启「Allow from this source（允许来自此来源的应用）」。
  3. 不同于传统无障碍木马，本样本 Manifest 中未注册任何 `AccessibilityService`；即便用户在 `DebugInstallActivity` 点击「打开无障碍设置」（`c2.k#onClick` case 4）跳转至 `android.settings.ACCESSIBILITY_SETTINGS`，系统无障碍列表中亦不存在该应用条目，且从权限页返回后不设强制循环重弹机制。
* **真实诱骗原话 / 界面文案**：

> **【未知来源安装引导提示与系统授权界面参照文案】**
> * 「请允许此应用安装未知来源应用」
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，不允许您的手机安装来自此来源的未知应用。——系统拦截参照页）
> * `"Allow from this source"`（允许来自此来源。——系统开关参照页）
> * `"Do you want to install this application?"`（要安装此应用吗？——系统安装确认参照页）

![阶段 3 实景（同序列系统机制参照）：Android 系统「安装未知应用（Install unknown apps）」权限拦截、开启「Allow from this source」开关及系统安装确认弹窗完整流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：解密 SVLT 加密容器、释放二阶段载荷与跨包启动

* **行为序列与强迫交互**：
  1. 未知来源安装权限放行后，一阶段释放器可在运行期通过 `d2.d#d` 与 `g2.e.B(path)` 解密 7.8 MB 自定义加密容器 `assets/wel3txgv.zip`（SVLT Vault），并结合 `PackageInstaller$Session` 安装能力与跨包启动逻辑安装或拉起二阶段载荷（`<queries>` 中预先声明同源目标包 `net.tiktitoks18gh.iceforge`）。
  2. 同时样本静态声明了 `BIND_VPN_SERVICE` 与 `vpn_service_prepare` 相关调用能力，具备在二阶段协同下进一步发起本地 VPN 流量接管或跨包恶意组件调度的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段二阶段载荷解密后的具体交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍 Manifest 与高危权限组合**：
  * 未声明 `BIND_ACCESSIBILITY_SERVICE` 及任何 `AccessibilityService`、`<accessibility-service>` 元数据或 `isAccessibilityTool`；核心高危声明集中在 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`、`BIND_JOB_SERVICE` 及 `DUMP`。
  * 额外声明约 60 个形如 `permission.content.checkout.v8` 的伪造自有权限，膨胀 `AndroidManifest.xml` 结构。
* **四类零宽字符与 50 个良性别名矩阵**：
  * `res/values/strings.xml` 中 `app_name` 在 `TikTok18+` 字符间嵌入 `U+200B`、`U+200C`、`U+200D`、`U+2060`。
  * 约 50 个 `activity-alias` 以 `ShortcutAlias*`、`QuickActionAlias*`、`WidgetConfigAlias*`、`SettingsAlias*` 等良性名称掩护 `DebugInstallActivity` 与 `UnknownSourcesPermissionActivity`（如 `store.pandaac.task9d.service.recommend.ScannerAlias2024`、`store.pandaac.task9d.biz.growth.MemberPortalAlias762`）。
* **关键代码与资源锚点**：
  * 冷启动路由：`com.shell.template.app.LaunchRouterActivity.onCreate` 调用协程 `d2.d#d` 读取 `assets/wel3txgv.zip`（magic `53 56 4C 54` `"SVLT"`，7,826,380 字节）并经 `g2.e.B(path)` 解密注入 WebView（`https://appassets.shelltemplate.internal/upgrade-template/index.html`）。
  * 权限与跨包跳转：`com.shell.template.platform.installer.UnknownSourcesPermissionActivity#c` 触发 `startActivityForResult(new Intent("android.settings.MANAGE_UNKNOWN_APP_SOURCES"), 6101)`；`c2.k#onClick`（case 4）绑定 `DebugInstallActivity` 布局 `2131427356` 按钮 `2131230735` 跳转 `android.settings.ACCESSIBILITY_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地落盘实样静态逆向与动态采集取证生成）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar_2022_2026`（`SVLT-Dropper-2026`）
  * 完整 SHA-256：`a1416a250bf7219f95961f484421dda844b5013b5561c4a40591489dcfcdd384`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SVLT-Dropper-2026_a1416a250bf7219f.apk`
  * 本地静态审计报告：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__a1416a250b/静态审计报告.md)
