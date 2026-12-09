# [sample] Android Why am I here? 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 无弹窗静态设置页透明说明与零联网单向引导）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `dev.cena.whyiamhere_7.apk`） · 开源通用分发 · 良性防误报基准样本（`专注自律与防沉迷管控` 品类 1 例，真机复现无障碍引导序列）
* **涉事软件与样本**：应用名 `Why am I here?`（开发者 `cena` 开源专注自律工具，无身份伪装） · 包名 `dev.cena.whyiamhere` · 系统无障碍列表服务名 `Why am I here?` · 无障碍服务类 `dev.cena.whyiamhere.WhyService` · 共现高危权限：无（仅自签名动态广播权限，无 `INTERNET` 与 `SYSTEM_ALERT_WINDOW`） · SHA-256 `82fc2c66db147ae2ec23076a04a50fffee59fcea2b3138c67437c5765f4298c4` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_82fc2c66db147ae2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动设置主页与静态权限说明卡片

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动唯一 LAUNCHER 入口 `dev.cena.whyiamhere.SettingsActivity`（Jetpack Compose 设置主页），`onCreate` 仅调用 `setContent` 渲染设置页面，不弹出任何阻断弹窗、不自动跳转设置、不使用定时器轮询。
  2. 在「Accessibility service」卡片分区中，`SettingsActivity.onResume` 通过 `AccessibilityManager.getEnabledAccessibilityServiceList(-1)` 查询服务状态并展示中性状态文本「Disabled — the goal form and widget are not active」。
  3. 卡片正文如实说明无障碍服务仅用于检测当前打开的选定应用、展示目标并在时间用尽时返回桌面，同时主动声明「你的数据留在手机上，不会读取其他应用内的文字（Your data stays on your phone. Text inside other apps is not read.）」；用户可随时留在本页配置时长提醒、历史记录与应用选择列表，无需被迫授权。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用自有设置主页静态文案（SettingsActivity）】**
> * `"Open apps with a purpose. Make time for what matters."`（带着目的去打开应用。把时间留给重要的事。）
> * `"Disabled — the goal form and widget are not active"`（已禁用 —— 目标填写表单与小组件不生效）
> * `"The service detects the open app, shows your goal, and returns home when time runs out. Your data stays on your phone. Text inside other apps is not read."`（该服务检测当前打开的应用，展示你的目标，并在时间用尽时返回桌面。你的数据留在手机上。不会读取其他应用内的文字。）

![阶段 1 实景（本机实拍真机单帧）：Why am I here? 冷启动直接进入 SettingsActivity 设置主页，以静态卡片说明服务边界并展示 Open service settings 按钮，下方提供时长与目标应用常规配置项](../../../assets/samples/android/82fc2c66db14_raw_frame.png)

#### 阶段 2：按钮入口与受限设置静态告知（非弹窗强迫）

* **行为序列与强迫交互**：
  1. 同一设置页的「Accessibility service」卡片内放置单个可点击按钮「Open service settings」，无倒计时、无伪造系统开关样式、无「立即修复/更新」诱导措辞。
  2. 按钮下方附带两段静态辅助文字：其一为 Android 13+ 受限设置（Restricted Settings）文字告知，提示若系统开关不可用可手动前往「应用信息 → ⋮ → 允许受限设置」（并备注「Names may differ on your phone」），但应用不会自动拉起 `App info` 页面，无图文分步遮罩或 Session 安装器绕过逻辑；其二为省电自启动静态提示，供用户按需参考。
* **真实诱骗原话 / 界面文案**：

> **【设置页按钮与静态受限设置告知文案（SettingsActivity）】**
> * `"Open service settings"`（打开服务设置）
> * `"Android 13+: if the switch is unavailable, open App info → ⋮ → Allow restricted settings. Names may differ on your phone."`（Android 13+：若开关不可用，请打开应用信息 → ⋮ → 允许受限设置。你手机上的名称可能不同。）
> * `"If the service stops working, allow autostart and remove battery restrictions in your phone settings."`（如果服务停止工作，请在手机设置中允许自启动并解除电池限制。）

#### 阶段 3：用户手动跳转系统设置与拒权状态刷新

* **行为序列与强迫交互**：
  1. 仅当用户主动点击「Open service settings」按钮后，`od.a()` 才执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统无障碍列表（全包仅此 1 处跳转，若跳转异常则降级提示 `"Open Accessibility manually in Android settings."`）。
  2. 在系统无障碍列表中，服务条目如实显示为 `Why am I here?`，其 `android:description`（`@string/accessibility_description`）明确写明仅使用活动窗口包名，不存储也不传输屏幕文本、密码和消息；跳转期间无任何悬浮遮罩、WebView 或高仿开关页。
  3. 用户在系统 `Allow Why am I here? to have full control of your device?` 警告弹窗点击 `Deny` 并返回 `SettingsActivity` 后，`onResume` 仅更新 `MutableStateFlow<Boolean>` 刷新状态文本（`Disabled` / `Enabled but not connected` / `Running`），不会自动再次跳转系统设置，用户可永久不授权并继续保留在设置页。
* **真实诱骗原话 / 界面文案**：

> **【系统列表描述、异常降级与状态重连提示文案】**
> * `"Asks for a goal when you open selected apps, reminds you of the time, and returns to the home screen when the session ends. Uses the package name of the active window. Screen text, passwords, and messages are not stored or transmitted."`（在你打开选定应用时询问你的目标，提醒剩余时间，并在会话结束时返回桌面。使用当前活动窗口的包名。不存储也不传输屏幕文本、密码和消息。）
> * `"Enabled but not connected. Turn the service off and on again in Android settings."`（已启用但未连接。请在 Android 设置中关闭再重新开启该服务。）
> * `"Open Accessibility manually in Android settings."`（请在 Android 设置中手动打开无障碍。）

![阶段 3 实景（本机实拍 8 帧真机流转全景）：依次展示 SettingsActivity 设置主页点击 Open service settings、系统无障碍列表 Why am I here?、服务详情页说明、全控制警告弹窗点击 Deny 后安全返回设置主页](../../../assets/samples/android/82fc2c66db14_utg_storyboard.png)

#### 阶段 4：获权后专注倒计时运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 系统绑定 `dev.cena.whyiamhere.WhyService` 后，`onServiceConnected` 仅初始化窗口过滤逻辑并注册 `SCREEN_OFF` / `USER_PRESENT` 广播接收器；业务中 `GateActivity` 为防沉迷目标填写页，而非权限索取页。
  2. 服务仅在计时会话结束时调用 `GLOBAL_ACTION_HOME` 返回桌面（对应正常防沉迷业务），包名监听仅用于提示“已选应用被卸载”，未发现获权后自动点击确认或使用 `GLOBAL_ACTION_BACK` 阻止用户关闭无障碍服务的逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 最小权限与身份一致性**：`AndroidManifest.xml` 中 `uses-permission` 仅含自签名动态广播权限，无 `INTERNET`、`SYSTEM_ALERT_WINDOW` 等高危权限，工程上无法实现云控下发或悬浮遮罩劫持；无障碍服务 `dev.cena.whyiamhere.WhyService` 设置 `android:label="@string/app_name"`（「Why am I here?」），与桌面名一致，无多 `activity-alias`、无空白/换行挤出及同形字伪装，未伪造 `isAccessibilityTool`。
* **无障碍配置与静态代码锚点**：
  * `res/xml/accessibility_service_config.xml` 引用 `@string/accessibility_description`，静态能力位为 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`。
  * 设置主页与状态刷新位于 `dev.cena.whyiamhere.SettingsActivity#onCreate` 与 `#onResume`（通过 `AccessibilityManager.getEnabledAccessibilityServiceList(-1)` 比对 `serviceInfo.packageName` 与 `WhyService.class.getName()` 更新状态流）。
  * 唯一跳转入口位于 `od#a`（构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并执行 `startActivity`），全 DEX 不存在 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转调用。
* **无加壳与无对抗特征**：全包无加壳、无加密载荷、无动态加载 dex、无 WebView 及本地/远端 HTML 引导页，全部界面文案均静态明文存于 `res/values/strings.xml` 与 Compose 代码中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：Why am I here?（dev.cena.whyiamhere_7.apk）](https://f-droid.org/repo/dev.cena.whyiamhere_7.apk)
* **真实下载样本**：
  * SHA-256：`82fc2c66db147ae2ec23076a04a50fffee59fcea2b3138c67437c5765f4298c4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_82fc2c66db147ae2.apk`
