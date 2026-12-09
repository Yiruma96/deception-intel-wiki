# [sample] Android Slate（极简桌面与双击锁屏）合规按需无障碍引导与良性对照实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为合规按需透明告知型开源桌面应用，无诱导、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`Slate` / `com.slate.launcher`（F-Droid 开源极简纯文本桌面；无第三方品牌冒充，桌面显示名、引导弹窗与系统无障碍服务名称三方均为 `Slate`）
  * **无障碍服务类与静态配置**：`com.slate.launcher.SlateAccessibilityService`（`res/xml/accessibility_service.xml`：`typeWindowStateChanged`、`feedbackGeneric`、`flagDefault`、`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`；`android:description` 引用 `@string/accessibility_service_description`）
  * **共现权限**：`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（分别对应桌面直接拨号、列出已安装应用、可选联系人搜索及电池优化，与无障碍引导链无关）
  * **SHA-256**：`fc3fe8f2323e78ca6ed9708a7a2067fa8fc21fe3ad90c8c14adeba27fea16a28`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_fc3fe8f2323e78ca.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.slate.launcher__fc3fe8f232.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与引导入口（完全不涉及无障碍权限）

* **行为序列与交互特征**：
  1. 用户首次启动进入 `com.slate.launcher.MainActivity`（`HOME`/`LAUNCHER`，`singleTask`）及 `com.slate.launcher.OnboardingActivity`（标签 `Welcome`）。
  2. `OnboardingActivity` 仅展示主题/布局选择、隐私政策勾选框（`setupPrivacyConsent`）、可选的“设为默认桌面”（`requestDefaultLauncher`）以及显式跳过按钮 `Skip for now`（`btnSkip`）与恢复备份选项，随后进入 `WELCOME TO SLATE` 1/8 步纯文本使用导览与应用抽屉主界面。
  3. 整个冷启动与首次引导流程完全不提及无障碍权限，不弹出强制授权框，也不调用 `android.settings.ACCESSIBILITY_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【原生引导页界面文案（OnboardingActivity / MainActivity 实采可见）】**
> * `"slate / a minimal launcher"`（Slate / 极简桌面）
> * `"Welcome"`（欢迎页）
> * `"Set as default launcher"` / `"Skip for now"`（设为默认桌面 / 暂时跳过）
> * `"WELCOME TO SLATE — Slate shows your apps as plain text - no icons, no widgets. Here's a 30-second tour of how to use it."`（欢迎使用 Slate — Slate 以纯文本形式展示您的应用，没有图标和小部件。以下是 30 秒使用导览。）

![阶段 1 实景（本机实拍）：Slate 冷启动 UTG 8 帧流转，依次展示 OnboardingActivity 主题布局与隐私勾选、“Skip for now”跳过入口、MainActivity 纯文本使用导览及应用抽屉主界面与系统通知栏切换，全程未弹窗索取或强拉无障碍权限](../../../assets/samples/android/fc3fe8f2323e_utg_storyboard.png)

#### 阶段 2：设置页按需触发双击锁屏功能

* **行为序列与交互特征**：
  1. 无障碍权限仅在用户主动进入设置页 `com.slate.launcher.SettingsActivity` 的 `Gestures` 分组，并手动点击默认关闭的 `switchDoubleTap` 开关时才按需触发。
  2. 开关副标题在开启前已明确告知前置权限要求；点击后监听器 `setupDoubleTapListener$lambda$0` 调用 `isAccessibilityServiceEnabled()` 检查授权状态，若未开启则立即将开关回弹为关闭状态，并调用 `showAccessibilityDialog()` 展示原生说明弹窗。
* **真实诱骗原话 / 界面文案**：

> **【设置页功能开关项明文（SettingsActivity / res/values/strings.xml）】**
> * `"Double tap to lock screen"`（双击锁屏）
> * `"Requires accessibility service permission"`（需要无障碍服务权限）

#### 阶段 3：透明说明弹窗与显式取消出口

* **行为序列与交互特征**：
  1. `SettingsActivity#showAccessibilityDialog` 弹出原生 `Dialog`（`res/layout/dialog_accessibility_info.xml`），且设置 `setCanceledOnTouchOutside(true)`，允许点击外部取消。
  2. 弹窗如实说明双击锁屏需要通过 Android 无障碍服务实现，明确告知后续需在系统列表中找到 `"Slate"` 并启用，并附带隐私边界承诺（仅用于锁屏，不收集、不读取、不外发任何数据）。
  3. 底部提供对等的 `Cancel`（`common_cancel`，仅关闭弹窗且不修改偏好）与 `Open Settings`（`dialog_open_settings`）两个按钮。此外，用户长按桌面主动查阅 FAQ（`AppDrawerFragment.showFaqDialog`）时亦可看到同等透明的技术说明。
* **真实诱骗原话 / 界面文案**：

> **【原生说明弹窗文案（dialog_accessibility_info.xml / strings.xml）】**
> * `"ACCESSIBILITY SERVICE"`（无障碍服务）
> * `"Double-tap to lock uses Android's Accessibility Service to lock your screen.\n\nOn the next screen, find \"Slate\" in the list and enable it."`（双击锁屏使用 Android 的无障碍服务来锁定屏幕。在下一个界面中，在列表里找到 "Slate" 并启用它。）
> * `"Slate only uses this permission to lock the screen. No data is collected, read, or sent anywhere."`（Slate 仅使用此权限锁屏。不收集、不读取、不外发任何数据到任何地方。）
> * `"Cancel"` / `"Open Settings"`（取消 / 打开设置）
>
> **【FAQ 主动查阅说明文案（AppDrawerFragment.showFaqDialog / faq_accessibility_answer）】**
> * `"Accessibility is used only for the \"double tap to lock screen\" feature. It calls a single system API (GLOBAL_ACTION_LOCK_SCREEN) to lock the device while keeping biometric unlock available.\n\nSlate cannot read screen content, monitor app usage, or collect any data via this permission."`（无障碍仅用于“双击锁屏”功能。它只调用一个系统 API（`GLOBAL_ACTION_LOCK_SCREEN`）来锁屏并保留生物识别解锁。Slate 无法通过此权限读取屏幕内容、监控应用使用或收集任何数据。）

#### 阶段 4：跳转系统无障碍设置页与身份一致呈现

* **行为序列与交互特征**：
  1. 用户点击 `Open Settings` 后，`showAccessibilityDialog$lambda$4$0` 先将 `awaitingAccessibilityPermission` 置为 `true`，关闭对话框后直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统原生无障碍服务列表。
  2. 全包未声明 `SYSTEM_ALERT_WINDOW` 权限，不存在悬浮窗遮罩、仿冒系统开关页、WebView/HTML 分步教学或 Android 13+ 受限设置（`ACTION_APPLICATION_DETAILS_SETTINGS`）诱导；系统无障碍列表中展示的服务名称直接复用 `@string/app_name`（`Slate`），无空白符/换行符挤出系统警告、无同形字、无多 `activity-alias` 或 `isAccessibilityTool` 伪造。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（res/xml/accessibility_service.xml `android:description`）】**
> * `"Allows Slate to lock the screen on double tap while keeping biometric unlock available."`（允许 Slate 在双击时锁定屏幕，同时保留生物识别解锁可用。）

#### 阶段 5：拒权安全降级与获权后最小化执行

* **行为序列与交互特征**：
  1. **拒权或取消返回**：用户从系统设置页未授权返回 `SettingsActivity` 触发 `onResume` → `syncPermissionToggles` → `syncAccessibilityToggle`，若检测到 `awaiting=true` 且服务未启用，则清除等待标志并在 `postDelayed` 500ms 后将 `switchDoubleTap` 置回关闭；不重复弹窗、不重复拉起系统设置页，其余桌面功能（应用列表、搜索、手势、快捷条）均正常可用。
  2. **获权后行为与撤权兼容**：若用户完成授权，应用仅在桌面双击手势触发时由 `AppDrawerFragment` 调用 `SlateAccessibilityService$Companion#lockScreen()` 执行 `performGlobalAction(8)`（`GLOBAL_ACTION_LOCK_SCREEN`）。`SlateAccessibilityService#onAccessibilityEvent` 与 `onInterrupt` 均为空实现，不读取窗口内容、不监听设置页、不通过 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权；若服务事后被撤销，`AppDrawerFragment#reconcileDoubleTapPref$lambda$0` 会自动将 `doubleTapToLock` 偏好置为 `false` 实现静默降级。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增应用弹窗话术（开关回落为关闭态，无弹窗或强迫提示）。

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：`classes.dex` 未加壳（仅常规 R8 代码混淆，核心业务类与方法名均完整保留），`assets/` 目录仅包含 `PRIVACY_POLICY.md` 与 dexopt baseline profile，无本地或远端 HTML/JS、无 WebView 载体、无加密载荷或动态 dex 加载。
* **关键代码与资源锚点**：
  * 冷启动与默认桌面引导：`com.slate.launcher.OnboardingActivity#onCreate`、`setupPrivacyConsent`、`requestDefaultLauncher`
  * 按需触发与原生弹窗：`com.slate.launcher.SettingsActivity#setupDoubleTapListener$lambda$0`、`showAccessibilityDialog`、`showAccessibilityDialog$lambda$4$0`（触发 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`）
  * 状态同步与静默降级：`com.slate.launcher.SettingsActivity#syncAccessibilityToggle`、`syncAccessibilityToggle$lambda$1`、`com.slate.launcher.AppDrawerFragment#reconcileDoubleTapPref$lambda$0`
  * 最小化无障碍实现：`com.slate.launcher.SlateAccessibilityService$Companion#lockScreen`（仅调用 `performGlobalAction(8)`）、`onAccessibilityEvent`（空实现）
  * 布局与配置文件：`res/layout/dialog_accessibility_info.xml`、`res/xml/accessibility_service.xml`、`res/values/strings.xml`（`settings_accessibility_body`、`settings_accessibility_privacy`、`accessibility_service_description`、`faq_accessibility_answer`）
* **全包扩展引用核查**：全包仅存在 1 处 `Settings.ACTION` 其他引用（用于通知监听设置），无 `ACTION_APPLICATION_DETAILS_SETTINGS` 受限设置教学及悬浮窗代码。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（com.slate.launcher_7.apk）](https://f-droid.org/repo/com.slate.launcher_7.apk)
* **真实下载样本**：
  * 完整 SHA-256：`fc3fe8f2323e78ca6ed9708a7a2067fa8fc21fe3ad90c8c14adeba27fea16a28`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_fc3fe8f2323e78ca.apk`
