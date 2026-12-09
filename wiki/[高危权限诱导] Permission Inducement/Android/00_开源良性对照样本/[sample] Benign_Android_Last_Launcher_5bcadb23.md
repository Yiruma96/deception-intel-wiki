# [sample] [良性对照] Android Last Launcher（极简桌面与双击锁屏）合规无障碍按需引导与单一锁屏动作实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍权限按需引导（极简桌面与双击锁屏品类防误报基准）
* **活跃时间与地区**：2025–2026 · F-Droid 开源生态 · 单包静态反编译与良性对照实测样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`Last Launcher` · `nl.bw20.last_launcher`（桌面显示名、设置页说明与系统无障碍列表服务名三方如实一致，无伪装）
  * **无障碍服务类名**：`nl.bw20.last_launcher.LockAccessibilityService`
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、未限定 `packageNames`；`android:description` 为 `"Allows Last Launcher to lock the screen on double tap."`
  * **共现高危权限**：`QUERY_ALL_PACKAGES`（无 `SYSTEM_ALERT_WINDOW` 悬浮窗权限）
  * **样本 SHA-256**：`5bcadb23383c09896d2e3e2db272491329ce57a7d323ea1877cc3f8a7b4e7cf1`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_5bcadb23383c0989.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面与双击手势提示（无权限强拉）

* **行为序列与强迫交互**：
  1. 用户点击桌面图标或通过 `HOME` Intent 启动 `nl.bw20.last_launcher.MainActivity`（由 Flutter 引擎承载，`AndroidManifest.xml` 中注册 `LAUNCHER + HOME` intent-filter）。
  2. 应用冷启动后直接渲染极简文本桌面（`libapp.so` 内 `package:last_launcher/main.dart`），全程不弹出任何无障碍权限窗口、不叠放引导遮罩、不打断用户常规浏览与启动应用操作。
  3. 仅当用户在桌面手势层（`features/home/shell_gestures.dart`）触及「双击休眠」相关手势提示（`shared/data/hints.dart`）时，仅展示常规功能提示；未开启无障碍服务时仅该手势不可用，不阻塞其他桌面功能。
* **真实诱骗原话 / 界面文案**：

> **【桌面手势层（hints.dart）常规功能提示文案】**
> * `"Double tap to sleep"`（双击休眠）
> * 「双击休眠」

#### 阶段 2：用户主动进入设置页查看透明用途说明

* **行为序列与强迫交互**：
  1. 用户自主导航进入应用内设置页面 `SettingsScreen`（`features/settings/screens/settings_screen.dart`），主动点击「`Turn on accessibility service`」开关/条目。
  2. 设置页面以清晰明文（内置英文与中文多语言本地化字符串）说明开启无障碍服务的唯一用途为「在双击时锁定屏幕，不做任何其他事情」，并预先告知用户即将被跳转至系统设置中手动开启；页面无倒计时、无强制遮罩，用户可随时点击返回键放弃。
* **真实诱骗原话 / 界面文案**：

> **【设置页（SettingsScreen）无障碍开关项与透明说明文案】**
> * `"Turn on accessibility service"`（开启无障碍服务）
> * `"This uses the AccessibilityService API to lock the screen when you double-tap. It does nothing else. You will be redirected to system settings to turn it on."`（这会使用 AccessibilityService API，在你双击时锁定屏幕，不做任何其他事情。你将被带到系统设置中开启它。）
> * 「这会使用 AccessibilityService API，在你双击时锁定屏幕，不做任何其他事情。你将被带到系统设置中开启它。」

![阶段 2 实景（良性同序列对照参照 · 开源工具 SuperFreezZ 8 步真机 UTG）：展示同类开源合规工具的按需透明引导序列——正常进入欢迎页与主界面且全程不强迫跳设置，仅在用户主动选择自动冻结等子功能时弹出透明用途说明对话框并保留 CANCEL 取消通道](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：按需跳转系统原生无障碍设置与服务说明核验

* **行为序列与强迫交互**：
  1. 当且仅当用户点击设置页中的 `Turn on accessibility service` 触发 Flutter MethodChannel 方法 `openAccessibilitySettings`，且 Java 侧检查 `LockAccessibilityService.e == null`（服务尚未启用）时，`W0.c#h`（分支 `L7c5/L7cf`）才执行 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并调用 `startActivity`。
  2. 应用直接拉起系统原生无障碍服务列表页，应用自身不自绘任何仿冒设置页、不使用 WebView 教学页、不叠加半透明引导悬浮窗；列表项显示应用真实名称 `Last Launcher` 与来自 `res/xml/accessibility_service_config.xml` 的 `android:description` 说明文本。
  3. 代码虽存在 `openOwnAppInfo` 分支调用 `android.settings.APPLICATION_DETAILS_SETTINGS`，但仅用于查看自身应用详情，不存在诱导用户点击右上角菜单开启 Android 13+「受限设置」的教学文案或流程。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（res/values/strings.xml#accessibility_service_description）】**
> * `"Allows Last Launcher to lock the screen on double tap."`（允许 Last Launcher 在双击时锁定屏幕。）

#### 阶段 4：拒权返回静态提示与获权后单一锁屏行为

* **行为序列与强迫交互**：
  1. **拒权或返回行为**：若用户在系统无障碍页未开启开关即返回应用，设置页通过 `isAccessibilityServiceEnabled` 校验状态为 `false`，仅在原设置列表项下显示一条静态未启用提示文本；无 `onResume` 死循环重跳、无 `Timer` 轮询拉起、无不可取消弹窗，应用抽屉、搜索、隐藏应用及任务模块等主功能完全不受影响。
  2. **获权后行为边界**：用户在系统页开启后，系统绑定 `LockAccessibilityService`，`onServiceConnected()` 仅将静态引用 `e = this` 保存下来；`onAccessibilityEvent()` 与 `onInterrupt()` 均为空实现。此后仅当用户双击桌面时，经 MethodChannel `lockScreen` 触发 `W0.c#h`（分支 `L23a/L244`）调用 `performGlobalAction(8)`（即 `GLOBAL_ACTION_LOCK_SCREEN`，要求 SDK ≥ 28）执行熄屏锁屏；不读取窗口内容、不注入点击、不监听设置页，也不使用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户关闭服务。
* **真实诱骗原话 / 界面文案**：

> **【未启用状态静态提示文案（libapp.so Flutter l10n 字符串表）】**
> * `"Requires accessibility service enabled in system settings"`（需要在系统设置中启用无障碍服务）
> * 「需要在系统设置中启用无障碍服务」

---

### 真实样本静态逆向与代码对抗特征

* **混合架构静态可见性**：无加壳、无加密载荷、无远端 HTML（`assets/flutter_assets` 中仅含字体、shader 与 `NOTICES`）。引导文案以 UTF-8 与 UTF-16LE 双份明文存放于 `lib/x86_64/libapp.so` 的 Flutter AOT l10n 字符串表及 `res/values/strings.xml`；通道分发与系统跳转逻辑在 Java 侧 `W0.c#h` 完整暴露。（注：APK 仅打包 `x86_64` 架构 `libapp.so`，未含 `arm64` 库，不影响字符串与通道逻辑还原。）
* **无障碍服务配置最小化（`res/xml/accessibility_service_config.xml`）**：
  * 显式声明 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`（不伪造无障碍工具身份）。
  * `android:description` 引用 `res/values/strings.xml#accessibility_service_description`（`"Allows Last Launcher to lock the screen on double tap."`）。
* **关键代码与资源锚点**：
  * 主入口与设置 UI：`nl.bw20.last_launcher.MainActivity`、`package:last_launcher/features/settings/screens/settings_screen.dart`、`package:last_launcher/features/home/shell_gestures.dart`、`package:last_launcher/shared/data/hints.dart`
  * MethodChannel 分发与跳转：`W0.c#h`（`openAccessibilitySettings` 跳 `android.settings.ACCESSIBILITY_SETTINGS`；`lockScreen` 执行 `performGlobalAction(8)`；`openOwnAppInfo` 跳 `android.settings.APPLICATION_DETAILS_SETTINGS`）
  * 无障碍服务：`nl.bw20.last_launcher.LockAccessibilityService#onServiceConnected`、`nl.bw20.last_launcher.LockAccessibilityService#onAccessibilityEvent`
  * 资源文件：`res/xml/accessibility_service_config.xml`、`res/values/strings.xml#accessibility_service_description`
* **无对抗与无伪装核验**：无 `TYPE_APPLICATION_OVERLAY` / `SYSTEM_ALERT_WINDOW` 声明，无多 `activity-alias`，无空白字符或同形字伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/nl.bw20.last_launcher_213.apk](https://f-droid.org/repo/nl.bw20.last_launcher_213.apk)
* **真实下载样本**：
  * SHA-256：`5bcadb23383c09896d2e3e2db272491329ce57a7d323ea1877cc3f8a7b4e7cf1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_5bcadb23383c0989.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/nl.bw20.last_launcher__5bcadb2338.apk`）
