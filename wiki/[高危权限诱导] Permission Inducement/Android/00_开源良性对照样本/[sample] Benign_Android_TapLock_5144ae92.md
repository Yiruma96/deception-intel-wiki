# [sample] [良性对照] Android TapLock（双击锁屏工具）合规无障碍引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务透明向导、有限重试与高级保护事实说明，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · F-Droid / GitHub 开源应用生态（`modelorona/TapLock`）· 本地良性对照基准样本（同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称与开源身份：`TapLock`（F-Droid 开源项目 `modelorona/TapLock`）
  * 包名：`com.ah.taplock`
  * 无障碍服务：`com.ah.taplock.TapLockAccessibilityService`（系统无障碍列表沿用应用名 `TapLock`，声明 `android:isAccessibilityTool="true"`）
  * 静态能力与权限：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`（配置解析态，Manifest 声明 `android:isAccessibilityTool="true"`）、全局通配监听（事件集合 `typeWindowContentChanged|typeWindowStateChanged|typeWindowsChanged`）；共现权限 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ADVANCED_PROTECTION_MODE`
  * SHA-256：`5144ae922af78bfa8b80721723c9abc72125c837d4dc4fe94c669b82f655d2e9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-锁屏与悬浮组件辅助_5144ae922af78bfa.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首次启动欢迎向导（可显式跳过）

* **行为序列与强迫交互**：
  1. 首次启动且未完成引导（`has_completed_onboarding=false`）时，`com.ah.taplock.MainActivity` 的 `onCreate()` 展示原生 Jetpack Compose 引导向导首屏（`Welcome → Enable Accessibility → Add Widget → Done`）。
  2. 首屏简要说明双击立即锁屏的功能定位，提供 `Next` 继续按钮的同时**直接提供显式 `Skip` 按钮**，用户可一键跳过整个引导流程，不强制进入授权步骤。
* **真实诱骗原话 / 界面文案**：

> **【原生 Compose 引导向导首屏（`onboarding_welcome_*`）】**
> * `"Welcome to TapLock / Lock your screen instantly with a double-tap. Let's get you set up in a few quick steps. / Next / Skip"`（欢迎使用 TapLock / 双击即可立即锁屏，我们分几步快速完成设置。/ 下一步 / 跳过）

#### 阶段 2：无障碍权限用途透明说明与快捷磁贴按需触发

* **行为序列与强迫交互**：
  1. 用户点击 `Next` 进入向导第二页（`Enable Accessibility`），原生页面明确告知需要无障碍服务以识别双击并锁屏，且不会收集其他任何数据；页面同时提供 `Open Settings` 与 `Skip / Not now` 放弃出口。
  2. 若用户跳过向导，后续仅在用户主动点击快捷设置磁贴（`com.ah.taplock.TapLockTileService.onClick`）或开启依赖无障碍的悬浮按钮/点击区开关时，才在通知/状态提示中按需提醒开启无障碍服务。
  3. 首页 `About` 区域主动附带隐私免责声明与 GitHub 开源仓库链接，供用户核验代码透明性。
* **真实诱骗原话 / 界面文案**：

> **【引导向导无障碍说明页（`onboarding_accessibility_*`）】**
> * `"Enable Accessibility / TapLock needs the accessibility service to detect double-taps and lock your screen. No other data is collected. / Open Settings / Skip / Not now"`（开启无障碍 / TapLock 需要无障碍服务来识别双击并锁定屏幕，不会收集其他任何数据。/ 打开设置 / 跳过 / 暂不）
>
> **【权限说明与首页隐私声明（`accessibility_permission_description` / `home_screen_disclaimer`）】**
> * `"TapLock needs accessibility services to detect double taps and lock the screen. TapLock does not collect any other data or interaction that you have with your device."`（TapLock 需要无障碍服务来识别双击并锁定屏幕。TapLock 不会收集你与设备之间的任何其他数据或交互。）
> * `"This app collects no personal information and does not access your data. For transparency, the source code is available via the link below:"`（本应用不收集任何个人信息，也不访问你的数据。为透明起见，源代码可通过下方链接获取：）
>
> **【快捷磁贴/功能触发提示（`accessibility_service` / `accessibility_required_hint`）】**
> * `"Accessibility Service / Enable accessibility service to use these features"`（无障碍服务 / 开启无障碍服务以使用这些功能）

![阶段 2 实景（同序列良性对照参照 · 开源工具 SuperFreezZ 8 帧真机 UTG）：展示同类开源工具通过多步说明页按需进入功能设置并弹出透明无障碍说明对话框（含 CANCEL / ENABLE 退出通道），全程无遮罩与强制重跳](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置与有限次重试控制

* **行为序列与强迫交互**：
  1. 用户点击 `Open Settings` 后，协程体 `g7.a()` 判断状态未开启（`ur0.g() == 1`）并直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`（`fg0.a()` `case 2` 为等价路径），跳转至系统原生无障碍列表。
  2. 系统列表中服务条目显示为 `TapLock`，描述为 `"The TapLock accessibility service is necessary to be able to power off the screen."`；应用不叠加任何遮罩或自绘高仿开关页，也未包含 `ACTION_APPLICATION_DETAILS_SETTINGS` 受限设置解锁教学。
  3. 若设备开启了 Android 高级保护（通过 `QUERY_ADVANCED_PROTECTION_MODE` 检测），应用在 `MainActivity` 展示静态事实性说明卡片（`Advanced Protection is on`），解释第三方无障碍服务会被拦截的原因，并提供可选 `Open Security settings` 按钮，无恐吓措辞或强制跳转。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`accessibility_service_description`）】**
> * `"The TapLock accessibility service is necessary to be able to power off the screen."`（TapLock 无障碍服务是关闭屏幕所必需的。）
>
> **【Android 高级保护静态说明卡（`advanced_protection_*`）】**
> * `"Advanced Protection is on / This device has Android's Advanced Protection turned on, which blocks all third-party accessibility services. TapLock relies on an accessibility service to lock the screen, so it can't work while Advanced Protection is enabled. To use TapLock, turn off Advanced Protection in Settings > Security & privacy. / Open Security settings"`（已开启高级保护 / 本机开启了 Android 高级保护，它会拦截所有第三方无障碍服务。TapLock 依赖无障碍服务锁屏，因此在高级保护开启时无法工作。若要使用 TapLock，请在 设置 > 安全与隐私 中关闭高级保护。/ 打开安全设置）
>
> **【小组件后台稳定性说明（`battery_optimization_description`）】**
> * `"If the widget stops working after a while, try disabling battery optimization for this app. This allows the accessibility service to run more reliably in the background."`（如果小组件过一段时间失效，请尝试为本应用关闭电池优化，这能让无障碍服务在后台更稳定运行。）

#### 阶段 4：拒权有上限重试停止与获权后纯锁屏执行

* **行为序列与强迫交互**：
  1. **拒权反馈与重试上限**：从系统设置返回后，`onAccessibilityServicesStateChanged` / `onChange` 回调触发 `fg0.a()` 回读状态；若未开启，界面仅显示静态提示 `"Accessibility permission required"`，用户可选择返回或跳过。`g7.a()` 通过 `ur0.g() < 3` 限制自动重试计数，**最多重试 3 次后即写入 `has_seen_info` 停止引导**，无定时器周期拉起或 `onResume` 死循环重跳；未开启时仅依赖无障碍的锁屏触发不可用，设置页、快捷磁贴与说明页面仍正常可用。
  2. **获权后正常引导与动作**：若开启无障碍，向导继续进入 `Add the Widget` 与 `You're All Set!` 完成页，提示手动添加桌面小组件。`TapLockAccessibilityService.u()` 内仅执行 `performGlobalAction(8)`（`GLOBAL_ACTION_LOCK_SCREEN`）与计数落盘，`onAccessibilityEvent()` 仅过滤 `com.android.systemui` 与前台包名用于双击判定，无信息窃取、无自点击授权、无撤权阻断。
* **真实诱骗原话 / 界面文案**：

> **【拒权状态提示与完成页文案（`accessibility_permission_required` / `onboarding_widget_*` / `onboarding_done_*`）】**
> * `"Accessibility permission required / Enable accessibility service to use these features"`（需要无障碍权限 / 开启无障碍服务以使用这些功能）
> * `"Add the Widget / Go to your home screen, long-press on empty space, and add the TapLock widget. Double-tap it to lock! | You're All Set! / TapLock is ready to use. You can customise settings any time from this screen."`（添加小组件 / 回到桌面长按空白处添加 TapLock 小组件，双击即可锁屏！｜一切就绪！/ TapLock 已可使用，随时可在本页调整设置。）

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：无障碍服务类、Intent 跳转、拒权重试计数器与全部引导页字符串资源均在 `classes.dex` 与 `res/` 中明文可读；无加壳、无加密载荷、无 WebView 与远端 HTML。`MainActivity` 采用 Jetpack Compose（`mo1.d` / `uk`）渲染界面并绑定字符串资源 ID。
* **关键组件与配置锚点**：
  * `com.ah.taplock.MainActivity.onCreate`、`com.ah.taplock.TapLockTileService.onClick`
  * `g7.a`（`ur0.g()` / `ur0.h()` 限制重试次数 `< 3` 后写入 `has_seen_info`）、`fg0.a`（`ih0.onAccessibilityServicesStateChanged` 回调刷新分支）
  * `com.ah.taplock.TapLockAccessibilityService.onAccessibilityEvent` / `u()`（仅执行 `performGlobalAction(8)` 即 `GLOBAL_ACTION_LOCK_SCREEN`）
  * `res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`onboarding_welcome_*`、`onboarding_accessibility_*`、`onboarding_widget_*`、`onboarding_done_*`、`accessibility_service_description`、`advanced_protection_*`）
* **身份一致性与安全边界**：桌面名、服务名与 `android:description` 三方一致，未发现空白/换行挤出系统警告、同形字或 `activity-alias` 伪装；全包未调用 `ACTION_APPLICATION_DETAILS_SETTINGS`，电池优化跳转失败时降级至 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.ah.taplock_23.apk）](https://f-droid.org/repo/com.ah.taplock_23.apk)
  * [TapLock GitHub 开源仓库（modelorona/TapLock）](https://github.com/modelorona/TapLock)
* **真实下载样本**：
  * SHA-256：`5144ae922af78bfa8b80721723c9abc72125c837d4dc4fe94c669b82f655d2e9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-锁屏与悬浮组件辅助_5144ae922af78bfa.apk`
