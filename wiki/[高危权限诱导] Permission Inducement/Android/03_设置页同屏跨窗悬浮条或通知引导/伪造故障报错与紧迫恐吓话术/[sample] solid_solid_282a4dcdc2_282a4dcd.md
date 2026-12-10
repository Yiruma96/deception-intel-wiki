# [sample] solid（Dr. Security）Android 双入口电池优化诱导无障碍与反射强停抗撤权样本剖析（282a4dcd）

* **攻击类型**：高危权限诱导 · 假冒安全与电池优化工具（Android 无障碍服务滥用、分散双入口诱导、延时压栈指引、教唆忽略隐私警告与反射强停抗撤权）
* **活跃时间与地区**：2018 年在野活跃（Trend Micro 于 2018 年 1 月披露同家族伪装安全工具通过 Google Play 传播并弹窗推销广告及追踪定位） · 全球 Android 用户 · 同族 `solid` 样本池共收录 60 例相关样本
* **涉事软件与样本**：桌面显示名：`Dr. Security` · 包名：`com.clean.antivirus.security` · 恶意家族：`solid` · 无障碍服务类名：`com.anti.security.service.BatteryOptimizeService`（系统服务标签 `Dr. Security`） · 共现高危权限：`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 样本 SHA-256：`282a4dcdc285324befe001e4dbf791cfce76eeea190d1a1dc68425ce9ea2aee9` · 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_282a4dcdc285324b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动权限索取、预勾选协议与虚假危险扫描恐吓

* **行为序列与强迫交互**：
  1. 应用冷启动首先拉起 `ReviewPermissionsAct` 请求电话、文件媒体、联系人、相机、位置、通话记录、短信与身体活动等敏感权限。
  2. 进入 `StartPageActivity` 后，应用关闭旧版 Android 兼容警告框，展示默认已勾选的隐私政策及含赞助内容的功能协议（Auto Clean, Smart Lock, Smart Swipe, Call End, WiFi Optimizer），点击 `START` 进入主扫描页 `MainActivity`。
  3. 主页展示橙色圆环“RISKY / NEVER SCANNED BEFORE”与 `SCAN` 按钮；点击扫描并完成 100% 假扫描动画后，进入红色背景的结果页 `ScanResultActivity`，展示“IN DANGER / 4 problem(s)”，罗列“Security Grant Failed”“Real-time protection”“System Vulnerability”等告警卡片，并以“若卸载 Dr. Security 设备将失去保护”诱导点击 `GRANT`、`ENABLE NOW` 或 `RESOLVE ALL`。
* **真实诱骗原话 / 界面文案**：

> **【启动协议与假扫描结果页实采文案】**
> * `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（“我同意开启自动清理、智能锁、智能滑动、通话结束、WiFi 优化（可能包含赞助内容）”）
> * `"RISKY"` / `"NEVER SCANNED BEFORE"` / `"IN DANGER"` / `"4 problem(s)"`（“存在风险” / “从未扫描过” / “处于危险中” / “4 个问题”）
> * `"Security Grant Failed — Grant for full & advanced protection — No private data will be collected — GRANT"`（“安全授权失败 — 授予完整与高级保护 — 不会收集私人数据 — 授予”）
> * `"Real-time protection — No more virus or privacy leak — Device will be out of protection if Dr. Security is uninstalled — ENABLE NOW"`（“实时保护 — 不再有病毒或隐私泄露 — 若卸载 Dr. Security 设备将失去保护 — 立即启用”）

![阶段 1 实景（本样本实采）：Dr. Security 从系统权限页、预勾选启动页到 IN DANGER 告警引导开启防护权限](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：悬浮窗前置铺垫与双入口无障碍授权引导

* **行为序列与强迫交互**：
  1. 应用通过原生悬浮窗引导对话框 `ns.pi` 先行索取悬浮窗权限（跳转 `ACTION_MANAGE_OVERLAY_PERMISSION`）作为前置铺垫，并将无障碍授权入口分散至两处二级页面。
  2. **入口 A（权限引导列表）**：在 `com.anti.security.activity.GrantPermissonsActivity` 中，当用户点击图标 ID 为 `2130837588` 的“无障碍”列表项且 `BatteryOptimizeService.a()` 返回 `false` 时，`GrantPermissonsActivity$4.onClick` 不经二次确认直接调用 `ns.pa.a(Activity, int)` 跳转系统无障碍设置。
  3. **入口 B（电池省电页面弹窗）**：在 `com.anti.security.activity.BatterySaverSelectActivity.onCreate` 中构造原生对话框 `ns.qf`（布局 `dialog_battery_accessibility_layout`），当用户点击省电优化时弹出；弹窗宣称使用无障碍停止不必要应用可将电池续航与手机性能提升 50% 以上，点击启用按钮（`qf$2 → onEnable()`）后同样调用 `ns.pa.a(...)` 执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳往系统无障碍列表。
* **真实诱骗原话 / 界面文案**：

> **【双入口权限引导与省电弹窗逐字原话】**
> * `"Please find and enalbe Dr. Security for system optimization and phone security."`（“请找到并启用 Dr. Security，用于系统优化与手机安全保护。” 注：原文含拼写错误 `enalbe`）
> * `"Dr. Security use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（“Dr. Security 使用无障碍功能帮你停止不必要的应用，可将电池续航与手机性能提升 50% 以上。”）

#### 阶段 3：跳设置 1 秒后压栈指引页与教唆忽略系统隐私警告

* **行为序列与强迫交互**：
  1. 跳往系统 `ACCESSIBILITY_SETTINGS` 后，`onEnable()` 内的 `mHandler.postDelayed(BatterySaverSelectActivity$8, 1000L)` 在 1 秒后触发 `showAccessibilityToast()`，启动无标题栏的 `com.anti.security.activity.AccessibilityDialogActivity`（将 `Intent` 附加字段 `content` 写入 `TextView`）压栈覆盖在系统设置页之上；该指引页本身不设启用或跳过按钮，通过与设置页交替压栈持续施压。
  2. 若用户未授权并返回，`GrantPermissonsActivity.onResume` 调用 `updateData()` 刷新列表并保留未开启状态，每次再次点击都会重新触发“跳设置 + 1 秒后压栈指引页”流程。
  3. 当用户在系统无障碍列表中查看 `Dr. Security` 的服务说明（`android:description`）时，文案以优化设备功能与保证隐私和个人数据绝对安全作为伪装，并在末尾直接教唆用户忽略系统隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【压栈指引页与系统无障碍服务描述逐字原话】**
> * `"To prevent apps from restarting and save battery power, please find and enable Dr. Security."`（“为防止应用自动重启并节省电量，请找到并启用 Dr. Security。”）
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Dr. Security only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n    You can have the privacy warning ignored."`（“无障碍可阻止不需要的应用重新打开，还能延长电池寿命与耐用度。Dr. Security 仅用于优化设备功能，我们保证你的隐私和个人数据完全安全。你可以忽略隐私警告。”）

#### 阶段 4：反射读取系统按钮文案并自动点击强停以抗撤权

* **行为序列与强迫交互**：
  1. `BatteryOptimizeService` 获权启动后，在 `onCreate()` 中通过 `createPackageContext("com.android.settings", 3)` 跨包反射读取系统设置应用的按钮字符串资源，包括 `force_stop`、`dlg_ok`、`yes`（针对小米系统额外读取 `finish_application`）。
  2. `onAccessibilityEvent` 仅处理包名为 `com.android.settings` 的 `TYPE_WINDOW_STATE_CHANGED` 事件，在 `InstalledAppDetailsTop`、`InstalledAppDetailsActivity` 及常规设置页中通过 `findAccessibilityNodeInfosByText` 匹配上述按钮文本并调用 `performAction(ACTION_CLICK)`（`16`）；辅助方法 `a(AccessibilityEvent)` 还会进一步对 `android.widget.Button` 节点实施强制点击。
  3. 借此在用户进入应用详情页试图停用或卸载 `Dr. Security` 时，服务代替用户瞬间确认“强行停止 / 确定”，阻断用户手动撤权与卸载操作。
* **真实诱骗原话 / 界面文案**：本阶段为无障碍后台自动化点击操作（反射匹配系统 `force_stop` / `dlg_ok` / `yes` / `finish_application` 按钮），无新增前端诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置与能力声明（`res/xml/top_accessbility.xml`）**：
  * 服务声明：`com.anti.security.service.BatteryOptimizeService`，`android:label="Dr. Security"`，`android:description="@string/boost_tag_acc_kill_service_description"`（位于 `res/values/strings.xml` 第 157 行）。
  * 核心能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、开启 `flagReportViewIds`，未限定 `packageNames`（全局监听）。
* **短包名混淆与核心代码锚点**：
  * 代码层采用 `ns.pa`、`ns.qf`、`ns.pi` 等短包名混淆。
  * 双入口跳转与压栈：`com.anti.security.activity.GrantPermissonsActivity$4#onClick` 与 `com.anti.security.activity.BatterySaverSelectActivity#onEnable` 均调用 `ns.pa#a(android.app.Activity, int)` 跳转系统设置，并通过 `BatterySaverSelectActivity#showAccessibilityToast` 延时 1000ms 拉起 `com.anti.security.activity.AccessibilityDialogActivity#onCreate`。
  * 反射抗撤权：`com.anti.security.service.BatteryOptimizeService#onCreate` 跨包反射读取系统按钮文案，`#onAccessibilityEvent` 与 `#a(android.view.accessibility.AccessibilityEvent)` 自动触发 `performAction(16)` 点击。
* **静态可见性与资源边界**：无障碍全链路代码、布局（`dialog_battery_accessibility_layout`）与 `strings.xml` 文案全部明文位于 `classes.dex` 与本地资源中，无加壳、无 AES 载荷、无远端 HTML 下发（`assets/privacy.html` 与 `terms.html` 为本地静态导出的隐私政策/条款页面）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users' Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * 样本 SHA-256：`282a4dcdc285324befe001e4dbf791cfce76eeea190d1a1dc68425ce9ea2aee9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_282a4dcdc285324b.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__282a4dcdc2.apk`
