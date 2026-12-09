# [sample] [良性对照] Android Taskbar（桌面任务栏辅助工具）合规无障碍按需引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务功能按需弹窗、显式取消降级与可选 ADB 授权说明，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源应用生态 · 本地良性对照基准样本（同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称与开源身份：`Taskbar`（开源桌面任务栏与多窗口辅助工具）
  * 包名：`com.farmerbb.taskbar`
  * 无障碍服务：`com.farmerbb.taskbar.service.PowerMenuService`（系统无障碍列表摘要 `Allows Taskbar to perform button press actions`）
  * 静态能力与权限：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`、全局通配监听；共现高危权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * SHA-256：`58dc239cef19f05b527335e7b723dd3dfd1d8bb651a50ecc0f52402796e509d9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_58dc239cef19f05b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规业务触发与启用状态检测（冷启动不强拉）

* **行为序列与强迫交互**：
  1. 应用冷启动进入桌面任务栏、应用抽屉与多窗口主业务时，**不主动拉起任何无障碍引导**，常规功能全程无需无障碍权限即可运行。
  2. 仅当用户主动点击电源菜单、返回/主页/最近任务或通知托盘等依赖系统按键模拟的功能时（由 `ContextMenuActivity.onPreferenceClick`、`c0.w0.W0`、`TouchAbsorberActivity.f` 等触发），后台静态工具类 `com.farmerbb.taskbar.util.g0#n2` 先调用 `q2()` 启用 `PowerMenuService` 组件，再通过 `g0#Q0` 读取 `Settings.Secure.enabled_accessibility_services` 检查服务是否已开启。
  3. 若服务未开启且应用未获 `WRITE_SECURE_SETTINGS` 权限（`N0() == false`），`g0.T1 → g0.U1` 处理悬浮窗前提后调用 `g0.I1`（携带 `extra: "accessibility"=true`、`FLAG_ACTIVITY_NEW_TASK | CLEAR_TASK`）拉起授权说明容器 `DummyActivity`。
* **真实诱骗原话 / 界面文案**：本阶段为后台功能入口判定，无前端弹窗文案。

#### 阶段 2：原生 AlertDialog 透明用途声明与可取消入口

* **行为序列与强迫交互**：
  1. `com.farmerbb.taskbar.activity.DummyActivity`（采用近乎空白的 `Taskbar.Incognito` 透明主题，`excludeFromRecents`，仅设置空 `View` 占位）在 `onResume()` 命中 `hasExtra("accessibility")` 后，弹出原生 `AlertDialog`。
  2. 弹窗直接复用系统无障碍说明全文，诚实告知激活无障碍仅用于执行返回、主页、最近任务、电源键及展示通知栏，且**明确承诺“不作其他任何用途”**。
  3. 尽管弹窗创建时调用了 `setCancelable(false)`（防止误触外部空白区域关闭），但底部同时提供显式 `Cancel` 与 `Activate` 两个按钮，用户可随时点击 `Cancel` 取消授权并正常退回原任务流，不存在单向强制通道。
* **真实诱骗原话 / 界面文案**：

> **【原生权限说明弹窗（`DummyActivity#onResume` / `strings.xml`）】**
> * `"Permission needed / Taskbar needs to be activated as an accessibility service in order to perform button press actions such as back, home, recents, and power, as well as displaying the notification tray.\n\nThis permission is used only to perform button press actions, and for no other purpose. / Cancel / Activate"`（需要权限 / Taskbar 需要被激活为无障碍服务，才能执行返回、主页、最近任务、电源等按键动作，以及显示通知栏。该权限仅用于执行按键动作，不作其他任何用途。/ 取消 / 激活）

![阶段 2 实景（同序列良性对照参照 · 开源工具 SuperFreezZ 8 帧真机 UTG）：展示同类开源工具在进入主界面后仅于用户启用自动功能时弹出透明无障碍说明对话框（含 CANCEL 与 ENABLE），全程无遮罩与强制循环](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置与可选 ADB 提权说明

* **行为序列与强迫交互**：
  1. 用户点击 `Activate` 后，`DummyActivity.f()` 校验动画偏好并直接发起标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转系统无障碍列表，其中展示条目 `Taskbar`（摘要 `Allows Taskbar to perform button press actions`）。
  2. 全包未叠加任何悬浮窗引导遮罩，无高仿系统开关页，也未包含 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或 Android 13+“允许受限设置”解锁教学。
  3. 此外，若用户在设置中主动点击可选偏好项 `Enable additional settings`（`Y.l.onPreferenceClick`），应用会打开 `EnableAdditionalSettingsActivity`（`Taskbar.Dialog` 主题），公开说明用户可自行在电脑端通过 `adb shell pm grant` 授予 `WRITE_SECURE_SETTINGS` 权限，以优化外接显示器桌面模式体验；未授予该权限时一律回退至上述弹窗手动授权流程。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务摘要与描述（`tb_accessibility_service.xml`）】**
> * `"Allows Taskbar to perform button press actions"`（允许 Taskbar 执行按键动作）
> * `"Taskbar needs to be activated as an accessibility service in order to perform button press actions such as back, home, recents, and power, as well as displaying the notification tray.\n\nThis permission is used only to perform button press actions, and for no other purpose."`（Taskbar 需要被激活为无障碍服务，才能执行返回、主页、最近任务、电源等按键动作，以及显示通知栏。该权限仅用于执行按键动作，不作其他任何用途。）
>
> **【可选 ADB 提权说明页（`EnableAdditionalSettingsActivity`）】**
> * `"Taskbar can optionally use elevated permissions to improve your desktop mode experience. These permissions are granted by running an adb shell command. … adb shell pm grant %1$s %2$s"`（Taskbar 可选择性地使用提权来改善桌面模式体验。这些权限需通过运行 adb shell 命令授予。…… `adb shell pm grant <包名> android.permission.WRITE_SECURE_SETTINGS`）

#### 阶段 4：拒权安全降级与获权后广播按键执行

* **行为序列与强迫交互**：
  1. **拒权安全降级**：点击 `Cancel` 后，`DummyActivity.w` 关闭弹窗并结束容器页面；从系统设置页未授权返回后，应用**不发生 `onResume` 死循环重跳或定时器反复拉起**，仅当用户再次点击依赖按键模拟的功能项时才重新触发提示（并通过 `SharedPreferences` 中的 `disable_animations` 与延时策略避免高频弹窗）。未开启无障碍时，任务栏、应用抽屉、多窗口等核心功能均不受影响。
  2. **获权后正常动作**：用户在系统页启用无障碍后，`g0.Q0()` 检测到服务已就绪，`n2()` 即直接发送 `Intent("com.farmerbb.taskbar.ACCESSIBILITY_ACTION")` 交由 `PowerMenuService` 执行返回/主页/最近任务/电源或通知托盘展示动作；`PowerMenuService` 不监听系统设置页、不自点击确认，也不阻断用户撤权。
* **真实诱骗原话 / 界面文案**：本阶段无无障碍引导或催促挽留文案。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：全包无加壳、无加密载荷、无远端或本地 HTML 页面、无 WebView，亦无用于无障碍引导的悬浮窗遮罩代码；弹窗文案与跳转 Intent 均静态明文位于 `strings.xml` 与 `DummyActivity` 中。
* **关键组件与配置锚点**：
  * `com.farmerbb.taskbar.util.g0#n2` / `#Q0` / `#q2` / `#T1` / `#U1` / `#I1` / `#H1`
  * `com.farmerbb.taskbar.activity.DummyActivity#onResume` / `#f` / `#w`
  * `com.farmerbb.taskbar.activity.EnableAdditionalSettingsActivity#u0`
  * `com.farmerbb.taskbar.service.PowerMenuService`
  * `res/xml/tb_accessibility_service.xml`、`res/values/strings.xml`（`tb_accessibility_service_description`、`tb_accessibility_service_summary`、`tb_permission_dialog_title`、`tb_enable_accessibility`、`tb_action_cancel`、`tb_action_activate`、`tb_enable_additional_settings_message_1`、`tb_adb_shell_command`）
* **特殊工程实现与透明性边界**：
  * **空白宿主窗口与 `setCancelable(false)`**：`DummyActivity` 仅作为弹窗载体采用 `Incognito` 主题与空 `View`，配合保留显式 `Cancel` 按钮的 `AlertDialog` 展示授权说明，属轻量弹窗路由设计，而非遮罩阻断。
  * **`enabled_accessibility_services` 直写机制**：`g0.n2()` 与 `g0.H1()` 在检测到 `N0() == true`（即用户主动通过 `adb shell pm grant ... android.permission.WRITE_SECURE_SETTINGS` 授予权限）时才会写入 `enabled_accessibility_services` 自动启用自身；无该权限时严格退回系统设置手工开启。
  * **常规 `activity-alias`**：Manifest 中仅存在一个 `com.farmerbb.taskbar.MainActivity → com.farmerbb.taskbar.activity.MainActivity` 的常规别名用于暴露桌面入口，无多别名伪装或 `isAccessibilityTool` 伪造。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.farmerbb.taskbar_208.apk）](https://f-droid.org/repo/com.farmerbb.taskbar_208.apk)
* **真实下载样本**：
  * SHA-256：`58dc239cef19f05b527335e7b723dd3dfd1d8bb651a50ecc0f52402796e509d9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_58dc239cef19f05b.apk`
