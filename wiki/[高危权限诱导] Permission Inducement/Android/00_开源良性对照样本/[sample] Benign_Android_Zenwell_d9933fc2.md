# [sample] [良性对照] Android Zenwell（专注自律与防沉迷管控）合规无障碍界面文案与按需引导实证（d9933fc2）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍与用量访问按需引导）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 开源防沉迷/专注自律工具，公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`Zenwell`（与引导卡片及系统无障碍列表服务名如实一致，未单独声明 `android:label` 而沿用应用名，无伪装）
  * 应用包名：`com.sarangem.zenwell`
  * 无障碍服务类名：`com.sarangem.zenwell.service.AppLockerService`（服务配置 `res/xml/app_blocker_service_config.xml` 存在模板占位残留 `android:settingsActivity="com.example.android.accessibility.ServiceSettingsActivity"`）
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`
  * 完整 SHA-256：`d9933fc2de7f0e9d9aceec44c1e04a066fff43d54a7f3bcd33602a8fafd43242`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_d9933fc2de7f0e9d.apk`（原数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.sarangem.zenwell__d9933fc2de.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动直入主界面与透明权限引导横幅（附跳过入口）

* **行为序列与强迫交互**：
  1. 用户从桌面启动单 Activity 入口 `com.sarangem.zenwell.MainActivity`，`onCreate` 通过 `ComposeView` 加载 `k11.j` 内容，直接进入 `Zenwell` 主界面。
  2. 首页展示日程创建提示与底栏功能入口，同时在权限未授予时于主界面上方渲染 Compose 权限引导卡片，以富文本加粗透明说明需要无障碍权限查看当前打开的应用以管控屏幕时间，并提示使用情况统计访问权限用途；右上角提供显式 `"Skip guide"` 按钮，无全屏遮罩或强制弹窗锁死。
* **真实诱骗原话 / 界面文案**：

> **【主界面常规引导卡片与提示文案（`res/values/strings.xml`）】**
> * `"Create schedules to lock distracting apps. Tap '+' to begin."`（创建日程以锁定让人分心的应用。点击“+”开始。）
> * `"Let’s unlock your focus goals! Zenwell needs <b>Accessibility permission</b> to see which apps are open so it can keep your screen time in check."`（来解锁你的专注目标吧！Zenwell 需要无障碍权限来查看当前打开了哪些应用，以便帮你控制屏幕使用时间。）
> * `"Enable permissions to unlock your focus"` / `"Grant permission"` / `"Enable all"` / `"Skip guide"`（启用权限以解锁你的专注 / 授予权限 / 全部启用 / 跳过引导）
> * `"<b>Usage Statistics Access</b> for Zenwell not enabled. It is required to monitor your app usage and display motivational statistics."`（Zenwell 的使用情况统计访问权限未开启。该权限用于监测应用使用情况并展示激励性统计。）

![阶段 1 实景（本样本真机实采）：Zenwell 冷启动直入真实工具主界面，顶部横幅以明确用途说明请求无障碍权限并附带 Grant permission 与 Skip guide 出口](../../../assets/samples/android/d9933fc2de7f_raw_frame.png)

#### 阶段 2：用户点击授权按钮直跳系统无障碍与用量访问设置

* **行为序列与强迫交互**：
  1. 用户主动点击横幅上的 `"Grant permission"` 按钮后，协程回调执行 `z1#a()` 分发逻辑：`case 0` 直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统无障碍服务列表；`default` 分支则跳转 `android.settings.USAGE_ACCESS_SETTINGS`（配合 `xo2#e` 对 `AppOps "android:get_usage_stats"` 的校验）引导 `PACKAGE_USAGE_STATS` 授权。
  2. 跳转目标为真实系统设置页，未发现 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或“受限设置”分步绕过教学，亦无悬浮窗遮罩或高仿系统开关页。
  3. 用户在系统 `DOWNLOADED APPS` 列表中点入 `Zenwell` 服务详情页时，系统展示 `android:description`（`app_locker_service_description`），并在开启开关时弹出完整控制权警告弹窗（`Allow Zenwell to have full control of your device?` / `Allow` / `Deny`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述与警告弹窗实录（`res/xml/app_blocker_service_config.xml` 与真机 UTG 实采）】**
> * `"Zenwell uses this service to know which app you are using and locks that app to cure your addiction."`（Zenwell 使用此服务了解你正在使用哪个应用，并锁定该应用以戒除成瘾。）
> * 系统权限警告弹窗：`"Allow Zenwell to have full control of your device?"`（允许 Zenwell 完全控制您的设备吗？），按钮：`"Allow"` / `"Deny"`

#### 阶段 3：拒权返回原页安全降级（零重跳循环）

* **行为序列与强迫交互**：
  1. 若用户在系统全权警告框点击 `Deny` 并返回应用，因 `MainActivity` 未覆写 `onResume` 做强制重跳，亦未注册无障碍状态监听反复拉起设置页，应用不会自动跳转。
  2. 真机 8 帧 UTG 实测显示，点 `Deny` 返回主界面后在 `+2.0s` 与 `+10.5s` 均稳定停留在原主界面，权限横幅仍保留供用户按需手动点击，无不可关闭弹窗、无通知骚扰、无锁屏阻断，用户可正常使用首页功能。
* **真实诱骗原话 / 界面文案**：原文未新增其他拒权分支提示文案（保留阶段 1 主界面提示卡片）。

![阶段 3 实景（本样本 8 帧真机 UTG 实测全链路）：依次记录 MainActivity 引导横幅点击 Grant permission -> 系统无障碍列表与 +0.8s/+2.0s 无遮罩停留 -> Zenwell 服务详情页 -> 系统警告框点击 Deny -> 返回主界面并在 +2.0s/+10.5s 稳定安全降级](../../../assets/samples/android/d9933fc2de7f_utg_storyboard.png)

#### 阶段 4：获权后按日程最小化拦截前台应用（无防撤权逻辑）

* **行为序列与强迫交互**：
  1. 系统绑定 `com.sarangem.zenwell.service.AppLockerService` 后，`onServiceConnected()` 启动协程加载用户配置的日程并调用 `setServiceInfo(eventTypes)`；服务内部 `a()` 方法会根据日程状态动态收缩 `eventTypes`（从 `2080` 收缩至 `32`）。
  2. `onAccessibilityEvent` 仅以 2000 毫秒节流处理 `typeWindowStateChanged`（`0x20`）与窗口内容变化（`0x800`）事件，交由 `ab2.r` 解析前台应用包名并按日程执行锁定（锁定前发出通知提醒，并调用 `PERFORM_GLOBAL_ACTION` 将被拦截应用退回桌面）。
  3. 服务不监听键盘输入或收集屏幕文本，亦不监听设置页阻止用户撤销授权。
* **真实诱骗原话 / 界面文案**：

> **【应用锁定前功能通知文案（`res/values/strings.xml#app_lock_notification_message`、`app_lock_notification_description`）】**
> * `"%1$s would soon lock %2$s"` / `"Send a notification before locking the app again."`（`%1$s` 即将锁定 `%2$s` / 再次锁定应用前发送通知。）

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：`classes.dex` 未加壳，全部关键逻辑静态可见，UI 为 Jetpack Compose 原生实现（单 `MainActivity` + `ComposeView`），无 WebView、远端 HTML 或密文二阶段载荷。仅 Compose 可组合函数名受常规 R8 混淆（如 `k11.j`），所有文案资源明文存于 `res/values/strings.xml`（含多语言）。
* **核心代码与资源锚点**：
  * 入口与主界面：`com.sarangem.zenwell.MainActivity.onCreate`（挂载 `k11.j`）
  * 权限设置统一跳转：`z1#a`（`case 0` → `android.settings.ACCESSIBILITY_SETTINGS`；`default` → `android.settings.USAGE_ACCESS_SETTINGS`）
  * 用量权限校验：`xo2#e`（`AppOps "android:get_usage_stats"`）
  * 无障碍服务实现与配置：`com.sarangem.zenwell.service.AppLockerService.onServiceConnected` / `onAccessibilityEvent` / `a()`、`res/xml/app_blocker_service_config.xml`
  * 文案资源：`res/values/strings.xml`（`home_screen_description`、`accessibility_service_permission`、`app_locker_service_description`、`grant_permission`、`enable_all`、`app_lock_notification_message`）
* **最小化行为与防误报鉴别特征**：桌面显示名与无障碍列表服务名均如实为 `Zenwell`，无同形字、空白/换行挤出警告、多 `activity-alias` 或伪造 `isAccessibilityTool`；`app_locker_service_config.xml` 虽残留开发模板 `android:settingsActivity="com.example.android.accessibility.ServiceSettingsActivity"`（应用内无该类，仅可能导致列表页设置图标无响应），不构成恶意伪装。DEX 中的 `PERFORM_GLOBAL_ACTION` 仅用于将被拦截应用退回桌面，不涉及撤权阻止。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zenwell v17 开源安装包分发源（F-Droid Repo）](https://f-droid.org/repo/com.sarangem.zenwell_17.apk)
* **真实下载样本**：
  * 完整 SHA-256：`d9933fc2de7f0e9d9aceec44c1e04a066fff43d54a7f3bcd33602a8fafd43242`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_d9933fc2de7f0e9d.apk`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.sarangem.zenwell__d9933fc2de.apk`
