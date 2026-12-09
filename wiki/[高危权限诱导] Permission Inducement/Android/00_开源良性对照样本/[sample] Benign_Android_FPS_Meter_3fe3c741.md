# [sample] [良性对照] Android FPS Meter（显示调节、截屏与分屏效率）合规无障碍界面文案与按需引导实证（3fe3c741）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍按需引导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（`rdevz-ph` 开源 Gaming Performance Monitor 项目，F-Droid 公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`FPS Meter`（桌面名、应用内身份与系统无障碍服务名 `@string/app_name` 三方如实一致，无伪装）
  * 应用包名：`com.rdevzph.fpsmeter`
  * 无障碍服务类名：`com.rdevzph.fpsmeter.accessibility.FpsAccessibilityService`
  * 静态能力位：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`，仅订阅 `typeWindowStateChanged|typeWindowsChanged`）
  * 共现高危权限：`SYSTEM_ALERT_WINDOW`（另有 `moe.shizuku.api.permission.SHIZUKU` 与 `ShizukuProvider` 支持 Shizuku 代开启）
  * SHA-256：`3fe3c7416ffa46642f52f3ab8399dce257cc8722f227211ac6028959b3c68777`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_3fe3c7416ffa4664.apk`（原数据集路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.rdevzph.fpsmeter__3fe3c7416f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动入口与主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `com.rdevzph.fpsmeter.MainActivity`（Jetpack Compose 主界面），`onCreate` 仅初始化通知渠道与 `ViewModel`，`onResume` 调用 `FpsViewModel.i()/e()/f()` 刷新权限状态。
  2. 冷启动直接进入应用主界面，不弹出任何无障碍权限引导弹窗、不叠加引导遮罩、不自动跳转系统设置页；真机 UTG 实测仅在首启呈现可点击 `"Got it"` 关闭的 `"What's New v3.6"` 版本更新半屏卡片，随后展示 `Shizuku (Optional)`、`Overlay Permission`、`START OVERLAY`、`Quick Access & Toggles`（含 `Floating Assistive Bubble` 与 `Auto-Hide Bubble & Double-Tap Overlay` 开关）、`Settings` 及 `How it works` 原理说明。
* **真实诱骗原话 / 界面文案**：

> **【应用内关于页开源与隐私说明（`res/values/strings.xml` → `about_feature7_desc`）】**
> * `"Free and open source. No advertisements, no telemetry, and no network tracking."`（免费开源。无广告、无遥测、无网络追踪。）

![阶段 1 实景（本样本 8 帧真机 UTG 实测流转）：冷启动关闭 What's New v3.6 半屏卡片后直接进入 FPS Meter 业务主界面，自由切换 Settings 与 Floating Assistive Bubble 等开关并展开 How it works 说明，全程未默认强拉无障碍权限或弹出强制阻塞框](../../../assets/samples/android/3fe3c7416ffa_utg_storyboard.png)

#### 阶段 2：业务设置按需触发与故障排障弹窗

* **行为序列与强迫交互**：
  1. 只有当用户在主界面或设置区主动开启“启动时/按应用自动显示 FPS 悬浮窗”相关功能时，`FpsViewModel.e()` 通过 `AccessibilityManager.getEnabledAccessibilityServiceList()` 与 `Settings.Secure.enabled_accessibility_services` 判定授权状态，在原生 Compose 卡片中呈现 `"Accessibility Service Required"` 提示。
  2. 若系统曾开启过该服务但后台进程被系统杀死（`e()` 返回 false 且 `Settings.Secure` 内仍含本组件），界面会弹出可关闭的原生 `AlertDialog`（`"Accessibility Service Stopped"`），给出三步公开排障指引与 `"Force Stop & Reset"` 按钮，供用户按需恢复，不阻止用户关闭弹窗。
* **真实诱骗原话 / 界面文案**：

> **【主界面按需授权提示卡片文案（`res/values/strings.xml` → `accessibility_required` / `accessibility_required_desc`）】**
> * `"Accessibility Service Required"`（需要无障碍服务）
> * `"Enable FPS Meter in Accessibility so it can detect foreground games."`（请在无障碍设置中启用 FPS Meter，以便检测前台游戏。）
>
> **【服务被系统终止后的可关闭排障弹窗文案（`accessibility_malfunctioning_title` / `_dialog_msg` / `accessibility_force_stop_shizuku`）】**
> * `"Accessibility Service Stopped"`（无障碍服务已停止）
> * `"Android stopped the FPS Meter accessibility service. To fix this, we need to re-enable the accessibility service under settings. If auto-start overlay still does not work after re-enabling the accessibility service, force stopping the app can fix it.\n\nSteps:\n1. Tap \"Force Stop & Reset\" below (or force stop in App Info).\n2. Re-open FPS Meter.\n3. Tap \"Via Shizuku\" or \"Enable\" to activate it cleanly."`（Android 停止了 FPS Meter 的无障碍服务。要修复此问题，需要在设置中重新启用无障碍服务；若重新启用后自动启动悬浮窗仍不生效，强制停止应用可修复。步骤：1. 点击下方“强制停止并重置”（或在应用信息中强制停止）；2. 重新打开 FPS Meter；3. 点击“Via Shizuku”或“Enable”干净地重新激活。）
> * 按钮文案：`"Force Stop & Reset"`（强制停止并重置）

#### 阶段 3：跳转系统无障碍设置、应用详情页与 Shizuku 替代路径

* **行为序列与强迫交互**：
  1. 用户主动点击卡片中的 `"Enable / Open settings"` 按钮后，由 `tw.a()` 默认分支（及 `wc.a()` case 3）调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 打开系统无障碍服务列表。
  2. 系统设置列表展示服务名 `FPS Meter` 与真实用途说明（`Automatically activates or deactivates the FPS overlay when designated apps and games are launched or closed.`），用户自主决定是否开启，亦可直接返回取消。
  3. 若用户点击 `"App Info / Force Stop & Reset"` 类按钮，`tw.a()` case 3/4 置布尔标记后跳转 `android.settings.APPLICATION_DETAILS_SETTINGS` 应用详情页，协助用户自行处理强制停止或系统受限设置（属公开排障入口，无图文引导点右上角绕过审核的话术，无 Session 安装器）。
  4. 应用同时提供 `Via Shizuku` 代开启替代路径（依赖用户事先安装并授权 `moe.shizuku.api.permission.SHIZUKU`），并以 Toast/Snackbar 如实反馈开启成功或失败结果。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（`res/xml/accessibility_service_config.xml` → `accessibility_service_desc`）】**
> * `"Automatically activates or deactivates the FPS overlay when designated apps and games are launched or closed."`（当指定应用和游戏启动或关闭时，自动开启或关闭 FPS 悬浮窗。）
>
> **【应用信息与 Shizuku 替代开启结果反馈（`res/values/strings.xml`）】**
> * `"App Info"` / `"Force Stop & Reset"`（应用信息 / 强制停止并重置）
> * `"Accessibility service enabled successfully"` / `"Failed to start accessibility service via Shizuku"`（无障碍服务启用成功 / 通过 Shizuku 启动无障碍服务失败，`accessibility_enable_success` / `accessibility_enable_failed`）

#### 阶段 4：拒权返回反馈与安全降级

* **行为序列与强迫交互**：
  1. 用户在系统设置页未开启无障碍或拒绝后返回应用，`MainActivity.onResume` 仅触发 `FpsViewModel.i() -> e(context)` 刷新状态流，卡片继续保持未启用提示，不重跳系统设置页、无定时器拉起、无遮罩阻塞主界面。
  2. 未授权无障碍仅影响“按应用自动启停 FPS 悬浮窗”，用户仍可直接在主界面授予 `SYSTEM_ALERT_WINDOW` 后手动启动 `FpsOverlayService` 悬浮窗查看帧率，或选择 Shizuku 替代方案。
* **真实诱骗原话 / 界面文案**：本阶段返回应用时仅静默刷新卡片状态，无新增弹窗或强迫话术。

#### 阶段 5：获权后最小化动作与无防撤权边界

* **行为序列与强迫交互**：
  1. 系统绑定 `FpsAccessibilityService` 后，`onServiceConnected` 仅置 `isServiceRunning=true`。
  2. `FpsAccessibilityService.onAccessibilityEvent` 仅处理 `typeWindowStateChanged` 与 `typeWindowsChanged` 事件，解析当前前台包名并与用户配置的自动启动/录制列表比对，以此自动启停 `FpsOverlayService` 前台服务。
  3. 因 `canRetrieveWindowContent=false`，服务不读取界面文本、不注入模拟点击、不自动确认授权弹窗，也未使用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤销无障碍权限。
* **真实诱骗原话 / 界面文案**：本阶段服务仅在后台比对前台包名并启停悬浮窗，无前端诱导弹窗或拦截界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：无障碍申请全链路均以原生 Jetpack Compose 卡片与原生 `AlertDialog` 实现，无加壳、无加密载荷、无 `assets` HTML、无远端 WebView 或悬浮窗遮罩（`FpsOverlayService` 悬浮窗仅用于展示帧率数据）。
* **核心代码与资源锚点**：
  * 授权状态检测与刷新：`com.rdevzph.fpsmeter.MainActivity.onCreate` / `onResume`、`com.rdevzph.fpsmeter.viewmodel.FpsViewModel.e`（调用 `AccessibilityManager.getEnabledAccessibilityServiceList()` 与读取 `Settings.Secure.enabled_accessibility_services` 写入两个 `StateFlow`）。
  * 设置页跳转：`tw.a`（默认分支跳转 `android.settings.ACCESSIBILITY_SETTINGS`，case 3/4 置标记后跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`）与 `wc.a`（case 3 跳转 `ACCESSIBILITY_SETTINGS`）。
  * 无障碍服务最小化实现：`res/xml/accessibility_service_config.xml` 明确 `canRetrieveWindowContent="false"` 并仅订阅 `typeWindowStateChanged|typeWindowsChanged`；`com.rdevzph.fpsmeter.accessibility.FpsAccessibilityService.onAccessibilityEvent` 与 `onServiceConnected` 仅识别前台包名并控制 `FpsOverlayService`。
  * 文案资源：`res/values/strings.xml`（lines 20–39，含 `accessibility_required`、`accessibility_required_desc`、`accessibility_service_desc`、`accessibility_malfunctioning_title`、`accessibility_malfunctioning_dialog_msg`、`accessibility_app_info`、`accessibility_force_stop_shizuku`、`accessibility_enable_success`、`accessibility_enable_failed`、`accessibility_restart_success`、`accessibility_restart_failed`、`accessibility_starting`、`accessibility_restarting`、`about_feature7_desc`）。
* **无对抗与防误报鉴别特征**：服务名与桌面应用名一致，未设置 `android:isAccessibilityTool`，未使用多 `activity-alias` 或空白/同形字挤出系统警告。需注意本应用具备公开明示的 Shizuku 代开启替代路径，若检测规则将所有程序化开启无障碍的行为一律判为恶意则会引发误报。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FPS Meter v28 开源安装包分发源（F-Droid Repo）](https://f-droid.org/repo/com.rdevzph.fpsmeter_28.apk)
* **真实下载样本**：
  * 完整 SHA-256：`3fe3c7416ffa46642f52f3ab8399dce257cc8722f227211ac6028959b3c68777`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_3fe3c7416ffa4664.apk`（`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.rdevzph.fpsmeter__3fe3c7416f.apk`）
