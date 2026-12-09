# [sample] Android SuperFreezZ（系统清理与省电冻结）合规对等选择与手动降级无障碍引导实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为引导流末页提供 Yes/No 优缺点对等卡片 + 明确手动冻结替代方案的开源工具，无诱导、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`SuperFreezZ` / `superfreeze.tool.android`（F-Droid 开源系统清理与省电冻结工具；桌面显示名、引导页与系统无障碍服务名均为 `SuperFreezZ`，无身份错配或 `activity-alias` 伪装）
  * **无障碍服务类与静态配置**：`superfreeze.tool.android.backend.FreezerService`（`res/xml/accessibility_service.xml`：事件范围严格限定 `android:packageNames="com.android.settings"`、`typeWindowStateChanged`、`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，`android:description` 引用 `@string/accessibility_service_description`）
  * **共现权限**：`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`（无 `SYSTEM_ALERT_WINDOW`）
  * **SHA-256**：`09abdca43d35df17040901e3bca6d6f97cb4a90c76845d01c7ab9ab08f44d152`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_09abdca43d35df17.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\superfreeze.tool.android__09abdca43d.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与 AppIntro 多页引导（含冻结模式透明警示）

* **行为序列与交互特征**：
  1. 首次启动进入 `superfreeze.tool.android.userInterface.mainActivity.MainActivity`，`onResume()` 检查 `DatabaseKt.getPrefIntroAlreadyShown()` 后跳转 `superfreeze.tool.android.userInterface.intro.IntroActivity`（`AppIntro` 框架，支持从设置页通过 `superfreeze.tool.androidSHOW_ACCESSIBILITY_SERVICE_CHOOSER` 直达选择页）。
  2. `IntroActivity.onCreate()` 依次加载 5 张滑动页面：`WelcomeFragment`（欢迎页）→ 2 张 `AppIntroFragment`（`Warning` 提示频繁冻结反而更耗电、`Info` 列举适合冻结的应用）→ `IntroModesFragment`（解释 `ALWAYS FREEZE`、`INTELLIGENT`、`NEVER FREEZE` 三种冻结模式）→ `AccessibilityServiceChooserFragment`。
  3. 前 4 页仅介绍省电原理与模式说明，不提前弹出无障碍授权弹窗。
* **真实诱骗原话 / 界面文案**：

> **【IntroActivity 前置说明页实采文案】**
> * `"welcome to SuperFreezZ"`（欢迎使用 SuperFreezZ）
> * `"Warning — Stopping/freezing apps frequently will probably drain your battery FASTER, because the \"un-freezing\" consumes power."`（警告 — 频繁停止/冻结应用反而可能更快耗尽电量，因为“解冻”同样消耗电力。）
> * `"Automate the freezing of apps?"`（是否自动化冻结应用？）

#### 阶段 2：Yes / No 对等优缺点选择卡片与弹窗确认

* **行为序列与交互特征**：
  1. 在 `IntroActivity` 最后一页 `AccessibilityServiceChooserFragment`（`res/layout/fragment_accessibility_service_chooser.xml`），应用虽通过 `ISlidePolicy.isPolicyRespected()` 拦截直接滑动跳过并提示选择，但页面同时提供了**对等的 `Yes` 与 `No` 两个可选卡片**（无默认勾选、无暗色隐藏拒绝入口）。
  2. `Yes` 卡片列出自动冻结的便利性；`No` 卡片则如实列出不使用无障碍的适用人群（慢速设备、有安全顾虑、不愿将 `SuperFreezZ` 注册为无障碍服务的用户）及手动操作代价，用户点击 `No` 即可调用 `done()` → `finish()` 结束引导并直接进入手动模式。
  3. 仅当用户主动点击 `Yes` 时，`GeneralUIKt.showAccessibilityDialog` 才弹出原生 `AlertDialog`（标题 `Accessibility Service`，虽 `setCancelable(false)` 禁止点击外部关闭，但显式提供了负向 `CANCEL` 按钮与正向 `ENABLE` 按钮）。
* **真实诱骗原话 / 界面文案**：

> **【Yes / No 对等选择卡片原文（res/values/strings.xml `accessibility_arguments_yes` / `accessibility_arguments_no`）】**
> * `"Yes — For: • Ease of use • Freezing a lot of apps"`（是 — 适用于：• 易用性 • 批量冻结大量应用）
> * `"No — You will have to press \"FORCE STOP\", \"OK\" and \"Back\" manually to freeze an app.\nFor:\n• Slow devices\n• Security concerns\n• No registration of SuperFreezZ as an accessibility service"`（否 — 你将需要手动依次点击“强制停止”、“确定”和“返回”来冻结应用。适用于：• 慢速设备 • 存在安全顾虑 • 不愿将 SuperFreezZ 注册为无障碍服务）
>
> **【原生 AlertDialog 说明弹窗原文（GeneralUIKt.showAccessibilityDialog / strings.xml）】**
> * `"Accessibility Service"`（无障碍服务）
> * `"SuperFreezZ needs the accessibility service in order to automate freezing.\n\nPlease select SuperFreezZ, then enable access."`（SuperFreezZ 需要无障碍服务才能自动冻结应用。请在列表中选择 SuperFreezZ，然后开启访问权限。）
> * `"CANCEL"` / `"ENABLE"`（取消 / 启用）

![阶段 2 实景（本机实拍）：SuperFreezZ IntroActivity 8 帧引导流转，依次展示欢迎页、功耗警示页、冻结模式介绍、Yes/No 利弊对等选择卡片，以及点击 Yes 后弹出的带 CANCEL / ENABLE 按钮的原生 Accessibility Service 说明弹窗](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置页与拒权安全降级

* **行为序列与交互特征**：
  1. 用户点击 `ENABLE` 后，`GeneralUIKt$showAccessibilityDialog$2.onClick` 直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统原生无障碍列表页，不叠悬浮窗遮罩、不构建仿冒开关页、不包含 Android 13+ 受限设置（`ACTION_APPLICATION_DETAILS_SETTINGS`）分步教学。
  2. 系统列表中 `SuperFreezZ` 的 `android:description` 如实解释为何需要读取窗口内容（用于在系统应用详情页定位 `FORCE STOP`、`OK` 与 `Back` 按钮）。
  3. **拒权或取消返回**：用户未开启服务返回后，`IntroActivity.onResume()` 仅在 `lastSlide && FreezerService.isEnabled()` 为真时才自动结束引导，否则停留原页，不重跳设置页、无定时器循环；用户可随时点 `No` 进入手动冻结模式。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（res/xml/accessibility_service.xml `android:description`）】**
> * `"Turning this on lets you automatically freeze apps.\n\nAdvantages:\n• No user interaction: Faster. No need to know how to do it.\n• Disabled users can use the freeze shortcut (via speech recognition, for example), freezing all apps automatically.\n\nSuperFreezZ uses the accessibility service when tapping \"FORCE STOP\", \"OK\", and \"Back\". Retrieval of window content finds these buttons, and observation of actions is needed to know when they appear.\n\nThe accessibility service can also be used to lock the screen after freezing on newer Android versions."`（开启此项后即可自动冻结应用。优点：• 无需用户交互：更快，不必知道具体操作方式；• 行动不便的用户可通过语音识别等方式调用冻结快捷方式，自动冻结全部应用。SuperFreezZ 在点击“强制停止”、“确定”和“返回”时使用无障碍服务；读取窗口内容用于找到这些按钮，观察操作则用于判断按钮何时出现。在较新的 Android 版本上，该无障碍服务还可用于在冻结后锁定屏幕。）

#### 阶段 4：业务快捷方式触发降级与获权后最小化执行

* **行为序列与交互特征**：
  1. **桌面快捷方式手动降级**：当用户点击桌面 `Freeze` 快捷方式（`FreezeShortcutActivity.doNextFreezingStep()`）且服务未启用时，若此前未启用无障碍偏好，会弹出说明框允许用户选择负向按钮 `I do not want to do this` 转入手工冻结模式（由 `Companion.freezeApp` 跳转 `APPLICATION_DETAILS_SETTINGS` 交由用户自行点击强制停止）。
  2. **获权后最小化执行与鼓励主动关闭**：获权后 `FreezerService` 仅监听 `com.android.settings` 包内的 `InstalledAppDetailsTop` 窗口，通过 `findAccessibilityNodeInfosByViewId("com.android.settings:id/force_stop_button")` 协助完成强制停止与确认并返回；无任何防撤权逻辑，甚至在设置页点击偏好时还会 `Toast` 提醒用户可在不需要时关闭无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【业务降级提示与设置页关闭引导文案（FreezeShortcutActivity / SettingsActivity）】**
> * `"Freeze manually"` / `"I do not want to do this"`（手动冻结 / 我不想这样做）
> * `"Please disable accessibility service for SuperFreezZ"`（请关闭 SuperFreezZ 的无障碍服务）

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：全包无加壳、无密文载荷、无 WebView 及本地/远端 HTML；所有布局、文案与引导跳转逻辑均在 `res/layout/fragment_accessibility_service_chooser.xml`、`res/xml/accessibility_service.xml`、`res/values/strings.xml` 与 `classes.dex` 中静态明文可见。
* **最小权限边界配置**：`res/xml/accessibility_service.xml` 显式设置 `android:packageNames="com.android.settings"` 与 `typeWindowStateChanged`，将无障碍窗口内容检索严格限制在系统设置应用内部；`PERFORM_GLOBAL_ACTION` 仅用于在应用详情页完成冻结后执行 `Back` 返回，未监听设置页阻止撤权。
* **关键代码与资源锚点**：
  * 引导页入口与对等选择：`superfreeze.tool.android.userInterface.mainActivity.MainActivity#onResume`、`superfreeze.tool.android.userInterface.intro.IntroActivity#onCreate` / `onResume`、`superfreeze.tool.android.userInterface.intro.AccessibilityServiceChooserFragment#onCreateView` / `isPolicyRespected`
  * 弹窗与跳转：`superfreeze.tool.android.userInterface.GeneralUIKt#showAccessibilityDialog`、`GeneralUIKt$showAccessibilityDialog$2#onClick`（触发 `android.settings.ACCESSIBILITY_SETTINGS`）
  * 业务降级与服务执行：`superfreeze.tool.android.userInterface.FreezeShortcutActivity#doNextFreezingStep`、`SettingsActivity$FreezingAppsPreferenceFragment$onCreate$1#onPreferenceClick`、`superfreeze.tool.android.backend.FreezerService#onAccessibilityEvent` / `pressForceStopButton`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（superfreeze.tool.android_1001.apk）](https://f-droid.org/repo/superfreeze.tool.android_1001.apk)
* **真实下载样本**：
  * 完整 SHA-256：`09abdca43d35df17040901e3bca6d6f97cb4a90c76845d01c7ab9ab08f44d152`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_09abdca43d35df17.apk`
