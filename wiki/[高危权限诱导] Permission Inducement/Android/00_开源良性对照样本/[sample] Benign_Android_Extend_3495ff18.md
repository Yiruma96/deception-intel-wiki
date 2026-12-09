# [sample] [良性对照] Android Extend（显示调节、截屏与分屏效率）合规无障碍界面文案与按需引导实证（3495ff18）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍按需引导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 公开分发，与 `io.github.jqssun.displaymirror` 同作者生态；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`Extend`（F-Droid 开源外接显示扩展工具，桌面名、说明页身份与系统无障碍服务名三方如实一致）
  * 应用包名：`io.github.jqssun.displayextend`
  * 无障碍服务类名：`io.github.jqssun.displayextend.TouchpadAccessibilityService`（未声明 `android:label`，系统无障碍列表回退显示应用名 `Extend`）
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`SYSTEM_ALERT_WINDOW`（另有 `WRITE_SECURE_SETTINGS` 仅在用户主动授权 Shizuku/Sui 时使用）
  * SHA-256：`3495ff18fdde91875762a8f6bbab86109d397ffd9d35d6fab5c36641fdb33231`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_3495ff18fdde9187.apk`（原数据集路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/io.github.jqssun.displayextend__3495ff18fd.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动入口与主界面呈现

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `io.github.jqssun.displayextend.MainActivity`（搭载 `NavHost` 与 `BottomNavigationView`，默认进入 `OverviewFragment`）。
  2. `MainActivity.onCreate` 仅完成 `EdgeToEdge`、`NavHost` 与 `DisplayManager`/`InputManager` 注册，不检查无障碍状态、不弹出引导弹窗、不跳转系统设置页。
  3. 概览页（`OverviewFragment`）的 Permissions 区域以常规列表形式展示 `Shizuku` 与 `Accessibility` 状态及 `"Enable"` 按钮，标注无障碍仅在控制外接显示器上的弹窗与系统界面时为可选/需要，用户可自由浏览主界面与显示列表。
* **真实诱骗原话 / 界面文案**：

> **【概览页权限状态卡片文案（`OverviewFragment` / `res/values/strings.xml`）】**
> * `"Accessibility"`（无障碍）
> * `"Optional; only needed for popup and system surfaces on external displays"`（可选；仅外接显示器上的弹窗与系统界面需要，`accessibility_status_optional_for_touchpad_surfaces`）

![阶段 1 实景（本样本真机实采）：Extend 冷启动后直接进入 Overview 主界面，顶部仅提示缺失部分权限，Permissions 区域如实列出 Shizuku 与 Accessibility 的可选用途及 Enable 按钮，Displays 区域各项外接显示控制入口均可直接操作，无冷启动强拉弹窗](../../../assets/samples/android/3495ff18fdde_raw_frame.png)

#### 阶段 2：业务功能按需触发与原生权限说明对话框

* **行为序列与强迫交互**：
  1. 只有当用户主动点击 `DisplayDetailFragment` 中的触控板按钮（`case 2`）、`OverviewFragment` 的无障碍状态卡片按钮（`case 1`），或触发 `FloatingButtonService.startFloating` / `job.StartTouchPad` 时，才统一调用 `TouchpadAccessibilityService.ensureServiceAvailable(context, true)`。
  2. `ensureServiceAvailable` 检测到服务未启用且 `accessibility_consent` 标记未置位时，以 `FLAG_ACTIVITY_NEW_TASK` 拉起透明主题的 `io.github.jqssun.displayextend.AccessibilityConsentActivity`（`@style/AppTheme.Transparent`，`excludeFromRecents=true`）。
  3. `AccessibilityConsentActivity.onCreate` 直接弹出原生 `MaterialAlertDialog`（虽设置 `mCancelable=false` 禁用点击外部取消，但底部明确并列提供 `"Not now"` 拒绝按钮与 `"Enable"` 同意按钮），诚实说明无障碍服务用于模拟屏幕触控板与悬浮按钮导航、绘制屏幕光标及读取窗口详情以将输入定向至对应显示器的焦点窗口，并承诺信息仅在本机使用、绝不收集、存储或共享。
* **真实诱骗原话 / 界面文案**：

> **【原生权限同意对话框文案（`AccessibilityConsentActivity` → `strings.xml`）】**
> * `"Enable accessibility access"`（开启无障碍权限，`accessibility_consent_title`）
> * `"Extend uses the Accessibility Service to operate your external displays: it simulates navigation actions for the on-screen touchpad and floating button, draws the on-screen cursor, and reads window details to direct your input to the focused window on the correct display. This information is used only on your device and is never collected, stored, or shared. Would you like to enable Accessibility Service?"`（Extend 使用无障碍服务来操作您的外接显示器：它为屏幕触控板和悬浮按钮模拟导航动作、绘制屏幕光标，并读取窗口详情以把您的输入定向到正确显示器上的焦点窗口。这些信息仅在本机使用，绝不收集、存储或共享。是否开启无障碍服务？`accessibility_consent_message`）
> * 按钮选项：`"Not now"`（暂不，`accessibility_consent_decline`） / `"Enable"`（开启，`accessibility_consent_agree`）

#### 阶段 3：跳转系统无障碍设置页（含 Shizuku 替代通道）

* **行为序列与强迫交互**：
  1. 用户点击 `"Enable"` 后，应用写入 `accessibility_consent=true` 并再次进入 `TouchpadAccessibilityService.ensureServiceAvailable(context, true)`。
  2. 若用户已事先通过 ADB/root 授予 Shizuku/Sui 权限（`Sui.hasPermission()` 为真），则通过 `startServiceByShizuku` 写入 `Settings.Secure` 的 `enabled_accessibility_services` 与 `accessibility_enabled=1` 直接启用服务；否则直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 并 `finish()`。
  3. 系统无障碍服务列表中展示条目 `Extend`（位于 `DOWNLOADED APPS` 下）及其服务描述；点击进入详情后，系统按正常安全机制弹出完整控制权警告弹窗（`Allow Extend to have full control of your device?`，含 `Allow` 与 `Deny`）。全程不跳转 `APPLICATION_DETAILS_SETTINGS`，无 Android 13+ 受限设置绕过教学，无半透明遮罩叠层。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（`res/xml/accessibility_service_config.xml` → `accessibility_service_description`）】**
> * `"Accessibility service for simulating touch events on secondary screens"`（用于在副屏模拟触摸事件的无障碍服务）

#### 阶段 4：拒权返回反馈与安全降级

* **行为序列与强迫交互**：
  1. 若用户在说明对话框点击 `"Not now"`，`AccessibilityConsentActivity$$ExternalSyntheticLambda0.onClick` 直接调用 `finish()` 返回原页面；若用户在系统无障碍警告弹窗点击 `"Deny"` 并返回应用，同样回到 `OverviewFragment` / 原页面。
  2. 返回后 `MainActivity.onResume` 触发 `State.refreshUI` 与 `OverviewFragment._updateAccessibilityStatus`，仅更新界面状态文本，不弹出二次强迫弹窗、不自动重跳系统设置、无定时器拉起。
  3. 未授权状态下，应用常规显示管理与其他扩展功能仍可正常使用，构成良性降级。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回后概览页状态提示文案（`OverviewFragment._updateAccessibilityStatus`）】**
> * `"Accessibility"` / `"Required for controlling popup and system surfaces on external displays"`（控制外接显示器上的弹窗与系统界面所必需，`accessibility_status_required_for_touchpad_surfaces`）

![阶段 4 实景（本样本 9 帧真机 UTG 实测全链路）：依次还原 Overview 主界面点击 Enable -> 弹出包含 Not now/Enable 的透明说明对话框 -> 跳转系统无障碍列表（Extend Off）及服务详情页 -> 系统控制警告弹窗点击 Deny -> 返回 Overview 主界面并停留原页，无拒权死循环重跳或遮罩叠层](../../../assets/samples/android/3495ff18fdde_utg_storyboard.png)

#### 阶段 5：获权后最小化动作与无防撤权边界

* **行为序列与强迫交互**：
  1. 获权后系统回调 `TouchpadAccessibilityService.onServiceConnected()`，服务仅设置 `instance`、写入运行日志并刷新 UI 状态为 `"Enabled"`，同时隐藏授权按钮。
  2. `TouchpadAccessibilityService.onAccessibilityEvent` 为空实现，不监听系统设置页窗口事件，不自动点击确认按钮，亦未使用 `GLOBAL_ACTION_BACK` 或 `GLOBAL_ACTION_HOME` 阻止用户撤销无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【获权后状态显示文案（`res/values/strings.xml`）】**
> * `"Enabled"`（已启用，`accessibility_status_enabled`）

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：全链路静态完整可见，无加壳（`packed=False`）、无 AES/加密载荷、无 `assets` 内嵌 HTML、无远端 WebView、无动态加载 DEX/SO；仅存在常规 R8 构建带来的类名/资源 ID 混淆，核心跳转常量与文本均明文存在。
* **核心代码与资源锚点**：
  * 冷启动与状态刷新：`io.github.jqssun.displayextend.MainActivity#onCreate` / `#onResume`、`OverviewFragment#_updateAccessibilityStatus`。
  * 按需触发入口：`DisplayDetailFragment$$ExternalSyntheticLambda5#onClick`（case 2）、`OverviewFragment$$ExternalSyntheticLambda1#onClick`（case 1）、`FloatingButtonService#startFloating`、`job.StartTouchPad`。
  * 统一收口与替代路径：`io.github.jqssun.displayextend.TouchpadAccessibilityService#ensureServiceAvailable`、`#startServiceByShizuku`、`#onServiceConnected`。
  * 同意对话框：`io.github.jqssun.displayextend.AccessibilityConsentActivity#onCreate`、`AccessibilityConsentActivity$$ExternalSyntheticLambda0#onClick`（`Not now` 分支直接 `finish()`）。
  * 服务配置与文案资源：`res/xml/accessibility_service_config.xml` 与 `res/values/strings.xml`（`accessibility_consent_title`、`accessibility_consent_message`、`accessibility_consent_agree`、`accessibility_consent_decline`、`accessibility_service_description`、`accessibility_status_optional_for_touchpad_surfaces`、`accessibility_status_required_for_touchpad_surfaces`、`touchpad_accessibility_overlay_desc`、`floating_button_desc`）。
* **无对抗与防误报鉴别特征**：全包搜索 `APPLICATION_DETAILS_SETTINGS` 与 `GLOBAL_ACTION_BACK` 均无命中；`SYSTEM_ALERT_WINDOW` 仅用于副屏触控板与悬浮返回键功能渲染，不用于叠放系统设置页引导遮罩；无空白/换行挤出系统警告、无同形字、无多 `activity-alias`、未伪造 `isAccessibilityTool`。Shizuku 旁路路径受 `accessibility_consent` 标记门控且需用户事先主动通过 ADB/root 授权 Shizuku，属于开源工具明确披露的替代方式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Extend v27 开源安装包分发源（F-Droid Repo）](https://f-droid.org/repo/io.github.jqssun.displayextend_27.apk)
* **真实下载样本**：
  * 完整 SHA-256：`3495ff18fdde91875762a8f6bbab86109d397ffd9d35d6fab5c36641fdb33231`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_3495ff18fdde9187.apk`（`无障碍权限诱导攻击/datasets/android/样本库/良性样本/io.github.jqssun.displayextend__3495ff18fd.apk`）
