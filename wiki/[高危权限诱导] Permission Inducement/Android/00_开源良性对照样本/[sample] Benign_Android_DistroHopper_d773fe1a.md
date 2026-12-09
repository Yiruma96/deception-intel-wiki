# [sample] [良性对照] Android DistroHopper（极简桌面与双击锁屏）合规无障碍界面文案与按需引导实证（d773fe1a）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍按需引导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（IzzyOnDroid / F-Droid 仓库公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`DistroHopper`（IzzyOnDroid 开源桌面替换应用，桌面名、引导页身份与系统无障碍列表名三方如实一致，无伪装与同形字混淆）
  * 应用包名：`be.robinj.distrohopper`
  * 无障碍服务类名：`be.robinj.distrohopper.accessibility.NotificationAccessibilityService`（未声明 `android:label`，系统无障碍列表回退显示应用名 `DistroHopper`）
  * 静态能力位：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`SYSTEM_ALERT_WINDOW`
  * SHA-256：`d773fe1ae96227737cb56ca2721102d6f5572d2a7b63491e151aa68c714eb962`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_d773fe1ae9622773.apk`（原数据集路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/be.robinj.distrohopper__d773fe1ae9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动入口与桌面默认角色引导

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `be.robinj.distrohopper.HomeActivity`（`LAUNCHER` / `HOME` 入口）。
  2. 在 `HomeActivity.onCreate` 中当 `OnboardingGate.shouldShow(prefs)` 为真时，应用跳转至原生 `be.robinj.distrohopper.onboarding.OnboardingActivity` 并 `finish()`。
  3. 首次冷启动的 `OnboardingActivity` 仅引导处理默认桌面角色与主屏基础设置，全程不请求、不弹出任何无障碍权限引导。
* **真实诱骗原话 / 界面文案**：本阶段无无障碍引导弹窗或权限索取文案（冷启动不涉及无障碍授权）。

#### 阶段 2：业务功能按需触发与分步透明说明页

* **行为序列与强迫交互**：
  1. **浅层按需触发路径**：用户在主屏执行下滑手势且此前已将该手势绑定为“打开通知栏”时，`HomeGestureController` 回调 `HomeActivity.lambda$onCreate$3` 调用 `promptEnableNotificationAccessibility()`，在屏幕上弹出一条简短 Toast 提示后自动以 `FLAG_ACTIVITY_NEW_TASK` 拉起系统无障碍设置页（该 Toast 自动消失、无取消按钮）。
  2. **设置页分步教学路径**：用户在应用设置页看到仅在服务未开启时可见的提示项 `hint_enable_notification_gestures`，点击偏好项 `dummy_enable_notification_gestures` 后，经 `lambda$applyGesturePreferences$5` 启动原生引导页 `be.robinj.distrohopper.accessibility.AccessibilityGestureSetupActivity`（顶部栏标题为 `"Notification gestures"`）。
  3. 该 Activity 使用 `ViewFlipper` 渲染说明页第 1 页（child 0，布局 `activity_accessibility_gesture_setup`），完整披露 Android 对普通应用打开通知栏的机制限制及本服务的单一动作边界（仅打开通知栏、不读取屏幕内容、不收集数据、不执行其他动作），并同时提供显式 `"Cancel"` 退出按钮与 `"I understand, proceed"` 确认按钮。
* **真实诱骗原话 / 界面文案**：

> **【手势触发 Toast 提示（`HomeActivity.promptEnableNotificationAccessibility` 硬编码）】**
> * `"Enable DistroHopper in Accessibility to use the notification gesture"`（请在无障碍中启用 DistroHopper 以使用通知手势）
>
> **【设置页偏好项与未授权提示文案（`res/values/strings.xml`）】**
> * `"Enable open notifications tray gestures"`（启用打开通知栏手势，`option_enable_notification_gestures`）
> * `"A system accessibility service needs to be enabled in order for this to work."`（此功能需要启用一个系统无障碍服务才能生效，`hint_enable_notification_gestures`）
>
> **【分步教学第 1 页原生说明文案（`gesture_setup_explain_title` / `gesture_setup_explain_body`）】**
> * `"Notification tray gesture setup"`（通知栏手势设置）
> * `"Android doesn't give ordinary apps any way to open the notification tray. For a home screen like DistroHopper, the only mechanism available is an accessibility service. DistroHopper's accessibility service needs to be enabled for that reason alone. It only opens the notification tray. It does not read what's on your screen, collect any data, or perform any other action."`（Android 不向普通应用提供打开通知栏的任何途径，对 DistroHopper 这类桌面应用唯一可用的机制就是无障碍服务。仅因为这个原因才需要启用 DistroHopper 的无障碍服务。它只用于打开通知栏，不读取你屏幕上的内容、不收集任何数据、也不执行任何其他操作。）
> * 按钮选项：`"Cancel"`（取消） / `"I understand, proceed"`（我已了解，继续）

![阶段 2 实景（同序列良性参照）：开源工具 SuperFreezZ 8 步真机 UTG 实测流转对照——正常进入欢迎页与主界面且全程不冷启动强拉无障碍，仅在用户选择自动冻结子功能时弹出透明说明 Accessibility Service 用途的原生对话框并保留 Cancel 与 Enable 通道](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：分步指引与跳转系统无障碍设置页

* **行为序列与强迫交互**：
  1. 用户在教学第 1 页点击 `"I understand, proceed"` 后，`ViewFlipper` 切换至第 2 页（child 1），提示用户自行在系统无障碍列表中找到 `DistroHopper` 并开启开关后返回应用；页面仅提供 `"Open accessibility settings"` 单一跳转按钮，无应用内伪造开关控件。
  2. 点击 `btnGestureSetupOpenSettings` 触发 `openAccessibilitySettings()`，经 `NotificationAccessibilityService$Companion.accessibilitySettingsIntent()` 发起原生 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 打开系统设置列表。
  3. 系统设置页面中不注入任何悬浮窗遮罩，亦不出现跳转 `APPLICATION_DETAILS_SETTINGS` 绕过 Android 13+ 受限设置的教学或 Session 安装器；系统列表直接展示 `DistroHopper` 及其 `android:description` 隐私与范围承诺。
* **真实诱骗原话 / 界面文案**：

> **【分步教学第 2 页原生指引文案（`gesture_setup_guide_title` / `gesture_setup_guide_body` / `gesture_setup_open_settings`）】**
> * `"Turn on the service"`（开启服务）
> * `"Find DistroHopper in the accessibility settings list and switch it on, then come back here."`（在无障碍设置列表中找到 DistroHopper 并打开它的开关，然后回到这里。）
> * `"Open accessibility settings"`（打开无障碍设置）
>
> **【系统无障碍列表服务描述（`res/xml/notification_accessibility_service.xml` → `accessibility_service_notification_tray_description`）】**
> * `"Lets DistroHopper open the notification tray when you swipe down on the home screen. Only used to perform that one action; no screen content is read."`（允许 DistroHopper 在你于主屏下滑时打开通知栏。仅用于执行这一动作；不读取任何屏幕内容。）

#### 阶段 4：拒权返回反馈与未授权安全降级

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍设置页未开启服务即返回应用，`AccessibilityGestureSetupActivity.onResume` 调用 `NotificationAccessibilityService.Companion.isEnabled(context)`（读取 `AccessibilityManager` 与 `Settings.Secure.enabled_accessibility_services`）检测到未授权后，静默停留在当前页面，不弹出二次强迫弹窗、不自动重跳设置页、无定时器反复拉起。
  2. 拒权或未授权状态下，应用实施良性降级：设置页手势列表通过 `populateGestureList(isEnabled)` 与 `resetIfNotifications` 自动剔除“打开通知栏”手势选项并重置已选项，仅显示 `hint_enable_notification_gestures` 提示，其余桌面与应用搜索功能正常可用。
* **真实诱骗原话 / 界面文案**：本阶段未开启服务返回时静默停留原页，无新增弹窗或强迫话术；设置列表仅回退显示阶段 2 中的 `hint_enable_notification_gestures` 提示。

#### 阶段 5：获权后最小化动作与无防撤权边界

* **行为序列与强迫交互**：
  1. 当用户在系统设置中主动开启 `DistroHopper` 服务并返回后，`AccessibilityGestureSetupActivity.onResume` 检测到 `isEnabled` 为真，弹出一条 Toast 提示通知栏手势已启用并调用 `finish()` 退出引导页。
  2. 系统回调 `NotificationAccessibilityService.onServiceConnected()` 仅保存服务实例；当用户执行主屏下滑手势时，调用 `openNotifications` 通过 `performGlobalAction` 打开通知栏。
  3. 服务的 `onAccessibilityEvent()` 为空实现，不读取任何屏幕窗口内容、不监听设置页 Activity、不自动点击确认框，也未使用 `GLOBAL_ACTION_BACK` 或 `GLOBAL_ACTION_HOME` 阻止用户撤销无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【获权成功反馈 Toast（`res/values/strings.xml` → `toast_gesture_setup_enabled`）】**
> * `"Notification tray gestures enabled"`（通知栏手势已启用）

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：全包无加壳、无加密二阶段载荷、无 `assets` 内嵌 HTML 或远端 WebView 承载引导；跳转逻辑、两页教学 `Activity`、`strings.xml` 原文、服务 XML 配置及空实现的 `onAccessibilityEvent` 均可在反编译产物中明文读取。
* **核心代码与资源锚点**：
  * 浅层提示与直接跳转：`be.robinj.distrohopper.HomeActivity.promptEnableNotificationAccessibility`（先弹硬编码 Toast，再 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(268435456))`）。
  * 分步教学与返回检测：`be.robinj.distrohopper.accessibility.AccessibilityGestureSetupActivity.onCreate` / `onResume` / `openAccessibilitySettings`，布局为 `res/layout/activity_accessibility_gesture_setup.xml`（使用 `ViewFlipper` 切换说明页与指引页，背景 `onboarding_scrim` 仅作用于自身独立 Activity，不叠放于系统页面之上）。
  * 跳转 Intent 与服务状态检查：`be.robinj.distrohopper.accessibility.NotificationAccessibilityService$Companion.accessibilitySettingsIntent` 与 `isEnabled(context)`。
  * 无障碍服务定义与最小化实现：`res/xml/notification_accessibility_service.xml` 声明 `canRetrieveWindowContent=false`、`canPerformGestures=false`，`android:description` 指向 `@string/accessibility_service_notification_tray_description`；`NotificationAccessibilityService.onAccessibilityEvent` 为空实现，`openNotifications` 仅触发 `performGlobalAction`。
  * 关键字符串资源：`res/values/strings.xml` 中的 `title_activity_gesture_setup`（`"Notification gestures"`）、`option_enable_notification_gestures`、`hint_enable_notification_gestures`、`gesture_setup_explain_title`、`gesture_setup_explain_body`、`gesture_setup_cancel`、`gesture_setup_proceed`、`gesture_setup_guide_title`、`gesture_setup_guide_body`、`gesture_setup_open_settings`、`toast_gesture_setup_enabled`、`accessibility_service_notification_tray_description`。
* **无对抗与防误报鉴别特征**：未使用 `SYSTEM_ALERT_WINDOW` 在系统设置页上叠放引导遮罩，无高仿无障碍开关页，未出现 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或 Android 13+ 受限设置绕过指引，无空白/换行挤出系统警告或 `isAccessibilityTool` 伪造。需要说明的是，浅层路径在下滑手势触发后仅显示短时 Toast 即跳设置，若动态采样间隔过大可能漏采 Toast，需结合 `AccessibilityGestureSetupActivity` 说明页与服务描述共同判别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DistroHopper v1.16 开源安装包分发源（IzzyOnDroid F-Droid Repo）](https://apt.izzysoft.de/fdroid/repo/be.robinj.distrohopper_116.apk)
* **真实下载样本**：
  * 完整 SHA-256：`d773fe1ae96227737cb56ca2721102d6f5572d2a7b63491e151aa68c714eb962`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_d773fe1ae9622773.apk`（`无障碍权限诱导攻击/datasets/android/样本库/良性样本/be.robinj.distrohopper__d773fe1ae9.apk`）
