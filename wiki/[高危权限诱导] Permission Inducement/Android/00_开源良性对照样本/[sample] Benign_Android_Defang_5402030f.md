# [sample] [良性对照] Android Defang（极简桌面与双击锁屏）合规无障碍引导与深链定位实证

* **攻击类型**：高危权限诱导（Android 无障碍服务）— 良性防误报对照样本（五页透明引导 + `:settings:fragment_args_key` 系统深链定位 + 60 秒冷却有限提示，含受权前按需门控）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（良性对照基准池，同品类实样 1 个）
* **涉事软件与样本**：
  * **应用名称 / 桌面显示名 / 无障碍服务标签**：`Defang`（桌面显示名 `Defang`，系统无障碍列表服务名 `Defang launcher`；F-Droid 开源数字自律启动器，无第三方品牌冒用）
  * **应用包名**：`com.defang.launcher`
  * **无障碍服务类名**：`com.defang.launcher.service.accessibility.DefangAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`（全局通配，未限定 `packageNames`）；共现权限 `CAMERA`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`5402030fddc9ba50f547bc52d28b3a8dd6f00797f87aca80b1fc7d5c1f47b8ca`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_5402030fddc9ba50.apk`（本地落盘文件：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.defang.launcher__5402030fdd.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

> 注：本篇为开源良性防误报对照样本，以下按“首次五页引导与设置页权限卡片 → 按需条件门控与系统深链跳转 → 60 秒冷却反馈与特权自开启边界 → 获权后暂停屏与撤权友好设计”四阶段还原其实际端侧交互链路；引用块内均为该应用及系统界面实际呈现的原文文案。

#### 阶段 1：首次五页引导与原生设置页权限卡片

* **行为序列与交互流转**：
  1. 首次启动进入 Jetpack Compose 五页引导 `com.defang.launcher.ui.onboarding.OnboardingActivity`（后续亦可从设置页 `"Read the intro again"` 重看），向用户说明该工具仅是“减速带而非封锁墙”（用户仍可打开目标应用、覆盖计时器），本阶段不强迫索取任何权限，且右上角提供 `"Skip"` 跳过按钮。
  2. 在 `com.defang.launcher.ui.settings.SettingsActivity` 中，无障碍权限与悬浮窗（`Draw over other apps`）、使用情况访问（`Usage stats`）、三星电池优化（`Battery optimisation`）以标准原生 Compose 卡片形式并列呈现；点击无障碍权限卡片（`SettingsActivity$onCreate$1$1.invoke$lambda$77$lambda$76`）才触发跳转，不点击则停留原页。
  3. 无障碍说明正文明确声明只读取前台应用包名与浏览器地址栏中的 URL 以识别受管应用和成人域名，从不读取页面内容、消息或用户输入的任何内容。
* **界面文案**：

> **【`OnboardingActivity` 首次引导文案（`res/values/strings.xml` `onboarding_1_heading` / `onboarding_1_body` / `onboarding_skip`）】**
> * 标题：`"This is a speed bump. Not a wall."`（这是一道减速带，不是一堵墙。）
> * 正文：`"Some apps will block your phone completely. Some will go full grayscale through developer settings. This is not that. You can still open Instagram. You can still override the timer. Nothing here is impossible to bypass."`（有些应用会彻底封锁你的手机，有些会通过开发者设置进入全屏灰阶。本应用不是那样。你仍然可以打开 Instagram，仍然可以覆盖计时器。这里没有任何东西是无法绕过的。）
> * 按钮：`"Skip"` / `"Continue to setup →"`（跳过 / 继续设置 →）
>
> **【`SettingsActivity` 权限卡片文案（`res/values/strings.xml` `perm_accessibility_*` / `perm_overlay_*` / `perm_battery_body`）】**
> * 无障碍卡片标题：`"Accessibility permission"`（无障碍权限）
> * 无障碍卡片正文：`"Defang needs to know when a watched app opens, and reads the browser's address bar to recognise adult domains. It never reads page content, messages, or anything you type — only the foreground app and the URL in the address field."`（Defang 需要知道受管应用何时打开，并读取浏览器地址栏以识别成人域名。它从不读取页面内容、消息或你输入的任何内容——只读取前台应用与地址栏中的 URL。）
> * 无障碍卡片按钮：`"Open accessibility settings"`（打开无障碍设置）
> * 悬浮窗卡片：`"Draw over other apps"` / `"Defang needs this to show the pause screen before watched apps open. Without it, the core feature doesn't work."`（在其他应用上层显示 / Defang 需要它在受管应用打开前显示暂停屏。没有它，核心功能无法工作。）
> * 电池优化卡片：`"Samsung's battery management can kill background services, which would stop the session timer working. Tap to exclude Defang from battery optimisation."`（三星的电池管理会杀掉后台服务，导致会话计时器失效。点击将 Defang 排除出电池优化。）

![阶段 1 实景（本机真机 UTG 8 步实测流转图，SHA-256 前缀 `5402030fddc9`）：展示 OnboardingActivity「This is a speed bump. Not a wall.」「Let's set it up. Two minutes.」引导页 → SettingsActivity 常规配置列表 → Watched websites 受控网站配置页，未配置受管名单前未弹窗强拉无障碍权限](../../../assets/samples/android/5402030fddc9_utg_storyboard.png)

#### 阶段 2：按需条件门控与系统深链定位跳转

* **行为序列与交互流转**：
  1. 主桌面 `com.defang.launcher.ui.launcher.LauncherActivity`（`HOME`/`LAUNCHER`，`singleTask`）在 `onResume` 协程（`LauncherActivity$onResume$1.invokeSuspend`）中调用 `GatePermissionPolicy.needsGatePermissions()`。**仅当**用户已实际配置了受管应用（`hasWatched()`）、已启用规则（`hasEnabled()`）或开启内置成人站点列表（`builtinAdultListEnabled`）时，才触发权限检查；未配置时完全不打扰用户。
  2. 若满足条件且 `!Settings.canDrawOverlays()` 且 `overlayPrompted==false`，先跳转系统悬浮窗权限页 `android.settings.action.MANAGE_OVERLAY_PERMISSION?package=com.defang.launcher`，并将 `overlayPrompted` 置为 `true`（每进程至多提示一次）。
  3. 随后 `AccessibilityServiceHelper.ensureEnabled()` 在服务未运行且未开启时调用 `openAccessibilitySettings()`：发起 `android.settings.ACCESSIBILITY_SETTINGS`，并在 extras 中携带 `:settings:fragment_args_key`（值为 `DefangAccessibilityService` 的 `ComponentName` 扁平串），在系统支持时直接定位并高亮自家服务项 `"Defang launcher"`。
  4. 系统无障碍列表内使用原生 `android:description` 如实陈述前台应用检测与地址栏读取用途，并承诺不记录、不存储或传输浏览历史。应用侧无半透明遮罩、无高仿系统设置页，亦无 Android 13+ 受限设置（`⋮ → Allow restricted settings`）教唆。
* **界面文案**：

> **【系统无障碍服务列表项说明（`AndroidManifest.xml` `<service android:name=".service.accessibility.DefangAccessibilityService">` `android:description`）】**
> * 服务名（`android:label=@string/accessibility_service_label`）：`"Defang launcher"`
> * 服务说明：`"Detects which app is in the foreground and reads the URL bar in your browser so Defang can show a pause screen before watched apps or adult websites open. Defang does not log, store, or transmit your browsing history."`（检测哪个应用位于前台，并读取浏览器地址栏，以便 Defang 在受管应用或成人网站打开前显示暂停屏。Defang 不会记录、存储或传输你的浏览历史。）

#### 阶段 3：60 秒冷却有限重跳与受限静态自开启路径

* **行为序列与交互流转**：
  1. **有限冷却重跳（非死循环）**：每次从设置页返回或 `ensureEnabled()` 执行后，`AccessibilityServiceHelper.verifyRebindLanded()` 延迟 `1500ms` 检查 `DefangAccessibilityService.Companion.isRunning()`；若服务仍未运行且距上次自动提示时间间隔 `>= 60000ms`（`AUTO_PROMPT_COOLDOWN_MS = 60000`），才再次调用 `openAccessibilitySettings()`。不存在无冷却高频死循环或定时器强拉，用户返回桌面仍可直接正常使用。
  2. **特权条件静默开启分支**：代码内包含 `AccessibilityServiceHelper.tryEnableSelf()`，仅当应用自身已通过用户 ADB 或特权方式提前获得 `WRITE_SECURE_SETTINGS` 权限（`checkSelfPermission == 0`，普通安装流程无法获得）时，才直接写入 `Settings.Secure` 的 `enabled_accessibility_services` 并弹出 `"Accessibility service enabled"` Toast；普通安装下该分支直接失败并回退至标准系统设置页。
* **界面文案**：

> **【原生 Toast 状态提示（`res/values/strings.xml` `accessibility_already_on` / `accessibility_now_on`）】**
> * `"Already enabled — you can turn it off here"`（已启用——你可以在这里关闭它）
> * `"Accessibility service enabled"`（无障碍服务已启用）

#### 阶段 4：获权后暂停屏干预与撤权友好边界

* **行为序列与交互流转**：
  1. **获权后正常功能运行**：系统绑定 `DefangAccessibilityService` 后，`onServiceConnected()` 置 `isRunning=true`、注册屏幕开关/NFC/QR 接收器并启动前台应用轮询协程；`onAccessibilityEvent` 仅处理窗口状态变化、浏览器地址栏文本变化（事件类型 `2048`）及自家 `LauncherActivity` 事件，配合 `OverlayManager` 在受管应用启动前弹出温和“暂停屏”（提问 `"Why do you need more time?"`）。
  2. **撤权友好且无对抗**：源码未见 `performGlobalAction`（包括 `GLOBAL_ACTION_BACK`/`HOME`）调用，未见监听设置页阻止撤权或自点确认逻辑；`onInterrupt()` 反而主动调用 `dismissAll()` 并清空待处理闸门，设置页点击已开启卡片亦通过 Toast 明示 `"Already enabled — you can turn it off here"` 告知关闭路径。
* **界面文案**：

> **【暂停屏交互提示（应用内界面资源）】**
> * `"I need more time"` / `"Why do you need more time?"`（我需要更多时间 / 你为什么需要更多时间？）

---

### 真实样本静态逆向与代码对抗特征

* **反编译与静态可见性**：`AndroidManifest.xml`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及 DEX 代码均为明文静态可见（仅存在 R8 常规标识符缩短如 `a`/`b`/`e3`），无加壳、无 AES 加密资源、无二阶段载荷、无远端 HTML 或 WebView 参与。
* **关键代码与资源锚点**：
  * 冷启动按需门控：`com.defang.launcher.ui.launcher.LauncherActivity$onResume$1#invokeSuspend` → `com.defang.launcher.util.GatePermissionPolicy#needsGatePermissions`。
  * 设置页卡片入口：`com.defang.launcher.ui.settings.SettingsActivity$onCreate$1$1#invoke$lambda$77$lambda$76` 与 `ComposableSingletons$SettingsActivityKt$lambda-58$1#invoke`。
  * 深链跳转与冷却机制：`com.defang.launcher.util.AccessibilityServiceHelper#ensureEnabled` / `#openAccessibilitySettings`（携带 `:settings:fragment_args_key`） / `#verifyRebindLanded$lambda$7`（`AUTO_PROMPT_COOLDOWN_MS = 60000`）/ `#tryEnableSelf`（受 `WRITE_SECURE_SETTINGS` 限制）。
  * 服务声明与事件边界：`com.defang.launcher.service.accessibility.DefangAccessibilityService#onServiceConnected` / `#onAccessibilityEvent`；`res/xml/accessibility_service_config.xml` 未声明 `android:isAccessibilityTool`，服务标签 `@string/accessibility_service_label`（`Defang launcher`）与桌面名一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 开源安装包：com.defang.launcher_26.apk](https://f-droid.org/repo/com.defang.launcher_26.apk)
* **真实下载样本**：
  * SHA-256：`5402030fddc9ba50f547bc52d28b3a8dd6f00797f87aca80b1fc7d5c1f47b8ca`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_5402030fddc9ba50.apk`
  * 原本地良性样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.defang.launcher__5402030fdd.apk`
