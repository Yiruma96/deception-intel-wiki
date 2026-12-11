# [事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护

* **攻击类型**：高危权限诱导 · 银行木马释放器诱导开启本地 `VpnService` 流量黑洞阻断安全防护并级联获取无障碍与设备管理器权限（含零无障碍两阶段投放器变体与内存 DEX 加载）
* **活跃时间与地区**：2026 年 8 月披露 `ToxicPanda 2.0` 活跃于欧洲与拉美地区；2026 年 12 月 3 日至 12 月 5 日捕获关联在野实样（涵盖面向欧洲英语/德语/斯洛伐克语用户的 `Ricardo` 投放器，以及面向印度交通电子罚单场景的 `Mparivahan NextGen` 与英语用户 `Google meet` 投放器；原始报道与样本档案未披露具体受害人数或涉案金额）
* **涉事软件与样本**：
  * **主事件报道家族**：`ToxicPanda`（`ToxicPanda 2.0` 释放器与核心银行木马载荷，瞄准 300 余家金融机构实施覆盖层钓鱼）
  * **关联在野实样 1（`AetherC2` 流量黑洞投放器）**：
    * **伪装应用 / 桌面名**：`Ricardo`（原始文件名 `ricardo.apk`，运行期端内切换伪装为 `Google Play Services`，开发者署名 `Google LLC`）
    * **包名与版本**：`com.nieicfs.eksuq`（`SDK 33`，体积 `14,534,523` 字节）
    * **签名证书主体**：`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`
    * **高危权限与组件**：仅声明 `7` 项权限（零无障碍服务），注册本地流量黑洞服务 `BlackoutVpnService`，DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`；含 `BadPack` ZIP 扩展字段篡改（`Corrupt extra field 2e2e (size=14439)`）
    * **SHA-256**：`f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_f1110340ebd5_f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_f1110340ebd515e0.apk`
  * **关联在野实样 2（`Veltrix-mParivahan` 双签名内存加载投放器）**：
    * **伪装应用 / 文件名**：`Mparivahan NextGen`（原始捕获文件名 `NextGen_mParivahan_challan02.apk`）
    * **包名与版本**：`com.vjn0.vbkf.q79c`（Target SDK `35`，Android 15；体积 `9,234,922` 字节，壳层 DEX 仅 `7,720` 字节）
    * **签名证书**：泄露的 AOSP 公开测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`；与同日捕获使用 NP 南京证书的 `d99d7150` 共享代码模板）
    * **高危权限与组件**：无 `AccessibilityService` 声明，清单声明 `16` 项权限（含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`FOREGROUND_SERVICE_SPECIAL_USE`）；共享 VPN 服务类 `com.mobile.core.service.Braeoabse` 与入口类 `Bfesetyyd`；内置 `assets/main_ui.html` 与 `assets/installer_ui.html`
    * **SHA-256**：`b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix-mParivahan_b535b8c3f086_b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix-mParivahan_b535b8c3f086648f.apk`
  * **关联在野实样 3（`Veltrix` 假冒 Google Meet 投放器）**：
    * **伪装应用 / 文件名**：`Google meet`（原始捕获文件名 `google_play_dropper_dppwda.apk`）
    * **包名与版本**：`dppwda.fgchtzv`（Target SDK `34`，体积 `10,473,317` 字节，DEX 总体积 `24,616` 字节）
    * **签名证书**：泄露的 AOSP 公开测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
    * **高危权限与组件**：清单声明 `10` 项权限，命中 `AccessibilityService`、`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES` 与 `USE_EXACT_ALARM`
    * **SHA-256**：`185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_185696bf7ab9_185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_185696bf7ab9be68.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：云存储与本地热点诱饵分发低权限释放器安装包

* **行为序列与强迫交互**：
  1. **ToxicPanda 2.0 主线分发**：攻击者通过云存储链接向欧洲与拉美地区用户分发 `ToxicPanda` 释放器（Dropper）Android 安装包，初期以低权限外观落地，规避系统与应用商店对无障碍服务或高危银行木马特征的拦截。
  2. **在野实样多品牌伪装与混淆落地**：
     * `AetherC2` 变体伪装为瑞士电商平台 `Ricardo`（`ricardo.apk`，包名 `com.nieicfs.eksuq`），Manifest 仅申请 `7` 项权限且完全不含无障碍服务，同时对 ZIP 扩展字段实施 `BadPack` 篡改（`2e2e` 异常尺寸）干扰静态解析。
     * `Veltrix-mParivahan` 变体针对印度交通电子罚单（`challan`）核查需求，伪装为官方车辆管理应用 `Mparivahan NextGen`（`NextGen_mParivahan_challan02.apk`，随机包名 `com.vjn0.vbkf.q79c`，`targetSdk=35`），舍弃无障碍声明并使用泄露的 AOSP 测试密钥签发（同日产线另有 NP 南京证书变体 `d99d7150`）。
     * `Veltrix` 变体伪装为视频会议工具 `Google meet`（`google_play_dropper_dppwda.apk`，随机包名 `dppwda.fgchtzv`，`targetSdk=34`），采用 `10` 项极简权限并将诱导逻辑内嵌于 `24,616` 字节紧凑 DEX 中。
* **真实诱骗原话 / 界面文案**：原文与样本档案未披露包外短信或云存储落地页的引流原文。

#### 阶段 2：内置 WebView 渲染假安装与假 Google Play 更新界面诱导交互

* **行为序列与强迫交互**：
  1. `ToxicPanda` 释放器启动后，通过内置 WebView 渲染出伪造的应用安装或更新进度界面，以环境安全配置与版本更新提示诱导用户点击确认按钮。
  2. 在 `AetherC2`（`Ricardo`）实样中，应用启动后直接以英语、德语或斯洛伐克语切换为高仿 Google Play 商店详情页样式，伪造 `Google Play Services`、`Google LLC`、`Tools & OS`、`4.3 ★`（`12 billion reviews`）、`+10B Downloads worldwide` 与系统安全宣传图，诱导点击大号蓝色 `Update` 按钮。
  3. 在 `Veltrix` 两份实样（`Mparivahan NextGen` 经 `assets/main_ui.html` 与 `assets/installer_ui.html` 渲染、`Google meet` 经 DEX 渲染）中，应用均展示白底高仿 `Google Play` 更新页面，列出 `4.7` 分（`3.12M reviews`）评价，并以「错误修复与性能改进」及「严重安全漏洞补丁（Critical security vulnerability patch.）」制造紧迫感，在仅提供 `MORE INFO` 与蓝色 `UPDATE` 按钮的界面中诱导点击升级。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ToxicPanda 2.0 WebView 假安装界面）】**
> * 释放器通过 WebView 展示伪造的安装界面，以环境安全配置与安装流程提示诱导受害者批准后续的系统权限弹窗。
>
> **【假 Google Play Services 商店更新页原话（`AetherC2 / Ricardo` 实样真机实采）】**
> * `"Google Play Services"` / `"Google LLC"` / `"Tools & OS"` / `"Update available"`（Google Play 服务 / Google LLC / 工具与系统 / 有可用更新）
> * `"4.3 ★"` / `"12 billion reviews"` / `"PEGI 3 Everyone"` / `"+10B Downloads worldwide"` / `"Update"`（4.3 星 / 120 亿条评价 / PEGI 3 所有人 / 全球下载量超 100 亿次 / 更新）
> * `"Google Play services Keeps your apps running smoothly"`（Google Play 服务让您的应用流畅运行）
> * `"Security at the core Protecting your data and your device."`（安全为核心：保护您的数据与设备。）
>
> **【假 Google Play 安全补丁更新页原话（`Veltrix` `b535b8c3` 与 `185696bf` 实样实采）】**
> * `"Google Play"` / `"Update Available"`（有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"Mparivahan NextGen"`（`Everyone • 0.0 MB` · `Last updated Dec 7, 2026`） / `"Google meet"`（`Everyone • 9.9 MB` · `Last updated Jun 23, 2026`）
> * `"We're always making changes and improvements to this app. To make sure you don't miss a thing, just keep your Updates turned on."`（我们一直在改进和完善此应用。为确保不错过任何内容，请保持自动更新开启。）
> * `"• Bug fixes and performance improvements."`（• 错误修复与性能改进。）
> * `"• Critical security vulnerability patch."`（• 严重安全漏洞补丁。）
> * `"MORE INFO"` / `"UPDATE"`（更多信息 / 更新）

![阶段 2 实景（本机实拍 · `AetherC2 / Ricardo` 样本 `f1110340`）：应用启动后呈现的高仿 Google Play 商店 Google Play Services 更新详情页，伪造 Google LLC 署名、120 亿条评价与大号蓝色 Update 按钮诱导点击](../../../../assets/samples/android/f1110340ebd5_emu_step1.png)

![阶段 2 实景（本机实拍 · `Veltrix-mParivahan` 样本 `b535b8c3`）：APK 内 WebView 渲染假冒 Mparivahan NextGen 的 Google Play「Update Available」页面，附带 Critical security vulnerability patch 漏洞恐吓文案与 4.7 评分](../../../../assets/samples/android/b535b8c3f086_apk_webview_overlay.png)

![阶段 2 实景（本机实拍 · `Veltrix` 样本 `185696bf`）：模拟器运行假冒 Google meet 首屏展示「Update Available」与严重安全漏洞补丁诱导按钮](../../../../assets/samples/android/185696bf7ab9_emu_step1.png)

#### 阶段 3：诱导开启本地 VpnService 流量黑洞阻断谷歌安全组件并拆盾放行未知来源安装

* **行为序列与强迫交互**：
  1. 在 `ToxicPanda 2.0` 主链路中，释放器率先触发系统 `VpnService` 连接请求弹窗，诱导受害者点击确认建立本地 VPN 通道；该本地 VPN 作为流量黑洞，专门阻断 Google Play 与 Google Play Services 的网络通信，使云端恶意应用查杀、安全校验与风险上报失效。
  2. 在 `AetherC2`（`f1110340`）与 `Veltrix`（`b535b8c3`、`185696bf`）等两阶段投放器中，用户点击 `Update` 后，应用触发 `REQUEST_INSTALL_PACKAGES` 并流转至系统「Install unknown apps（安装未知应用）」页面，引导用户开启「Allow from this source（允许来自此来源的应用）」以解除侧载安装阻断，并调用 `BlackoutVpnService` 或 `com.mobile.core.service.Braeoabse` 建立本地 VPN 黑洞。
  3. 完成安全通信阻断与未知来源放行后，`ToxicPanda` 释放器离线解密释放二阶段核心木马，继续采用无障碍服务与设备管理器（`BIND_DEVICE_ADMIN`）权限话术诱导用户逐一授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（`ToxicPanda` 权限与未知来源放行阶段）】**
> * 通过伪装安装与更新流程诱导用户确认系统弹出的 `VpnService` 本地连接请求、打开「允许安装未知应用」开关，并在释放二阶段核心载荷后引导授予无障碍服务与 `BIND_DEVICE_ADMIN` 设备管理器权限。
>
> **【系统未知来源安装授权界面参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，不允许您的手机安装来自此来源的未知应用。）
> * `"Allow from this source"`（允许来自此来源）
> * `"Do you want to install this application?"`（要安装此应用吗？）

![阶段 3 机制参照（本机实拍同类样本 `545fb5d571ca` UTG 序列）：展示两阶段释放器点击更新后流转至系统 Install unknown apps 页放行 Allow from this source 开关、确认安装二阶段 APK 并进入后续授权的典型路径](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：载荷解密加载、无线调试配对与三百余家金融机构覆盖窃密

* **行为序列与强迫交互**：
  1. `ToxicPanda` 核心载荷获得无障碍与设备管理器权限后，可自动配对无线调试并针对 300 余家金融机构应用叠加钓鱼覆盖层，实施账户凭据窃密与资金盗刷。
  2. 在 `Veltrix-mParivahan`（`b535b8c3`）实样中，仅 `7,720` 字节的外层壳 DEX 在获取环境与 VPN 权限后，调用 `InMemoryDexClassLoader` 在内存中动态解密加载二阶段载荷，静态包体不留明文 C2 地址，由内存加载的 DEX 接管后续 `QUERY_ALL_PACKAGES` / `PACKAGE_USAGE_STATS` 探测与流量劫持。
  3. 在 `AetherC2`（`f1110340`）中，投放器依托 `BlackoutVpnService` 屏蔽安全通信并配合 `keyguard_pin_check` 与 `webview_js_interface`，协同落地高权限远控主体（如同日捕获的 `4e1e5af3`）完成设备控制与凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段金融机构覆盖层钓鱼页的逐字文本。

---

### 真实样本静态逆向与代码对抗特征

* **`BadPack` ZIP 结构篡改对抗（`AetherC2 / Ricardo` `f1110340`）**：
  * 样本为 `14,534,523` 字节的 `PK` 头 APK，但 ZIP 扩展字段被刻意篡改，导致标准自动化解析器直接报错 `Corrupt extra field 2e2e (size=14439)` 并中止提取 Manifest 与 DEX。
  * 情报核验其包名为 `com.nieicfs.eksuq`（`SDK 33`，仅 `7` 项权限且无无障碍服务），注册了特征性本地黑洞类 `BlackoutVpnService`，DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`，证书采用占位主体 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`。
* **Android 15 零无障碍轻量壳层与内存无文件加载（`Veltrix-mParivahan` `b535b8c3`）**：
  * 适配 `targetSdk=35`（Android 15）彻底放弃 `AccessibilityService` 声明，仅申请 `16` 项清单权限（含 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`FOREGROUND_SERVICE_SPECIAL_USE`）。
  * 壳层 DEX 仅 `7,720` 字节，命中 `dynamic_dex_loader` 与 `inmemory_dex_loader`（`InMemoryDexClassLoader`），恶意主体隐匿于内存解密阶段；与同日 NP 南京证书样本 `d99d7150` 共享 VPN 服务类 `com.mobile.core.service.Braeoabse` 与入口类 `Bfesetyyd`，但改用泄露 AOSP 测试密钥签发，内置 `assets/main_ui.html` 与 `assets/installer_ui.html`。
* **紧凑原生 DEX 渲染与泄露测试签名（`Veltrix / Google meet` `185696bf`）**：
  * 全包静态 DEX 仅 `24,616` 字节，不含任何 HTML 资产与明文 URL，伪装更新界面由紧凑 DEX 直接渲染；Manifest 声明 `10` 项权限（集中包含 `AccessibilityService`、`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`USE_EXACT_ALARM`），包名采用随机字符串 `dppwda.fgchtzv`，同样由泄露 AOSP 测试密钥签发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The ToxicPanda Never Sleeps: ToxicPanda 2.0 Prepares its Next Strike on Mobile - Zimperium](https://zimperium.com/blog/the-toxicpanda-never-sleeps-toxicpanda-2-0-prepares-its-next-strike-on-mobile)
* **真实下载样本**：
  * **样本 1（`AetherC2 / Ricardo`）**：[MalwareBazaar 档案 `f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279`](https://bazaar.abuse.ch/sample/f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279/) · 完整 SHA-256：`f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_f1110340ebd5_f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_f1110340ebd515e0.apk`
  * **样本 2（`Veltrix-mParivahan`）**：来源 `MalwareBazaar_Live` · 完整 SHA-256：`b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix-mParivahan_b535b8c3f086_b535b8c3f086648fec9a1ff6135daf065a9192d5f071f938ef246167bfc39b18.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix-mParivahan_b535b8c3f086648f.apk`
  * **样本 3（`Veltrix / Google meet`）**：来源 `MalwareBazaar_Live` · 完整 SHA-256：`185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_185696bf7ab9_185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_185696bf7ab9be68.apk`
