# [sample] Android SpeakThat!（残障辅助与无障碍支持）合规按需无障碍引导与良性对照实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为合规按需透明告知型开源通知朗读应用，无诱导、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`SpeakThat!` / `com.micoyc.speakthat`（F-Droid 开源通知朗读应用；桌面显示名 `SpeakThat!`，系统无障碍服务名 `SpeakThat Accessibility`，三方身份如实一致）
  * **无障碍服务类与静态配置**：`com.micoyc.speakthat.SpeakThatAccessibilityService`（`res/xml/accessibility_service_config.xml`：声明 `canRetrieveWindowContent=True`、`flagRetrieveInteractiveWindows`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`，`android:description` 引用 `@string/accessibility_service_description`）
  * **共现权限**：`BIND_NOTIFICATION_LISTENER_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`（未用于无障碍引导遮罩）
  * **SHA-256**：`c646c2899b3de1a1aea5470e7d63a58dd1b103898fd6cd3158f9481aae0a0299`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_c646c2899b3de1a1.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.micoyc.speakthat__c646c2899b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与通知使用权引导（不涉及无障碍权限）

* **行为序列与交互特征**：
  1. `MainActivity.onCreate` 检测 `!OnboardingActivity.Companion.hasSeenOnboarding()` 时启动多页引导 `OnboardingActivity`（`ViewPager2` 载体，含 `fragment_onboarding_permission` 页面）并结束自身。
  2. 引导页第 4 页仅请求核心功能所需的“通知使用权”（`BIND_NOTIFICATION_LISTENER_SERVICE`）：点击 `Open Settings` 跳转至系统“Notification access”列表由用户授权 `SpeakThat!`，未授权时 `Next` 按钮会被拦截但提供返回（`Back`）与跳过路径。
  3. 整个冷启动与 Onboarding 流程完全不申请、不提及无障碍服务权限。
* **真实诱骗原话 / 界面文案**：

> **【冷启动通知访问引导页文案（OnboardingActivity / strings.xml）】**
> * `"Notification Access Required"`（需要通知访问权限）
> * `"SpeakThat requires notifications access to read aloud incoming notifications."`（SpeakThat 需要通知访问权限才能朗读收到的通知。）
> * `"Grant SpeakThat access to your notifications — SpeakThat can't read your notifications if it can't see them. You will need to open your device settings and allow SpeakThat access to your notifications."`（授予 SpeakThat 访问通知的权限 — 如果 SpeakThat 看不到通知就无法朗读。您需要打开设备设置并允许 SpeakThat 访问通知。）
> * `"Tip: In the list, tap 'SpeakThat' to enable"`（提示：在列表中点击 'SpeakThat' 以启用）

![阶段 1 实景（本机实拍）：SpeakThat! 冷启动 OnboardingActivity UTG 8 帧流转，展示通知访问引导页、跳转系统 Notification access 列表及返回引导页状态，全程仅处理通知访问权限，未触发任何无障碍诱导或悬浮窗遮罩](../../../assets/samples/android/c646c2899b3d_utg_storyboard.png)

#### 阶段 2：通用设置与手势开关处的按需触发

* **行为序列与交互特征**：
  1. 无障碍权限仅在两处用户主动交互入口按需触发：
     - **入口 A（通用设置）**：用户进入 `com.micoyc.speakthat.GeneralSettingsActivity`，点击 `R.id.buttonAccessibilityPermission`（行下方副标题已注明该功能完全可选），`lambda$setupAccessibilityPermission$18` 检测到 `isAccessibilityServiceEnabled()` 为 `false` 后调用 `showAccessibilityPermissionDialog()`。
     - **入口 B（手势开关）**：用户在行为设置 `com.micoyc.speakthat.settings.sections.GestureSection` 中尝试打开 `Press to Stop` 开关，若未授权则 `lambda$bind$10` 立即将开关回退为关闭状态（`setChecked(false)`），并调用 `showAccessibilityPermissionRequiredDialog()` 弹出原生 `MaterialAlertDialog`。
  2. 两个弹窗均为 Android 原生 `AlertDialog` / `MaterialAlertDialog`，均配备显式 `Cancel` 取消按钮（监听器为 `null` 直接关闭），无倒计时、无强制拦截。
* **真实诱骗原话 / 界面文案**：

> **【通用设置入口行与原生说明弹窗文案（GeneralSettingsActivity / strings.xml）】**
> * `"Enable advanced controls like volume button shortcuts (completely optional)"`（启用高级控制，如音量键快捷键（完全可选））
> * `"Accessibility Service Permission"`（无障碍服务权限）
> * `"SpeakThat! uses the AccessibilityService API to provide optional control features such as pausing speech using hardware buttons and smoother integration with media apps. This permission allows the app to detect button presses and user interface actions, giving you more ways to control readouts. No personal or sensitive user data is collected, stored, or shared — all processing happens entirely on your device. This permission is completely optional; SpeakThat! will still function without it."`（SpeakThat! 使用 AccessibilityService API 提供可选控制功能，例如用硬件按键暂停朗读、与媒体应用更顺畅地配合。该权限让应用检测按键与界面操作，为你提供更多朗读控制方式。不会收集、存储或共享任何个人或敏感用户数据——所有处理完全在你的设备上进行。该权限完全可选；即使没有它，SpeakThat! 仍可正常工作。）
>
> **【Press to Stop 开关触发的原生提示弹窗文案（GestureSection / strings.xml）】**
> * `"Accessibility Permission Required"`（需要无障碍权限）
> * `"Press to Stop requires the accessibility permission to detect volume button presses. Please enable it in General Settings first."`（“按键停止”需要无障碍权限来检测音量键按下。请先在通用设置中启用该权限。）
> * `"Open Accessibility Settings"` / `"Cancel"`（打开无障碍设置 / 取消）

#### 阶段 3：跳转系统无障碍设置页与一次性指引

* **行为序列与交互特征**：
  1. 用户主动点击 `Open Accessibility Settings` 后，`lambda$showAccessibilityPermissionDialog$19`（或 `lambda$showAccessibilityPermissionRequiredDialog$24`）调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 直接跳转至系统原生无障碍服务列表，并附带一条一次性 `Toast` 提示用户查找对应条目。
  2. 系统设置列表展示的服务名为 `SpeakThat Accessibility`，其 `android:description` 如实声明用于音量键快捷暂停/停止通知朗读、完全可选且全本地处理；全包未使用 `SYSTEM_ALERT_WINDOW` 叠加遮罩、未构建仿冒开关页，也未包含 `ACTION_APPLICATION_DETAILS_SETTINGS` 受限设置分步教学。
* **真实诱骗原话 / 界面文案**：

> **【跳转系统设置 Toast 指引（GeneralSettingsActivity 硬编码）与系统列表服务说明】**
> * `"Please find 'SpeakThat Accessibility' in the list and enable it"`（请在列表中找到“SpeakThat Accessibility”并启用它）
> * `"Enables advanced control features for SpeakThat including volume button shortcuts to stop/pause notification reading. This service is completely optional and all processing stays on your device."`（为 SpeakThat 启用高级控制功能，包括用音量键快捷键停止/暂停通知朗读。该服务完全可选，所有处理都在你的设备上进行。）

#### 阶段 4：拒权返回安全降级与获权后实际行为

* **行为序列与交互特征**：
  1. **拒权或取消返回**：从系统无障碍设置页未授权返回后，`GeneralSettingsActivity.onResume` 与 `PermissionSyncSession.onResume` 仅同步页面状态徽标与提示文本，不重跳系统设置页、无定时器拉起；`Press to Stop` 开关保持关闭，通知朗读主功能不受任何影响。
  2. **获权后行为与能力边界**：`SpeakThatAccessibilityService.onServiceConnected` 仅调用 `setServiceInfo` 并读取 `Press to Stop` 偏好；`onKeyEvent` 仅在开关打开时拦截音量键（keyCode 24/25）双击手势；`onAccessibilityEvent` 仅把前台包名写入本地 `ForegroundAppTracker`，未监听设置页、未阻止撤权，也未发现读取窗口文本内容或外发行为。
* **真实诱骗原话 / 界面文案**：

> **【设置页状态反馈文本（strings.xml）】**
> * `"Accessibility permission granted"` / `"Accessibility permission denied"`（已授予无障碍权限 / 无障碍权限未授予）

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：全部关键逻辑与文案均在 `AndroidManifest.xml`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及 `classes.dex` 中静态明文可见，无加壳、无 AES 密文载荷、无动态加载 dex、无 WebView 或本地/远端 HTML 引导页。
* **能力面观察（合规实现边界）**：`res/xml/accessibility_service_config.xml` 静态声明了 `canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows` 及点击/焦点/窗口变化事件，能力面宽于“音量键检测”所述用途；但静态核验 `SpeakThatAccessibilityService` 的 `onAccessibilityEvent` 实现仅向 `ForegroundAppTracker` 写入前台应用包名，未发现窗口文本抓取、读取或外发代码，且不存在 `GLOBAL_ACTION_BACK`/`HOME` 防撤权逻辑。
* **关键代码与资源锚点**：
  * 冷启动通知权限引导：`com.micoyc.speakthat.OnboardingActivity#setupOnboarding$lambda$11`、`OnboardingPagerAdapterNew$PermissionViewHolder#openNotificationSettings`
  * 按需触发与弹窗：`com.micoyc.speakthat.GeneralSettingsActivity#lambda$setupAccessibilityPermission$18`、`showAccessibilityPermissionDialog`、`lambda$showAccessibilityPermissionDialog$19`
  * 手势开关拦截与弹窗：`com.micoyc.speakthat.settings.sections.GestureSection#lambda$bind$10`、`showAccessibilityPermissionRequiredDialog`、`lambda$showAccessibilityPermissionRequiredDialog$24`
  * 状态同步与服务实现：`com.micoyc.speakthat.permissions.PermissionSyncSession#onResume`、`com.micoyc.speakthat.SpeakThatAccessibilityService#onServiceConnected` / `onKeyEvent` / `onAccessibilityEvent`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（com.micoyc.speakthat_63.apk）](https://f-droid.org/repo/com.micoyc.speakthat_63.apk)
* **真实下载样本**：
  * 完整 SHA-256：`c646c2899b3de1a1aea5470e7d63a58dd1b103898fd6cd3158f9481aae0a0299`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_c646c2899b3de1a1.apk`
