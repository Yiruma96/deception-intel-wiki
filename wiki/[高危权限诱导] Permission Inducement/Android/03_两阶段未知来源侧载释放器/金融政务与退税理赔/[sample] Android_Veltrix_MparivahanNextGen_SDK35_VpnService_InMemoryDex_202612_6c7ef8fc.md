# [sample] Android 2026-12 Veltrix 仿印度交通政务 Mparivahan NextGen（SDK 35 + 零无障碍 VpnService + 内存 DEX 加载实样）

* **攻击类型**：高危权限诱导 · 零无障碍交通政务仿冒投放与 VpnService 流量接管（Zero-Accessibility Dropper & In-Memory DEX Loader）
* **活跃时间与地区**：2026-12-03 首次捕获 · 印度（仿冒印度官方交通政务与电子罚单应用 `Mparivahan NextGen`）
* **涉事软件与样本**：
  * 伪装应用名称：`Mparivahan NextGen`（原始交付文件名：`mParivahan_apkstore67.apk`）
  * 应用包名与目标版本：`gxq3.tzoaqf.yncic.oaybk`（随机四段包名；Target SDK `35`，Android 15）
  * 签名证书：NP Manager 默认南京签名证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`）
  * 恶意家族：`Veltrix`
  * 样本文件规格：体积 `9,771,521` 字节，壳层 DEX 仅 `14,900` 字节，主体载荷通过 `InMemoryDexClassLoader`（`inmemory_dex_loader` / `dynamic_dex_loader`）在内存中解密加载
  * 高危权限与资产：Manifest 无 `AccessibilityService` 与 `DeviceAdmin` 声明（`a11y=0`, `admin=0`），清单实测声明 15 项权限（原摘要曾记 14 项），核心含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`；内置伪装安装界面 `assets/main_ui.html` 与 `assets/installer_ui.html`，静态无可见 C2 URL
  * 样本 SHA-256：`6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_6c7ef8fcfa14_6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_6c7ef8fcfa14fbfc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：印度电子交通罚单短信引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以印度电子交通罚单（eChallan / mParivahan）通知为诱饵发送诱骗短信，诱导受害者点击并侧载名为 `mParivahan_apkstore67.apk` 的伪装应用。
  2. 该变体面向 Android 15（`targetSdk=35`），在 Manifest 中彻底取消无障碍服务与设备管理器声明（`a11y=0`, `admin=0`），直接规避 Android 13–15 系统对侧载应用开启无障碍服务时触发的「受限设置（Restricted Settings）」拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以印度电子交通罚单（eChallan / mParivahan）核查与处理为由诱导用户下载并侧载安装 `Mparivahan NextGen`。

#### 阶段 2：端内渲染仿冒 Google Play 更新页与状态就绪引导

* **行为序列与强迫交互**：
  1. 应用启动后加载内置 HTML 资产 `assets/main_ui.html` 与 `assets/installer_ui.html`，呈现高仿 Google Play 的「Update Available」界面。
  2. 页面展示红色汽车与手机图标、`Mparivahan NextGen`、`Everyone • 10.1 MB` 与 `Last updated Dec 7, 2026`，通过「Bug fixes and performance improvements.」和「Critical security vulnerability patch.」引导用户点击蓝色 `UPDATE` 按钮，同时配合 ARSC 资源中的 `"Your app is up to date"`、`"Settings"`、`"Retry"` 等提示维持状态流转。
* **真实诱骗原话 / 界面文案**：

> **【包内实提仿冒 Google Play 更新页英文原话】**
> * `"Google Play"`
> * `"Update Available"`（有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"Mparivahan NextGen"` / `"Everyone • 10.1 MB"`
> * `"What's new"` / `"Last updated Dec 7, 2026"`
> * `"We're always making changes and improvements to this app. To make sure you don't miss a thing, just keep your Updates turned on."`（我们一直在改进和完善此应用。为确保不错过任何内容，请保持自动更新开启。）
> * `"• Bug fixes and performance improvements."`（• 错误修复与性能改进。）
> * `"• Critical security vulnerability patch."`（• 严重安全漏洞补丁。）
> * `"MORE INFO"` / `"UPDATE"`（更多信息 / 更新）
>
> **【外壳 ARSC 资源暴露的交互提示英文原话】**
> * `"Mparivahan NextGen"`
> * `"Your app is up to date"`（您的应用已是最新版本）
> * `"Settings"`（设置）
> * `"Retry"`（重试）

![阶段 2 实景（本机实拍 · APK 内 WebView 渲染界面）：Veltrix 仿冒 Mparivahan NextGen 加载高仿 Google Play「Update Available」页面（10.1 MB），含 Critical security vulnerability patch 诱导文本与蓝色 UPDATE 按钮](../../../../assets/samples/android/6c7ef8fcfa14_apk_webview_overlay.png)

#### 阶段 3：诱导放行「允许安装未知应用」与系统 VpnService 授权

* **行为序列与强迫交互**：
  1. 在两阶段释放器交互下，应用借 `REQUEST_INSTALL_PACKAGES` 权限触发系统「Install unknown apps（安装未知应用）」页，诱导用户开启「Allow from this source（允许来自此来源的应用）」开关以安装二阶段组件。
  2. 同时借助 `Settings` 引导提示拉起 Android 系统 `VpnService` 授权弹窗，诱导非安全专业用户批准该应用建立本地 VPN 连接，从而接管整机网络流量。
* **真实诱骗原话 / 界面文案**：

> **【系统未知来源安装授权界面参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，不允许您的手机安装来自此来源的未知应用。）
> * `"Allow from this source"`（允许来自此来源）
> * `"Do you want to install this application?"`（要安装此应用吗？）

![阶段 3 实景（同序列系统机制参照）：Android 系统「Allow from this source?」未知来源安装开关与二阶段 APK 安装确认交互流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：内存无文件 DEX 解密、代理隧道建立与凭据窃取

* **行为序列与强迫交互**：
  1. 应用外层 DEX 体积仅 `14,900` 字节，在运行期通过 `InMemoryDexClassLoader` 无文件动态解密二阶段 DEX 载荷，避开对落盘二阶段文件的静态查杀。
  2. 获准 `VpnService` 后，二阶段载荷在后台建立本地代理/VPN 隧道接管网络请求，进一步窃取用户的支付信息与短信凭据。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段内存载荷运行期的具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **规避 Android 15 受限设置机制**：
  * 面向 `targetSdk=35` 声明 `a11y=0`、`admin=0`，清单实测仅 15 项权限（含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`），规避侧载应用无障碍受限拦截，转而通过 `VpnService` 与未知来源安装达成控制与流量接管。
* **内存无文件加载与极简 ARSC 外壳**：
  * DEX 体积仅 `14,900` 字节，静态命中 `inmemory_dex_loader` 与 `dynamic_dex_loader`；外壳 ARSC 仅暴露 `Mparivahan NextGen`、`Your app is up to date`、`Settings`、`Retry` 等极简键名，前端诱导页由 `assets/main_ui.html` 与 `assets/installer_ui.html` 承担，静态 URL 列表为空。
* **NP Manager 签名同源特征**：
  * 签名证书为 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（NP Manager 默认签名，与同期 `Coper`、`Hydra`、`BankBot`、`Wedding Invitation` 等多家族样本复用同一加壳签名工具链）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地落盘实样字节取证与页面资产实提生成）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar_Live`（`Veltrix`）
  * 完整 SHA-256：`6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_6c7ef8fcfa14_6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip`（归档密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_6c7ef8fcfa14fbfc.apk`
