# [sample] Android Nudge（专注自律与防沉迷管控）合规无障碍按需引导良性对照样本（3d1b87e5）

* **攻击类型**：良性对照样本（Benign Control · 专注自律与防沉迷管控类应用，主界面内嵌卡片透明说明并如实引导系统无障碍及受限设置）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`Nudge`（F-Droid 开源专注自律应用 · 专注自律与防沉迷管控）
  * **包名**：`com.nitulshah.nudge`
  * **系统无障碍服务名称（`android:label`）**：`Nudge Scroll Tracker`
  * **无障碍服务类名**：`com.nitulshah.nudge.MyAccessibilityService`
  * **静态能力配置**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局通配监听（订阅 `typeViewScrolled|typeViewTextChanged|typeWindowStateChanged`）
  * **共现权限**：`SYSTEM_ALERT_WINDOW`（可选悬浮计数气泡功能使用）
  * **样本 SHA-256**：`3d1b87e5238ad6687eb5d90e3a594289fcacd2b29519c1718b6ffb1ee29aa48f`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_3d1b87e5238ad668.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.nitulshah.nudge__3d1b87e523.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动进入主界面与内嵌卡片透明说明

* **行为序列与强迫交互**：
  1. `com.nitulshah.nudge.MainActivity.onCreate` 冷启动后初始化 `FIRST_LAUNCH_DATE`、注册午夜重置 Worker、按需申请 `POST_NOTIFICATIONS` 并挂载 Jetpack Compose 主界面，无全屏遮罩、无强阻断弹窗或 `AlertDialog` 拦截。
  2. 主界面内通过内嵌 Compose Card 卡片（`S1.E.d`）呈现功能说明：`Turn on scroll tracking`，清晰告知应用利用 Android 无障碍服务统计滚动和解锁次数，在开启之前不追踪任何内容、不生成评分，并展示绿色 `Open accessibility settings` 按钮及并列的可选悬浮窗权限按钮 `Allow display over other apps`。
  3. 卡片下方同时正常展示计数仪表板（`0 Scrolls`、`0 Unlocks`、`- Screen Time`）与底部 `Home` / `History` 导航栏，未强制阻塞用户浏览应用其他区域。
* **真实诱骗原话 / 界面文案**：

> **【主界面内嵌说明卡片原文（良性透明功能与边界说明）】**
> * `"Turn on scroll tracking"`（开启滚动追踪）
> * `"Nudge counts scrolls and unlocks with an Android accessibility service. Nothing is tracked, and there's no score, until it's on."`（Nudge 通过 Android 无障碍服务统计滚动与解锁次数。在开启之前不会追踪任何内容，也不会生成评分。）
> * `"Find Nudge under Downloaded apps (or Installed apps) and switch it on."`（在「已下载的应用」（或「已安装的应用」）中找到 Nudge 并打开开关。）
> * `"Optional: allow Display over other apps to show the floating scroll-count bubble."`（可选：允许「显示在其他应用上层」，以显示悬浮的滚动计数气泡。）

![阶段 1 实景（本机实拍）：Nudge（com.nitulshah.nudge）主界面高清实拍图，展示深色主题下的内嵌 Compose Card（Turn on scroll tracking）、绿色 Open accessibility settings 按钮、明确标注 Optional 的悬浮窗授权按钮以及底部 Scrolls / Unlocks / Screen Time 统计面板](../../../assets/samples/android/3d1b87e5238a_raw_frame.png)

#### 阶段 2：按需跳转系统无障碍列表及 Android 13+ 受限设置官方路径说明

* **行为序列与强迫交互**：
  1. 用户主动点击卡片主按钮 `Open accessibility settings` 后，`S1.u.c`（case 2）以 `FLAG_ACTIVITY_NEW_TASK` 发起官方 `android.settings.ACCESSIBILITY_SETTINGS` 跳转，进入系统无障碍服务列表中的 `Nudge Scroll Tracker` 条目及详情开关页。
  2. 在 `SDK_INT >= 33`（Android 13+）环境下，卡片内 `S1.E.d` 分支提供受限设置官方路径说明与跳转按钮（`S1.u.c` case 3 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`，指向 `package:com.nitulshah.nudge`），说明如遇选项呈灰色或显示 `Restricted setting` 时可在「应用信息」右上角菜单中开启「允许受限设置」。该提示纯属 AOSP 官方流程如实说明，无恐吓、无假故障、无 Session 安装器绕过或伪造安装包投递。
  3. 另一按钮（`S1.u.c` default 分支 / `S1.U.c` case 1）供用户可选开启悬浮窗气泡（`android.settings.action.MANAGE_OVERLAY_PERMISSION`），明确标注 `Optional`，拒绝授权不影响核心统计功能。
* **真实诱骗原话 / 界面文案**：

> **【Android 13+ 受限设置官方说明及系统无障碍服务描述原文】**
> * `"Is Nudge greyed out or showing \"Restricted setting\"? Open App info, tap the ⋮ menu, choose Allow restricted settings, then try again."`（Nudge 显示为灰色或提示「受限设置」？打开应用信息，点右上角 ⋮ 菜单，选择「允许受限设置」，然后重试。）
> * `"Nudge Scroll Tracker"`（系统无障碍列表服务名称）
> * `"Nudge counts your scrolls to help you track your phone use. It only learns that a scroll happened and in which app. It cannot read text or anything else on your screen."`（Nudge 统计你的滚动次数，帮助你了解手机使用情况。它只会知道发生了一次滚动以及发生在哪个应用里，无法读取屏幕上的文字或其他任何内容。）

#### 阶段 3：拒权返回与良性降级（无遮罩、无死循环）

* **行为序列与强迫交互**：
  1. 真机测试在系统无障碍详情页弹出系统安全警告弹窗（`Allow Nudge Scroll Tracker to have full control of your device?`）时点击 `Deny` 拒绝授权，随后返回应用主界面。
  2. 全程未在系统设置页上方绘制任何半透明悬浮遮罩或高仿开关页（`WindowManager` 叠层未用于设置页）。
  3. 返回主界面后，`MainActivity.onResume` 仅执行 `LAST_SCROLL_DATE` 与 `DayBoundary.today()` 的跨日计数重置，不检查或重跳无障碍设置页，无 `Timer` 定时拉起；应用保持正常可浏览状态，仅功能降级为无滚动计数、无评分，等待用户按需再次点击。
* **真实诱骗原话 / 界面文案**：本阶段未弹出新提示或拦截文案，沿用阶段 1 主界面内嵌卡片显示。

![阶段 3 实景（本机实拍）：Nudge（com.nitulshah.nudge）8 步真机 UTG 流转全图，展示主界面内嵌卡片点击跳转系统无障碍列表（Nudge Scroll Tracker）、服务详情页、系统警告对话框点 Deny 后安全返回主界面且未发生死循环重跳的完整链路](../../../assets/samples/android/3d1b87e5238a_utg_storyboard.png)

#### 阶段 4：获权后本地滚动计数与休息提醒（无防撤权）

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务后，`MyAccessibilityService` 在 `onAccessibilityEvent` 中按应用包名与滚动事件做本地计数（由 `TelemetryFlushWorker` 本地聚合），主界面再次进入时由 `l2.a.x` 读取 `Settings.Secure.accessibility_enabled` / `enabled_accessibility_services` 刷新卡片状态。
  2. 当滚动达到阈值时，由 `MyAccessibilityService.checkIntervention` 发出本地通知并在点击后展示 `InterventionActivity` 休息干预界面，若开启可选气泡则显示 `_isBubbleVisible` 数字气泡。
  3. 服务未声明 `canRetrieveWindowContent`，代码侧未见节点文本读取或联网上报路径，也未包含 `GLOBAL_ACTION_BACK`/`HOME` 防撤权或自动点击确认逻辑。
* **真实诱骗原话 / 界面文案**：

> **【获权后本地防沉迷干预提醒原文（正常业务提示）】**
> * `"You're scrolling fast"`（你滚动得太快了）
> * `"Take a breath? Tap to take a break."`（需要喘口气吗？点击休息一下。）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与配置细节**：全部引导逻辑位于 `classes.dex`（Kotlin/Compose，仅常规 R8 类名混淆如 `S1.E`、`S1.u`、`S1.U`、`l2.a`）与明文 XML 资源中，无加壳、无密文二阶段载荷、无 `WebView`、无 `assets/*.html` 引导页。
* **核心代码锚点**：
  * `S1.E#d`：渲染主界面内嵌 Compose Card 及 `SDK_INT >= 33` 受限设置官方路径提示。
  * `S1.u#c` / `S1.U#c`：按分支发起官方 `android.settings.ACCESSIBILITY_SETTINGS`（case 2）、`android.settings.APPLICATION_DETAILS_SETTINGS`（case 3）与 `android.settings.action.MANAGE_OVERLAY_PERMISSION`（default / case 1）。
  * `l2.a#x`：读取 `Settings.Secure` 判断服务连接状态；`MainActivity#onResume` 仅做跨日计数重置，不拦截或重跳。
  * `res/xml/accessibility_service_config.xml`：配置 `feedbackGeneric`、无 `flagRetrieveInteractiveWindows`、无 `canRetrieveWindowContent`、`isAccessibilityTool=false`；仅技术配置层面订阅了 `typeViewScrolled|typeViewTextChanged|typeWindowStateChanged`，但 `MyAccessibilityService` 代码中并未读取或上报节点文本。
* **三方身份一致性**：桌面名 `Nudge`、服务标签 `Nudge Scroll Tracker` 与 `android:description`（`strings.xml` 第 14 行 `accessibility_description`）均如实说明仅统计滚动所在应用且无法读取屏幕文字，无空白挤出、同形字或 `activity-alias` 伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.nitulshah.nudge_18.apk）](https://f-droid.org/repo/com.nitulshah.nudge_18.apk)
* **真实下载样本**：
  * **SHA-256**：`3d1b87e5238ad6687eb5d90e3a594289fcacd2b29519c1718b6ffb1ee29aa48f`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_3d1b87e5238ad668.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.nitulshah.nudge__3d1b87e523.apk`）
