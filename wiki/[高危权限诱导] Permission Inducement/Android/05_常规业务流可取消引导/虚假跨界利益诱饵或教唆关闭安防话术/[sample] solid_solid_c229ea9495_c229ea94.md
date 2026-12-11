# [sample] solid（Deep Cleaner）Android 省电清理引导无障碍与全屏遮罩批量强停样本剖析（c229ea94）

* **攻击类型**：高危权限诱导 · 假冒深度清理与省电优化工具（Android 无障碍服务滥用、运行期动态注入压栈指引、全屏悬浮窗遮蔽系统 UI 与批量强停）
* **活跃时间与地区**：2018 年在野活跃（Trend Micro 于 2018 年 1 月披露同家族伪装安全工具通过 Google Play 传播并弹窗推销广告及追踪定位） · 全球 Android 用户 · 同族 `solid` 样本池共收录 60 例相关样本
* **涉事软件与样本**：桌面显示名：`Deep Cleaner` · 包名：`com.antivirus.deep.cleaner` · 恶意家族：`solid` · 无障碍服务类名：`com.anti.security.service.BatteryOptimizeService`（服务标签 `Deep Cleaner`） · 共现高危权限：`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 样本 SHA-256：`c229ea94958340fdbe928c8424a0fa365e3228a35701ab3dd4f81b69f3e0296b` · 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_c229ea94958340fd.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限索取、预勾选启动与耗电/隐私泄漏恐吓

* **行为序列与强迫交互**：
  1. 应用冷启动首先由 `ReviewPermissionsAct` 请求电话、文件媒体、联系人、相机、位置、通话记录与身体活动等敏感权限；进入启动页 `cmstapge` 关闭旧版 Android 兼容警告弹窗后，默认勾选隐私政策及包含赞助内容的功能协议（Auto Clean, Smart Lock, Smart Swipe, Call End, WiFi Optimizer），点击 `START` 进入主界面 `CleanMainActivity`（显示 `5%` 圆环仪表与 `CLEAN` 按钮）。
  2. 主页提供 Scan、Junk Clean、Phone Boost、Battery Saver、Cpu Cooler、WiFi Optimizer 等入口；点击进入 `cmbatsaver` 执行假扫描至 `100%`（提示“Analyzing power usage”）。
  3. 随后跳转 `cmressafe` / `cmshcutani` 等安全结果页，一方面宣称“BATTERY SAVED”，另一方面通过“Catch your privacy invaders / Lock apps to prevent snooping”与“Possible security risks / Scan now to avoid privacy leaking”卡片持续诱导点击 `PROTECT` 或 `SCAN`。
* **真实诱骗原话 / 界面文案**：

> **【启动协议与清理/安全结果页实采文案】**
> * `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（“我同意开启自动清理、智能锁、智能滑动、通话结束、WiFi 优化（可能包含赞助内容）”）
> * `"Analyzing power usage"` / `"BATTERY SAVED"`（“正在分析电量使用情况” / “电池已省电”）
> * `"Catch your privacy invaders — Lock apps to prevent snooping — PROTECT"`（“抓住你的隐私入侵者 — 锁定应用以防窥探 — 立即保护”）
> * `"Possible security risks — Scan now to avoid privacy leaking — SCAN"`（“存在潜在安全风险 — 立即扫描以避免隐私泄露 — 扫描”）

![阶段 1 实景（本样本实采）：Deep Cleaner 从系统权限总览、仪表盘清理页到隐私风险诱导页面](../../../../assets/samples/android/c229ea949583_utg_storyboard.png)

#### 阶段 2：省电流程前置悬浮窗授权与双按钮无障碍弹窗诱导

* **行为序列与强迫交互**：
  1. 进入电池省电结果/选择页 `cn.sc.sec.act.cmbatsavsel`（布局 `activity_battery_select_layout`）时，若携带 `Intent extra operate=true` 且悬浮窗权限尚未授予，应用先行弹出 `cmoverlay` 对话框（`cmbatsavsel.enableOverlayDIalog`），引导跳往 `android.settings.action.MANAGE_OVERLAY_PERMISSION` 授予悬浮窗权限。
  2. 用户点击 `tv_optimize` 或进入 `trySuperSave()` 流程时，系统检测 `BatteryOptimizeService.a()`；只要无障碍服务尚未开启，即将其作为硬性前置条件弹出原生对话框 `cn.sc.sec.v.cmaccess`（布局 `dialog_battery_accessibility_layout.xml`，标题 `@string/enable_dr_security`），底部提供 `Not now`（`@string/not_now`）与 `Enable`（`@string/enable2`）双按钮。
  3. 尽管界面提供 `Not now` 取消按钮，但 `trySuperSave()` 每次检测到无障碍未开启即重新 `show()` 弹窗；用户点击 `Enable` 后，经 `cmaccess$2.onClick → BatteryAccessibilityDialog.OnDialogBtnClickListener.onEnable → cmbatsavsel.onEnable` 调用 `ns.mt.a(Activity, int)` 执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳往系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【省电弹窗逐字原话】**
> * `"Deep Cleaner use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（“Deep Cleaner 使用无障碍功能帮你停止不必要的应用，可将电池续航与手机性能提升 50% 以上。”）
> * `"Not now"` / `"Enable"`（“暂不” / “开启”）

#### 阶段 3：1 秒后动态注入压栈指引、拒权重跳循环与教唆忽略警告

* **行为序列与强迫交互**：
  1. 跳往系统无障碍列表页并将引导状态记为 `k=true` 后，`onEnable()` 内的 `mHandler.postDelayed(cmbatsavsel$8, 1000L)` 在 1 秒后触发 `showAccessibilityToast()`，在系统无障碍页上方压栈启动 `cn.sc.sec.act.cmaccessdia`（布局 `accessibility_toast_view.xml`）；该页面正文内容由运行期 `Intent` 附加字段 `"content"` 动态注入 `TextView`。
  2. 与此同时，`mHandler.post(checkAcessiblity)` 持续检测授权状态；若用户未开启即返回，会再次触发拉起系统设置页与提示页的重跳循环。
  3. 在系统无障碍列表查看 `Deep Cleaner` 服务说明（`android:description`）时，文案先声称阻止应用重启、延长电池寿命并绝对保证隐私安全，随后换行明示用户可忽略系统隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表描述逐字原话】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Deep Cleaner only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（“无障碍功能可阻止不需要的应用重新启动，还能延长电池寿命并提升其耐用性。Deep Cleaner 仅用于优化设备功能，我们保证您的隐私与个人数据完全安全。您可以让隐私警告被忽略。”）

#### 阶段 4：全屏悬浮窗遮蔽系统 UI 批量强停第三方应用与广播保活

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，`cn.sc.sec.mgr.cmoption.j()` 与 `a(int, Activity)` 启动自动化清理循环，通过 `sendEmptyMessageDelayed(..., 3000L)` 每隔 3 秒依次使用 `startActivityForResult`（requestCode `1024`）拉起下一个目标应用的系统详情页 `android.settings.APPLICATION_DETAILS_SETTINGS`。
  2. 在系统应用详情页加载的同时，应用借助 `WindowManager` 在详情页上方叠放全屏半透明悬浮窗 `layout_battery_clean`（展示应用图标、`tv_appindex` / `tv_total` 处理进度与 `tv_cancel`），并调用 `setSystemUiVisibility(5895)` 隐藏系统状态栏与导航栏，遮蔽底层系统操作界面以减少用户干预。
  3. 底层 `ns.mt` 利用无障碍权限调用 `findAccessibilityNodeInfosByText` 匹配 `com.android.settings` 页面中的 `force_stop` 按钮文本，并执行 `performAction(16)` 自动点击实现批量强停；同时在 `AndroidManifest.xml` 注册应用安装/替换/卸载广播（`PACKAGE_ADDED` / `PACKAGE_REPLACED` / `PACKAGE_REMOVED`，接收器 `cn.sc.sec.rev.cmnewinstall`）以及亮屏/解锁/关闭系统弹窗广播（`SCREEN_ON` / `USER_PRESENT` / `CLOSE_SYSTEM_DIALOGS`，接收器 `cn.sc.sec.rev.cmscreen`），用于监控卸载与屏幕状态保活。
* **真实诱骗原话 / 界面文案**：本阶段界面主要为全屏悬浮窗进度遮罩（`tv_appindex` / `tv_total` 计数与 `iv_cancel`/`tv_cancel`），无新增诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置与能力声明（`res/xml/top_accessbility.xml`）**：
  * 服务声明：`com.anti.security.service.BatteryOptimizeService`，`android:label="Deep Cleaner"`，`android:description="@string/boost_tag_acc_kill_service_description"`（`res/values/strings.xml` 第 159 行）。
  * 核心能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听 `typeWindowStateChanged`，未限定 `packageNames`。
* **类名混淆与多载体引导锚点**：
  * 核心类名与资源键采用短前缀混淆（如 `cmaccessdia`、`cmbatsavsel`、`cmoption`、`cmoverlay`、`cmnewinstall`、`cmscreen`），将引导分散于 `Activity`、`Dialog` 与悬浮窗三套载体。
  * 弹窗与跳转：`cn.sc.sec.act.cmbatsavsel#onCreate`、`#trySuperSave`、`#onEnable`、`cn.sc.sec.v.cmaccess#onCreate`、`ns.mt#a(Activity, int)`。
  * 动态压栈与全屏遮罩强停：`cn.sc.sec.act.cmaccessdia#onCreate`（正文由运行期 `Intent` extra `"content"` 注入）、`cn.sc.sec.mgr.cmoption#a(Activity, String)`、`cn.sc.sec.mgr.cmoption#j`、`ns.mt#a(AccessibilityNodeInfo, String[])`（配合 `setSystemUiVisibility(5895)` 隐藏系统 UI）。
* **静态与动态分析边界**：应用未加壳，DEX 代码、布局文件与主要文案均静态可见；唯一运行期变量为 `cmaccessdia` 压栈提示页正文通过 `Intent` 的 `"content"` 参数在运行时传入，纯静态无法还原其逐字内容。包内 `assets/privacy.html` 与 `terms.html` 为静态隐私政策页，内置 GMS 依赖字符串来自 Google Play services 公共资源，不参与无障碍诱导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users' Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * 样本 SHA-256：`c229ea94958340fdbe928c8424a0fa365e3228a35701ab3dd4f81b69f3e0296b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/solid_c229ea94958340fd.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__c229ea9495.apk`
