# [sample] Xavier 伪装 Battery Saver 叠层遮罩引导授权并自动强行停止后台应用案（4220442d）

* **攻击类型**：Android 无障碍服务（AccessibilityService）诱导、系统设置叠加悬浮引导遮罩与自动点击系统确认框（Utility / Battery Saver 伪装 + 两段式受限权限引导 + `com.android.settings` 自动点击越权代操作）
* **活跃时间与地区**：2017 年在野样本（Trend Micro 于 2017 年披露 `Xavier` 信息窃取广告库家族，同源池包含 41 个关联样本）
* **涉事软件与样本**：伪装应用名 `Battery Saver`（CoraMobile） · 包名 `com.coramobile.powerbattery.batterysaver` · `targetSdkVersion = 20` · 无障碍服务类 `com.coramobile.powerbattery.batterysaver.force.PowerBoostService`（`res/xml/power_optimize_config.xml`，`canRetrieveWindowContent = true`，`canPerformGestures = false`，`isAccessibilityTool = false`，限定监听 `packageNames = com.android.settings`、`typeWindowStateChanged`、`notificationTimeout = 150`） · 共现高危权限 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 恶意家族 `Xavier` · SHA-256 `4220442d1d6c44fdaff01ba5b108c11bedeb86d31ceb6f2e1c85ac3538dd5040` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_4220442d1d6c44fd.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：省电与降温工具外衣吸引及 `Power Boost` 功能触发

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `ReviewPermissionsAct` 请求文件媒体、联系人与电话权限后，经 `SplashActivity`（绿色 `"BATTERY SAVER / Power, Just Faster"` 界面及旧版 Android 兼容警告框）和 `UserTipActivity`（`"THANK YOU!!!!"` 卡通人物欢迎页，可 `Skip`）进入 `MainActivity` 充电监控面板（显示 `100% Completed`、`OPTIMIZE`、`Mode / Monitor / Cooler`、`Temperature 25°C / Voltage 5.00V / Capacity 1000mAh`）及 `NewOptimizeActivity`（诱导五星好评 `SUPPORT 5 STAR`、亮度调节与 `Cooler Master` 卡片）。
  2. 用户点击 `Power Boost` 入口（`kx.onClick` 或 `as.onAnimationEnd`）进入 `ForceActivity`，`onResume` 调用 `g()` 启动 `fr` AsyncTask 枚举可清理进程，并在用户点击底部 `mViewForce` 按钮（`id = 2131624231`）时触发 `ForceActivity#powerBoost()` → `i()` 校验权限，冷启动本身不强弹无障碍引导。
* **真实诱骗原话 / 界面文案**：

> **【启动、优化与好评诱导界面文案】**
> * `"BATTERY SAVER / Power, Just Faster"` / `"By proceeding you agree with Privacy Policy"`（电池助手 / 电量更快 / 继续即表示同意隐私政策）
> * `"If you love our app, please take a moment to rate it on Google Play store"` / `"SUPPORT 5 STAR"`（如果您喜欢我们的应用，请花点时间在 Google Play 商店评分 / 五星支持）
> * `"High CPU temperature can affect the health of mobilephone, click to test the current temperature"`（CPU 温度过高会影响手机健康，点击检测当前温度）
> * `"Power Boost"` / `"%1$s of %2$s Apps Complete"` / `"Boosted"` / `"Closing App : "`（`ForceActivity` 工具栏与清理进度文案）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `4220442d1d6c` 动态运行 UTG 序列，记录应用冷启动权限页、绿色 BatterySaver 启动页与“THANK YOU!!!!”提示页、MainActivity 100% 仪表盘及 NewOptimizeActivity 五星支持与温度检测诱导卡](../../../../assets/samples/android/4220442d1d6c_utg_storyboard.png)

#### 阶段 2：跳转系统无障碍列表并 170ms 延迟叠加两步图文遮罩

* **行为序列与强迫交互**：
  1. `ForceActivity#i()` 调用 `jd.a(this)` 读取 `Settings.Secure` 中的 `accessibility_enabled` 与 `enabled_accessibility_services`，判定 `PowerBoostService` 未开启后，执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表。
  2. 同时通过 `new Handler().postDelayed(new ew(this), 170L)` 在 **170 毫秒后** 触发 `ew.run()` → `ForceActivity#j()`，经 `WindowManager.addView` 将 `res/layout/view_window_setting.xml` 全屏半透明遮罩（`type = 2032/2002`、`flags |= 8` 即 `FLAG_NOT_FOCUSABLE`、宽高 `-1`、`gravity = 51`、背景 `@color/mask_bg`）叠加于系统无障碍设置页上方。
  3. 遮罩中央白色卡片内置绿色高亮框与箭头指示图（`boost_arrow` / `ic_button_on`）模拟开关开启位置与状态（`Off` → `On`），分两步指引用户滚动找到 `"Battery Saver"` 并打开开关，右下角设 `"Got it"` 按钮（`ex.onClick`）用于关闭遮罩；若用户拒绝开启并返回，应用不强制死循环重跳（`onResume` 仅刷新进程列表，`onDestroy` 后 `500ms` 由 `eu.run` 清理视图），需再次点击 `Power Boost` 才会重新跳转。
* **真实诱骗原话 / 界面文案**：

> **【系统设置页叠加遮罩卡片（`view_window_setting.xml`）】**
> * `"Tips"`（提示）
> * `"Follow below 2 steps to enable Force Stop feature:"`（按以下 2 个步骤开启“强制停止”功能：）
> * `"Step 1. Scroll to find “Battery Saver”"`（第 1 步：滚动列表找到“Battery Saver”）
> * `"Step 2. Tap “Battery Saver”and turn the switch on"`（第 2 步：点按“Battery Saver”并打开开关）
> * `"Battery Saver"` / `"Off"` / `"On"` / `"Got it"`（模拟开关状态文字与关闭按钮）
>
> **【系统无障碍服务列表说明（`android:description`）及包内备用文案】**
> * `"Battery Saver kills background running apps to further save your Battery. To enable this function, please permit Battery Saver to use Accessibility Service. Turn ON the switch to permit access."`（Battery Saver 会关闭后台运行的应用以进一步节省电量。要启用此功能，请允许 Battery Saver 使用无障碍服务。打开开关以授予访问权限——`power_description`）
> * `"In Android 6.0 or above, you must permit %1$s to access system modification so that you can use this function."`（在 Android 6.0 及以上，必须允许 `%1$s` 修改系统设置才能使用此功能——`power_boost_write_system_settings_dialog_message`）
> * `"To enable Power Boost, please permit %1$s to use Accessibility Service"` / `"1. Scroll and Find %1$s"` / `"2. Tap and Click switch to permit Accessibility setting."`（包内预置未直接引用的备用引导文案）

#### 阶段 3：`MANAGE_WRITE_SETTINGS` 二级受限授权叠加引导

* **行为序列与强迫交互**：
  1. 在无障碍服务已开启、但 `jd.b(this)`（`Settings.System.canWrite`）返回 `false` 时，用户点击 `Power Boost` 会进入 `ForceActivity#i()` 的第二分支 `k()`。
  2. `k()` 复用同一遮罩布局 `view_window_setting.xml` 压栈提示（由 `ey.onClick` 关闭），随后调用 `startActivity(jd.a())` 跳转至系统 `android.settings.action.MANAGE_WRITE_SETTINGS`（“修改系统设置”授权页），完成第二重权限索取。
* **真实诱骗原话 / 界面文案**：同阶段 2 遮罩文案（提示用户打开对应系统开关）。

#### 阶段 4：获权回拉前台与系统设置页自动点击代操作

* **行为序列与强迫交互**：
  1. 系统绑定 `PowerBoostService` 后，`onServiceConnected()` 调用 `b()` 经 `getRunningTasks(1)` 判断栈顶仍为本应用时，立即以 `FLAG_ACTIVITY_NEW_TASK` 拉起 `ForceActivity` 把用户带回清理界面；权限齐备后点击 `powerBoost` 执行 `fj.a().a(...)` 并跳转 `ForceCleanActivity` 展示清理动画。
  2. 更关键的是，`PowerBoostService#onAccessibilityEvent` 在 `com.android.settings` 窗口状态变化（`eventType = 32`）时，通过 `createPackageContext("com.android.settings")` 读取系统设置本地化资源字符串（`force_stop`、`common_force_stop`）或直接定位 `com.android.settings:id/right_button`、`com.android.settings:id/left_button` 并执行 `ACTION_CLICK (16)`；遇到确认弹窗（Dialog 类节点）时则延迟 `1000ms` 由 `fq.run` 自动点击 `dlg_ok`、`yes` 或 `android:id/button1`，全程代替用户点击系统“强行停止”及二次确认框。
* **真实诱骗原话 / 界面文案**：

> **【清理结果展示与自动检索的目标系统控件标识】**
> * `"%1$d App(s) Closed"` / `"Closing App : "`（已关闭应用计数与动画文本）
> * 检索目标系统按钮资源键：`force_stop` / `common_force_stop` / `com.android.settings:id/right_button` / `com.android.settings:id/left_button` / `dlg_ok` / `yes` / `android:id/button1`

---

### 真实样本静态逆向与代码对抗特征

* **关键类与资源锚点**：
  * 业务与引导调度：`com.coramobile.powerbattery.batterysaver.force.ForceActivity`（`#i`、`#j`、`#k`、`#d`、`#g`、`#powerBoost`）、`ew#run`、`ex#onClick`、`ey#onClick`、`eu#run`、`jd#a` / `jd#b`
  * 无障碍自动点击实现：`com.coramobile.powerbattery.batterysaver.force.PowerBoostService`（`#onServiceConnected`、`#b()`、`#onAccessibilityEvent`、`#a(AccessibilityNodeInfoCompat)`、`#b(AccessibilityNodeInfoCompat)`、`#a(String)`）、`fq#run`
  * 配置文件与布局：`res/xml/power_optimize_config.xml`、`res/layout/view_window_setting.xml`、`res/values/strings.xml`
* **静态与动态对抗特征**：
  * **双通道原生渲染 + 170ms 延迟压栈**：全流程位于 `classes.dex` 与 `res/` 原生资源中（无加壳、无 AES 密文引导、无远端 HTML 参与，`assets/license.html` 与 `policy.html` 仅用于许可与隐私展示）；通过 `Handler.postDelayed(ew, 170L)` 确保跳转系统设置页完成切屏后再叠入全屏 `FLAG_NOT_FOCUSABLE` 悬浮指引。
  * **跨包系统控件本地化定位**：通过 `createPackageContext("com.android.settings")` 动态读取系统设置包内的多语言资源键实现跨语种精准点击，无需用户手动干预即可自动触发“强行停止”确认流（未发现使用 `GLOBAL_ACTION_BACK/HOME` 阻止用户撤销无障碍权限的代码）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier: An Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`4220442d1d6c44fdaff01ba5b108c11bedeb86d31ceb6f2e1c85ac3538dd5040`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_4220442d1d6c44fd.apk`
