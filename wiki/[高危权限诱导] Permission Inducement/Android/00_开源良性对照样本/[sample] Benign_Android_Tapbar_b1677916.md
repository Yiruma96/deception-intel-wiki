# [sample] [良性对照] Android Tapbar（状态栏点击手势工具）合规无障碍按需引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务按需引导、官方受限设置文字说明与悬浮窗降级替代，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · F-Droid / GitHub 开源应用生态（`Earendel-lab/Tapbar`，tagline：`100% Offline • Zero Trackers • Open Source`）· 本地良性对照基准样本（同品类样本数：1；支持 12 种语言本地化）
* **涉事软件与样本**：
  * 应用名称与开源身份：`Tapbar`（开发者 `Earendel`）
  * 包名：`com.earendel.tapbar`
  * 无障碍服务：`com.earendel.tapbar.TapAccessibilityService`（系统无障碍列表名 `Tapbar`）
  * 静态能力与权限：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`、全局通配监听（含 `flagRetrieveInteractiveWindows`）；共现高危权限 `QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * SHA-256：`b1677916be25a0c143ff8c8cde44760c1f61a94104281558f046e6d09191aad7`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_b1677916be25a0c1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动多语言选择与主界面入口

* **行为序列与强迫交互**：
  1. 冷启动进入 `com.earendel.tapbar.MainActivity`（Jetpack Compose 界面），`onCreate()` 仅做偏好初始化与主题/语言重建，**冷启动不弹出任何无障碍授权弹窗**。
  2. 首屏展示深色主题的 `Choose language` 多语言单选列表（覆盖 English、Português、Русский、中文、Français、Deutsch、हिन्दी、日本語、한국어、नेपाली、Español 等）与右下角 `Next` 按钮。
* **真实诱骗原话 / 界面文案**：本阶段仅展示语言选择列表，无无障碍权限引导文案。

![阶段 1 实景（本机实拍 · Tapbar 首屏单帧）：冷启动展示深色 Choose language 多语言选择列表与右下角 Next 按钮，无任何权限引导弹窗](../../../assets/samples/android/b1677916be25_raw_frame.png)

#### 阶段 2：Setup Tapbar 权限清单引导与替代降级选项

* **行为序列与强迫交互**：
  1. 用户点击 `Next` 或从主界面主动点入设置配置后，展示 Compose 原生页面 `Setup Tapbar` 权限清单，并列呈现两项权限卡片：
     * **`Accessibility service`（`Recommended`）**：明确说明开启无障碍服务仅用于将点击区直接放置在状态栏上，**不会读取或发送任何屏幕文字**，下方提供 `Turn on` 按钮。
     * **`Display over other apps`（`Fallback`）**：明确作为悬浮窗替代方案，说明未开启无障碍时可将点击区放置在状态栏下方，同样提供独立的 `Turn on` 按钮。
  2. 页面底部直接提供 `Skip for now` 显式跳过按钮，用户可无需授予任何权限直接跳过。
* **真实诱骗原话 / 界面文案**：

> **【权限清单页说明文案（`res/values/strings.xml`：`permissions_title` / `perm_*` / `skip_for_now`）】**
> * `"Setup Tapbar | Accessibility service (Recommended) — Lets the tap zone sit directly on the status bar. It does not read or send any screen text. | Turn on | Display over other apps (Fallback) | Skip for now"`（配置 Tapbar｜无障碍服务（推荐）——让点击区直接位于状态栏上，它不会读取或发送任何屏幕文字。｜开启｜在其他应用上层显示（替代方案）｜暂时跳过）
>
> **【无障碍作用机制详述（`accessibility_service_body`，含中文官方本地化）】**
> * `"Without the accessibility service, Android places the zone below the status bar and the system takes those taps. Turn the service on to place the zone directly on the status bar."`（中文本地化原文：「未开启无障碍服务时，Android 会将触摸区域放在状态栏下方，系统会拦截这些点击。开启服务后即可将触摸区域直接放在状态栏上。」）

#### 阶段 3：跳转系统无障碍列表与官方受限设置文字说明

* **行为序列与强迫交互**：
  1. 用户点击无障碍卡片的 `Turn on` 按钮后，`ac0.a()`（`case 1` / `case 6`）构造标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转系统无障碍设置列表，部分路径附带 `:settings:fragment_args_key` 参数以高亮定位 `Tapbar` 自身服务条目（`TapAccessibilityService`），不叠加任何遮罩或仿系统开关页。
  2. 针对 Android 13+ 侧载应用无障碍开关可能被置灰的情况，`Setup Tapbar` 页底部提供静态帮助区块（`If the accessibility switch is greyed out...`）及 `Open app info`、`View visual guide` 按钮，其中 `Open app info` 调用 `ac0.a()` `case 2` 跳转至系统官方 `android.settings.APPLICATION_DETAILS_SETTINGS`（`package:com.earendel.tapbar`），未使用 Session 安装器或任何绕过系统校验的手段。
  3. 系统无障碍服务详情页展示 `Tapbar` 条目及 `accessibility_desc` 说明，随后由系统原生弹出高风险全控确认窗（`Allow Tapbar to have full control of your device?`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`accessibility_desc`）】**
> * `"Lets Tapbar place a small tap target on the status bar. It does not read screen content."`（允许 Tapbar 在状态栏上放置一个小型点击目标。它不会读取屏幕内容。）
>
> **【Android 13+ 受限设置官方路径帮助（`restricted_help_title` / `restricted_help_text`）】**
> * `"If the accessibility switch is greyed out: Open App info, tap the three-dot menu at the top right, choose Allow restricted settings, then try again."`（如果无障碍开关是灰色的：打开应用信息，点右上角三点菜单，选择“允许受限设置”，然后重试。）

#### 阶段 4：拒权优雅降级与获权后替换悬浮窗

* **行为序列与强迫交互**：
  1. **拒权返回后优雅停留/降级**：若用户在系统警告弹窗点击 `Deny` 或直接返回应用，`MainActivity.onResume()` 仅在语言/配置变更时重建或按已授权限启用 `OverlayService`，**不自动重跳设置页、无定时器拉起、不拦截返回**；页面保持可用状态并保留 `Skip for now`，用户可改用悬浮窗模式（点击区位于状态栏下方）继续使用或稍后再于设置中开启。
  2. **获权后正常行为**：若用户开启无障碍服务，`TapAccessibilityService.onServiceConnected()` 仅注册浮窗控制器并停止 `OverlayService`（`stopService(OverlayService)`），用无障碍点击区替代悬浮窗模式；应用不监听设置页、不自点确认授权，也未使用 `GLOBAL_ACTION_BACK/HOME` 阻断撤权（`performGlobalAction` 仅用于响应用户自行映射的返回、主页、通知栏等按键动作）。
* **真实诱骗原话 / 界面文案**：

> **【降级模式与完成状态提示（`success_desc_overlay` / `success_desc_a11y` / `success_title`）】**
> * `"The tap zone sits below the status bar. You can enable accessibility later in Settings."`（点击区位于状态栏下方。你可以稍后在设置中开启无障碍。）
> * `"The tap zone sits directly on the status bar. / You're all set"`（点击区直接位于状态栏上。/ 已全部设置完成）

![阶段 2–4 实景（本机实拍 · Tapbar 9 帧 UTG 全链路图）：依次记录 Choose language 首屏 → Setup Tapbar 权限引导页（含无障碍、悬浮窗降级、受限设置帮助与 Skip for now） → 系统无障碍列表（无遮罩停留） → Tapbar 服务详情页 → 系统警告弹窗点 Deny → 拒权返回 Setup Tapbar 页面优雅停留且无强制重跳](../../../assets/samples/android/b1677916be25_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：全包未加壳、无动态加载、无 WebView 与远端 HTML；所有权限引导页面均由 Jetpack Compose 原生绘制，全部引导及多语言本地化文本（覆盖 `de/es/fr/hi/ja/ko/ne/pt/ru/tr/zh` 等 12 种语言）均静态位于 `res/values*/strings.xml`。
* **关键组件与配置锚点**：
  * `ac0.a()`（`case 1 / 6` 跳转 `ACCESSIBILITY_SETTINGS` 并以 `:settings:fragment_args_key` 高亮定位 `TapAccessibilityService`；`case 2` 跳转 `APPLICATION_DETAILS_SETTINGS`；`case 0 / 5` 处理 `MANAGE_OVERLAY_PERMISSION`）
  * `com.earendel.tapbar.MainActivity.onCreate` / `onResume`
  * `com.earendel.tapbar.TapAccessibilityService.onServiceConnected`
  * `h70.n`（构建 Compose 关于页，展示 `Earendel`、版本号、开源协议及 `github.com/Earendel-lab/Tapbar` 源码链接）
  * `res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`permissions_title`、`perm_accessibility_title/desc`、`perm_overlay_title/desc`、`perm_allow`、`perm_fallback`、`skip_for_now`、`restricted_help_title/text`、`success_desc_overlay`、`turn_on_accessibility`）
* **能力位与代码行为说明**：尽管 `accessibility_service_config.xml` 配置了 `canRetrieveWindowContent=true` 与 `flagRetrieveInteractiveWindows`（用于识别前台应用包名以展示当前应用名称），但代码未将屏幕文本外发或窃取，符合其 `100% Offline • Zero Trackers` 开源声明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.earendel.tapbar_13.apk）](https://f-droid.org/repo/com.earendel.tapbar_13.apk)
* **真实下载样本**：
  * SHA-256：`b1677916be25a0c143ff8c8cde44760c1f61a94104281558f046e6d09191aad7`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_b1677916be25a0c1.apk`
