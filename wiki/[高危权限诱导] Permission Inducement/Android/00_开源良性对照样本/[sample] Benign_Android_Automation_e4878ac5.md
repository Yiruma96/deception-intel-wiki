# [sample] [良性对照] Android Automation 合规多权限说明与可取消降级引导实证（e4878ac5）

* **攻击类型**：良性对照样本（无诱导/无遮罩，开源规则自动化工具通过原生说明页与前置 AlertDialog 逐项透明申请权限并支持受限模式降级，用于防误报基准评测）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（`Benign_OSS_2024_2026` 来源池） · 单包静态逆向与真机动态 UTG 实测对照样本（同池样本数：1）
* **涉事软件与样本**：
  * **应用名称 / 开源定位**：`Automation`（开源规则自动化工具，未冒充系统或其他品牌）
  * **包名**：`com.jens.automation2`
  * **无障碍服务类名**：`com.jens.automation2.MyAccessibilityService`（`android:label=@string/app_name`，系统列表显示为 `Automation`）
  * **静态能力位**：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：全局通配（未限定 `packageNames`，`flagDefault`，`onAccessibilityEvent` 为空实现）
  * **共现高危权限**：`BIND_NOTIFICATION_LISTENER_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **SHA-256**：`e4878ac5a7308f886747214168abffa332f8ae5577bcd1ab9ea8d6a41e84df87`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_e4878ac5a7308f88.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.jens.automation2__e4878ac5a7.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 界面原文文案 × 对应实景截图）

#### 阶段 1：冷启动检测缺失权限与主界面受限提示

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动，进入 `com.jens.automation2.ActivityMainTabLayout`（LAUNCHER，`singleTask`），承载 `com.jens.automation2.ActivityMainScreen` 标签页（Overview / Locations / Rules / Profiles）。
  2. `ActivityMainScreen.onCreate` 调用 `ActivityPermissions.needMorePermissions(this)`（仅依据用户已配置的规则与配置档通过 `getRequiredPermissions()` 动态计算所需权限，如 `ActivityManageRule$3.onClick` 场景）。若缺少权限，则以请求码 `7000` 执行 `startActivityForResult(new Intent(this, ActivityPermissions.class), 7000)` 进入权限说明页。
  3. 即使取消权限申请回到主界面，主界面 `tvMainScreenNotePermissions`（`mainScreenPermissionNote`）也仅展示可点击的提示文本，说明应用在受限模式下运行，用户仍可浏览设置、配置规则或使用控制中心。
* **真实诱骗原话 / 界面文案**：

> **【主界面权限提示文案原文（`res/values/strings.xml` `mainScreenPermissionNote`）】**
> * `"Automation requires more permissions to fully function. Click on this text to find out more and request them."`（中文直译：Automation 需要更多权限才能完整运行。点击此文本了解详情并发起申请。）

#### 阶段 2：原生权限说明页（可取消退路）与前置 AlertDialog 逐项教学

* **行为序列与强迫交互**：
  1. `com.jens.automation2.ActivityPermissions` 加载原生布局 `layout/permissions_activity`，标题为 `Required permissions`，正文展示 `permissionsExplanationGeneric`（若携带 `specificPermissionsToRequest` 仅申请特定功能权限，则显示 `permissionsExplanationSmall`）。
  2. `fillExplanationText()` 通过 `Html.fromHtml` 逐条列出当前缺失权限的名称与具体原因（如 `Exclude from battery optimization`），并在下方 `tvPermissionsExplanationSystemSettings` 展示系统设置说明（`systemSettingsNote1/2`）。
  3. 页面底部并列提供明确的取消按钮 `Cancel`（`bCancelPermissions`，对应 `ActivityPermissions$1.onClick` 直接调用 `finish()` 退出并返回受限模式）与继续按钮 `Continue`（`bRequestPermissions`）。
  4. 用户点击 `Continue` 后，`ActivityPermissions$2.onClick` 调用 `requestPermissions(list, false)`，按 `WRITE_SETTINGS` → `DEVICE_ADMIN` → `NOTIFICATION_POLICY` → `SYSTEM_ALERT_WINDOW` → `BIND_ACCESSIBILITY_SERVICE` 的顺序逐项处理。每次跳转系统设置前，均先弹出标题为中性 `info` 的系统原生 `AlertDialog`（`Miscellaneous.messageBox`），如实告知点击 `OK` 后将跳转系统页并选择 `Automation` 授权（例如 `overlayPermissionHint` 提示悬浮窗授权、`accessibilityApiPermissionHint` 提示无障碍 API 授权）。
* **真实诱骗原话 / 界面文案**：

> **【原生权限说明页与前置 AlertDialog 提示原文（`res/values/strings.xml`）】**
> * `"The app is current running in limited mode and has deactivated some features. To fully function it requires permissions. If you want to use all functionality you have to grant the permissions in the following rights dialogues. If you do, not certain rules can not be executed. In the following you are given an explanation for the requested permissions. Click continue, when you are ready to proceed."`（中文直译：应用当前处于受限模式并已停用部分功能。完整运行需要权限。若想使用全部功能，需要在随后的权限对话框中授予权限。否则某些规则将无法执行。下面会说明所申请权限的用途。准备好后点击继续。）
> * `"To enable the feature you just tried to use more permissions are required. Click continue to request them."`（中文直译：要启用您刚才尝试使用的功能，需要更多权限。点击继续进行申请。）
> * `"After clicking OK you'll be sent to a system dialog. Please select Automation there and allow Display over other apps."`（中文直译：点击确定后您将被送到系统对话框，请在其中选择 Automation 并允许“显示在其他应用上层”。）
> * `"After clicking OK you'll be sent to a system dialog. Please select Automation there and allow Allow accessibility API."`（中文直译：点击确定后您将被送到系统对话框，请在其中选择 Automation 并允许“无障碍 API”。）

#### 阶段 3：跳转系统无障碍设置页与服务列表如实呈现

* **行为序列与强迫交互**：
  1. 仅当所需权限列表命中 `BIND_ACCESSIBILITY_SERVICE` 且用户点击前置 `AlertDialog` 的确定按钮后，`OnDismissListener`（`ActivityPermissions$4.onDismiss`）才触发 `ActivityPermissions.requestBindAccessibilityService()`。
  2. 该方法构造标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并附带 `FLAG_ACTIVITY_NEW_TASK`，将用户送至系统“无障碍”设置列表页面。
  3. 系统无障碍列表中服务项名称取 `@string/app_name`（即 `Automation`），描述取 `@string/accessibility_service_explanation`（`Required for certain actions.`），由用户自行决定是否开启，应用不代点确认。全包未出现通过 `ACTION_APPLICATION_DETAILS_SETTINGS` 教唆开启 Android 13+“允许受限设置”的代码（全包唯一的 `APPLICATION_DETAILS_SETTINGS` 位于 `ActivityPermissions$7.onDismiss`，仅用于 Android 10+ 后台定位授权）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项描述原文（`res/values/strings.xml` `accessibility_service_explanation`）】**
> * `"Required for certain actions."`（中文直译：仅用于某些动作。）

#### 阶段 4：拒权返回安全降级与获权后无障碍极简行为

* **行为序列与强迫交互**：
  1. 用户在系统设置页返回后触发 `ActivityPermissions.onActivityResult(requestCodeForPermissionsAccessibility)`：仅当 `havePermission("android.permission.BIND_ACCESSIBILITY_SERVICE")` 为真时才继续后续权限请求；随后 `onResume` 校验 `getRequiredPermissions()`，若未齐备则静默停留在 `ActivityPermissions` 页面，用户可随时点击 `Cancel` 按钮直接退出，不存在定时器重跳、`onResume` 死循环或悬浮窗遮罩。
  2. 在真机运行主界面路径中，用户拒绝或跳过权限后可正常进入 `ActivityMainScreen`（Overview 展示 `Service: OFF` / `Active location: Service is not running`）、`ActivityControlCenter`（配置导入导出、音量校准、默认设置）以及 `ActivitySettings`（通用设置），缺权限启动服务时 `AutomationService.checkStartupRequirements` 仅以 Toast 提示并拒绝启动，属典型良性安全降级。
  3. 若所需权限全部齐备，`onResume` 调用 `setHaveAllPermissions()` 并 `finish()`（同时取消通知 ID `1001`）。`MyAccessibilityService` 的 `onAccessibilityEvent` 与 `onInterrupt` 均为空实现，`onServiceConnected` 仅输出日志，全包无 `dispatchGesture` 与 `getRootInActiveWindow` 调用，`performGlobalAction` 仅在用户显式配置截图规则动作（`Actions.takeScreenshot`）时调用，无任何防撤权或屏蔽设置页退出逻辑。
* **真实诱骗原话 / 界面文案**：
  * `ActivityPermissions.onActivityResult` / `onResume` 返回复查与 `MyAccessibilityService` 服务连接阶段无额外前端弹出话术；真机实测主界面弹窗仅包含一次常规新闻订阅询问（`"Would you like to receive (only important) news about this app on the main screen?..."`，提供 `Yes` / `No` 选项）及系统电池优化原生弹窗（`"Let app always run in background?"`，提供 `Deny` / `Allow` 选项）。

![阶段 4 实景（本机实拍）：Automation 真机 8 帧 UTG 完整流转序列，展示冷启动 ActivityPermissions 原生说明页含 Cancel/Continue 按钮（帧 1）、系统电池优化原生弹窗 Allow（帧 2）、主界面新闻提示弹窗与 Overview 受限状态页 Service: OFF（帧 3–5）、以及 Control center 与 General settings 界面可用且全程无遮罩/无强拉无障碍（帧 6–8）](../../../assets/samples/android/e4878ac5a730_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **完全静态可见、无任何隐藏载体**：全部引导逻辑位于 `classes.dex` 的 `ActivityPermissions` 及其内部类、`res/values/strings.xml` 与 `res/xml/config_accessibility_service.xml`，明文可静态还原；无加壳、无 AES 密文载荷、无远端 HTML、无 WebView、无全屏引导遮罩或高仿系统设置页。
* **无障碍服务静态配置与极简实现**：
  * `res/xml/config_accessibility_service.xml` 中配置 `canRetrieveWindowContent="false"`、`canRequestFilterKeyEvents="false"`、`flagDefault`，`android:label="@string/app_name"`（`Automation`），`android:description="@string/accessibility_service_explanation"`（`Required for certain actions.`），无空白/换行挤出系统警告、无同形字、无多 `activity-alias`、无伪造 `isAccessibilityTool`。
  * `com.jens.automation2.MyAccessibilityService#onAccessibilityEvent` 与 `onInterrupt` 为空实现；`onServiceConnected` 仅打印日志；全包未调用 `dispatchGesture` 或 `getRootInActiveWindow`；`performGlobalAction` 仅在 `Actions.takeScreenshot` 中响应用户规则。
* **核心代码锚点**：
  * `com.jens.automation2.ActivityMainTabLayout#onCreate` & `ActivityMainScreen#onCreate`：判断是否缺权并在缺失时 `startActivityForResult(ActivityPermissions, 7000)`。
  * `com.jens.automation2.ActivityPermissions#onCreate` / `fillExplanationText` / `ActivityPermissions$1.onClick` / `ActivityPermissions$2.onClick`：渲染权限原因列表，绑定 `bCancelPermissions`（直接 `finish()`）与 `bRequestPermissions`。
  * `com.jens.automation2.ActivityPermissions#requestPermissions` & `ActivityPermissions$4.onDismiss` → `requestBindAccessibilityService()`：先弹 `Miscellaneous.messageBox(info, R$string.accessibilityApiPermissionHint)`，确认后以 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` + `FLAG_ACTIVITY_NEW_TASK` 跳转系统无障碍设置。
  * `com.jens.automation2.ActivityPermissions#onActivityResult` / `onResume` / `setHaveAllPermissions`：返回复查与降级停留逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.jens.automation2_149.apk](https://f-droid.org/repo/com.jens.automation2_149.apk)
* **真实下载样本**：
  * 完整 SHA-256：`e4878ac5a7308f886747214168abffa332f8ae5577bcd1ab9ea8d6a41e84df87`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_e4878ac5a7308f88.apk`（数据集原始路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.jens.automation2__e4878ac5a7.apk`）
