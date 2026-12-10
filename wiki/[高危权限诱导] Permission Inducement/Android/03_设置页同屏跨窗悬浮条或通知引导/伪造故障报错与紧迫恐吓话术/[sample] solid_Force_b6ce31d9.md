# [sample] solid（Powerful Security）Android 省电清理伪装诱导无障碍与防撤权强停样本剖析（b6ce31d9）

* **攻击类型**：高危权限诱导 · 假冒安全与省电清理工具（Android 无障碍服务滥用、设置页延时压栈遮罩、教唆忽略系统隐私警告与自动点击强停抗卸载）
* **活跃时间与地区**：2018 年在野活跃（Trend Micro 于 2018 年 1 月披露同家族伪装安全工具通过 Google Play 传播并弹窗推销广告及追踪定位） · 全球 Android 用户 · 同族 `solid` 样本池共收录 60 例相关样本
* **涉事软件与样本**：桌面显示名：`Powerful Security` · 包名：`com.antivirus.powerful.security`（归档标识 `Force`） · 恶意家族：`solid` · 无障碍服务类名：`com.anti.security.service.BatteryOptimizeService`（底层实现 `ns.ne` / `TopAccessibilityService`，服务标签 `@string/app_name` 即 `Powerful Security`） · 共现高危权限：`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 样本 SHA-256：`b6ce31d96ffd135ddc9e4819af09d5decc14af8e464fa93ee33e82623293d89a` · 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_b6ce31d96ffd135d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动权限索取、预勾选协议与虚假危险扫描恐吓

* **行为序列与强迫交互**：
  1. 应用安装首次启动时先通过 `ReviewPermissionsAct` 请求电话、文件媒体、联系人、相机、位置、通话记录与身体活动等运行时权限，随后进入启动页 `an.sc.clean.act.smstapge`（`SplashTheme`）。
  2. 关闭旧版 Android 兼容提示弹窗后，启动页默认勾选隐私政策及包含自动清理、智能锁、WiFi 优化等赞助条款的同意框，点击 `START` 进入主扫描页 `an.sc.clean.act.smmain`。
  3. 主页中央圆形雷达显示醒目的“RISKY / NEVER SCANNED BEFORE”恐吓提示诱导扫描；假扫描进度条走至 100% 后进入红色背景结果页 `smscanres`，展示“IN DANGER / 4 problem(s)”，罗列“Security Grant Failed”“Real-time protection”“System Vulnerability”等告警卡片，并以卸载后设备将失去保护、不会收集隐私数据等话术诱使用户点击 `GRANT`、`ENABLE NOW` 或 `RESOLVE ALL` 进入权限引导页。
* **真实诱骗原话 / 界面文案**：

> **【启动协议与假扫描结果页实采文案】**
> * `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（“我同意开启自动清理、智能锁、智能滑动、通话结束、WiFi 优化（可能包含赞助内容）”）
> * `"RISKY"` / `"NEVER SCANNED BEFORE"` / `"IN DANGER"` / `"4 problem(s)"`（“存在风险” / “从未扫描过” / “处于危险中” / “4 个问题”）
> * `"Security Grant Failed — Grant for full & advanced protection — No private data will be collected — GRANT"`（“安全授权失败 — 授予完整与高级保护 — 不会收集私人数据 — 授予”）
> * `"Real-time protection — No more virus or privacy leak — Device will be out of protection if Powerful Security is uninstalled — ENABLE NOW"`（“实时保护 — 不再有病毒或隐私泄露 — 若卸载 Powerful Security 设备将失去保护 — 立即启用”）

![阶段 1 实景（本样本实采）：Powerful Security 从系统权限请求、预勾选同意页到 IN DANGER 假扫描告警全流程](../../../../assets/samples/android/b6ce31d96ffd_utg_storyboard.png)

#### 阶段 2：权限聚合页与省电弹窗双重诱导跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 在权限聚合页 `com.anti.security.activity.GrantPermissonsActivity`（布局 `activity_grant_permission`）中，应用以“防止他人卸载你的应用”为由列出「使用情况访问、悬浮窗、无障碍」三项权限，提供 `CONTINUE` / `CANCEL`。当用户点击无障碍条目（资源 ID `2130837588`）且 `BatteryOptimizeService.a()` 返回未开启时，`GrantPermissonsActivity$4.onClick` 直接调用 `ns.ne.a(Activity, int)` 执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳往系统无障碍服务列表。
  2. 另一条触发路径位于电池省电页 `an.sc.clean.act.smbatsavsel`：页面 `onCreate` 时弹出自定义对话框 `an.sc.clean.v.smaccess`（`upgrade_dialog_style`），宣称启用无障碍可阻止耗电应用重启并提升电池续航与性能 50% 以上；用户点击开启按钮（`an.sc.clean.v.smaccess$2.onClick → onEnable()`）后同样立即跳往系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【权限聚合页与省电弹窗逐字原话】**
> * `"Access Permission"` / `"Grant the necessary permission to prevent others from uninstalling your apps."`（“访问权限” / “授予必要权限，以防止他人卸载你的应用。”）
> * `"Enable %s to clean battery-consuming apps"`（“启用 %s 以清理耗电应用”）
> * `"To prevent apps from restarting and save battery power, please find and enable Powerful Security."`（“为防止应用重启并节省电量，请找到并启用 Powerful Security。”）
> * `"Powerful Security use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（“Powerful Security 使用无障碍功能帮你停止不必要的应用，可提升电池续航与手机性能 50% 以上。”）

#### 阶段 3：1 秒后压栈引导页、拒权死循环与教唆忽略系统隐私警告

* **行为序列与强迫交互**：
  1. 跳转至系统无障碍列表页后，应用通过 `Handler.postDelayed(..., 1000ms)` 触发 `GrantPermissonsActivity.showAccessibilityToast()`，在系统设置页面之上直接压栈启动无标题栏（`AppTheme.NoActionBar`）的原生引导页 `an.sc.clean.act.smaccessdia`（布局 `accessibility_toast_view`）；该页面仅展示诱导文本而无任何取消或跳过按钮。
  2. 同时应用调用 `post(checkAcessiblity)` 持续轮询无障碍授权状态；若用户未授权即返回，`GrantPermissonsActivity$2.run / $3.run` 回调触发 `jumpBackFrombackgroundSetting()`，以 `FLAG_ACTIVITY_NEW_TASK (0x100000)` 重新拉起授权页并保持未勾选状态，形成“返回即重进引导”的强迫循环。
  3. 当用户在系统无障碍服务列表点击 `Powerful Security` 条目时，其 `android:description` 说明文本先保证“仅用于优化设备功能，隐私与个人数据绝对安全”，紧接着换行直接写入教唆用户忽略系统隐私警告的文字。
* **真实诱骗原话 / 界面文案**：

> **【压栈指引页与系统无障碍服务描述逐字原话】**
> * `"Please find and enalbe Powerful Security for system optimization and phone security."`（“请找到并启用 Powerful Security，以实现系统优化与手机安全。” 注：原文含拼写错误 `enalbe`）
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability. Powerful Security only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（“无障碍功能可阻止不需要的应用重新打开，也能延长电池寿命与耐用度。Powerful Security 仅用于优化设备功能，我们保证你的隐私和个人数据完全安全。你可以忽略隐私警告。”）

![阶段 3 实景（同序列跨窗压栈参照）：系统设置列表页上方并发叠加引导卡片与后台保活授权框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后监控系统应用详情页并自动点击「强制停止」防撤权

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，`BatteryOptimizeService`（底层 `ns.ne#onAccessibilityEvent`）即全局监听界面变化事件（未限定目标 `packageNames`）。
  2. 当监听到包名为 `com.android.settings` 且界面类名为 `InstalledAppDetailsTop` 或 `InstalledAppDetailsActivity` 的 `TYPE_WINDOW_STATE_CHANGED` 事件时，服务自动匹配多语言按钮文本（`"Force stop"`、`"结束运行"`、`"强行停止"`、`"确定"`、`"ok"`）以及控件 ID（`com.android.settings:id/force_stop_button`、`android:id/button1`）。
  3. 服务在无需用户触摸确认的情况下直接调用 `performAction(16)`（`ACTION_CLICK`）替用户点击“强制停止”与“确定”，从而在用户试图停用或卸载本应用时强行终止操作，实现防撤权驻留。
* **真实诱骗原话 / 界面文案**：本阶段为无障碍后台自动化点击行为（自动匹配系统 `"Force stop"` / `"结束运行"` / `"强行停止"` / `"确定"` / `"ok"` 控件），无新增前端诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置与能力声明（`res/xml/top_accessbility.xml`）**：
  * 服务声明：`com.anti.security.service.BatteryOptimizeService`，`android:label="@string/app_name"`（即 `Powerful Security`），`android:description="@string/boost_tag_acc_kill_service_description"`。
  * 核心能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、包含 `flagReportViewIds`，且未设置 `packageNames` 过滤范围（全局通配监听）。
* **核心诱导与压栈代码锚点**：
  * 跳转设置：`ns.ne#a(android.app.Activity, int)` 内部构造 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * 延时压栈与轮询：`com.anti.security.activity.GrantPermissonsActivity$4#onClick` 触发 `Handler.postDelayed(1000ms)` 调用 `showAccessibilityToast()` 启动 `an.sc.clean.act.smaccessdia`（`accessibility_toast_view`），并结合 `checkAcessiblity` 与 `jumpBackFrombackgroundSetting()`（`addFlags(0x100000)`）形成返回重拉循环。
  * 省电页第二入口：`an.sc.clean.act.smbatsavsel#onEnable` 与自定义对话框 `an.sc.clean.v.smaccess$2#onClick`。
  * 获权后抗卸载自动点击：`ns.ne#onAccessibilityEvent` 与 `ns.ne#a(java.util.List)` 针对 `com.android.settings` 的 `InstalledAppDetailsTop` / `InstalledAppDetailsActivity` 执行 `performAction(16)`。
* **静态可见性与资源边界**：全链路逻辑（跳转、延时压栈、轮询、自动化点击）均以明文 DEX 与 `res/xml`、`res/values/strings.xml` 静态可读，未采用加壳、AES 加密或远端 HTML 动态引导（包内 `assets/privacy.html` 与 `terms.html` 仅为静态隐私条款页）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users' Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * 样本 SHA-256：`b6ce31d96ffd135ddc9e4819af09d5decc14af8e464fa93ee33e82623293d89a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_b6ce31d96ffd135d.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__b6ce31d96f.apk`
