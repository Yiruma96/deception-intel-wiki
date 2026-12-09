# [sample] Xavier 伪装 Battery Saver 省电清理并在系统设置页压栈两步透明遮罩诱导授权案（3f3c4b57）

* **攻击类型**：Android 无障碍服务（AccessibilityService）诱导与系统设置叠加悬浮引导遮罩（Utility / Battery Saver 伪装 + 两步图文化权限诱导 + 隐瞒 `com.android.settings` 监听范围）
* **活跃时间与地区**：2017 年在野样本（Trend Micro 于 2017 年 6 月披露 `Xavier` 信息窃取广告库家族，同源池包含 41 个关联样本）
* **涉事软件与样本**：伪装应用名 `Battery Saver` · 包名 `com.coramobile.powerbattery.batterysaver` · `targetSdkVersion = 20` · 无障碍服务类 `com.coramobile.powerbattery.batterysaver.force.PowerBoostService`（服务配置 `res/xml/power_optimize_config.xml`，`canRetrieveWindowContent = true`，`canPerformGestures = false`，`isAccessibilityTool = false`，限定监听 `packageNames = com.android.settings`） · 共现高危权限 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（动态运行初始页亦请求 Files and media / Contacts / Phone 运行时权限） · 恶意家族 `Xavier` · SHA-256 `3f3c4b573f77390cbd852f2b86450979d7d23fcfea43f8836e1b8b194abc5f6d` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_3f3c4b573f77390c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：省电工具冷启动与功能入口触发

* **行为序列与强迫交互**：
  1. 应用冷启动后进入 `ReviewPermissionsAct` 与旧版 Android 兼容提示弹窗，经 `SplashActivity` 展示电池图标与 `"BatterySaver"` 品牌及 `"START"` 按钮（底部附 `"By proceeding you agree with Privacy Policy"`），随后经 `UserTipActivity` 轮播页（可点击 `Skip`）进入 `MainActivity` 电量仪表主界面（显示 `100%`、`OPTIMIZE`、`Mode / Advanced Saving / Cooler` 及 `Smart charge` 卡片）。
  2. 用户进入 `ForceActivity`（`Power Boost` 功能页，列出后台运行进程与复选框）并点击底部 `power_boost_button` 时，触发 `ForceActivity#powerBoost(View)`，按需启动权限检查，而非冷启动直接阻断强制索权（`ForceActivity` 亦可由 `PowerBoostService#onServiceConnected`、广告点击 `ni#onClick` 或动画结束回调 `ci#onAnimationEnd` 拉起）。
* **真实诱骗原话 / 界面文案**：

> **【启动页与功能页界面文案】**
> * `"By proceeding you agree with Privacy Policy"`（继续即表示您同意隐私政策）
> * `"Thank you for choosing Battery Saver"` / `"Swipe left or right to see more tips."`（感谢选择 Battery Saver / 左右滑动查看更多提示）
> * `"Display status and speed up 30%."`（显示状态并提速 30%）
> * `"In Android 6.0 or above, you must permit %1$s to access system modification so that you can use this function."`（在 Android 6.0 及以上，你必须允许 `%1$s` 修改系统，才能使用该功能——`power_boost_write_system_settings_dialog_message`）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `3f3c4b573f77` 动态运行 UTG 序列，依次展示运行时权限聚合页、BatterySaver 旧版系统兼容弹窗与 START 启动页、UserTipActivity 轮播页及 MainActivity 100% 电量仪表盘与 OPTIMIZE/Smart charge 界面](../../../../assets/samples/android/3f3c4b573f77_utg_storyboard.png)

#### 阶段 2：跳转系统无障碍设置并延迟 170ms 压栈全屏引导遮罩

* **行为序列与强迫交互**：
  1. `ForceActivity#i()` 调用 `li.a(context)` 读取 `Settings.Secure.enabled_accessibility_services`，判定本服务尚未开启后，立即执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍服务列表。
  2. 跳转同时，代码通过 `new Handler().postDelayed(new gv(this), 170L)` 在 **170 毫秒后** 触发 `gv#run` → `ForceActivity#j()`，调用 `getWindowManager().addView(...)` 将 `res/layout/view_window_setting.xml` 全屏半透明遮罩（`type = 2032/2002`、`flags |= 8` 即 `FLAG_NOT_FOCUSABLE`、宽高 `-1`、背景 `@color/mask_bg`）直接压栈叠加在系统无障碍设置页之上。
  3. 遮罩中央白色卡片展示 `"Tips"` 与分步图文，引导用户在底层系统列表中滚动找到 `"Battery Saver"` 并打开无障碍开关；系统无障碍列表项本身复用应用名 `Battery Saver`（服务未声明独立 `android:label`），说明文字为 `power_description`，对外仅宣称“杀后台应用省电”，**完全隐瞒其无障碍配置限定监听 `com.android.settings` 且开启 `canRetrieveWindowContent = true` 的真实能力范围**。
  4. 该遮罩并非死循环强制锁屏：用户可点击 `"Got it"`（`gx#onClick`）立即 `removeView`，或等待 `ToolTipPopup.DEFAULT_POPUP_DISPLAY_TIME` 后由 `gw#run` 自动移除；返回 `ForceActivity` 后需再次点击 `Power Boost` 才会重新跳转，具备退出出口。
* **真实诱骗原话 / 界面文案**：

> **【系统设置页叠加遮罩卡片（`view_window_setting.xml`）】**
> * `"Tips"`（提示）
> * `"Follow below 2 steps to enable Force Stop feature:"`（按以下两步开启“强制停止”功能：）
> * `"Step 1. Scroll to find “Battery Saver”"` / `"Battery Saver"` / `"Off"`（第 1 步：滚动查找“Battery Saver” / 关）
> * `"Step 2. Tap “Battery Saver”and turn the switch on"` / `"Battery Saver"` / `"On"`（第 2 步：点按“Battery Saver”并打开开关 / 开）
> * `"Got it"`（知道了）
>
> **【系统无障碍列表说明与包内储备引导文案】**
> * `"Battery Saver kills background running apps to further save your Battery. To enable this function, please permit Battery Saver to use Accessibility Service. Turn ON the switch to permit access."`（Battery Saver 会关闭后台运行的应用以进一步省电。要启用此功能，请允许 Battery Saver 使用无障碍服务，打开开关以授予访问权限——`power_description`）
> * `"To enable Power Boost, please permit %1$s to use Accessibility Service"`（要启用 Power Boost，请允许 `%1$s` 使用无障碍服务——`power_dialog_message`）
> * `"1. Scroll and Find %1$s"` / `"2. Tap and Click switch to permit Accessibility setting."`（1. 滚动并找到 `%1$s` / 2. 点按开关以允许无障碍设置——`power_optimize_accessibility_overlay_line1/2`）

#### 阶段 3：二段式受限权限串联引导（`MANAGE_WRITE_SETTINGS`）

* **行为序列与强迫交互**：
  1. 当用户开启无障碍服务后，若 `ForceActivity#i()` 检测到 `li.b(context)`（即 `Settings.System.canWrite`）仍为 `false`，应用会进入 `k()` 分支执行第二段授权引导。
  2. `k()` 先在当前页面上方叠加同款全屏遮罩（`this.f`，由 `gz#onClick` 或 `gy#run` 关闭），随即跳转系统 `android.settings.action.MANAGE_WRITE_SETTINGS`（修改系统设置授权页），指导用户进一步开启写入系统设置开关，形成“无障碍 → 修改系统设置”的两段式连续授意链。
* **真实诱骗原话 / 界面文案**：

> **【修改系统设置引导文案】**
> * `"2. Tap and Click switch to permit Write System Settings."`（第 2 步：点按开关以允许写入系统设置——`power_optimize_write_settings_overlay_line2`）

#### 阶段 4：获权回调回拉前台与系统设置页监听能力

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务并完成系统绑定后，`PowerBoostService#onServiceConnected` 立即通过 `new Intent(this, ForceActivity.class)` 重新拉起 `ForceActivity`。
  2. 回到 `ForceActivity` 并再次点击 `Power Boost` 时，`i()` 判定权限齐全，调用 `hl.a().a(c.b())` 并进入 `ForceCleanActivity` 展示清理结果。
  3. 静态配置文件 `res/xml/power_optimize_config.xml` 显示无障碍服务限定 `packageNames = "com.android.settings"`、监听 `typeWindowStateChanged` 且 `canRetrieveWindowContent = true`，具备读取系统设置窗口内容的能力（静态审计未发现 `GLOBAL_ACTION_BACK/HOME` 阻止撤权逻辑，其 `onAccessibilityEvent` 运行期具体拦截与 `xavier.lib` 推广链行为处于静态分析边界之外）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键类与资源锚点**：
  * 引导与遮罩逻辑：`com.coramobile.powerbattery.batterysaver.force.ForceActivity`（`#powerBoost`、`#i`、`#j`、`#k`）、延迟调度 `gv#run`、自动消退 `gw#run`、关闭按钮监听 `gx#onClick` / `gz#onClick`、状态检测 `li#a(Context)` / `li#b(Context)`
  * 无障碍服务：`com.coramobile.powerbattery.batterysaver.force.PowerBoostService#onServiceConnected`
  * 布局与配置：`res/layout/view_window_setting.xml`、`res/xml/power_optimize_config.xml`、`res/values/strings.xml`
* **静态与动态对抗特征**：
  * 引导链路与全部英文提示文本均以明文形式位于 `classes.dex` 及 `res/values/strings.xml`、`res/layout/view_window_setting.xml` 中，未加壳、未使用远端 HTML 承载引导（`assets/policy.html`、`license.html` 仅承载隐私与许可文本）。
  * 核心对抗手法在于 **时序压栈与能力范围隐瞒**：点击跳转系统无障碍设置后延迟 `170ms` 才由 `WindowManager.addView` 压入 `type = 2032/2002`、`flags |= 8`（`FLAG_NOT_FOCUSABLE`）的全屏半透明遮罩，既确保遮罩精准浮于系统设置页面上方引导点击，又因不可聚焦属性规避部分窗口层级采集；同时服务描述仅说明“杀后台省电”，隐去了对 `com.android.settings` 的窗口内容读取配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier: An Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`3f3c4b573f77390cbd852f2b86450979d7d23fcfea43f8836e1b8b194abc5f6d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_3f3c4b573f77390c.apk`
