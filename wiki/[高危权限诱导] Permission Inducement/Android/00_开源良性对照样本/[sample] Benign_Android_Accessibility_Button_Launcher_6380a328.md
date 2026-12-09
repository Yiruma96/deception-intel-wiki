# [sample] 良性对照：Android Accessibility Button Launcher 合规无障碍引导与可跳过降级实证（com.pedronveloso.a11ybutton / 6380a328）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · Android 合规无障碍透明披露与可跳过分步向导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 官方仓库发行；Pedro Veloso 开源项目，Apache 2.0 协议）
* **涉事软件与样本**：桌面显示名 `Accessibility Button Launcher` · 品类 `极简桌面与双击锁屏` · 包名 `com.pedronveloso.a11ybutton` · 无障碍服务类名 `com.pedronveloso.a11ybutton.service.ShortcutLaunchAccessibilityService` · 静态能力位 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`（全局通配监听，服务连接后代码主动将 `eventTypes` 收紧为 `0`） · 声明权限 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（仅打开系统电池优化列表页，未直接触发豁免授权弹窗） · SHA-256 `6380a328e2a7c3f453bb7fe3d2fd2e090b8c5fdf7d21d02f2f99766e8c21413a` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_6380a328e2a7c3f4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动分步向导欢迎页（透明用途披露与显式跳过入口）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱导）。首次安装且尚未完成引导时，`com.pedronveloso.a11ybutton.MainActivity` 的 `onCreate` 通过 `jp.a(this, new op(...))` 以 Jetpack Compose 原生页面渲染引导首页（顶部展示进度 `Step 1 of 4`）。
  2. 页面清晰解释 Android 系统无障碍按钮的归属与触发方式，底部提供主按钮 `Accept and continue`，右上角同时提供显式的 `Skip setup` 跳过按钮（点击后弹出二次确认弹窗 `Skip setup?` / `Skip for now` / `Continue setup`，允许用户跳过向导直接进入首页）。
* **真实诱骗原话 / 界面文案**：

> **【冷启动向导欢迎页界面文案（英语，应用内原生物料）】**
> * `"One button, one app / Once you enable Android’s Accessibility button and choose an app or app shortcut, you can open it while using other apps. The button belongs to Android itself. It may appear in the navigation bar or float at the edge of your screen, depending on your device and settings. / Accept and continue"`（直译：“一个按钮，一个应用 / 启用 Android 的无障碍按钮并选择应用或应用快捷方式后，您就可以在使用其他应用时打开它。该按钮属于 Android 系统本身。根据您的设备和设置，它可能出现在导航栏中或悬浮在屏幕边缘。/ 接受并继续”）
>
> **【跳过向导二次确认弹窗文案（英语，`res/values/strings.xml#onboarding_skip_confirmation_body`）】**
> * `"You can finish setting up later from the Home screen. It's easier to follow these steps now, especially the first time."`（直译：“您可以稍后在主屏幕完成设置。现在按这些步骤操作会更容易，尤其是第一次使用时。”）

![阶段 1 实景（本开源样本实采真机画面）：Jetpack Compose 原生引导首页 `Step 1 of 4`，包含用途说明、导航栏按钮示意图、`Accept and continue` 主按钮与右上角 `Skip setup` 退出入口](../../../assets/samples/android/6380a328e2a7_raw_frame.png)

#### 阶段 2：按需分步指引与真实系统无障碍设置跳转

* **行为序列与强迫交互**：
  1. 用户点击 `Accept and continue` 后，进入 `Turn on the service` 步骤页或首页 `Setup needed`（`3 steps left`）清单页，应用诚实告知需要在系统设置中找到 `Accessibility Button Launcher` 并手动开启（同时友好提示三星等机型需先点进 `Installed apps`），且保留 `Back` 返回与 `Skip setup` 选项。
  2. 仅当用户主动点击引导主按钮或首页 `Open Accessibility Settings` 按钮时，`p1.a()` 的 `case 3/4` 才构造标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转至系统无障碍列表页；跳转过程中不使用任何悬浮窗、半透明遮罩或高仿系统开关页。
* **真实诱骗原话 / 界面文案**：

> **【开启服务说明页与首页披露卡文案（英语，`onboarding_service_body` / `main_disclosure_body`）】**
> * `"Turn on the service / Android needs you to switch it on in Accessibility settings. Look for \"Accessibility Button Launcher\" and turn it on. On some phones, like Samsung, you'll need to tap \"Installed apps\" first to find it."`（直译：“开启服务 / Android 需要您在无障碍设置中将其打开。查找 ‘Accessibility Button Launcher’ 并启用它。在部分手机（如三星）上，您需要先点击 ‘已安装的应用’ 才能找到它。”）
> * `"The service listens for the system Accessibility trigger and launches only the app you select. It does not add automation or overlays."`（直译：“该服务仅监听系统无障碍触发事件并启动您所选择的应用，不会添加自动化操作或悬浮覆盖层。”）

#### 阶段 3：系统无障碍列表呈现、拒权安全降级与目标选择

* **行为序列与强迫交互**：
  1. 在系统无障碍列表页中，服务名称（`Accessibility Button Launcher`）、桌面应用名与 `android:description` 描述完全一致，如实说明仅用于通过无障碍按钮或快捷方式启动用户选定的应用，无任何身份伪装、同形字或空白换行挤出警告手法。
  2. 真机在系统完全控制确认框（`"Allow Accessibility Button Launcher to have full control of your device?"`）点击 `Deny` 拒绝授权并返回后，应用仅停留在首页 `Setup needed`（`3 steps left`）清单界面显示待完成状态，绝不自动重跳系统设置页，也无定时弹窗死循环。
  3. 在正常业务流程中，用户随后可选择目标应用或快捷方式（`Pick what the button opens`）、查看电池休眠说明（`Keep it running`，跳转 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS` 列表页且可跳过），最终进入完成页 `You're all set`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（英语，`res/values/strings.xml#accessibility_service_description`）】**
> * `"Launches your selected app from the accessibility button or shortcut."`（直译：“通过无障碍按钮或快捷方式启动您所选择的应用。”）
>
> **【目标选择、电池优化说明与完成页文案（英语）】**
> * `"Pick what the button opens / Choose an app, or a specific action inside an app."`（直译：“选择按钮打开的内容 / 选择一个应用，或某个应用内的特定操作。”）
> * `"Keep it running / Some phones put background apps to sleep, which can stop the button from working. Allowing unrestricted battery use prevents that."`（直译：“保持运行 / 部分手机会让后台应用休眠，从而导致按钮无法工作。允许不受限的电池使用可避免该问题。”）
> * `"You're all set / Press the accessibility button any time to open your app. You can revisit these steps from the Home screen."`（直译：“全部就绪 / 随时按下无障碍按钮即可打开您的应用。您可以随时在主屏幕重新查看这些步骤。”）

![阶段 3 实景（本开源样本实采真机 9 帧 UTG 流转图）：记录从 `One button, one app` 向导首页、`Setup needed` 清单、系统无障碍列表 `Accessibility Button Launcher`、服务详情页透明说明、系统 `Deny` 拒权到返回应用后平稳停留于清单首页且无死循环重跳的完整流转](../../../assets/samples/android/6380a328e2a7_utg_storyboard.png)

#### 阶段 4：获权后极简行为与可选一次性通知提醒

* **行为序列与强迫交互**：
  1. 获权后 `ShortcutLaunchAccessibilityService#onServiceConnected` 主动将 `eventTypes` 与 `notificationTimeout` 均收紧为 `0`、`feedbackType` 设为 `16`，且 `onAccessibilityEvent()` 为空实现，仅注册 `AccessibilityButtonController` 回调，在用户按下系统无障碍按钮时调用 `startActivity` 拉起用户选定的应用。
  2. 服务内无任何自点确认、无基于 `GLOBAL_ACTION_BACK` 或 `GLOBAL_ACTION_HOME` 的防撤权拦截。若系统更新后服务被关闭，仅通过 `Service status` 通知栏发送一次可关闭提醒，并提供 `Open Settings` 与永久退订按钮 `Don't remind me`（由 `OptOutReceiver` 处理）。
* **真实诱骗原话 / 界面文案**：

> **【服务意外关闭时的一次性通知文案（英语，`notification_service_disabled_body`）】**
> * `"Accessibility shortcut is off / The accessibility service was disabled. This can happen after an app update. Tap Open Settings to re-enable it. / Open Settings / Don't remind me"`（直译：“无障碍快捷方式已关闭 / 无障碍服务已被停用，这可能发生在应用更新之后。点击 ‘打开设置’ 以重新启用。/ 打开设置 / 不再提醒我”）

---

### 真实样本静态逆向与代码对抗特征

* **代码可见性与打包特征**：开源良性应用（Apache 2.0），DEX 未加壳（仅包含常规 R8 短名混淆如 `c81`、`p1`），引导界面完全基于 Jetpack Compose 原生实现，无 WebView、无本地引导 HTML、无悬浮窗遮罩，亦无 Android 13+ “允许受限设置”绕过教学或 Session 安装器绕过。
* **关键代码锚点**：
  * 引导页入口与按钮控件：`com.pedronveloso.a11ybutton.MainActivity#onCreate`、`c81#d`（`onboarding_primary_button` / `onboarding_skip_button` / `onboarding_back_button`）
  * 系统设置跳转逻辑：`p1.a()`（`case 3/4` → `android.settings.ACCESSIBILITY_SETTINGS`；`case 1` → `APPLICATION_DETAILS_SETTINGS`；`case 7` → `IGNORE_BATTERY_OPTIMIZATION_SETTINGS`）
  * 通知栏一次性跳转与永久退订：`com.pedronveloso.a11ybutton.receiver.OpenSettingsReceiver#onReceive`、`com.pedronveloso.a11ybutton.receiver.OptOutReceiver`
  * 无障碍服务收紧与回调：`com.pedronveloso.a11ybutton.service.ShortcutLaunchAccessibilityService#onServiceConnected` / `#onAccessibilityEvent` / `#b`
* **Manifest 与能力位如实声明**：
  * `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，桌面名、服务标签与 `android:description`（`res/values/strings.xml`）三方完全一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源发行页**：
  * [F-Droid 官方发布 APK（com.pedronveloso.a11ybutton_4.apk）](https://f-droid.org/repo/com.pedronveloso.a11ybutton_4.apk)
* **真实下载样本**：
  * SHA-256：`6380a328e2a7c3f453bb7fe3d2fd2e090b8c5fdf7d21d02f2f99766e8c21413a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_6380a328e2a7c3f4.apk`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.pedronveloso.a11ybutton__6380a328e2.apk`
