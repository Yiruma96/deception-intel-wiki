# [sample] Android Quick Ball（按键映射与手势导航）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 按键映射与手势导航）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `Quick Ball`｜开发者：开源项目 `chayanforyou/QuickBall`（F-Droid 分发）｜包名：`io.github.chayanforyou.quickball`｜无障碍服务类名：`io.github.chayanforyou.quickball.core.QuickBallService`（未设独立服务 label，继承应用名 `Quick Ball`）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅订阅 `typeWindowStateChanged|typeWindowsChanged`）｜共现高危权限：`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`｜完整 SHA-256：`53c24332369940b68b6d51d03f52e2d0588cd27cffc933b1eb19a1ce853308e5`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_53c24332369940b6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动欢迎向导页（透明用途与隐私承诺）

* **行为序列与强迫交互**：
  1. 应用启动后进入 `io.github.chayanforyou.quickball.ui.MainActivity#onCreate`，加载 Jetpack Compose 原生引导向导（R8 编译后内容体位于 `g.b`）。
  2. 首屏展示「Meet Quick Ball」介绍页，向用户说明应用提供屏幕任意位置的悬浮球单手导航与快捷操作，并明确承诺「从不读取屏幕内容，任何数据都不会离开设备」，引导页同时包含跳转至真实 GitHub 开源仓库（`https://github.com/chayanforyou/QuickBall`）的透明入口。
  3. 页面底部提供 `Get started` 按钮进入下一步权限说明页，用户也可随时使用系统返回键离开，不存在强制阻断。
* **真实诱骗原话 / 界面文案**：

> **【冷启动引导向导文案（`res/values/strings.xml`）】**
> * `"Meet Quick Ball"`（认识 Quick Ball）
> * `"A floating button that puts one-handed navigation and quick actions anywhere on your screen. It never reads screen content, and nothing leaves your device."`（一颗悬浮按钮，在屏幕任意位置提供单手导航与快捷操作。它从不读取屏幕内容，任何数据都不会离开你的设备。）
> * `"Get started"`（开始使用）

![阶段 1 实景（本机实拍）：Quick Ball 冷启动「Meet Quick Ball」欢迎页单帧实采，明文说明悬浮球单手导航功能与不读屏、不出端承诺，底部为「Get started」按钮](../../../assets/samples/android/53c243323699_raw_frame.png)

#### 阶段 2：Permissions 权限汇总卡片与最小化声明

* **行为序列与强迫交互**：
  1. 点击 `Get started` 后进入 `MainActivity` 内的 `Permissions` 页面，页面仅列出运行悬浮球所需的两项核心权限卡片：`Accessibility` 与 `Modify System Settings`，并声明其它权限仅在用户开启相应功能时按需申请。
  2. `Accessibility` 卡片明确告知权限用途为驱动悬浮按钮并执行 Home、返回、最近任务等导航动作，再次强调不会读取屏幕内容；右侧提供独立的 `Grant`（已授权后变为 `Granted`）按钮。
  3. 底部提供 `Back` 返回上一步按钮以及初始呈禁用态的 `Start using Quick Ball` 按钮，未包含恐吓话术、悬浮引导遮罩或强制勾选陷阱。
* **真实诱骗原话 / 界面文案**：

> **【Permissions 页面分项说明文案（`res/values/strings.xml`）】**
> * `"Permissions"` / `"Quick Ball needs just these two to run. Anything else is asked for only when you turn on a feature that needs it."`（权限 / Quick Ball 仅需这两项即可运行，其它权限只在你开启需要它的功能时才会申请。）
> * `"Quick Ball needs Accessibility and System Settings permissions to work properly."`（Quick Ball 需要无障碍与修改系统设置权限才能正常工作。）
> * `"Accessibility"` / `"Powers the floating button and lets Quick Ball perform navigation actions like Home, Back and Recents. It never reads screen content."`（无障碍 / 用于驱动悬浮按钮，并让 Quick Ball 执行 Home、返回、最近任务等导航动作。它从不读取屏幕内容。）
> * `"Modify System Settings"` / `"Lets Quick Ball adjust system settings like screen brightness and volume directly from the floating menu."`（修改系统设置 / 让 Quick Ball 直接从悬浮菜单调节屏幕亮度与音量。）
> * `"Grant"` / `"Granted"`（授予 / 已授予）

#### 阶段 3：精准定位跳转系统无障碍列表与人工确认

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `Accessibility` 卡片上的 `Grant`（或设置页的 `Open Accessibility settings`）时，点击回调 `l4.f#a`（`case 0`）才调用 `k3.a#F` 构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`，并附加 `:settings:fragment_args_key` 参数精准高亮定位至 `io.github.chayanforyou.quickball/...core.QuickBallService` 条目。若跳转失败，仅弹出 Toast `"Could not open accessibility settings"` 后返回，不强制重试。
  2. 系统列表中服务条目显示为 `Quick Ball`，详情页展示 `android:description`（悬浮球浮层服务说明），点击开启开关后触发系统原生的「完全控制设备」授权警告弹窗（`Allow` / `Deny`）。
  3. 若用户在其他设置入口点击保持后台运行或电池优化白名单，`l4.f#a`（`case 2` / `case 3`）仅按 `Build.BRAND` 跳转对应厂商后台管理页（找不到时回退至本应用的 `APPLICATION_DETAILS_SETTINGS`），全程未包含引导绕过 Android 13+ 受限设置的教学文案或高仿系统开关页。
* **真实诱骗原话 / 界面文案**：

> **【跳转提示与系统无障碍列表服务描述（`res/values/strings.xml`、`k3.a#F`）】**
> * `"Open Accessibility settings"` / `"Quick Ball needs Accessibility access to show the floating button and perform navigation actions."`（打开无障碍设置 / Quick Ball 需要无障碍权限以显示悬浮按钮并执行导航动作。）
> * `"QuickBall floating ball service that provides a floating ball overlay on your screen for quick access to features."`（QuickBall 悬浮球服务，在你的屏幕上提供悬浮球浮层，以便快速访问各项功能。）
> * `"Could not open accessibility settings"`（跳转失败兜底 Toast：无法打开无障碍设置）

![阶段 3 实景（本机实拍）：Quick Ball 9 步真机 UTG 全链路流转图，完整记录从「Meet Quick Ball」引导页（Step 1）→「Permissions」权限卡片页点击 Grant（Step 2）→ 系统无障碍列表高亮定位 Quick Ball（Step 3–5）→ 服务详情页与系统授权弹窗点击 Deny（Step 6–7）→ 返回 Permissions 页面且无循环重跳或引导遮罩（Step 8–9）](../../../assets/samples/android/53c243323699_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后悬浮球服务边界

* **行为序列与强迫交互**：
  1. 若用户在系统授权弹窗点击 `Deny` 并返回 `MainActivity`，`MainActivity` 仅重写了 `onCreate` 与 `attachBaseContext`，未在 `onResume` 或 `onWindowFocusChanged` 中再次自动拉起系统设置页，返回后页面停留在 `Permissions` 说明页等待用户自主决定，未出现弹框轰炸或遮罩锁死（仅因未获权而保留在权限向导页待用户点击授权或返回退出）。
  2. 获权后，`QuickBallService#onServiceConnected` 初始化 `WindowManager` 悬浮球与边把手视图并注册 `SCREEN_ON` / `SCREEN_OFF` / `USER_PRESENT` 广播，供用户自主开启 `Start using Quick Ball` / `Turn on Quick Ball` / `Enable gestures`。
  3. `QuickBallService#onAccessibilityEvent` 仅读取 `getPackageName()` 用于在用户选定应用中隐藏悬浮球；服务中 `performGlobalAction` 仅用于悬浮菜单执行 Home（`1`）、Back（`2`）、Recents（`3`）及音量调节（`8`/`9`）等本职功能，未发现监听设置页或阻止撤权的对抗行为。
* **真实诱骗原话 / 界面文案**：

> **【获权后启用开关文案（`res/values/strings.xml`）】**
> * `"Start using Quick Ball"` / `"Turn on Quick Ball"` / `"Enable gestures"`（开始使用 Quick Ball / 开启 Quick Ball / 启用手势）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与代码特征**：单 `Activity` + 单 `AccessibilityService` 架构，无加壳、无加密载荷，DEX 可直接反编译出完整方法体；全包未命中 `WebView` `loadUrl` 或 `javascriptEnabled`（唯一的 `"WebView"` 字面量位于服务前台包名白名单中），不存在本地或远端 HTML 教学页。仅 Compose UI 层级被 R8 重命名为 `j4`、`m4`、`l4`、`g.b` 等匿名类/lambda。
* **无障碍配置与身份核验**：`res/xml/accessibility_service_config.xml` 仅声明 `typeWindowStateChanged|typeWindowsChanged` 与 `flagDefault`，未声明 `canRetrieveWindowContent`、`canPerformGestures` 或 `isAccessibilityTool`；且无网络外发逻辑（隐私承诺与代码行为一致）。无 `activity-alias`、无同形字或空白挤出混淆。
* **关键代码与资源锚点**：
  * 引导与跳转：`io.github.chayanforyou.quickball.ui.MainActivity#onCreate`、`l4.f#a`（`case 0` 触发无障碍跳转、`case 1` 打开 `https://github.com/chayanforyou/QuickBall`、`case 2/3` 跳转厂商后台优化白名单页）、`k3.a#F`（构建 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并携带 `:settings:fragment_args_key`）。
  * 服务配置与回调：`res/xml/accessibility_service_config.xml`、`io.github.chayanforyou.quickball.core.QuickBallService#onServiceConnected` 与 `#onAccessibilityEvent`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：Quick Ball (`io.github.chayanforyou.quickball_26.apk`)](https://f-droid.org/repo/io.github.chayanforyou.quickball_26.apk)
  * [QuickBall 官方 GitHub 开源仓库](https://github.com/chayanforyou/QuickBall)
* **真实下载样本**：
  * 完整 SHA-256：`53c24332369940b68b6d51d03f52e2d0588cd27cffc933b1eb19a1ce853308e5`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_53c24332369940b6.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\io.github.chayanforyou.quickball__53c2433236.apk`）
