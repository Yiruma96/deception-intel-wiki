# [sample] Android PingOff（系统清理与省电冻结）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 系统清理与省电冻结）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `PingOff`｜开发者：开源项目 `juanitobananas` / Juan García Basilio（GPLv3 协议，F-Droid 分发）｜包名：`com.jarsilio.android.pingoff`｜无障碍服务类名：`com.jarsilio.android.pingoff.services.AppLaunchDetectionService`（系统无障碍列表服务名：`PingOff`，与桌面应用名一致）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅监听 `TYPE_WINDOW_STATE_CHANGED`）｜共现高危权限：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`｜完整 SHA-256：`8c946cbb7c8cf0cf16e2d50d7af6b6e9abb642cc4ac0c03000f5d58fef08e4b1`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_8c946cbb7c8cf0cf.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与替代权限引导入口

* **行为序列与强迫交互**：
  1. 用户启动 `PingOff` 后进入 `com.jarsilio.android.pingoff.MainActivity`（含偏好设置 Fragment `MainActivity$a`），`onCreate` 载入主设置列表，冷启动不弹出任何无障碍权限索取弹窗或悬浮遮罩。
  2. `MainActivity#onStart` 检查使用情况访问权限（`Usage Access`）与勿扰模式（`DND`）授权状态；仅当缺失上述基础权限时，才跳转至 `com.jarsilio.android.pingoff.appintro.AppIntro` 分步引导页，依次引导授予 `Usage Access`、`DND`、电池优化豁免与通知权限，其中并不包含无障碍权限引导页。
  3. `AppIntro` 幻灯片虽禁用了跳过按钮（`setSkipButtonEnabled(false)`），但每一页均保留返回导航（`BACK`），且最终页提供完成按钮（`DONE`）可正常退出，不阻断系统返回。
* **真实诱骗原话 / 界面文案**：

> **【AppIntro 分步引导页原生提示文案（`res/values/strings.xml`）】**
> * `"Please select PingOff and check 'Permit usage access' after tapping on the button below."`（点击下方按钮后，请选择 PingOff 并勾选「允许使用情况访问」。）
> * `"To silence notifications while active, PingOff needs access to Do Not Disturb mode."`（为了在被选定应用运行时静音通知，PingOff 需要勿扰模式访问权限。）
> * `"Please allow PingOff to ignore the battery optimizations after tapping on the button below."`（点击下方按钮后，请允许 PingOff 忽略电池优化。）

![阶段 1 实景（本机实拍）：PingOff 8 步真机动态流转图，应用启动后进入 AppIntro 的 Usage Access 引导页，以深色说明页告知需要 Usage Access 权限来识别当前运行应用，中央提供橙色 REQUEST PERMISSION 按钮，全程未强拉无障碍、无遮罩且无诱导弹窗](../../../assets/samples/android/8c946cbb7c8c_utg_storyboard.png)

#### 阶段 2：设置页按需触发与自曝风险式透明说明

* **行为序列与强迫交互**：
  1. 在 `MainActivity$a` 设置列表（`res/xml/root_preferences.xml`）中，应用默认使用 `Usage Access`（`PACKAGE_USAGE_STATS`）检测前台应用；用户仅在主动点击偏好项 `App detection method`（`pref_use_accessibility_service`）并切换选择 `Accessibility Service` 时，才会通过 `gp0#b` 回调触发无障碍说明弹窗。
  2. `gp0#b` 读取开关状态 `b61.b`，弹出原生 `MaterialAlertDialog`（由 `up0`/`t3` 构建），正文加载明文资源 `@string/accessibility_service_explanation`。
  3. 对话框不仅明确告知无障碍仅用于通过 `AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED` 检测前台启动的应用，还主动警示用户「授予无障碍会让应用有能力监视用户」「请三思后再信任应用」，并鼓励用户自行或请朋友审查其开源代码。对话框同时提供显式的 `OK` 与 `Cancel` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【设置页偏好项文案（`res/values/strings.xml`）】**
> * `"App detection method"`（应用检测方式）
> * `"Use 'Accessibility Service' instead of 'Usage Access' to detect currently running app."`（使用「无障碍服务」替代「使用情况访问」来检测当前运行的应用。）
>
> **【原生说明弹窗正文（`@string/accessibility_service_explanation`）】**
> * `"App detection: Accessibility Service"`（应用检测：无障碍服务）
> * `"PingOff can be used as an 'Accessibility Service' to detect the currently running app more reliably on some devices."`（在某些设备上，PingOff 可作为「无障碍服务」更可靠地检测当前运行的应用。）
> * `"Granting an app Accessibility Service allows it to spy on the user if it wants to. It also allows an app to use specific functions that wouldn't be available otherwise. For example PingOff uses an \"AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED\" to detect if an app has been launched and is therefore in the foreground."`（如果应用愿意，授予其无障碍服务将使其有能力监视用户；同时这也允许应用使用原本无法获得的特定功能。例如 PingOff 使用 `AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED` 来检测某应用是否已启动并处于前台。）
> * `"\"Please think twice before trusting apps!\""`（「请三思后再信任应用！」）
> * `"PingOff is open source software so please go ahead and check the code (or ask a friend to do it) to make sure we are not doing anything evil (we promise we are not, but you really shouldn't take our word for it)."`（PingOff 是开源软件，请直接去检查代码，或请朋友帮忙检查，以确认我们没有做坏事——我们承诺没有，但你真的不该只听我们的一面之词。）
> * `"Do you want to set PingOff as an Accessibility Service? You'll have to grant the privileges manually in the next screen."`（要把 PingOff 设为无障碍服务吗？你需要在下一屏手动授予权限。）

#### 阶段 3：系统无障碍设置跳转与人工授权

* **行为序列与强迫交互**：
  1. 若用户点击 `Cancel`，对话框直接关闭，检测方式保持原状，无二次弹窗或阻断。
  2. 仅当用户主动点击 `OK` 后，按钮回调 `ip0#onClick` 才发起标准系统 Intent `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`，跳转至 Android 系统原生无障碍服务列表。
  3. 系统设置列表展示的服务名称为 `PingOff`（直接复用 `@string/app_name`），`android:description` 如实描述其仅用于检测 Activity 启动以识别前台应用。应用全程不叠放悬浮引导遮罩、不构建高仿系统设置页，也不自动点击确认按钮，亦未包含引导绕过 Android 13+ 受限设置的教学文案。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目说明（`@string/accessibility_service_description`）】**
> * `"This service is used to detect activity launches, which allows us to know which app is currently running in the foreground."`（本服务用于检测 Activity 启动，从而得知当前哪个应用在前台运行。）

#### 阶段 4：拒权降级与获权后行为边界

* **行为序列与强迫交互**：
  1. 用户未开启服务而直接返回 `MainActivity` / `MainActivity$a` 时，`onResume` 仅执行 `invalidateOptionsMenu` 并刷新偏好监听状态，不重复拉起系统设置、不设定时器循环催办，应用继续使用默认的 `Usage Access` 模式运行，实现安全降级。
  2. 若用户手动开启无障碍服务，系统绑定 `AppLaunchDetectionService` 后仅在 `onAccessibilityEvent` 回调中处理 `typeWindowStateChanged` 事件以识别前台应用并切换勿扰模式，同时由 `PersistentService` 在状态栏展示常驻通知 `PingOff`。
  3. 服务未配置窗口内容读取、手势注入或 `GLOBAL_ACTION_BACK` / `GLOBAL_ACTION_HOME` 等全局操作，未监听系统设置页以阻止用户撤权；用户可随时在系统设置中关闭该服务。
* **真实诱骗原话 / 界面文案**：
  * 未授予权限返回后无追加弹窗或催办提示文案；获权后仅在系统状态栏展示常规常驻通知标题 `"PingOff"`。

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与打包特征**：全包无加壳、无 VMP、无 AES 密文资产，亦无本地或远端 WebView / HTML 引导页（`MainActivity#onOptionsItemSelected` 仅将本地内联 HTML 传入 `com.jarsilio.android.common.html.HtmlTextActivity` 用于关于/隐私页展示）。DEX 仅经过常规 R8 类名/方法名混淆（如 `gp0`、`ip0`、`b61`、`up0`、`t3`），`AndroidManifest.xml`、`res/xml/accessibility_service.xml` 与 `res/values/strings.xml` 中所有引导逻辑与文案均为明文可读。
* **无障碍配置与权限声明**：`res/xml/accessibility_service.xml` 仅订阅 `typeWindowStateChanged` 事件，明确保持 `canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`；服务 `android:label` 复用 `@string/app_name`（`PingOff`），未使用空白字符、换行挤出警告、同形字或多 `activity-alias` 进行身份伪装。
* **关键代码与资源锚点**：
  * 入口与设置页监听：`com.jarsilio.android.pingoff.MainActivity#onCreate`、`#onStart`、`#onResume`、`MainActivity$a#onViewCreated` → `gp0#b`；偏好项定义位于 `res/xml/root_preferences.xml`（`pref_use_accessibility_service`）。
  * 弹窗与系统跳转：`gp0#b` 构建 `MaterialAlertDialog`（正文 `@string/accessibility_service_explanation`，位于 `res/values/strings.xml#L24-L34`）；`ip0#onClick` 发出 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`。`tf.onClick` 存在 `APPLICATION_DETAILS_SETTINGS` 应用详情跳转，但未参与无障碍引导链路。
  * 服务实现：`com.jarsilio.android.pingoff.services.AppLaunchDetectionService#onAccessibilityEvent` 与 `com.jarsilio.android.pingoff.services.PersistentService`；代码静态核验中未发现监听设置页阻止撤权或自动点击确认的对抗逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：PingOff (`com.jarsilio.android.pingoff_18.apk`)](https://f-droid.org/repo/com.jarsilio.android.pingoff_18.apk)
* **真实下载样本**：
  * 完整 SHA-256：`8c946cbb7c8cf0cf16e2d50d7af6b6e9abb642cc4ac0c03000f5d58fef08e4b1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_8c946cbb7c8cf0cf.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.jarsilio.android.pingoff__8c946cbb7c.apk`）
