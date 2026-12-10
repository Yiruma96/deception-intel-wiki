# [sample] Xavier 伪装 S6 Launcher 借通知显示按需弹窗申请无障碍案（8d4e75cb）

* **攻击类型**：Android 无障碍服务（AccessibilityService）品牌伪装与通知事件监听（仿三星 Galaxy S6 桌面品牌身份 + 按需原生 `AlertDialog` 引导 + 全局通知事件广播回传）
* **活跃时间与地区**：2017 年在野样本（Trend Micro 于 2017 年披露 `Xavier` 信息窃取广告库家族，同源池包含 41 个关联样本）
* **涉事软件与样本**：伪装应用名 `S6 Launcher`（实际包名 `com.helpdesk.slauncher`，类路径 `com.helpdesk.*`） · `targetSdkVersion = 19` · 无障碍服务类 `com.helpdesk.accessibility.NotificationAccessibilityService`（`res/xml/notification_accessibility_service.xml`，`canRetrieveWindowContent = false`，`canPerformGestures = false`，`isAccessibilityTool = false`，未限定 `packageNames` 全局通配监听 `TYPE_NOTIFICATION_STATE_CHANGED` 与 `TYPE_WINDOW_STATE_CHANGED`） · 共现高危权限 `CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（运行时权限页另列 `Call logs`） · 恶意家族 `Xavier` · SHA-256 `8d4e75cb28b8091d79b3f175020bf7ec8d01468ac75569a7c526c59737875594` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_8d4e75cb28b8091d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：品牌桌面伪装与过度运行时权限申请

* **行为序列与强迫交互**：
  1. 应用以 `S6 Launcher`（借三星 Galaxy S6 桌面品牌名义取信用户）启动，首先经系统运行时权限聚合页 `ReviewPermissionsAct` 一次性请求 `Phone`、`Contacts`、`Files and media`、`SMS`、`Call logs` 与 `Camera` 等多项高敏感权限。
  2. 随后通过 `ResolverActivity` 弹出旧版 Android 兼容提示并引导用户将 `S6 Launcher` 设为默认主屏幕桌面（Home），进入蓝色背景带彩色 S 形图标的 `Launcher` 首页，底部放置 `"GO"` 按钮及服务条款/隐私政策声明。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动页界面文案】**
> * `"S6 Launcher"` / `"GO"`
> * `"By continuing you accept our Terms of Service and Privacy Policy"`（继续即表示您接受我们的服务条款和隐私政策）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `8d4e75cb28b8` 动态运行 UTG 序列，展示 S6 Launcher 请求电话/联系人/文件/短信/通话记录/相机权限页、ResolverActivity 主屏幕选择页及蓝底 S6 Launcher GO 启动首页](../../../../assets/samples/android/8d4e75cb28b8_utg_storyboard.png)

#### 阶段 2：桌面设置项按需触发原生弹窗引导

* **行为序列与强迫交互**：
  1. 该样本未在冷启动阶段强制索取无障碍权限；只有当用户进入 `com.helpdesk.slauncher.LauncherSetting`（`PreferenceActivity`，入口 `com.helpdesk.slauncher://kk_setting`）并主动点击“显示通知内容”相关设置项开关（`onPreferenceClick`）时，才会调用 `LauncherSetting.c(LauncherSetting)` 弹出原生 `AlertDialog`。
  2. 弹窗标题为 `pref_desktop_show_notification_title`，正文询问是否前往开启 `S6 Launcher Accessibility Service` 以激活通知显示功能，并提供正向按钮 `"yes"` 与取消按钮 `"no"`（`setNegativeButton` 监听器为 `null`，点击即关闭，不设强制锁死）。
* **真实诱骗原话 / 界面文案**：

> **【桌面设置页 `AlertDialog` 引导弹窗文案】**
> * `"To activate notification, please turn on S6 Launcher Accessibility Service on Accessibility Setting. \nDo you want to open Accessibility Settings?"`（要启用通知功能，请在“无障碍设置”中开启 S6 Launcher 无障碍服务。是否要打开无障碍设置？——`pref_desktop_show_notification_content`）

#### 阶段 3：跳转系统无障碍或通知监听设置页（无遮罩、无循环重跳）

* **行为序列与强迫交互**：
  1. 用户在弹窗中点击 `"yes"` 后，触发 `qw.onClick` 执行 `startActivityForResult("android.settings.ACCESSIBILITY_SETTINGS", 2001)` 跳转至真实系统无障碍设置列表；另一处通知权限设置项则由 `qx.onClick` 在 Android SDK ≥ 18 时跳转 `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS`。
  2. 系统无障碍列表中该服务未声明独立 `android:label`，直接回落显示应用名 `"S6 Launcher"`，品牌名硬编码在 `android:description` 中（实际包名 `com.helpdesk.slauncher` 与三星品牌无关联）。
  3. 跳转过程未使用 `TYPE_ACCESSIBILITY_OVERLAY` 或 `SYSTEM_ALERT_WINDOW` 叠加引导遮罩，也未高仿系统开关页；用户返回 `LauncherSetting` 后，`onActivityResult(requestCode = 2001)` 仅通过 `util.u.a()` 回读真实开关状态并同步勾选框（`U.setChecked`），拒绝授权后不会触发重跳循环或定时器强拉。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目说明（`android:description`）】**
> * `"To activate notification, please turn on S6 Launcher Accessibility Service on Accessibility Setting."`（要启用通知功能，请在“无障碍设置”中开启 S6 Launcher 无障碍服务——`accessibility_service_description`）

#### 阶段 4：获权后通知事件捕获与进程内广播

* **行为序列与强迫交互**：
  1. 用户开启权限且 `Launcher.a(boolean)` 中状态位 `this.cj` 为真时，应用调用 `NotificationAccessibilityService.a(this)` 启动服务并注册 `com.kk.launcher.accessibility.CHANGE_NOTIFICATION` 广播接收器。
  2. `NotificationAccessibilityService#onAccessibilityEvent` 仅处理 `TYPE_NOTIFICATION_STATE_CHANGED (64)` 与 `TYPE_WINDOW_STATE_CHANGED (32)`，提取通知包名、图标、`largeIcon` 与文本内容并通过进程内广播回传给桌面用于通知展示；因 `canRetrieveWindowContent = false`，不具备窗口内容树抓取或自动点击注入能力，亦未见阻止撤权代码（`qe`/`qf.onPreferenceClick` 可直接调用 `b(Context)` 停止服务）。
  3. 需说明的是，本次代码审计聚焦于无障碍引导主链，该样本同包内还包含 `com.helpdesk.ad` 广告模块与 `update.*` 自更新模块，属于 Xavier 家族常规信息窃取广告库与推广链的配套组件（其运行时远端下发行为不在本次无障碍静态引导链范围内）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键类与资源锚点**：
  * 弹窗与跳转逻辑：`com.helpdesk.slauncher.LauncherSetting#c(LauncherSetting)`、`com.helpdesk.slauncher.qw#onClick`、`com.helpdesk.slauncher.qx#onClick`、`com.helpdesk.slauncher.LauncherSetting#onActivityResult`、`com.helpdesk.slauncher.util.u#a(Context, String)`
  * 无障碍与广播流转：`com.helpdesk.slauncher.Launcher#a(boolean)`、`com.helpdesk.accessibility.NotificationAccessibilityService#onAccessibilityEvent`、`#a(Context)`
  * 资源文件：`res/xml/notification_accessibility_service.xml`、`res/values/strings.xml`（`pref_desktop_show_notification_content`、`accessibility_service_description`）
* **静态与动态对抗特征**：
  * 无障碍诱导链全部静态明文可见（`assets/Privacy.html`、`help.html`、`licenses.html` 仅为本地说明页，不承载权限引导）；未见空白挤出、同形字或悬浮遮罩对抗。
  * 其主要混淆点在于 **品牌身份错配与权限范围声明模糊**：代码包名与类路径均为 `com.helpdesk.*`，却以 `S6 Launcher` 借用三星 Galaxy S6 品牌形象；且无障碍配置未限定 `packageNames`，在系统无障碍列表中直接以品牌名吸引用户开启。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier: An Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`8d4e75cb28b8091d79b3f175020bf7ec8d01468ac75569a7c526c59737875594`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_8d4e75cb28b8091d.apk`
