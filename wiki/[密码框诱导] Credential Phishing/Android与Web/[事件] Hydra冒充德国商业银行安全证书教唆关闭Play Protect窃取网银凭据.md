# [事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据

* **攻击类型**：Android 银行覆盖层木马（Banking Overlay Trojan）· 仿冒银行安全证书 / 系统更新与浏览器升级诱导侧载、教唆关闭 Google Play Protect 并劫持无障碍服务窃取网银凭据与交易验证码
* **活跃时间与地区**：2023 年至 2024 年 2 月 · 欧洲地区（重点针对德国与奥地利移动网银用户，重点仿冒德国商业银行 Commerzbank 与奥地利 BAWAG 银行，并伴随仿冒 Chrome 浏览器更新形态）· 原文未披露全网统一发案数与涉案金额统计；本地共关联核验 7 份实测与真机交互还原恶意样本（`2023` 年样本 3 份，`2024-01` 至 `2024-02` 样本 4 份）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（含 `Hydra-Commerzbank` 分支）
  * **伪装应用名与活动别名（`activity-alias`）**：`Commerzbank Sicherheitszertifikat`（德国商业银行安全证书）、`Commerzbank Security`、`Commerzbank Update`、`BAWAG Security`、`Chrome`；内置多重伪装别名包括 `Portal service`、`GoogleReader`、`Settings`（系统齿轮图标 `@drawable/ic_settings_main`、`alternative_app_name`）、`MainActivity2`
  * **涉案包名**：`com.grand.brothan`（`789d04c9`）、`com.ngdwdilok.ekzxtxuay`（`bb5c7940`）、`com.lzqpbjlnr.lmrmmdyei`（`9cf1ad53`）、`com.digpbzgcd.pelnoisux`（`f49e1713`）、`com.grand.dogla`（`ceb48e4b`，DEX 内含同源 `com.grand.snail.MainActivity`）、`com.grand.yoypop`（`5621f926`）、`com.camp.make`（`cd3ff09b`）
  * **签名证书**：
    * `789d04c9`：`CN=x, OU=y, O=z, L=x, ST=y, C=z`（证书 SHA-256：`51 12 59 D7 A3 92 1E 17 D0 AE 2D 71 74 D3 2F 58 8F F1 30 90 72 93 87 E7 08 0A 27 59 64 26 5E 99`）
    * `bb5c7940` & `9cf1ad53`：罕见双证书签名——同时携带泄露的 AOSP 测试密钥（`Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California, C=US`）与中国南京 NP 管理器证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`）
  * **高危权限与系统组件**：声明 28–35 项权限，集成无障碍服务（`InjAccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`BIND_DEVICE_ADMIN`）、通知监听（`NotificationListener`）、悬浮窗（`SYSTEM_ALERT_WINDOW` / `ACTION_MANAGE_OVERLAY_PERMISSION`）、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`、`MediaProjection`（`cd3ff09b`）、忽略电池优化白名单与默认短信应用请求
  * **内网调试残留**：`10[.]38[.]162[.]35:9085`（`9cf1ad53` 样本内留存测试端口痕迹）
  * **本地归档样本 SHA-256**：`789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93`、`bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5`、`9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd`、`f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016`、`ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd`、`5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7`、`cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505`（详细路径见文末来源清单）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全证书与浏览器升级的侧载投递

* **行为序列与强迫交互**：
  1. **德国商业银行（Commerzbank）安全证书/更新变体**：攻击者冒充德国商业银行发送短信通知，谎称客户必须安装新版安全证书或安全更新组件，诱导受害者脱离应用商店侧载 `Commerzbank Sicherheitszertifikat`（`789d04c9` / `ceb48e4b`）、`Commerzbank Security`（`cd3ff09b`）或 `Commerzbank Update`（`5621f926`）。
  2. **奥地利 BAWAG 银行安全组件变体**：同类载荷更换图标与品牌壳为 `BAWAG Security`（`f49e1713`），以银行安全组件升级为由诱导侧载。
  3. **Chrome 浏览器更新变体**：部分 `Hydra` 样本直接以 `chrome.apk` 交付，桌面名称与图标完全仿冒 `Chrome`（`bb5c7940`、`9cf1ad53`），借“最新版 Chrome 安全运行前提”降低受害者戒备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充德国商业银行发送短信通知，声称「必须安装新版安全证书」，诱导用户下载并侧载安装仿冒 APK。

#### 阶段 2：冷启动不可跳过四步图文教学与教唆关闭 Google Play Protect

* **行为序列与强迫交互**：
  1. 应用冷启动后立即进入不可跳过的原生/WebView 引导页面（顶部展示德国商业银行黄黑三角标识、BAWAG 红底白菱形标识或 Chrome 彩色图标），宣称“最新版组件需要启用无障碍功能方能正常工作”。
  2. 页面分列 `Step 1` 至 `Step 4` 明确路径指引，并在底部设置醒目的蓝色 `GO TO SETTINGS` 按钮，点击后直接拉起系统无障碍设置列表；运行期间，屏幕上方同步叠加常驻通知横幅持续复述同一诱导文案。
  3. 在 `789d04c9`、`ceb48e4b`、`f49e1713`、`5621f926` 等样本中，木马配套弹出假冒 Google Play Protect 页面（对应 ARSC 资源 `enablePlayProtect_message`），以恐吓话术教唆受害者手动关闭 Google Play Protect 的设备扫描防护（Scan device）；部分变体（如 `5621f926`）还在同一向导流程中一并索要悬浮窗、忽略电池优化白名单（`enable_control_battery_usage`）与默认短信应用权限。
  4. 若受害者在系统弹出的高危控制警告框中点击「Deny（拒绝）」，样本在返回桌面后仍持续保留顶部通知横幅，并在屏幕底部弹出 Toast 提示用户前往「已下载的服务」列表启用对应名称的服务项。
* **真实诱骗原话 / 界面文案**：

> **【仿德国商业银行安全证书无障碍四步引导页文案（实拍画面直采）】**
> * `"In order for the latest version of Commerzbank Sicherheitszertifikat to work, you will need to enable accessibility. Please follow the steps below:"`（“为使最新版德国商业银行安全证书正常工作，您需要启用无障碍功能。请按照以下步骤操作：”）
> * `"Step 1 - Go to “Settings”"`（“第 1 步 - 前往‘设置’”）
> * `"Step 2 - Open “Accessibility”"`（“第 2 步 - 打开‘无障碍’”）
> * `"Step 3 - Open “Installed Services”"`（“第 3 步 - 打开‘已安装的服务’”）
> * `"Step 4 - Turn “Commerzbank Sicherheitszertifikat” on"`（“第 4 步 - 开启‘Commerzbank Sicherheitszertifikat’”）
> * 底部按钮：`"GO TO SETTINGS"`（“前往设置”）
> * 顶部通知横幅：`"Commerzbank Sicherheitszertifikat / In order for the latest version of Commerzbank Sicherh.."`

> **【仿 Chrome / BAWAG / Commerzbank Security 变体文案与拒权残留提示（实拍画面直采）】**
> * 仿 Chrome 变体（`bb5c7940` / `9cf1ad53`）：`"In order for the latest version of Chrome to work, you will need to enable accessibility. Please follow the steps below:"` 与 `"Step 4 - Turn “Chrome” on"`（“为使最新版 Chrome 正常工作，您需要启用无障碍功能……第 4 步 - 开启‘Chrome’”）
> * 仿 BAWAG 变体（`f49e1713`）：`"In order for the latest version of BAWAG Security to work, you will need to enable accessibility. Please follow the steps below:"` 与 `"Step 4 - Turn “BAWAG Security” on"`
> * 仿 Commerzbank Security / Update 变体（`cd3ff09b` / `5621f926`）：分别将步骤 4 替换对应银行安全/更新名称 `"Step 4 - Turn “Commerzbank Security” on"`
> * 拒权返回桌面后的底部 Toast 提示：`"Check in 'Downloaded Services' list: Commerzbank Sicherheitszertifikat"` / `"Check in 'Downloaded Services' list: BAWAG Security"` / `"Check in 'Downloaded Services' list: Commerzbank Security"` / `"Check in 'Downloaded Services' list: Commerzbank Update"`（“请在‘已下载的服务’列表中检查：……”）

> **【原文转述话术】**
> * 教唆关闭防护话术：内置假 Play Protect 引导页（`enablePlayProtect_message`）以「安全更新」及「关闭 Google Play Protect / Scan device」恐吓引导受害者手动撤除系统扫描保护。

![阶段 2 实景（本机实拍）：Hydra 仿德国商业银行安全证书（789d04c9）冷启动四步无障碍引导页与 GO TO SETTINGS 按钮](../../assets/samples/android/789d04c93488_emu_step1.png)

![阶段 2 实景（本机实拍）：Hydra 仿德国商业银行安全证书（789d04c9）叠加顶部常驻诱导通知横幅](../../assets/samples/android/789d04c93488_emu_step2.png)

![阶段 2 实景（本机实拍）：Hydra 仿 Chrome 变体（bb5c7940）无障碍四步教学页与 Chrome 顶部通知条](../../assets/samples/android/bb5c79401899_emu_step2.png)

![阶段 2 实景（本机实拍）：Hydra 仿 Chrome 变体（9cf1ad53）无障碍四步教学页与 Chrome 顶部通知条](../../assets/samples/android/9cf1ad53db4a_emu_step2.png)

![阶段 2 实景（本机实拍）：Hydra 仿德国商业银行安全证书（ceb48e4b）从四步引导跳转系统无障碍列表、空描述详情页至完全控制弹窗流转](../../assets/samples/android/ceb48e4b9d82_utg_storyboard.png)

#### 阶段 3：无障碍列表零描述裸开关欺骗与系统「Settings」图标别名驻留

* **行为序列与强迫交互**：
  1. 在 Android 系统无障碍服务列表与详情页中，恶意服务 `InjAccessibilityService` 刻意省略 `android:description`（部分样本亦省略 `android:label` 或设为空字符串），导致系统详情页直接显示 `No description provided.`（未提供描述），列表项则回退显示 `Commerzbank Sicherheitszertifikat`、`BAWAG Security`、`Chrome` 或 `Portal service` 等伪装名称，借此隐藏“屏幕读取、手势注入与界面覆盖”的真实能力。
  2. 一旦诱骗开启无障碍服务并授予设备管理器权限（`BIND_DEVICE_ADMIN`），样本随即通过预埋的多重 `activity-alias`（多达 5 个启动别名）完成自我“变脸”隐藏：将原本默认 `enabled=false` 的 `MainActivity2`（`label="Settings"`、`icon=@drawable/ic_settings_main`）激活或切换为 `GoogleReader` 等别名，使恶意应用在桌面上伪装成系统原生「设置」齿轮图标长期驻留，躲避受害者排查与手动卸载。
* **真实诱骗原话 / 界面文案**：
  * 原文与真机流转证实，系统无障碍详情页仅呈现伪装服务名及系统默认的无描述提示 `"No description provided."`，应用内多别名切换为 `"Settings"`、`"GoogleReader"` 与 `"Portal service"` 掩盖真实归属。

![阶段 3 实景（本机实拍）：Hydra 仿 BAWAG Security 变体（f49e1713）无障碍引导原帧画面](../../assets/samples/android/f49e1713594d_raw_frame.png)

![阶段 3 实景（本机实拍）：Hydra 仿 BAWAG Security 变体（f49e1713）跳转系统无障碍列表、No description provided. 空描述详情页、系统授权框与拒权残留流转](../../assets/samples/android/f49e1713594d_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Hydra 仿 Commerzbank Security 变体（cd3ff09b）无障碍列表空描述与高危授权流转](../../assets/samples/android/cd3ff09b5070_utg_storyboard.png)

#### 阶段 4：目标网银覆盖层劫持、锁屏凭据窃取与交易验证码拦截

* **行为序列与强迫交互**：
  1. 获得无障碍服务、悬浮窗（`ACTION_MANAGE_OVERLAY_PERMISSION`）与后台保活白名单权限后，木马在后台持续监测前台活动窗口包名；当受害者打开德国商业银行、BAWAG 等目标移动网银应用或触发系统锁屏检测（`KeyguardManager` / `keyguard_pin_check`）时，通过内置 `WebView JSInterface` 与动态加载的二阶段 DEX（`dynamic_dex_loader`）在目标界面上方瞬时渲染全屏钓鱼覆盖层。
  2. 诱骗受害者输入移动网银登录账号、密码、银行卡信息或设备解锁 PIN 码。
  3. 同步借助通知监听服务（`NotificationListener`）及默认短信/短信读取权限（`READ_SMS`、`RECEIVE_SMS`）拦截银行下发的一次性交易确认码（TAN / OTP），配合远端控制实现账户劫持与资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层网页文字；本地实样静态与真机分析证实其通过 `WebView JSInterface`、二阶段 `dynamic_dex_loader` 及 `KeyguardManager` 实施银行与锁屏覆盖窃密，并配合短信和通知监听劫持交易验证码。

---

### 真实样本静态逆向与代码对抗特征

* **多入口 `activity-alias` 图标变脸与重名混淆**：
  * 样本普遍声明高达 5 个桌面启动别名（`launchers=5`）：在 `f49e1713`、`cd3ff09b`、`5621f926` 中均预埋 `MainActivity2` 休眠别名（默认 `enabled=false`），其 `android:label` 指向 `@string/alternative_app_name`（解析为 `"Settings"`）且 `android:icon` 指向系统齿轮图标 `@drawable/ic_settings_main`，感染后可动态启用以伪装成系统设置。
  * 在 `ceb48e4b` 中还存在 `com.grand.snail.MainActivity` 同时作为 `activity` 与 `activity-alias` 的同名重叠欺骗结构。
* **无障碍服务配置隐匿（`InjAccessibilityService`）**：
  * `AndroidManifest.xml` 与 XML 配置文件（如 `res/o5.xml`）仅保留 `settingsActivity=""`、无障碍事件类型与 `canPerformGestures` 等全权能力项，刻意省略 `android:description` 与 `android:label`（或设为空串 `bb5c7940`），使系统设置列表完全回退显示为银行/浏览器伪装名，不披露任何自动化与屏幕读取用途。
* **ARSC 社工资源锚点**：
  * `789d04c9` 的 `resources.arsc` 中明确包含完整五步社工引导键名：`enablePlayProtect_message`（教唆关防护）、`acc_message` + `instruction_button_activate`（诱开无障碍）、`enable_control_battery_usage`（申请电池白名单）与 `alternative_app_name`（多别名换标隐匿）。
* **加壳混噪与双证书供应链异常**：
  * 多份样本使用 `DexProtector` 加壳或在 DEX 中保留 `dynamic_dex_loader` 与 `keyguard_pin_check`、`webview_js_interface` 原语；`9cf1ad53` 在 DEX 字符串中刻意混入大量正规商业 SDK 文档链接（友盟 `developer[.]umeng[.]com`、高德定位 `lbs[.]amap[.]com`）进行静态降噪，并遗留 `10[.]38[.]162[.]35:9085` 调试痕迹。
  * `bb5c7940` 与 `9cf1ad53` 两份仿 Chrome 样本均携带罕见的双重签名证书——公开泄露的 AOSP 测试密钥（`android@android.com`）与中文地区 NP 管理器证书（`CN=np, L=南京`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本档案依据既有研判归档与以下 7 份本地实测恶意 APK 样本逆向取证整理）
* **真实下载样本**：
  * **样本 1（Hydra 仿 Commerzbank Sicherheitszertifikat）**：SHA-256 `789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93`（MalwareBazaar 首次捕获 `2024-01-15`）｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra-Commerzbank_789d04c93488_789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra-Commerzbank_789d04c93488adf8.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_202401_Hydra_CommerzbankSecurityCert_5Alias_DisablePlayProtect_789d04c9.md)）
  * **样本 2（Hydra 仿 Chrome 双证书签名）**：SHA-256 `bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5`（MalwareBazaar 首次捕获 `2024-02-24`）｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_bb5c79401899_bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_bb5c794018995f39.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940.md)）
  * **样本 3（Hydra 仿 Chrome 混入友盟/高德 SDK）**：SHA-256 `9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd`（MalwareBazaar 首次捕获 `2024-02-04`）｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_9cf1ad53db4a_9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_9cf1ad53db4a31e4.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Hydra_Chrome_5Alias_DualSigned_AMap_Overlay_9cf1ad53.md)）
  * **样本 4（Hydra 仿 BAWAG Security 含 Settings 别名）**：SHA-256 `f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016`｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_f49e1713594da76a.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Hydra_BAWAGSettingsAlias_f49e1713.md)）
  * **样本 5（Hydra 仿 Commerzbank Sicherheitszertifikat `ceb48e4b`）**：SHA-256 `ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Hydra_CommerzbankCert_ceb48e4b.md)）
  * **样本 6（Hydra 仿 Commerzbank Update `5621f926`）**：SHA-256 `5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Hydra_CommerzbankUpdate4Step_5621f926.md)）
  * **样本 7（Hydra 仿 Commerzbank Security 四重别名 `cd3ff09b`）**：SHA-256 `cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Hydra_CommerzbankPortalSettings_cd3ff09b.md)）
