# [sample] Android Xavier / Lollipop Launcher 内嵌广告 SDK 与透明无障碍授权边界实样（eed48f54）

* **攻击类型**：Android 桌面换皮应用内嵌信息窃取广告 SDK（Xavier Ad-Stealing Library）与动态 DEX 加载（无障碍授权采用用户按需透明触发，属非 UI 诱骗边界对照实样）
* **活跃时间与地区**：2017 年样本（MalRadar 2014–2021 样本池 · 开发者签名归属芬兰 `FI`） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：伪装/宿主应用 `Lollipop Launcher`（基于 `KK Launcher` 换皮，内部残留 `AFast Launcher` 文案与 `kk_launcher_custompageview` / `kk_setting` scheme）；包名 `com.minfivezz.launcher`；TargetSDK `23`（minSdk `14`）；签名证书 `CN=Minfivez Team, O=Minfivez Team, C=FI`；无障碍服务 `com.minfivezz.accessibility.NotificationAccessibilityService`（`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`）；声明 49 项权限（Manifest 实测声明 35 项，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`CALL_PHONE`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）；DEX 命中 `dynamic_dex_loader`、`a11y_find_by_text`、`device_admin_lock`、`keyguard_pin_check`、`package_installer_session`、`screen_brightness_zero`、`type_accessibility_overlay`、`webview_js_interface`；内嵌 4 份本地 HTML/JS 说明页（`assets/help.html`、`about.html`、`licenses.html`、`translations.html`）；SHA-256 `eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Xavier-AdSDK-Boundary_eed48f54be3778b4.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：桌面安装启动与系统运行时权限复核

* **行为序列与强迫交互**：
  1. 样本以 `Lollipop Launcher`（Android 5.0 风格桌面启动器）名义投放安装，底层基于 `KK Launcher` 换皮，资源中遗留部分 `AFast Launcher` 命名痕迹。
  2. 首次启动进入系统运行时权限复核页 `ReviewPermissionsAct`，集中列出电话（`Phone`）、联系人（`Contacts`）、照片与文件媒体（`Files and media`）、短信（`SMS`）、通话记录（`Call logs`）、位置（`Location`）及相机（`Camera`）权限开关，提供 `Cancel` 与 `Continue` 按钮。
  3. 确认后进入桌面主屏，因面向较旧版本 Android 构建，系统弹出兼容提示弹窗，点击 `OK` 后即可正常操作桌面入口（包含 `Lollipop Tool Box`、`Lollipop Boost`、`Theme`、`Lollipop Setting`、`App Store` 等）。
* **真实诱骗原话 / 界面文案**：

> **【系统权限复核与兼容提示文案（本机实拍）】**
> * `"Choose what to allow Lollipop Launcher to access"`（请选择允许 Lollipop Launcher 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 1 实景（本机实拍）：Lollipop Launcher（SHA-256 前缀 eed48f54be37）真机 UTG 实测 8 帧流程，依次呈现系统运行时权限复核页、旧版兼容弹窗、桌面主屏及 Common 设置中用户主动操作开关的透明交互路径](../../../../assets/samples/android/eed48f54be37_utg_storyboard.png)

#### 阶段 2：桌面功能按需触发无障碍说明对话框（非强迫交互路径）

* **行为序列与强迫交互**：
  1. 本样本未在冷启动阶段设置强阻断弹窗，亦未在系统设置上方叠加半透明诱导遮罩。仅当用户主动进入桌面设置（`CommonPrefActivity` / `LauncherSetting`）切换「Show Notification」开关时，由 `com.minfivezz.launcher.ul#onClick` 弹出原生 `AlertDialog`，说明需开启 `Lollipop Launcher Accessibility Service` 以激活透明状态栏通知克隆显示，并自带系统「取消」按钮。用户点击确定后，调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 2)` 跳转系统无障碍列表。
  2. 第二处入口位于电池工具箱自动休眠页（`com.minfivezz.pusianwidget.toolbox.battery.HibernateActivity`）。用户点击「Auto」按钮后，由 `com.minfivezz.pusianwidget.toolbox.battery.q#onClick` 弹出分步操作说明对话框，列出 3 步开启流程并同步提供「Manually」替代降级按钮；若选择「Manually」，则跳转 `APPLICATION_DETAILS_SETTINGS` 应用信息页由用户手动点击「Force stop」完成休眠，无需开启无障碍权限。
  3. 用户点击取消或从系统无障碍设置直接返回后，应用不重弹、不重试，仅保持对应功能未启用状态，桌面其余功能正常可用。
* **真实诱骗原话 / 界面文案**：

> **【应用内功能触发说明对话框原文（静态资源提取）】**
> * `"To activate notification, please turn on Lollipop Launcher Accessibility Service on Accessibility Setting. Do you want to open Accessibility Settings?"`（要激活通知显示，请在无障碍设置中开启 Lollipop Launcher 无障碍服务。是否要打开无障碍设置？）
> * `"To Auto-hibernate the selected apps, please turn on AFast Launcher Accessibility Service: 1. Click bellow \"Auto\", 2. Find the AFast Launcher in the list, click the item, 3. Enable the switch on Top-Right bar (If you click \"Manually\", please click \"Force stop\" manually to hibernate app)"`（要自动休眠所选应用，请开启 AFast Launcher 无障碍服务：1. 点击下方“Auto”；2. 在列表中找到 AFast Launcher 并点击该项；3. 打开右上角开关。（若点击“Manually”，请手动点击“强制停止”来休眠应用））
> * `"The \"App info\" window will popup, please click \"Force stop\" to hibernate the app."`（将弹出“应用信息”窗口，请点击“强制停止”来休眠该应用。）

#### 阶段 3：系统无障碍服务列表呈现与无障碍能力边界

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，该服务以 `Lollipop Launcher Accessibility Service` 名义展示，条目说明引用 `@string/accessibility_service_description` 如实陈述用途，未发现空白字符/换行挤出系统警告、同形字欺骗、多 `activity-alias` 伪装或伪造 `isAccessibilityTool` 等对抗手法。
  2. 服务实现类 `com.minfivezz.accessibility.NotificationAccessibilityService` 在 `res/xml/notification_accessibility_service.xml` 中仅注册 `typeNotificationStateChanged|typeWindowStateChanged`（`notificationTimeout=100`），且 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`，不能读取窗口内文本节点，静态代码中亦未见获权后自点确认或阻止撤权逻辑。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明原文（静态资源提取）】**
> * `"To activate notification, please turn on Lollipop Launcher Accessibility Service on Accessibility Setting."`（要激活通知显示，请在无障碍设置中开启 Lollipop Launcher 无障碍服务。）

#### 阶段 4：内嵌 Xavier 广告 SDK 与动态 DEX 恶意载荷面

* **行为序列与强迫交互**：
  1. 尽管该样本的无障碍授权交互本身属于用户按需触发的透明流程，但其底层集成了 `Xavier` 信息窃取广告库（Xavier Ad-Stealing Library），并携带 `DexClassLoader` 动态加载机制。
  2. 结合 Manifest 声明的 `READ_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`BIND_DEVICE_ADMIN` 及包内 `NotificationToolbar`、`update.CheckUpdateActivity`、`gameApps.db` 等组件，底层广告 SDK 具备在后台静默下载/加载动态 DEX 代码、采集设备与用户敏感信息及触发非授权广告点击/外传行为的能力（具体运行期广告 SDK 外发细节未在本轮无障碍 UTG 流程中触发）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：样本为标准未加壳 APK，包含 1 个明文 DEX（`6,871,452` 字节），未发现商用加壳特征；`assets/` 目录下的 `help.html`、`about.html`、`licenses.html`、`translations.html` 均为本地帮助与开源许可文本，未参与无障碍诱导。
* **无障碍配置与代码锚点**：
  * 服务配置：`res/xml/notification_accessibility_service.xml` 声明 `android:accessibilityEventTypes="typeNotificationStateChanged|typeWindowStateChanged"`、`android:canRetrieveWindowContent="false"`、`android:enabled="@bool/accesibility_service_enabled"`。
  * 关键触发点：`com.minfivezz.launcher.ul#onClick`（触发 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 2)`）；`com.minfivezz.pusianwidget.toolbox.battery.q#onClick`（触发 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 及 `APPLICATION_DETAILS_SETTINGS` 手动降级分支）；`Launcher#a` 与 `HibernateActivity#h`。
  * 文案资源锚点：`res/values/strings.xml` 中的 `accessibility_service_description`、`pref_desktop_show_notification_content`、`pref_desktop_show_notification_summary`、`start_service_details`、`start_hibernate_details_bellow_android4_2`。
* **换皮残留与风险解耦特征**：包名 `com.minfivezz.launcher` 与内部 scheme（`kk_launcher_custompageview`、`kk_setting`）源自 `KK Launcher`，且休眠引导文案残留 `AFast Launcher` 名称，属多轮换皮打包遗留，无针对系统或银行品牌的恶意仿冒；其恶意归属主要由底层内嵌 `Xavier` 广告 SDK 与 `dynamic_dex_loader` 等高危原语构成，是区分「UI 界面诱骗」与「底层恶意广告 SDK」的典型误报边界对照样本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier: An Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Xavier-AdSDK-Boundary_eed48f54be3778b4.apk`
  * 本地原始归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Xavier__eed48f54be.apk`
