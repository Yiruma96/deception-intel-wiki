# [sample] [良性对照] Android Tap, Tap（背部双击手势工具）合规无障碍按需引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务按需触发、风险主动警示与开源透明说明，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · GitHub / XDA / APKMirror 开源生态（Kieron Quinn 基于 Google Columbus 模型开发）· 本地良性对照基准样本（同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称与开源身份：`Tap, Tap`（`v1.6.2`，开发者 Kieron Quinn）
  * 包名：`com.kieronquinn.app.taptap`
  * 无障碍服务：`com.kieronquinn.app.taptap.service.accessibility.TapTapAccessibilityService`（系统列表名 `Tap, Tap`）、`com.kieronquinn.app.taptap.service.accessibility.TapTapGestureAccessibilityService`（系统列表名 `Tap, Tap Secondary Service`）
  * 静态能力与权限：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`、全局通配监听；共现权限 `CAMERA`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * SHA-256：`0228c5ffdc8a3d1b7db01461f80bdceefcad74119519db452f794c0d6a7cc071`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_0228c5ffdc8a3d1b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动落地页与开源风险主动警示

* **行为序列与强迫交互**：
  1. 首次安装或未完成设置时冷启动 `MainActivity`，导航图 `nav_graph_setup.xml` 进入 `SetupLandingFragment`，页面仅提供 `Get started` 与 `Skip setup` 两个按钮，**不索取任何权限，且允许直接跳过整个向导**。
  2. 点击 `Get started` 后进入 `SetupInfoFragment`（原生页面内嵌本地 HTML 渲染 `R.string.setup_foss_info_content`）及 `SetupInfoWarningBottomSheetFragment`，向用户明示应用完全免费开源、仅应从官方渠道（GitHub / XDA / APKMirror）下载，并主动警示无障碍服务具备自动操作设备能力，不应授予不信任的应用。
  3. 随后弹窗仅询问联网更新检查权限（`Allow Internet Access?`，含 `Allow Always`、`Allow while Tap, Tap is open`、`Deny` 三个平等选项），全程无无障碍强制跳转。
* **真实诱骗原话 / 界面文案**：

> **【向导落地页按钮（`SetupLandingFragment`）】**
> * `"Get started / Skip setup"`（开始使用 / 跳过设置）
>
> **【开源声明与渠道警告（`SetupInfoFragment` / `setup_foss_info_content`）】**
> * `"Tap, Tap is and always will be free, building off open source components. The source code is available for anyone to view and make edits to at the GitHub repository. Official free downloads for the app are only available at XDA, the GitHub repository, and APKMirror."`（Tap, Tap 现在和将来都免费，基于开源组件构建。源码在 GitHub 仓库公开，任何人都可查看和修改。官方免费下载仅限 XDA、GitHub 仓库和 APKMirror。）
>
> **【无障碍服务风险警示（`SetupInfoWarningBottomSheetFragment` / `setup_foss_info_bs_content`）】**
> * `"Tap, Tap uses an Accessibility Service. This gives it access to perform actions on your device automatically, and should not be granted to apps you do not trust. This is why Tap, Tap is open source - so you and everyone else who wants to can look at the code and verify it's not doing anything it shouldn't be."`（Tap, Tap 使用无障碍服务，这使它能自动在你的设备上执行操作，因此不应授予不信任的应用。这也是 Tap, Tap 开源的原因——任何人都可以查看代码，验证它没有做不该做的事。）

#### 阶段 2：通知说明与背部双击手势功能自检

* **行为序列与强迫交互**：
  1. 离开开源信息页后进入 `SetupNotificationsFragment`，向用户解释通知权限仅用于提示动作/条件要求及错误信息（对应 `POST_NOTIFICATIONS`，非无障碍权限，拒绝亦不影响继续）。
  2. 随后进入 `SetupGestureFragment`（`startDemoMode`），引导用户实际双击设备背部触发手势演示，并提供 `Gesture Configuration` 底部面板供调节 `Device Size` 与 `Sensitivity`，帮助校准传感器识别效果；向导结束后进入 `SetupCompleteFragment` 提示后续动作或条件首次添加使用时可能需单独授权。
  3. **整个首次启动 Setup 向导不主动跳转系统无障碍设置页面**。
* **真实诱骗原话 / 界面文案**：

> **【通知说明页、手势自检页与完成页文案（`SetupNotificationsFragment` / `SetupGestureFragment` / `SetupCompleteFragment`）】**
> * `"Tap, Tap uses notifications to inform you of action and gate requirements, as well as possible errors and other important app functions."`（Tap, Tap 使用通知来告知你动作与条件需求、可能发生的错误以及其他重要应用功能。）
> * `"Double tap the back of your device to activate the gesture. Try to tap firmly, using the tip of your index finger. / Great! Tap to continue."`（双击设备背部以激活手势。请用食指指尖稍用力敲击。/ 太好了！点击继续。）
> * `"Setup Complete / Actions & Gates may require permissions to be granted the first time they are added or used, look out for notifications to set them up."`（设置完成 / 动作与条件在首次添加或使用时可能需要授予权限，请留意通知进行配置。）

![阶段 1–2 实景（本机实拍 · Tap, Tap 8 帧 UTG 全链路图）：依次记录 Welcome 欢迎页（含 Skip setup） → 开源与官方渠道警示页 → Allow Internet Access? 权限弹窗 → 背部双击演示页及 Gesture Configuration 尺寸/灵敏度调节面板，全程未强拉系统无障碍设置](../../../assets/samples/android/0228c5ffdc8a_utg_storyboard.png)

#### 阶段 3：添加特定动作/条件时按需跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 仅当用户在主界面或设置中具体添加需要无障碍能力的动作（Action）或条件（Gate），或点击对应通知栏提示按钮时（如 `TapTapAction.showAccessibilityNotification`、`TapTapGate.showAccessibilityNotification`、`SettingsActionsAddGenericFragment.requestAccessibilityService`），应用才通过唯一的 `Extensions_ContextKt.getAccessibilityIntent()` 构造 `ACTION_ACCESSIBILITY_SETTINGS` 跳转系统无障碍页面。
  2. 系统无障碍列表清晰区分主服务（`Tap, Tap`）与手势辅助服务（`Tap, Tap Secondary Service`），两者的 `android:description` 均明确声明不从任何应用中收集数据，并如实说明为何独立拆分具备手势能力的辅助服务（甚至主动举例说明开启手势无障碍服务后 Chrome 滚动时不会隐藏地址栏等平台 UI 影响）。
  3. 全包无 `SYSTEM_ALERT_WINDOW` 无障碍引导遮罩，无高仿系统开关页，也未发现引导用户绕过 Android 13+ 受限设置的教学路径。
* **真实诱骗原话 / 界面文案**：

> **【主无障碍服务系统说明（`accessibility_service_description`）】**
> * `"Tap, Tap Accessibility Service\n\nImportant Note: No data is collected from any of your apps, this service is simply used to keep the recognition active and provide interaction with the device"`（Tap, Tap 无障碍服务 / 重要提示：不会收集你任何应用中的数据，该服务仅用于保持识别活跃并与设备进行交互）
>
> **【手势辅助服务系统说明（`accessibility_service_description_gesture`）】**
> * `"Tap, Tap Gesture Accessibility Service.\n\nYou don't need to enable this if the app does not tell you to. It's only required for certain actions.\n\nImportant Note: No data is collected from any of your apps, this service is simply used to provide the gesture interaction with the device.\n\nThis is a separate service due to how Android works and how apps adapt their UI when services that can perform gestures are enabled. For example, Chrome will not hide the Omnibar on scroll with this service enabled."`（Tap, Tap 手势无障碍服务。如果应用没有提示你，就无需启用此服务；它仅用于某些特定动作。重要提示：不会收集你任何应用中的数据，该服务仅用于提供设备手势交互。拆分为独立服务是因为 Android 系统机制以及具备手势能力的服务开启时其他应用的 UI 适配行为——例如启用该服务后 Chrome 在滚动时不会隐藏地址栏。）

#### 阶段 4：拒权无循环降级与免无障碍替代方案

* **行为序列与强迫交互**：
  1. **拒权返回与免循环机制**：用户拒绝授权或从系统设置返回后，`SetupGestureFragment.onResume()` 仅在 `isLoaded` 后调用 `startDemoMode()` 播放手势演示动画，不检测无障碍启用状态、不自动重跳设置页；未启用的动作/条件仅在通知栏中以提示形式出现，用户可忽略并停留在说明页或设置页。
  2. **替代路径与获权后行为**：设置页提供 `Shizuku / Sui`（基于 ADB 或 root）免无障碍替代路径；已声明的 `SYSTEM_ALERT_WINDOW` 权限仅用于 Reachability 可达性悬浮面板等业务功能。`TapTapAccessibilityService` 与 `TapTapGestureAccessibilityService` 在 `onServiceConnected()` 后仅运行输入敲击识别，无自点击确认授权，也无监听设置页使用 `GLOBAL_ACTION_BACK/HOME` 阻断撤权的行为。
* **真实诱骗原话 / 界面文案**：本阶段无新增无障碍引导或催促挽留文案。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：无障碍申请链、向导页面导航图、字符串资源与跳转 Intent 均完整静态可见，无加壳、无 VMP、无密文动态加载，无远端 HTML 引导页（说明文字全部取自本地 `strings.xml`，部分文本以 `Html.fromHtml` 渲染）。
* **关键组件与配置锚点**：
  * `com.kieronquinn.app.taptap.utils.extensions.Extensions_ContextKt#getAccessibilityIntent`（全包唯一构造 `ACTION_ACCESSIBILITY_SETTINGS` 的位置，共有 8 处按需调用方）
  * `com.kieronquinn.app.taptap.ui.screens.setup.landing.SetupLandingFragment#setupSkip`、`SetupInfoFragment#setupContent`、`SetupInfoWarningBottomSheetFragment`、`SetupGestureFragment#onResume`
  * `TapTapAction.showAccessibilityNotification`、`TapTapGate.showAccessibilityNotification`、`TapTapAccessibilityService.setupInputListener`
  * `res/navigation/nav_graph_setup.xml`、`res/xml/accessibilityservice.xml`、`res/xml/gesture_accessibilityservice.xml`、`res/values/strings.xml`
* **辅助跳转边界**：全包中 `APPLICATION_DETAILS_SETTINGS` 仅用于前台服务通知（`TapTapForegroundService#createForegroundNotification`）与手电筒权限错误通知（`FlashlightToggleActivity#showErrorNotification`），与无障碍受限设置无关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Release 官方安装包（TapTap-v1.6.2.apk）](https://github.com/KieronQuinn/TapTap/releases/download/1.6.2/TapTap-v1.6.2.apk)
* **真实下载样本**：
  * SHA-256：`0228c5ffdc8a3d1b7db01461f80bdceefcad74119519db452f794c0d6a7cc071`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_0228c5ffdc8a3d1b.apk`
