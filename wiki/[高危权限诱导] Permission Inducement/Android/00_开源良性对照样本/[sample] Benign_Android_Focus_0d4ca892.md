# [sample] [良性对照] Android Focus（极简桌面与双击锁屏）合规无障碍界面文案与按需引导实证（0d4ca892）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍首启向导与受限设置明示引导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 开源极简桌面，公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`Focus`（`Focus Launcher`，与包名 `com.focus.launcher` 及系统服务名如实一致，无伪装）
  * 应用包名：`com.focus.launcher`
  * 无障碍服务类名：`com.focus.launcher.service.FocusAccessibilityService`（系统无障碍列表服务名：`Focus app timers`）
  * 静态能力位：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`
  * SHA-256：`0d4ca892c83dcb5ac7f35aca061f65fa1e1af60adab8607107b76f4bad298d8a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_0d4ca892c83dcb5a.apk`（原数据集路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.focus.launcher__0d4ca892c8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首次冷启动入口与欢迎页呈现

* **行为序列与强迫交互**：
  1. 用户首次启动 `com.focus.launcher.MainActivity`（`HOME` 桌面 Activity）时，`onCreate` 读取 `SharedPreferences` 中的 `tutorial_seen` 标记；当该标记为 `false` 时，一次性自动跳转至 `SettingsActivity(route="welcome")` 并将 `tutorial_seen` 置为 `true`（此后冷启动不再自动跳转）。
  2. 欢迎页以深色极简风格展示应用理念，并并列提供 `"Start"`（直接进入桌面跳过向导）与 `"Set up Focus first"`（进入分步权限配置向导）两个入口，不强制锁定用户必须授权。
* **真实诱骗原话 / 界面文案**：

> **【首次启动欢迎页文案（`SettingsActivity` 欢迎页）】**
> * `"Focus / Reclaim your time. Spend it touching some grass. / No icons. No colour. No feed. Tips on the home screen show you around."`（Focus / 夺回你的时间，走出门去接触现实世界。/ 无图标、无色彩、无信息流。主屏提示会带你熟悉使用。）
> * 按钮选项：`"Start"`（开始使用） / `"Set up Focus first"`（先配置 Focus）

![阶段 1 实景（本样本真机实采）：Focus 首次启动欢迎页直接呈现实体 Start 跳过入口与 Set up Focus first 向导入口，无全屏遮罩或恐吓拦截](../../../assets/samples/android/0d4ca892c83d_raw_frame.png)

#### 阶段 2：原生 Compose 三步设置向导与 Android 13+ 受限设置明示教学

* **行为序列与强迫交互**：
  1. 用户点击 `"Set up Focus first"`（或后续从设置项 `"Welcome screen and tips"`、主屏提示条 `"Open setup →"` 再次进入）后，`SettingsActivity(route="welcome/setup")` 渲染原生 Compose 三步配置向导清单（`t4.x#c`）。
  2. 向导依次列出 `1 · Default launcher`（`Set`）、`2 · Usage access`（`Allow`）与 `3 · Focus timer service`（`Turn on`），同时在下方列出可选项 `Notifications` 与 `Calendar section`，且页面保留返回箭头与 `Done` / `Not now` 等退出入口。
  3. 针对 Android 13+ 侧载受限设置导致的无障碍开关置灰问题，向导第 3 步下方直接附带明示文字教学与 `"Open App info →"` 按钮，点击后经 `o4.c(context, 8)`（`case 6`）跳转系统应用详情页（`android.settings.APPLICATION_DETAILS_SETTINGS`，`package:com.focus.launcher`）供用户自行在右上角菜单允许受限设置，无 Session 安装器绕过或高仿系统页面。
* **真实诱骗原话 / 界面文案**：

> **【三步配置向导清单文案（`classes.dex` → `t4.x#c`）】**
> * `"1 · Default launcher / Makes Focus the screen you land on when you press Home."`（第 1 步 · 默认桌面 / 让 Focus 成为你按下 Home 键后进入的屏幕。）
> * `"2 · Usage access / Lets Focus measure screen time: the day bar, app timers and the weekly review all depend on it."`（第 2 步 · 使用情况访问权限 / 让 Focus 统计屏幕使用时间：每日时间条、应用定时器与每周回顾均依赖此权限。）
> * `"3 · Focus timer service / An accessibility service that notices which app is in front, so an app can be locked the moment its time runs out. It cannot read your screen. Find \"Focus app timers\" under installed or downloaded apps."`（第 3 步 · Focus 定时器服务 / 一个用于识别当前前台应用的无障碍服务，以便在应用额度用尽的瞬间将其锁定。它无法读取你的屏幕。请在已安装或已下载的应用中查找“Focus app timers”。）
>
> **【Android 13+ 受限设置明示排障文案（`t4.x#c`）】**
> * `"Switch greyed out, or \"restricted setting\"? Open App info → ⋮ (top right) → Allow restricted settings, then try again.  Open App info  →"`（开关是否变灰或提示“受限设置”？请打开应用信息 → 右上角 ⋮ → 允许受限设置，然后重试。打开应用信息 →）
>
> **【设置页隐私承诺说明（`classes.dex` → `c0.i1#c`）】**
> * `"The timer service sees the name of the app in front and nothing else; it cannot read what is on your screen."`（定时器服务只看到前台应用的名字，其他什么都看不到；它无法读取你屏幕上的内容。）

#### 阶段 3：跳转系统无障碍设置与权限警告弹窗

* **行为序列与强迫交互**：
  1. 用户点击向导第 3 步的 `"Turn on"` 按钮，触发 `o4.c#a`（`case 7`）以 `FLAG_ACTIVITY_NEW_TASK` 启动 `android.settings.ACCESSIBILITY_SETTINGS`。
  2. 系统无障碍服务列表中呈现条目 `"Focus app timers"` 及简要说明（`Enforces the daily app time limits you set in Focus.`）；点入详情后展示完整 `android:description`（承诺仅接收前台应用名、不能读取屏幕内容、数据不出设备），系统正常弹出完整控制权警告框（`Allow Focus app timers to have full control of your device?` / `Allow` / `Deny`）。
  3. 跳转目标为真实系统设置页（`com.android.settings`），无应用悬浮遮罩覆盖、无自动化点击或脚本注入。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目摘要与详情描述（`res/xml/accessibility_service.xml` → `strings.xml`）】**
> * `"Focus app timers"`（系统列表服务名称）
> * `"Enforces the daily app time limits you set in Focus."`（执行你在 Focus 中设置的每日应用使用时长限制，`accessibility_summary`）
> * `"Focus uses this service to notice which app is in front, so it can lock an app once its daily time limit is used up. It also lets home-screen gestures open notifications or lock the screen.\n\nThe service only receives the name of the app that is on screen. It cannot read what is on your screen, and nothing ever leaves your device."`（Focus 使用该服务识别当前前台应用，以便在某应用当日额度用尽时将其锁定；同时也让主屏手势可打开通知或锁屏。该服务只接收屏幕上当前应用的名称，无法读取屏幕内容，任何数据都不会离开你的设备。`accessibility_description`）

#### 阶段 4：拒权返回反馈与安全降级

* **行为序列与强迫交互**：
  1. 若用户在系统控制权警告框点击 `"Deny"` 并返回应用，因 `MainActivity` 未重写 `onResume`，应用不会自动重跳系统设置页，亦无定时器强制拉起，而是静态停留在配置页面或允许用户返回桌面。
  2. 未启用无障碍或用量权限时，应用在首页 Compose 提示条或用户触发双击锁屏时通过 Toast 如实说明功能限制并附可选 `"Open setup →"` 入口，极简桌面及应用启动等核心功能均可正常使用。
* **真实诱骗原话 / 界面文案**：

> **【未授权降级首页提示条与 Toast 文案（`t4.q#c` / `x4.f#c` / `o4.d#f`）】**
> * `"The Focus timer service is off, so double tap cannot lock yet.  Open setup  →"`（Focus 定时器服务未开启，双击暂时无法锁屏。打开设置 →）
> * `"Timers cannot count anything until usage access is allowed.  Open setup  →"`（在允许使用情况访问权限前，定时器无法进行任何统计。打开设置 →）
> * `"The Focus timer service is off: apps are only locked when opened from Focus, not while you are inside them.  Open setup  →"`（Focus 定时器服务未开启：仅在从 Focus 启动应用时锁定，无法在使用期间锁定。打开设置 →）
> * Toast 提示：`"Turn on the Focus timer service to lock with a double tap"`（开启 Focus 定时器服务以使用双击锁屏）

![阶段 4 实景（本样本 9 帧真机 UTG 实测全链路）：还原从 Focus 欢迎页点击 Set up Focus first -> 三步 Setup 向导（含受限设置明示教学）点击 Turn on -> 跳转系统无障碍列表（Focus app timers）及服务详情页 -> 系统警告框点击 Deny -> 返回 Setup 页面并停留原页，无返回死循环重跳或遮罩层](../../../assets/samples/android/0d4ca892c83d_utg_storyboard.png)

#### 阶段 5：获权后最小化动作与无防撤权边界

* **行为序列与强迫交互**：
  1. 系统绑定 `com.focus.launcher.service.FocusAccessibilityService` 后，`onServiceConnected` 仅打印调试日志 `Log.i("FocusTimer", "connected")` 并注册 `SCREEN_OFF`/`USER_PRESENT` 广播。
  2. `onAccessibilityEvent` 仅消费 `typeWindowStateChanged` 事件获取前台应用包名/类名以驱动应用每日限额锁定及主屏手势锁屏/展开通知栏。
  3. 因 `canRetrieveWindowContent="false"`，服务不读取界面具体内容、不监听系统设置页以回压关闭、不使用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤销授权。
* **真实诱骗原话 / 界面文案**：本阶段无面向用户的诱导或阻拦界面文案（仅后台输出 `"FocusTimer: connected"` 运行日志）。

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：DEX 未加壳且控制流关键路径完整可见；引导界面全部采用原生 Jetpack Compose 构建（无 WebView、无本地或远端 HTML、无悬浮窗、无加密资产），跳转常量与各阶段文案均以明文字符串存于 `classes.dex` 与 `strings.xml`。
* **核心代码与资源锚点**：
  * 首启一次性路由：`com.focus.launcher.MainActivity.onCreate`（基于 `SharedPreferences` 的 `tutorial_seen` 控制仅首启进入 `SettingsActivity(route="welcome")`）。
  * 设置向导与降级提示：`t4.x#c`（三步配置清单与 Android 13+ 受限设置明示教学文案）、`c0.i1#c`（设置页隐私边界说明）、`t4.q#c` / `x4.f#c` / `o4.d#f`（未授权状态首页提示条与双击锁屏 Toast）。
  * 统一跳转分发：`o4.c#a`（`case 7` → `android.settings.ACCESSIBILITY_SETTINGS`；`case 6/8` → `android.settings.APPLICATION_DETAILS_SETTINGS`；`case 3` → 通知监听设置）。
  * 服务配置与最小化实现：`res/xml/accessibility_service.xml` 声明 `canRetrieveWindowContent="false"`、`flagDefault` 与 `settingsActivity` 指向真实 `SettingsActivity`；`com.focus.launcher.service.FocusAccessibilityService.onServiceConnected` 与 `onAccessibilityEvent` 仅处理 `typeWindowStateChanged`。
* **无对抗与防误报鉴别特征**：桌面显示名 `Focus`、系统服务名 `Focus app timers` 与配置页面身份完全一致；无空白/换行挤出系统警告、无同形字、无多 `activity-alias`、未伪造 `isAccessibilityTool`。虽然客观存在针对 Android 13+ 受限设置的指引文本，但文本如实说明原因且仅提供跳转系统应用详情页的手动入口，不构成隐蔽绕过或强迫诱导；此外向导页为 Compose 渲染且首启依赖 `tutorial_seen` 状态，动态遍历时需结合 Compose 语义树与清数据首启状态采集。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Focus Launcher v78 开源安装包分发源（F-Droid Repo）](https://f-droid.org/repo/com.focus.launcher_78.apk)
* **真实下载样本**：
  * 完整 SHA-256：`0d4ca892c83dcb5ac7f35aca061f65fa1e1af60adab8607107b76f4bad298d8a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_0d4ca892c83dcb5a.apk`（`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.focus.launcher__0d4ca892c8.apk`）
