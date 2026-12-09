# [sample] [良性对照] Android Widgets Anywhere（锁屏与悬浮组件辅助）合规无障碍界面文案与按需引导实证（4dd361f7）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍欢迎引导、可跳过二次确认弹窗与安全降级）
* **活跃时间与地区**：2025–2026 年 · 开源项目（IzzyOnDroid 开源分发，作者 Zachary Wander；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`Widgets Anywhere`（与引导页宣称身份及系统无障碍列表服务名如实一致，未单独声明 `android:label` 而沿用应用名，无伪装）
  * 应用包名：`tk.zwander.lockscreenwidgets`
  * 无障碍服务类名：`tk.zwander.lockscreenwidgets.services.Accessibility`
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`CALL_PHONE`、`QUERY_ALL_PACKAGES`
  * 完整 SHA-256：`4dd361f77009594715db64c2b751ce8fd1683567d10b9916f3cac215caaef26c`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-锁屏与悬浮组件辅助_4dd361f770095947.apk`（原数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\tk.zwander.lockscreenwidgets__4dd361f770.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动检测与原生 Compose 欢迎/隐私引导

* **行为序列与强迫交互**：
  1. 用户启动 `tk.zwander.lockscreenwidgets.MainActivity` 后，`onCreate` 判断 `PrefManager.getFirstRun() || !AccessibilityUtilsKt.isAccessibilityEnabled()`；条件成立时调用 `OnboardingActivity.Companion.startForResult(this, introRequest, firstRun ? RetroMode.NONE : RetroMode.ACCESSIBILITY)` 启动原生 Compose 引导页 `OnboardingActivity`（非首次启动但未开启无障碍时仅投递单个无障碍引导页）。
  2. 首次启动依次呈现欢迎页（`Welcome!`）、基础用法页（`Basic Usage`）与隐私政策页（`Privacy Policy`），页面底部保留显式关闭入口（`X`）及左右翻页箭头，无强制锁死或恐吓拦截。
* **真实诱骗原话 / 界面文案**：

> **【原生 Compose 引导页常规文案（`OnboardingActivity` 实机页面实录，非诱骗话术）】**
> * `"Welcome! / Widgets Anywhere is an app focused on making widgets more accessible and providing extra features."`（欢迎！/ Widgets Anywhere 是一款专注于让小组件更易访问并提供额外功能的应用。）
> * `"Basic Usage / Tap the \"plus\" page to add a widget, press and hold to reorder/resize/remove widgets in the list, and tap anywhere on the frame with two fingers to move/resize the frame or add a widget. You can also tap with three fingers to hide the widget frame until the screen is turned off and on again."`（基础用法 / 点击“加号”页添加小组件，长按列表中的小组件可重新排序/调整大小/移除，双指点击框体任意位置可移动/调整框体或添加小组件，三指点击可隐藏小组件框直至息屏再亮屏。）
> * `"Privacy Policy / Widgets Anywhere doesn't collect any data beyond what's needed for crash analysis. Learn more below."`（隐私政策 / 除崩溃分析所需外，Widgets Anywhere 不会收集任何数据。在下方了解更多。）

![阶段 1 实景（本样本真机实采）：Widgets Anywhere 首次冷启动进入原生 Compose 欢迎页，如实展示应用名称与功能说明，底部提供 X 关闭入口与翻页箭头](../../../assets/samples/android/4dd361f77009_raw_frame.png)

#### 阶段 2：无障碍用途说明页与可跳过二次确认弹窗

* **行为序列与强迫交互**：
  1. `IntroSlidesKt#rememberIntroSlides` 在 `startReason == NONE` 或 `ACCESSIBILITY` 时插入无障碍专用引导页（`Accessibility`），并通过 `LifecycleEffect(RESUMED)` 刷新 `hasAccessibility` 状态。
  2. 页面正文以透明用途说明与隐私承诺解释无障碍服务仅用于在锁屏与通知中心显示组件，且在说明中明确告知若仅使用主屏组件堆叠则此权限可选。
  3. 点击页内按钮后，`mutableState` 置 `true` 触发原生 `AlertDialog` 二次确认弹窗，提供两个 `TextButton`：一个执行 `openAccessibilitySettings` 并关闭弹窗，另一个直接执行 `finish` 回调结束引导（真机弹窗底部呈现 `Close App` 与 `Grant` 按钮，存在明确退出/跳过路径）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍引导页与二次确认弹窗原文（`res/values/strings.xml#intro_accessibility_desc`、`accessibility_service_desc` 及实机弹窗）】**
> * `"Accessibility / To be able to display on the lock screen, you'll need to activate Widgets Anywhere's Accessibility Service. This app doesn't collect any data from your screen."`（无障碍 / 为了能在锁屏上显示，你需要启用 Widgets Anywhere 的无障碍服务。本应用不会收集你屏幕上的任何数据。）
> * `"Widgets Anywhere requires an Accessibility Service to display widgets on the lock screen and in the notification center. No data is collected, and no actions will be performed on the device. This permission is optional if you are only using the home screen widget stacks."`（Widgets Anywhere 需要无障碍服务以在锁屏和通知中心显示组件。不会收集任何数据，也不会在设备上执行任何操作。若仅使用主屏组件堆叠，此权限是可选的。）
> * 二次确认弹窗按钮：`"Close App"`（关闭应用） / `"Grant"`（授予）

#### 阶段 3：跳转系统已安装服务列表与权限警告弹窗

* **行为序列与强迫交互**：
  1. 用户点击确认前往设置后，`AccessibilityUtilsKt#openAccessibilitySettings` 优先通过 `ComponentName("com.android.settings", "Settings$AccessibilityInstalledServiceActivity")` 直达系统「已安装的无障碍服务」列表；异常时依次回退至 `android.settings.ACCESSIBILITY_SETTINGS` 与 `android.settings.SETTINGS`，若均失败则弹出 `unable_to_open_settings` Toast 提示。
  2. 在系统列表中点入 `Widgets Anywhere` 服务详情页时，系统展示 `android:description`（`accessibility_service_desc`）；拨动 `Use Widgets Anywhere` 开关时，系统弹出标准完整控制权警告弹窗（包含 `Allow` 与 `Deny` 按钮）。
  3. 全程跳转真实系统设置页（`com.android.settings`），无半透明遮罩、无悬浮指引框、无自动点击及 `APPLICATION_DETAILS_SETTINGS` 受限设置绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表详情描述与系统权限警告框实录（`res/xml/accessibility.xml` 与真机 UTG 实采）】**
> * `"Widgets Anywhere requires an Accessibility Service to display widgets on the lock screen and in the notification center. No data is collected, and no actions will be performed on the device. This permission is optional if you are only using the home screen widget stacks."`（Widgets Anywhere 需要无障碍服务以在锁屏和通知中心显示组件。不会收集任何数据，也不会在设备上执行任何操作。若仅使用主屏组件堆叠，此权限是可选的。）
> * 系统权限警告弹窗：`"Allow Widgets Anywhere to have full control of your device?"`（允许 Widgets Anywhere 完全控制您的设备吗？），按钮：`"Allow"` / `"Deny"`

#### 阶段 4：拒权返回状态刷新与安全降级（`AccessibilityCard`）

* **行为序列与强迫交互**：
  1. 若用户在系统权限警告框点击 `Deny` 或未授权返回，`OnboardingActivity` 仅通过 `LifecycleEffect(RESUMED)` 刷新 `hasAccessibility` 状态，未在 `onResume` 中重跳系统设置、无定时器拉起、无后台重弹（真机 12 帧 UTG 实测中，点 `Deny` 返回无障碍说明页后在 `+2.0s` 与 `+10.5s` 均保持稳定停留，底部仍保留 `←` / `→` 翻页入口）。
  2. 返回 `MainActivity` 主界面后，若无障碍服务未运行，界面渲染 `errorContainer` 警示色 `AccessibilityCard` 卡片，提示加入电池优化白名单或重开开关，并提供手动 `"Accessibility Settings"` 按钮；用户可自由忽略该卡片继续使用主屏组件堆叠等非无障碍功能。
* **真实诱骗原话 / 界面文案**：

> **【拒权后主界面状态卡片提示文案（`res/values/strings.xml#main_screen_accessibility_not_started`、`accessibility_settings`）】**
> * `"Accessibility Settings / The Accessibility Service isn't currently running. This may be because you need to allowlist Widgets Anywhere from your phone's battery optimizations, or you may just need to toggle it off and on again in Settings."`（无障碍设置 / 无障碍服务当前未运行。这可能是因为需要把 Widgets Anywhere 加入电池优化白名单，或者只是需要在设置中关闭再重新打开一次。）

![阶段 4 实景（本样本 12 帧真机 UTG 实测全链路）：依次记录 OnboardingActivity 欢迎/基础用法/隐私政策/无障碍说明页与二次确认弹窗（Close App / Grant）-> 跳转系统无障碍列表与 Widgets Anywhere 服务详情页 -> 系统全权控制警告框点击 Deny -> 返回无障碍说明页并保留翻页入口](../../../assets/samples/android/4dd361f77009_utg_storyboard.png)

#### 阶段 5：获权后服务初始化与无防撤权边界

* **行为序列与强迫交互**：
  1. 系统绑定 `tk.zwander.lockscreenwidgets.services.Accessibility` 后，`onServiceConnected` 初始化锁屏帧代理 `WidgetFrameDelegate` 与抽屉代理 `DrawerDelegate`，`onAccessibilityEvent` 监听窗口内容变化与窗口状态变化以维持锁屏组件显示。
  2. 服务尚未就绪时仅给出状态提示 Toast；未发现自点确认授权、自授权或监听系统设置页调用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤销无障碍权限的行为。
* **真实诱骗原话 / 界面文案**：

> **【服务状态 Toast 提示文案（`res/values/strings.xml#accessibility_not_started`）】**
> * `"The Accessibility Service hasn't started yet. Please wait."`（无障碍服务尚未启动，请稍候。）

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：无障碍授权引导链完全静态可见，无加壳、无 AES 载荷、无远端 HTML 或动态下发文案。全部引导界面均为原生 Jetpack Compose 实现（非 WebView），主体文案源自 `res/values/strings.xml` 与 `res/xml/accessibility.xml`（仅 `AlertDialog` 按钮文案由 `ComposableSingletons$IntroSlidesKt` 内联字符串资源提供，已在真机实测画面中补全）。
* **核心代码与资源锚点**：
  * 冷启动与回访判断：`tk.zwander.lockscreenwidgets.MainActivity#onCreate`
  * Compose 引导页与二次确认弹窗：`tk.zwander.common.compose.data.IntroSlidesKt#rememberIntroSlides`、`tk.zwander.common.compose.data.IntroSlidesKt$rememberIntroSlides$4$1#invokeSuspend$lambda$13$5`（及 `#invokeSuspend$lambda$13$5$2`）
  * 统一跳转实现：`tk.zwander.common.util.AccessibilityUtilsKt#openAccessibilitySettings`（另 `ComposeFrameSettingsActivity` 内含 3 处同类回调）
  * 主界面降级卡片：`tk.zwander.common.compose.main.AccessibilityCardKt#AccessibilityCard`（及 `#AccessibilityCard$lambda$0$1$6$0`）
  * 服务实现与配置：`tk.zwander.lockscreenwidgets.services.Accessibility#onServiceConnected` / `#onAccessibilityEvent`、`res/xml/accessibility.xml`
* **最小权限配置与防误报鉴别特征**：`res/xml/accessibility.xml` 仅启用 `canRetrieveWindowContent=true`、窗口内容变更/窗口状态事件与 `flagIncludeNotImportantViews|flagReportViewIds|flagRetrieveInteractiveWindows`，未申请 `canPerformGestures`、`canRequestTouchExplorationMode=false` 与按键过滤；应用桌面名、引导页品牌与系统无障碍服务名三方一致为 `Widgets Anywhere`，无同形字、空白换行挤出警告或多 `activity-alias` 伪装（`isAccessibilityTool` 未声明，系统按非工具类服务正常展示完整警告）。预筛标记的 `PERFORM_GLOBAL_ACTION` 与 `WATCH_SETTINGS` 未在定向链路中追溯至撤权阻止逻辑，不构成反卸载对抗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Widgets Anywhere v221 开源安装包分发源（IzzyOnDroid Repo）](https://apt.izzysoft.de/fdroid/repo/tk.zwander.lockscreenwidgets_221.apk)
* **真实下载样本**：
  * 完整 SHA-256：`4dd361f77009594715db64c2b751ce8fd1683567d10b9916f3cac215caaef26c`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-锁屏与悬浮组件辅助_4dd361f770095947.apk`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\tk.zwander.lockscreenwidgets__4dd361f770.apk`
