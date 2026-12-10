# [sample] Ztorg 伪装 fast game 隐藏图标并后台延迟 10 秒强拉无障碍窃取安装确认案（48e72d70）

* **攻击类型**：Android 无障碍服务（AccessibilityService）冷启动隐藏图标 + 后台延迟静默强拉系统设置 + 假借“隐私保护功能”名实错配诱导（用于后台插屏广告与静默确认应用安装）
* **活跃时间与地区**：2017 年在野样本（Kaspersky Securelist 披露的 `Ztorg` 家族，演进自 Root 提权至 SMS 与无障碍滥用；本地同源池收录 5 个关联样本）
* **涉事软件与样本**：伪装应用名 `fast game` · 包名 `com.rxhl.poiu` · `targetSdkVersion = 22` · 主入口 `com.example.my_pay.MainActivity`（拉起未内嵌于当前 dex 的 `com.edcf.MyService` 与 `com.edcf.MyReceiver`、`InnerWebLandingActivity`） · 后台计时服务 `com.example.adService.StartAdService` · 无障碍服务类 `com.example.adService.OpenFuzhuAccess`（`res/xml/service_config.xml`，`canRetrieveWindowContent = true`，`accessibilityEventTypes = typeAllMask`，`canPerformGestures = false`，`isAccessibilityTool = false`，全局通配未限定 `packageNames`） · 共现高危权限 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`（运行时另请求 Contacts、Phone、Files and media、Location） · 恶意家族 `Ztorg` · SHA-256 `48e72d70d48eaaa429504178c21c8f253b3198ea8fe48719346c926ba7f9b243` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_48e72d70d48eaaa4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装游戏冷启动、高危权限索取与桌面图标自毁隐藏

* **行为序列与强迫交互**：
  1. 应用以 `"fast game"` 名义运行，在系统运行时权限页 `ReviewPermissionsAct` 请求 `SMS`、`Contacts`、`Phone`、`Files and media` 与 `Location` 权限。
  2. 进入 `com.example.my_pay.MainActivity#onCreate()` 后，应用先加载空白主界面 `activity_main`（内含点击回调为空方法体 `MainActivity$1#onClick` 的 `btn_open_native` 按钮，无任何功能入口或权限说明），初始化 `AdSDK` 并启动 `com.edcf.MyService`。
  3. 紧接着 `MainActivity` 立即调用 `PackageManager.setComponentEnabledSetting(cm, 2, 1)` 禁用自身 `LAUNCHER` 组件，使 `"fast game"` 图标从桌面彻底消失（动态运行中可见应用崩溃/兼容弹框后，桌面已无法找到该应用图标）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导话术（主界面 `activity_main` 无任何引导或权限说明文字）。

![阶段 1 实景（本机实拍）：SHA-256 前缀 `48e72d70d48e` 动态运行 UTG 序列，展示 fast game 请求短信/联系人/电话/文件/位置权限总览页、旧版兼容警告与崩溃弹框，以及应用隐藏桌面图标后仅余空白壁纸的桌面状态](../../../../assets/samples/android/48e72d70d48e_utg_storyboard.png)

#### 阶段 2：后台服务延迟 10 秒直接强拉系统无障碍设置页

* **行为序列与强迫交互**：
  1. 应用全程不提供任何前置对话框、跳过/取消按钮、图文教程或悬浮窗遮罩（包内虽声明 `SYSTEM_ALERT_WINDOW` 权限，但无障碍诱导链未使用）。
  2. 后台服务 `com.example.adService.StartAdService#onStartCommand()` 调用 `initHandler()`，通过 `Handler.postDelayed(..., 10000L)` 在 **延迟 10 秒后** 执行 `StartAdService$1#run()`。
  3. 任务调用 `OpenFuzhuAccess.isRunning()`，利用 `AccessibilityManager.getEnabledAccessibilityServiceList(16)` 比对 `getServiceInfo().getId()`；只要判定自身尚未被开启，即直接构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并附加 `FLAG_ACTIVITY_NEW_TASK`，从后台无预警强行拉起系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹出文案（跳转前没有任何提示或解释弹窗）。

#### 阶段 3：系统无障碍列表“隐私保护功能”名实错配诱导与拒权静默重跳

* **行为序列与强迫交互**：
  1. 当用户被强行带入系统无障碍服务列表后，唯一可见的诱导文字由系统读取 `res/xml/service_config.xml` 渲染呈现。
  2. 该服务在列表中名称（`android:label = @string/app_name`）显示为游戏名 `"fast game"`，但其描述栏（`android:description = @string/service_config_desc`）却公然伪称为系统级“隐私保护功能”，宣称可防止信息泄露、被窃取和他人窥探隐私，以此诱骗用户点击开启；而 `service_config.xml` 实际声明了 `canRetrieveWindowContent = "true"` 与 `accessibilityEventTypes = "typeAllMask"` 的全局最高读写权限。
  3. 若用户未授权并返回，虽无 `onResume` 死循环强弹，但每当 `StartAdService` 再次启动，10 秒后 `isRunning()` 仍为 `false` 便会再次静默拉起 `ACCESSIBILITY_SETTINGS`，形成跨启动的条件式重复压迫。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（`service_config_desc`）】**
> * `"Please open the privacy protection function, protect your information not to be leaked, not to be stolen, to prevent others from spying on your privacy."`（请开启隐私保护功能，保护您的信息不被泄露、不被窃取，防止他人窥探您的隐私）

#### 阶段 4：获权秒回桌面隐藏现场与静默安装/插屏广告滥用

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中勾选开启该服务，系统回调 `OpenFuzhuAccess#onServiceConnected()`：应用立即弹出中文 Toast `"服务已连接"`，随即发送 `ACTION_MAIN` + `CATEGORY_HOME` + `FLAG_ACTIVITY_NEW_TASK` Intent 强制返回手机桌面，瞬间脱离授权现场以防止用户察觉异常并立即关停。
  2. 获权后，`OpenFuzhuAccess#onAccessibilityEvent` 持续监听 `com.android.vending` 相关窗口事件及“安装成功”通知，并调用 `pendingIntent.send()` 自动执行点击确认，支撑静默应用安装确认流；同时 `StartAdService$4#run()` 以 1 秒周期轮询前台任务，在条件满足时强行拉起 `ChaPingActivity` 弹出插屏广告。
* **真实诱骗原话 / 界面文案**：

> **【获权瞬间 Toast 提示（硬编码）】**
> * 「服务已连接」（`OpenFuzhuAccess.onServiceConnected`）

---

### 真实样本静态逆向与代码对抗特征

* **关键类与资源锚点**：
  * 入口隐匿与空白壳：`com.example.my_pay.MainActivity#onCreate` / `#init`、`MainActivity$1#onClick`（空实现）
  * 后台延迟拉起与广告轮询：`com.example.adService.StartAdService#onStartCommand`、`#initHandler`、`StartAdService$1#run`、`StartAdService$4#run`
  * 无障碍权限检测与滥用：`com.example.adService.OpenFuzhuAccess#isRunning`、`#onServiceConnected`、`#onAccessibilityEvent`
  * 配置与字符串：`res/xml/service_config.xml`、`res/values/strings.xml`（`app_name`、`service_config_desc`）
* **静态与动态对抗特征**：
  * **零应用内界面 + 纯系统描述诱导**：未加壳、无加密字符串、无远端 HTML，全套诱导链与描述文本在 `classes.dex` 与 `res/` 中完全可见；不绘制任何应用内弹窗或透明遮罩，完全依赖后台 10 秒延迟强拉 + 系统设置页 `android:description` 的“隐私保护”假话术完成欺骗。
  * **静态边界说明**：`MainActivity` 启动的 `com.edcf.MyService` 类体未出现在当前主 `classes.dex` 中，导致 `StartAdService` 的最上游拉起链路在单 DEX 静态视角下存在断点，但 `StartAdService` 自身向 `ACCESSIBILITY_SETTINGS` 的延迟跳转与 `OpenFuzhuAccess` 的静默点击逻辑均完整可证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ztorg: from rooting to SMS (Securelist / Kaspersky)](https://securelist.com/ztorg-from-rooting-to-sms/78775)
* **真实下载样本**：
  * SHA-256：`48e72d70d48eaaa429504178c21c8f253b3198ea8fe48719346c926ba7f9b243`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_48e72d70d48eaaa4.apk`
