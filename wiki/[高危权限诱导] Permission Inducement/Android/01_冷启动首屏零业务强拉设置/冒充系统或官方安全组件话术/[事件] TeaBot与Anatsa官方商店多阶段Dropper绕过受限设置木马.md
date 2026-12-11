# [事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马

* **攻击类型**：高危权限诱导 / Google Play 官方商店多阶段释放器（Multi-stage Dropper）+ 绕过 Android 13 受限设置（Restricted Settings）+ 无障碍键盘记录与覆盖层（Overlay）设备接管（DTO）银行木马
* **活跃时间与地区**：2020 年首次发现，2023 年 6 月、2023 年 11 月–2024 年 2 月、2024 年 5 月及 2025 年 8 月持续活跃；攻击波次采取区域聚焦策略（每波定向 3–5 个国家/地区），覆盖英国、德国、西班牙、荷兰、斯洛伐克、斯洛文尼亚、捷克、美国、芬兰、韩国及新加坡等；2023 年上半年 6 个 Dropper 累计安装 **13 万+**，2023 年 11 月–2024 年 2 月 5 个 Dropper 累计安装 **10 万+**，2024 年 5 月 PDF/QR 双 Dropper 累计安装 **7 万+**，2025 年多款诱饵应用单个安装量超 **5 万+**；针对金融机构覆盖范围由 **650+ 家**扩大至 **831+ 家**全球银行及加密货币应用（2025 年新增 150+ 款）。
* **涉事软件与样本**：
  * **恶意家族**：`Anatsa`（又称 `TeaBot`）
  * **2024-02 ThreatFabric 披露官方商店 Dropper**：`Phone Cleaner - File Explorer`（开发者 `anlina`）、`com.volabs.androidcleaner`（更新后新增 `Adapters.FileManagerApkActivity`、`SplashActivity` 与 `CleanerTaskJobService`）
  * **2024-05 Zscaler 披露 Dropper 与载荷**：
    * `com.appandutilitytools.fileqrutility`（MD5：`718659f464c3231dc0eeeacfdcbdfa74`，C2：`https://menusand.com/pdffile`、`https://menusand.com/hanihani`；二阶段载荷 `hanihani` / `https://menusand.com/86.apk`，MD5：`36089c60ce1bfc975c3b561abb67f0de`）
    * `com.ultimatefilesviewer.filemanagerwithpdfsupport`（MD5：`7c6f2ccd081b383c2a4924eb4c793d71`，C2：`https://becorist.com/juranfile`、`https://becorist.com/trani`）
    * 最终载荷 `com.nfctnofxy.tmzcwkcjd`（MD5：`cb02f9e5a5671e3f13bc26d3017b8632`，C2：`http://185.215.113.31:85/api`、`http://91.215.85.55:85/api/`）
  * **2025-08 Zscaler 披露最新文档阅读器诱饵与载荷**：
    * `com.synexa.fileops.fileedge_organizerviewer`（MD5：`5f85261cf55ed10e73c9b68128092e70`，C2：`https://saurkanot.com/policy.html`、`https://saurkanot.com/privacy.html`）
    * `com.trend.bid`（MD5：`9b6e5703bb0dc0ce8aa98281d0821642`，C2：`http://185.215.113.108:85/api/`、`http://193.24.123.18:85/api/`、`http://162.252.173.37:85/api/`）
    * `com.applicationsresearchgroup.docxploremanagerviewer`（MD5：`a4973b21e77726a88aca1b57af70cc0a`，C2：`https://docsresearchgroup.com/`）
    * `com.mvivhzsmq.gqrzqsubj`（MD5：`ed8ea4dc43da437f81bef8d5dc688bdb`，C2：`http://37.235.54.59/`、`http://91.215.85.55:85`、`http://185.215.113.108:85`）
  * **关联本地实样与声明高危权限**：
    * `QR Code Scanner: Add-On`（`com.nnawozvvi.pamwhbawm`，Target SDK 28，南京 NP 签名证书 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`，声明 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES` 等，SHA-256：`47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot-Anatsa_47bb7f855cdf116c.apk`）
    * `WiFi QrCode Password scanner`（`com.apputils.wifiqrcode`，Target SDK 33，含 `CAMERA`/`INTERNET`/`ACCESS_WIFI_STATE`/`DUMP` 等 15 项权限，SHA-256：`c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_c2d2a636a84eba96.apk`）
    * `Mister Phone Cleaner`（SHA-256：`8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_8f9b45c674d016ac.apk`）
    * `FileVoyager`（SHA-256：`618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-FileVoyager_618ee1e79a927c57.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装正规工具上架 Google Play 并刷榜潜伏）

* **行为序列与强迫交互**：
  1. 攻击者将初始功能完全无害的 PDF 阅读器、文档查看器、二维码扫描器、手机清理器或文件管理器上传至 Google Play 官方商店，借此绕过商店上架初期的静态与动态审核。
  2. 攻击者集中资源在 3–5 个目标国家/地区推广这些诱饵应用，将其刷至 Google Play「热门免费新应用（Top New Free）」榜单前列（例如 2023 年 11 月 28 日，诱饵应用 `Phone Cleaner - File Explorer` 在捷克和荷兰的 Top New Free 榜单中分别冲至第 3 位和第 2 位），利用官方榜单背书与数万次下载量大幅降低受害者警觉。
  3. 初始版本在用户手机上正常运行约一周后，攻击者通过应用更新下发恶意组件（如在 `com.volabs.androidcleaner` 中新增 `Adapters.FileManagerApkActivity`、`SplashActivity` 与 `CleanerTaskJobService`），并在执行后续投毒前严格校验手机厂商（如限定 `samsung`）、Android SDK 版本（如 `SDK 33`）、模拟器特征及运营商国家码（`de`、`nl`、`es`、`gb`、`hk`、`cz`、`sk`）；若环境不匹配，则仅展示正常文件管理界面以隐蔽自身。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 Google Play 商店详情页的完整宣传文本，主要依托「Top New Free」高排名与 `Phone Cleaner - File Explorer`、PDF/文档阅读器等正规实用工具外观建立用户信任。

![阶段 1 实景（报告原图）：伪装为 Phone Cleaner - File Explorer 的 Anatsa Dropper 在 Google Play 上架并冲至捷克/荷兰榜单前列](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-3ca77dbae4_e39a00b7.png)

#### 阶段 2：诱导进入与分阶段更新下载（假借“应用更新”投递二阶段载荷并绕过受限设置）

* **行为序列与强迫交互**：
  1. **2023–2024 年多阶段动态 DEX 投放链**：确认设备符合目标条件且 C2 在线后，Google Play 上的 Dropper 从远端服务器下载 4 个关键文件：① 恶意 DEX 所需的字符串配置（避免 `dalvik.system.InMemoryDexClassLoader` 等高危类名静态暴露在 Dropper 中）；② 负责安装载荷的二阶段 DEX 文件（通过内存加载与反射重定向控制流）；③ 含最终载荷下载链接的配置；④ 最终 Anatsa 银行木马 APK（对外伪装成无害的“应用更新”）。
  2. **2025 年精简投放链**：Zscaler 观测到最新 Anatsa 变体取消了中间远程 DEX 动态加载环节，改为在通过仿真器与机型核验后，直接从 C2 下载并诱导安装伪装为合法更新的 Anatsa 最终 APK，并周期性更换包名与安装包哈希规避特征库查杀。
  3. **绕过 Android 13 受限设置（Restricted Settings）**：由于 Android 13 起系统默认禁止侧载 APK 直接申请无障碍权限，Anatsa 团伙一方面依托官方商店首发 Dropper 携带的审核上下文与清理类借口（宣称需要无障碍功能来「休眠耗电应用」），另一方面采用 Dropper-as-a-Service 的会话式安装投放技术（Session-based Installation）安装二阶段载荷，使其在安装后依然能够顺利引导用户或自动获批无障碍权限而不被“受限设置”拦截。
* **真实诱骗原话 / 界面文案**：

> **【清理类 Dropper 向商店及用户申请无障碍借口原话（ThreatFabric 披露）】**
> * `"hibernate draining apps"`（休眠高耗电应用——以此功能借口在 Google Play 申请并向用户解释开启无障碍服务的合理性）
>
> **【本地归档关联实用工具样本诱骗原话（真机实拍）】**
> * `WiFi QrCode Password scanner`（`c2d2a636a84e`）应用内引导与前置权限弹窗：`"Point to the QR code to get the password"`（对准二维码以获取密码） / `"To use the app with all its functions it is necessary to give access to the camera."`（要使用应用的全部功能，必须授予相机权限。）
>
> **【原文转述话术（Zscaler 披露二阶段更新诱饵）】**
> * 商店内初始干净的应用在后台校验通过后，将从 C2 拉取的二阶段恶意载荷伪装成正常的“应用更新（innocuous application update）”，欺骗受害者认为正在安装合法升级包。

![阶段 2 实景（报告原图）：Dropper 应用在更新后于 AndroidManifest.xml 中注入恶意 Activity 与 JobService 的对比图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-3ca77dbae4_0bf475f7.png)

![阶段 2 关联实景（本机实拍）：WiFi QrCode Password scanner 样本以扫码获取密码为由弹出功能强绑弹窗并调用系统相机授权](../../../../assets/samples/android/c2d2a636a84e_emu_step1.png)

#### 阶段 3：端内强迫交互与权限授权（剥离可读标签、无障碍强导与自动扩权）

* **行为序列与强迫交互**：
  1. 在安装或启动 Anatsa / TeaBot 核心载荷后，木马随即引导或强迫用户开启 `BIND_ACCESSIBILITY_SERVICE` 无障碍服务（在同源工具类 Dropper `Mister Phone Cleaner` 中亦同步引导开启「允许修改系统设置」以推进后续系统配置篡改）。
  2. 在本地实测样本 `QR Code Scanner: Add-On`（`47bb7f855cdf`）中，应用启动即以二维码附加组件外壳直接跳转至系统无障碍设置页，并在屏幕底部悬浮红色提示条催促开启；同时该样本刻意将 `AndroidManifest.xml` 中全部 9 个业务 Activity 的 `android:label` 置为空字符串 `""`，并在无障碍配置文件 `res/xml/asclllservizio.xml` 中省略 `android:description` 与 `label`，抹除无障碍列表中的可读身份信息。
  3. 一旦受害者授予无障碍权限，Anatsa 即可利用其自动点击与界面操作能力（2023–2024 年部分版本专门针对三星 One UI 界面元素编写了自动化点击逻辑），在用户无感知或来不及干预的情况下自动放行 Manifest 中声明的全部高危权限，包括 `SYSTEM_ALERT_WINDOW`（悬浮窗覆盖）、`READ_SMS`、`RECEIVE_SMS` 与 `USE_FULL_SCREEN_INTENT`（全屏意图覆盖）。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `QR Code Scanner: Add-On`（`47bb7f85`）真机实拍无障碍引导提示原话】**
> * 底部红色悬浮引导条：`"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）
>
> **【本地实样 `Mister Phone Cleaner`（`8f9b45c6`）真机实拍系统设置授权引导原话】**
> * 应用内引导弹窗：`"Allow write system settings"` / `"You need turn on permission to use this funtion"`（允许修改系统设置 / 您需要开启权限才能使用此功能——原文自带拼写错误 `funtion`）

![阶段 3 实景（本机实拍）：TeaBot 样本 QR Code Scanner Add-On 直跳系统无障碍页并弹出红色 Tooltip 诱导开启无障碍](../../../../assets/samples/android/47bb7f855cdf_utg_storyboard.png)

![阶段 3 关联实景（本机实拍）：Mister Phone Cleaner 样本弹窗引导用户开启修改系统设置权限](../../../../assets/samples/android/8f9b45c674d0_emu_step1.png)

#### 阶段 4：窃密、虚假登录覆盖与设备接管（DTO）收割

* **行为序列与强迫交互**：
  1. **设备注册与金融目标清单匹配**：Anatsa 使用单字节 XOR 密钥（2025 年版本为十进制 `66`）解密与 C2 的通信数据，向服务器上报已安装应用数量及列表，拉取更新的注入包版本（`injects_version`）与键盘记录器配置（`keyloggers_version`）。一旦在受害者手机上命中 650–831+ 家目标银行或加密货币应用中的任意一款，木马即向 C2 回传信号并请求对应的定制化网页注入模板。
  2. **JSI WebView 高仿登录页覆盖与键盘记录**：当受害者打开目标银行 App 时，Anatsa 弹出启用了 JavaScript Interface（JSI）的 WebView 覆盖层展示高仿登录页（针对尚未完善注入页的应用，如 Zscaler 分析期间的 `com.robinhood.android`，则先显示假维护公告并结合无障碍键盘记录收集输入）；受害者输入的账号、密码与 PIN 码通过 JSI 实时回传至 C2。
  3. **短信拦截与设备接管（DTO）资金转移**：借助 `hide_sms`、`gauth_confirm` 等远程指令，木马隐藏并拦截银行一次性短信验证码及双因素认证信息，随后利用无障碍服务的全局读屏与手势注入能力，直接在受害者本机后台或伪装黑屏状态下完成设备接管（Device Takeover），向欺诈账户发起多国银行转账与加密资产转移。
* **真实诱骗原话 / 界面文案**：

> **【2025 年 Anatsa 目标应用覆盖层占位提示原话（Zscaler 披露 `com.robinhood.android` 注入配置）】**
> * `"Scheduled maintenance We're working on enhancements and will have things back up and running soon. Thanks for your patience."`（计划维护中。我们正在进行功能升级，很快将恢复正常运行。感谢您的耐心等待。）
>
> **【原文转述话术】**
> * 检测到目标银行或金融应用存在时，从 C2 下载对应的高仿银行登录界面并在启用 JSI 的 WebView 中全屏覆盖，诱骗受害者输入金融账户登录凭据。

---

### 真实样本静态逆向与代码对抗特征

* **区域/机型/版本定向筛选与多阶段内存加载（ThreatFabric 披露）**：
  * Dropper 通过以下条件严格过滤目标设备（非韩国/欧洲等指定区域或非三星 Android 13 直接退回普通界面），并结合 `dalvik.system.InMemoryDexClassLoader` 在内存中动态加载远端 DEX：
```java
if(!Build.MANUFACTURER.equalsIgnoreCase("samsung") || Build.VERSION.SDK_INT != 33) {
    Intent intent0 = new Intent(context0, class0);
    intent0.addFlags(0x10000000);
    context0.startActivity(intent0);
    return;
}
TelephonyManager telephonyManager0 = (TelephonyManager)context0.getSystemService("phone");
String s = telephonyManager0.getNetworkCountryIso().isEmpty() ? "uat" : telephonyManager0.getNetworkCountryIso();
if(!s.startsWith("de") && !s.startsWith("nl") &&
!s.startsWith("es") && !s.startsWith("gb") &&
!s.startsWith("hk") && !s.startsWith("cz") &&
!s.startsWith("sk")) {
    Intent intent1 = new Intent(context0, class0);
    intent1.addFlags(0x10000000);
    context0.startActivity(intent1);
    return;
}
```
* **损坏 ZIP 压缩头与运行时 DES/XOR 对抗（Zscaler 2024–2025 披露）**：
  * **恶意畸形归档抗静态分析**：Anatsa 载荷故意向 APK 注入未压缩的原始 Manifest 数据，并将内部隐藏 DEX（常藏匿于 JSON 文件中，加载后立即删除）的 ZIP 压缩参数与加密标志位破坏，使依赖标准 Java ZIP 库校验头部的静态分析工具报错失效，但仍可在标准 Android 系统上正常安装运行。
  * **动态 DES 解密与单字节 XOR 通信协议**：2025 年样本在父级安装器中使用动态生成的 DES 密钥在运行时解密字符串；C2 配置（含 `hide_sms`、`gauth_confirm`、`lock_device`、`injects_version`、`keyloggers_version` 等字段）与覆盖层 JSON 载荷采用十进制 `66` 单字节 XOR 加密传输。
  * **2025 年 C2 下发配置与注入 JSON 结构示例**：
```json
{
 "hide_sms": null,
 "gauth_confirm": null,
 "lock_device": null,
 "extensive_logging": null,
 "injects_version": 254,
 "keyloggers_version": 403,
 "commands": null,
 "installed_apps_count": 37,
 "domains": [
   "http://185.215.113.108:85/api/",
   "http://193.24.123.18:85/api/",
   "http://162.252.173.37:85/api/"
 ],
 "active_injects": null
}
```
```json
{
 "application": "com.robinhood.android",
 "html": "Scheduled maintenance We're working on enhancements and will have  things back up and running soon. Thanks for your patience.",
 "inj_type": "bank"
}
```
* **本地归档实样组件隐身特征**：
  * `QR Code Scanner: Add-On`（`47bb7f85`）将 9 个业务 Activity 的 `android:label` 全部置为空字符串 `""`，无障碍 XML `res/xml/asclllservizio.xml` 缺失 `android:description` 与 `label`，使用南京 NP 证书签名，Manifest 声明 30 项权限（命中 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES` 等）。
  * `WiFi QrCode Password scanner`（`c2d2a636`）在静态层面完全不声明 `BIND_ACCESSIBILITY_SERVICE` 与安装器权限（Manifest 仅 15 项权限，含 `CAMERA`/`INTERNET`/`ACCESS_WIFI_STATE`/`DUMP`），以低敏感度实用工具面貌规避安装前拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Anatsa Trojan Returns — Targeting Europe and Expanding Its Reach (2024-02)](https://www.threatfabric.com/blogs/anatsa-trojan-returns-targeting-europe-and-expanding-its-reach)
  * [Zscaler: Technical Analysis of Anatsa Campaigns Active in Google Play Store (2024-05)](https://www.zscaler.com/jp/blogs/security-research/technical-analysis-anatsa-campaigns-android-banking-malware-active-google)
  * [Zscaler: Android Document Readers and Deception — Tracking Latest Updates to Anatsa (2025)](https://www.zscaler.com/jp/blogs/security-research/android-document-readers-and-deception-tracking-latest-updates-anatsa)
* **真实下载样本**：
  * SHA-256：`47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd`（`QR Code Scanner: Add-On` / `com.nnawozvvi.pamwhbawm`）｜本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot-Anatsa_47bb7f855cdf116c.apk`
  * SHA-256：`c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1`（`WiFi QrCode Password scanner` / `com.apputils.wifiqrcode`，MalwareBazaar 实样）｜本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_c2d2a636a84e_c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_c2d2a636a84eba96.apk`
  * SHA-256：`8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13`（`Mister Phone Cleaner`）｜本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_8f9b45c674d0_8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_8f9b45c674d016ac.apk`
  * SHA-256：`618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828`（`FileVoyager`）｜本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-FileVoyager_618ee1e79a92_618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-FileVoyager_618ee1e79a927c57.apk`
