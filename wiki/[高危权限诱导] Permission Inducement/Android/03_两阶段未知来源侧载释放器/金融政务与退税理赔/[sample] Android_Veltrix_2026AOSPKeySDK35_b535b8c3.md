# [sample] Android 2026 Veltrix 仿印度交通政务 Mparivahan NextGen（AOSP 测试密钥 + SDK 35 + 内存 DEX 加载实样）

* **攻击类型**：高危权限诱导 · 零无障碍双阶段释放器与 VpnService 流量劫持（Zero-Accessibility Dropper & In-Memory DEX Loader）
* **活跃时间与地区**：2026-12-03 首次捕获 · 印度（仿冒印度官方交通政务应用 `Mparivahan NextGen`，针对交通电子罚单场景）
* **涉事软件与样本**：
  * 伪装应用名称：`Mparivahan NextGen`（原始捕获文件名：`NextGen_mParivahan_challan02.apk`）
  * 应用包名与目标版本：`com.vjn0.vbkf.q79c`（Target SDK `35`，Android 15）
  * 签名证书：泄露的 AOSP 公开测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）；与同日（2026-12-03）捕获的 `d99d7150`（NP 南京证书签发）完全共享代码模板，实证同一黑产产线同时运行两条签名产线
  * 恶意家族：`Veltrix-mParivahan`（`Veltrix`）
  * 样本文件规格：体积 `9,234,922` 字节，`badpack=False`，壳层 DEX 仅 `7,720` 字节，主体逻辑经 `InMemoryDexClassLoader`（`inmemory_dex_loader` / `dynamic_dex_loader`）加载
  * 核心服务与入口类：共享 VPN 服务类 `com.mobile.core.service.Braeoabse` 与入口类 `Bfesetyyd`
  * 高危权限与资产：Manifest 无 `AccessibilityService` 声明（`a11y=0`），清单实测声明 16 项权限（原摘要曾记 15 项，实测多出 `FOREGROUND_SERVICE_SPECIAL_USE`），包含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`FOREGROUND_SERVICE_SPECIAL_USE`；APK 内含伪装安装界面资产 `assets/main_ui.html` 与 `assets/installer_ui.html`
  * 样本 SHA-256：`b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix-mParivahan_b535b8c3f086_b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix-mParivahan_b535b8c3f086648f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：交通罚单诱饵投放与多产线签名分发

* **行为序列与强迫交互**：
  1. 攻击者以印度交通电子罚单（`challan`）核查为诱饵，分发名为 `NextGen_mParivahan_challan02.apk` 的仿冒安装包，图标与名称均模仿印度官方车辆管理应用 `Mparivahan NextGen`。
  2. 包名采用随机字符串组合 `com.vjn0.vbkf.q79c`，适配 Android 15（Target SDK `35`）且完全去除 `AccessibilityService` 声明，以规避 Android 13–15 系统对侧载应用启用无障碍服务的「受限设置（Restricted Settings）」拦截；同一天另有 8 份同构 `Braeoabse/Bfesetyyd` 模板样本分别以 NP 南京默认证书与 AOSP 测试密钥两条产线批量换包签发。
* **真实诱骗原话 / 界面文案**：原文未披露包外短信或聊天软件中的具体引流文本。

#### 阶段 2：端内加载仿冒 Google Play「Update Available」伪装界面

* **行为序列与强迫交互**：
  1. 用户安装并打开应用后，主界面通过内置网页资产 `assets/main_ui.html` 与 `assets/installer_ui.html` 渲染出高度仿冒 Google Play 商店样式的「Update Available」页面。
  2. 页面顶部展示 `Google Play` 标志，中部列出红色汽车图标、`Mparivahan NextGen`、`Everyone • 0.0 MB` 与 `Last updated Dec 7, 2026`，以「Bug fixes and performance improvements.」和「Critical security vulnerability patch.」制造安全修复紧迫感，并放置 `MORE INFO` 与醒目的蓝色 `UPDATE` 按钮及 `4.7` 星（`3.12M reviews`）虚假评分诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【包内实提仿冒 Google Play 更新页英文原话】**
> * `"Google Play"`
> * `"Update Available"`（有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"Mparivahan NextGen"` / `"Everyone • 0.0 MB"`
> * `"What's new"` / `"Last updated Dec 7, 2026"`
> * `"We're always making changes and improvements to this app. To make sure you don't miss a thing, just keep your Updates turned on."`（我们一直在改进和完善此应用。为确保不错过任何内容，请保持自动更新开启。）
> * `"• Bug fixes and performance improvements."`（• 错误修复与性能改进。）
> * `"• Critical security vulnerability patch."`（• 严重安全漏洞补丁。）
> * `"MORE INFO"` / `"UPDATE"`（更多信息 / 更新）

![阶段 2 实景（本机实拍 · APK 内 WebView 渲染界面）：Veltrix-mParivahan 伪装 Mparivahan NextGen 加载高仿 Google Play「Update Available」页面，含 Critical security vulnerability patch 诱导文案、UPDATE 按钮及 4.7 评分](../../../../assets/samples/android/b535b8c3f086_apk_webview_overlay.png)

#### 阶段 3：诱导放行「允许安装未知应用」拆盾与本地 VPN 服务授权

* **行为序列与强迫交互**：
  1. 用户点击 `UPDATE` 后，一阶段释放器触发 `REQUEST_INSTALL_PACKAGES` 流程，拉起 Android 系统「Install unknown apps（安装未知应用）」设置页，诱导用户打开「Allow from this source（允许来自此来源的应用）」开关并确认安装二阶段载荷。
  2. 与此同时，应用借助共享服务类 `com.mobile.core.service.Braeoabse` 与 `BIND_VPN_SERVICE` 权限准备建立本地 VPN 通道，配合 `QUERY_ALL_PACKAGES` 与 `PACKAGE_USAGE_STATS` 探测设备已安装应用与前台运行状态。
* **真实诱骗原话 / 界面文案**：

> **【系统未知来源安装授权界面参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，不允许您的手机安装来自此来源的未知应用。）
> * `"Allow from this source"`（允许来自此来源）
> * `"Do you want to install this application?"`（要安装此应用吗？）

![阶段 3 实景（同序列系统机制参照）：一阶段释放器诱导用户放行系统「Allow from this source?」未知来源安装开关并确认安装内嵌/二阶段 APK 序列参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：内存无文件 DEX 动态加载与流量接管

* **行为序列与强迫交互**：
  1. 样本外层 DEX 体积仅 `7,720` 字节，完成前端伪装交互与环境权限获取后，通过 `InMemoryDexClassLoader` 在内存中动态解密加载二阶段载荷。
  2. 静态环境下无可见明文 C2 URL，核心窃密、本地 VPN 流量劫持或二阶段投放逻辑全部由内存加载的 DEX 接管执行。
* **真实诱骗原话 / 界面文案**：原文未披露内存加载二阶段后的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍 SDK 35 轻量壳层设计**：
  * 针对 Android 15（`targetSdk=35`）彻底放弃高噪音的 `AccessibilityService` 声明，仅保留 16 项清单权限（`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`FOREGROUND_SERVICE_SPECIAL_USE` 等），绕过无障碍受限设置与常规无障碍检测。
* **内存无文件加载与双签名产线**：
  * 静态 DEX 仅 `7,720` 字节，命中 `dynamic_dex_loader` 与 `inmemory_dex_loader` 原语，主体恶意逻辑隐藏于内存解密阶段。
  * 与同日样本 `d99d7150`（NP 南京默认证书）完全共享 `com.mobile.core.service.Braeoabse` VPN 服务与 `Bfesetyyd` 入口类名，但本样本改用泄露的 AOSP 测试密钥签发；APK 内置 `assets/main_ui.html` 与 `assets/installer_ui.html` 承担前端诱导展示。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地落盘实样字节取证与页面资产实提生成）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar_Live`（`Veltrix-mParivahan`）
  * 完整 SHA-256：`b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix-mParivahan_b535b8c3f086_b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18.zip`（归档密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix-mParivahan_b535b8c3f086648f.apk`
