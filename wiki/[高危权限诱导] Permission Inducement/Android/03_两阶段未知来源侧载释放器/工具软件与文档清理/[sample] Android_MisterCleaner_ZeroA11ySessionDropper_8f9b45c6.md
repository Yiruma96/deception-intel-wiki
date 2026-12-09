# [sample] `Mister Phone Cleaner`（`com.mbkristine8.cleanmaster` / `8f9b45c6`）零无障碍一阶段 Session 投放器样本剖析

* **攻击类型**：高危权限诱导 · 伪装手机清理工具、零无障碍一阶段释放器（Dropper）与放行「允许安装未知应用」绕过受限设置（`Anatsa / TeaBot` 投放链路）
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar 收录实样）· 面向全球移动银行用户的官方商店/侧载双阶段投放载体，具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`Mister Phone Cleaner`（包名 `com.mbkristine8.cleanmaster`，`targetSdk=30`，体积 `3,719,441` 字节）
  * **签名证书**：原静态摘要记录 `Common Name: Kristine Soft, Country: XX`，本地盘面实测包含 `META-INF/BNDLTOOL.RSA`
  * **恶意家族**：`SessionDropper-Anatsa`（`Anatsa / TeaBot` 投放链路）
  * **高危权限**：`AndroidManifest.xml` 实测声明 21 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS`；**不声明 `BIND_ACCESSIBILITY_SERVICE`**（`a11y=0`）
  * **SHA-256**：`8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_8f9b45c674d0_8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_8f9b45c674d016ac.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零无障碍清理工具上架伪装与启动期修改系统设置诱导

* **行为序列与强迫交互**：
  1. 攻击者将一阶段投放器包装为日常工具类应用 `Mister Phone Cleaner`（包名 `com.mbkristine8.cleanmaster`），刻意不在 `AndroidManifest.xml` 中申请任何无障碍服务（`BIND_ACCESSIBILITY_SERVICE`），以干净的工具应用权限面规避官方应用商店预审。
  2. 受害者安装并首次运行后，应用内率先弹出自定义蓝色卡片对话框，展示拨动开关图标并声称必须开启 `Allow write system settings`（修改系统设置）权限才能使用清理功能，诱导用户点击底部 `OK` 按钮放行基础系统权限并逐步进入高敏授权流转。
* **真实诱骗原话 / 界面文案**：

> **【应用内自定义权限引导弹窗文案（真机实拍提取）】**
> * 弹窗标题栏：`Mister Phone Cleaner`
> * 开关提示项：`"Allow write system settings"`（允许修改系统设置）
> * 功能阻断说明：`"You need turn on permission to use this funtion"`（您需要开启权限才能使用此功能）
> * 确认按钮：`OK`

![阶段 1 实景（本机实拍）：Mister Phone Cleaner 应用内弹出自定义蓝色卡片框，显示 Allow write system settings 拨动开关图示与 You need turn on permission to use this funtion 文案，引导点击底部 OK 按钮](../../../../assets/samples/android/8f9b45c674d0_emu_step1.png)

#### 阶段 2：借「安装未知应用」放行开关绕过 Android 13+ 受限设置并触发会话安装

* **行为序列与强迫交互**：
  1. 待潜伏期或远端策略就绪后，一阶段投放器以应用更新或组件扩展名义触发二阶段载荷安装流程，借 `REQUEST_INSTALL_PACKAGES` 权限拉起系统安装器拦截提示框。
  2. 系统弹出当前来源未被允许安装未知应用的提示后，引导用户点击 `Settings` 进入「Install unknown apps（安装未知应用）」系统页面，手动开启 `Allow from this source`（允许来自此来源的应用）开关。
  3. 用户授权未知来源并确认系统弹窗 `"Do you want to install this application?"` 后，由基于 `PackageInstaller$Session` 机制的会话安装流程完成二阶段载荷落地。由于二阶段包由已获信任的商店/已知来源会话安装，从而绕开 Android 13+ 对浏览器直接侧载应用默认灰显禁用无障碍权限的「受限设置（Restricted Settings）」防护。
* **真实诱骗原话 / 界面文案**：原文未披露 `Mister Phone Cleaner` 二阶段更新跳转页的独立引导原文，其系统侧依赖标准的未知来源安装放行流程。

![阶段 2 实景（同机制真实参照）：前 4 帧展示系统安装器拦截未知应用后引导跳转 Install unknown apps 设置页开启 Allow from this source 开关并确认 Do you want to install this application? 的标准会话安装流转（注：后 4 帧为同机制参照样本 Crocodilus 的土耳其语无障碍页，本样本自身不声明无障碍服务）](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：二阶段银行木马接管与全包可见性侦察

* **行为序列与强迫交互**：
  1. 一阶段投放器通过 `QUERY_ALL_PACKAGES` 与 `PACKAGE_USAGE_STATS` 感知设备上已安装及正在运行的金融应用与工具生态，并通过 `SYSTEM_ALERT_WINDOW` 具备悬浮窗覆盖能力。
  2. 在原有家族分析链路中，此类投放器协同远端下发或动态加载二阶段 `Anatsa / TeaBot` 银行木马执行锁屏状态探测（`KeyguardManager`）、WebView JSI 登录框覆盖劫持及短信验证码窃取。注：对本地落盘的一阶段 APK 磁盘字节核验显示其仅含单一 `classes.dex`（无内嵌资产包），其二阶段载荷获取与动态加载逻辑需在联网动态环境下进一步触发确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与落盘结构**：标准未加壳 APK（体积 `3,719,441` 字节），包含单一 `classes.dex`（`3,953,292` 字节），无商用加壳特征；磁盘解包未见内置二阶段 APK 资产，静态可见外联基础 URL 含 `hxxps://play[.]google[.]com/store`。
* **零无障碍（Zero-A11y）权限面特征**：
  * `AndroidManifest.xml` 声明 21 项权限，刻意完全剥离 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService` 组件，与同波文件管理（`b45edcbd`）及 WiFi 扫码（`c2d2a636`）构成同一家族的“工具壳投放器”模板。
  * 实测高频权限集中于投放与侦察组合：`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS`。
* **签名与能力标签边界**：包名 `com.mbkristine8.cleanmaster`，证书文件实测包含 `META-INF/BNDLTOOL.RSA`（原分析报告摘要记为 `CN=Kristine Soft, C=XX`）；原静态摘要标注命中 `dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session` 与 `webview_js_interface` 原语，但本地盘面仅见单 DEX，二阶段核心木马文件需由云控下发或动态触发落地。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 实样静态与真机实测剖析；关联父级事件见同目录 `[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md`）
* **真实下载样本**：
  * SHA-256：`8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13`
  * 样本总库归档：[SessionDropper-Anatsa_8f9b45c674d0...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_8f9b45c674d0_8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip) / [SessionDropper-Anatsa_8f9b45c674d016ac.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_8f9b45c674d016ac.apk)
  * Corpus 归档：[8f9b45c674d016ac...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f9b45c674d016ac/8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk)
