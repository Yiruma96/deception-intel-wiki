# [sample] Android 仿谷歌游戏组件 Play Games Extension 极简 7 权限零无障碍投放器实样（SHA-256: 3055fc20）

* **攻击类型**：高危权限诱导 · 伪装官方游戏扩展组件、仅申请 7 项基础权限且不声明无障碍服务的两阶段安装包投递器（Zero-A11y Session Dropper）实样
* **活跃时间与地区**：首次捕获与归档日期 `2025-04-21`（来源：`live_malwarebazaar`）；单个在野样本静态逆向档案未披露独立发案国家/地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用名与交付文件名**：桌面显示名 `Play Games Extension`（原始交付文件名 `3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.apk`，样本大小 `1,656,334` 字节）
  * **包名与恶意家族**：`com.karabasstudio.nightdescent`（`targetSdk=26`）；归类家族 `Android-MinimalPerm-SessionDropper`
  * **签名信息**：容器内包含 `META-INF/CERT.RSA`（原元数据档案记载签名主体为 `CN=Arif Onur ŞEN`，独立本地容器核验仅确认签名文件存在，未展开主体字段校验）
  * **高危权限与组件**：Manifest 仅申请 `7` 项权限，包含 `REQUEST_INSTALL_PACKAGES`（允许请求安装未知来源应用）与 `RECEIVE_BOOT_COMPLETED`（开机自启）；**零无障碍服务声明**（无 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`）、零设备管理器与零通知监听声明
  * **样本 SHA-256**：`3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Android-MinimalPerm-SessionDropp_3055fc207f21_3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Android-MinimalPerm-SessionDropp_3055fc207f21d414.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官方手游扩展组件诱装

* **行为序列与强迫交互**：
  1. 攻击者将安装包命名为面向手游玩家的工具/扩展组件 `Play Games Extension`，借助官方谷歌游戏组件（Google Play Games）的品牌联想诱导用户侧载安装。
  2. 安装前，由于该一阶段 APK 在 `AndroidManifest.xml` 中刻意只申请 `7` 项基础权限，且完全不声明无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器或短信读取等敏感权限，从而在安装提示阶段规避基于高危权限数量的粗粒度风险感知。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与品牌伪装标识】**
> * `Play Games Extension`（仿冒谷歌游戏扩展组件名称）

#### 阶段 2：诱导放行「允许安装未知应用」系统限制

* **行为序列与强迫交互**：
  1. 应用运行后利用其 Manifest 中声明的 `REQUEST_INSTALL_PACKAGES` 权限触发 Android 系统「安装未知应用」拦截与授权流转。
  2. 引导用户在系统设置页面（`Settings$ManageAppExternalSourcesActivity`）手动打开「允许来自此来源（Allow from this source）」开关，解除系统针对未知来源安装包的前置安全防护。
* **真实诱骗原话 / 界面文案**：

> **【同序列系统「允许安装未知应用」授权流转参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（“为了您的安全，您的手机不允许安装来自此来源的未知应用。”——系统安装器前置拦截对话框，含 `"Cancel"` / `"Settings"`）
> * `"Allow from this source — Your phone and personal data are more vulnerable to attack by unknown apps. By installing apps from this source, you agree that you are responsible for any damage to your phone or loss of data that may result from their use."`（“允许来自此来源——您的手机和个人数据更容易受到未知应用的攻击……”——系统设置页授权开关说明）

![阶段 2 实景（同序列「允许安装未知应用」拆盾与安装流转参照）：展示一阶段投放器触发系统未知来源拦截弹窗、跳转设置开启“Allow from this source”开关并弹出二阶段安装确认框的完整序列](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：确认安装并释放二阶段载荷与开机自启驻留

* **行为序列与强迫交互**：
  1. 用户放行未知来源安装开关并返回后，系统弹出应用安装确认框（`"Do you want to install this application?"`），诱导用户点击 `"Install"` 完成二阶段载荷释放。
  2. 一阶段投递器同时注册 `RECEIVE_BOOT_COMPLETED` 权限实现开机自启动驻留，以支撑后续持续拉起或投放行为。
* **真实诱骗原话 / 界面文案**：

> **【同序列系统安装确认框参照文案】**
> * `"Do you want to install this application?"`（“是否安装此应用？”——按钮为 `"Cancel"` / `"Install"`）

#### 阶段 4：载荷接管边界说明（静态可核验边界）

* **行为序列与强迫交互**：
  1. 原旧静态档案曾记载该包内还含 `PackageInstaller$Session`、动态 DEX 加载（`dynamic_dex_loader`）、无障碍覆盖层（`type_accessibility_overlay`）、`WebView` JS 接口及锁屏 PIN 检查等 `7` 项 DEX 原语（并提及同日换皮变种 `Amazing Monster Car` / `32c3c173`）；但经本地二进制与字节级核验，实际盘内 APK 仅含单一未加壳 `classes.dex`，Manifest 与字节检索仅实证命中 `REQUEST_INSTALL_PACKAGES` 与 `RECEIVE_BOOT_COMPLETED`，未见无障碍服务、URL 硬编码或凭据输入框证据。
  2. 因此，本样本可确证的端侧直接攻击能力为「极简权限伪装 + 未知来源安装投递 + 开机自启」。
* **真实诱骗原话 / 界面文案**：包内静态未检出独立无障碍或凭据钓鱼界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 与 DEX 容器实测特征**：
  * 落盘 APK 实体大小 `1,656,334` 字节，包含 `63` 个 ZIP 条目，内含 `1` 个未加商用壳的 `classes.dex`（`3,588,092` 字节），无原生 `.so` 动态库及 `.html` 本地网页资源。
* **AndroidManifest 极简权限对抗**：
  * Manifest 仅声明 `7` 项权限，零 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService` 声明，明确包含 `REQUEST_INSTALL_PACKAGES` 与 `RECEIVE_BOOT_COMPLETED`。
  * 桌面显示名仿冒谷歌生态组件 `Play Games Extension`，而包名实为 `com.karabasstudio.nightdescent`（`targetSdk=26`），存在显著的品牌名与包名归属背离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于在野实样的独立逆向剖析档案，未附带新增外部网页报告；关联主事件档案见 `[[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]`。
* **真实下载样本**：
  * **样本来源**：`live_malwarebazaar`（首次捕获 `2025-04-21`）
  * **SHA-256**：`3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7`
  * **本地样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Android-MinimalPerm-SessionDropp_3055fc207f21_3055fc207f21d4140249a3eb3efcdea047dfe005a4c23388ab917ffe3a8515d7.zip`
  * **本地样本总库载荷路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Android-MinimalPerm-SessionDropp_3055fc207f21d414.apk`
