# [sample] ewind（Security Antivirus）Android 假杀毒省电双入口诱导与半透明遮罩教学剖析（e6b8803a5ca0）

* **攻击类型**：高危权限诱导 · Android 假杀毒/省电优化伪装 + 系统设置页上压栈半透明遮罩教学 + 500ms 拒权轮询重拉无障碍权限
* **活跃时间与地区**：2018 年（源自 `MalRadar_2014_2021` 样本池及趋势科技 2018 年 1 月针对假冒安全工具发送广告并追踪位置的研究披露） · 地区与具体感染规模原样本档案未单独披露（同池共收录 `ewind` 家族样本 2 个）
* **涉事软件与样本**：伪装应用名 `Security Antivirus` · 包名 `com.antivirus.booster.security` · `targetSdkVersion=22` · 恶意家族 `ewind` · 无障碍服务类名 `com.anti.security.service.BatteryOptimizeService`（底层实现类 `ns.ne`，`android:label=@string/app_name` 即 `Security Antivirus`，`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、`flagReportViewIds`，全局通配未限定 `packageNames`） · 共现高危权限 `CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · SHA-256 `e6b8803a5ca0220b931f69f530916a7941732615d581842badd028d764c92f13` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ewind_e6b8803a5ca0220b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统权限预授权、协议捆绑同意与安全风险恐吓

* **行为序列与强迫交互**：
  1. 启动后先经系统 `ReviewPermissionsAct` 请求电话、文件媒体、联系人、相机、定位、通话记录、身体活动等宽泛权限。
  2. 进入应用启动页 `an.sc.clean.act.smstapge`（`SplashTheme`），系统弹出旧版 Android 兼容性警告后，界面呈现捆绑勾选同意页：默认/诱导勾选隐私政策与自动清理、智能锁、通话结束、Wi-Fi 优化（含赞助内容）等功能条款，点击绿色 `START` 按钮进入主界面 `an.sc.clean.act.smmain`（`MainActivity`）。
  3. 主面板以大面积橙红色卡片展示 `RISKY` 与 `NEVER SCANNED BEFORE` 告警状态，并列出 `Junk Clean`、`Phone Boost`、`Battery Saver`、`CPU Cooler` 四个功能入口。用户点击 `Battery Saver` 后进入 `smbatsaver`（显示 `100%` 与 `Analyzing power usage`），随后跳转 `smressafe` 安全页，展示 `BATTERY SAVED`、`Catch your privacy invaders`（`PROTECT`）及 `Possible security risks`（`SCAN`）等诱导卡片。
* **真实诱骗原话 / 界面文案**：

> **【启动捆绑同意页与主面板风险告警文案】**
> * 兼容提示：`"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常工作。请尝试检查更新或联系开发者。）
> * 捆绑勾选框 1：`"I agree to Privacy Policy by starting the app"`（启动应用即表示同意隐私政策）
> * 捆绑勾选框 2：`"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（同意开启自动清理、智能锁、智能滑动、通话结束、Wi-Fi 优化（可能包含赞助内容））
> * 主面板与安全页告警：`"RISKY / NEVER SCANNED BEFORE"`（高风险 / 从未扫描） · `"Catch your privacy invaders / Lock apps to prevent snooping"`（捕获隐私入侵者 / 锁定应用以防窥探） · `"Possible security risks / Scan now to avoid privacy leaking"`（存在潜在安全风险 / 立即扫描以避免隐私泄露）

![阶段 1 实景（本机动态实采）：ewind（e6b8803a5ca0）从系统权限复核、启动页捆绑勾选、RISKY 告警主面板到 Battery Saver 与隐私风险扫描页的 8 帧实测界面](../../../../assets/samples/android/e6b8803a5ca0_utg_storyboard.png)

#### 阶段 2：权限汇总页与省电功能页双入口诱导索权

* **行为序列与强迫交互**：
  1. **入口一（权限引导汇总页）**：用户点击主界面导航栏中的安全等级入口（`NavigationFragment$1.onClick`），进入单实例页面 `com.anti.security.activity.GrantPermissonsActivity`（`activity_grant_permission`）。页面顶部展示安全等级（`basic` → `Full Protection`）及未授权提示，下方列出 `Accessibility`、`Notification`、`Usage` 三张权限卡片，诱导用户逐项点击开启。
  2. **入口二（省电优化原生弹窗）**：当用户进入省电优化页 `an.sc.clean.act.smbatsavsel`（`activity_battery_select_layout`）或触发 `trySuperSave()` 时，代码检查 `BatteryOptimizeService.a()` 为 `false`，立即弹出不可通过外部点击取消的遮罩式原生对话框 `an.sc.clean.v.smaccess`（`dialog_battery_accessibility_layout.xml`），宣称开启无障碍可停止不必要的应用并提升续航与手机性能 50% 以上。点击 `NOT NOW` 仅临时关闭本次弹窗（无“不再提示”持久化标记），点击 `ENABLE` 则直接进入系统设置。
  3. 此外，样本在引导 `Usage` 与 `Overlay` 权限时还会弹出 `ns.nh.a` 对话框与 `EnableOverlayDIalog`（`an.sc.clean.u.smoverlay`），进一步以隐私保护和应用锁为名索要系统权限并作出“绝不收集私人数据”承诺。
* **真实诱骗原话 / 界面文案**：

> **【权限汇总页与省电原生弹窗话术（`res/values/strings.xml`）】**
> * 安全等级提示（`security_level_tip_basic`）：`"Please grant all permissions to enhance security level"`（请授予全部权限以提升安全等级）
> * 无障碍卡片标题与副标题（`acessibility` / `acessibility_content`）：`"Accessibility"` / `"System optimization and phone security"`（无障碍 / 系统优化与手机安全）
> * 省电弹窗标题（`enable_dr_security`）：`"Enable Security Antivirus"`（启用 Security Antivirus）
> * 省电弹窗正文（`battery_permission_desc`）：`"Security Antivirus use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（Security Antivirus 使用无障碍功能帮助您停止不必要的应用，可提升电池续航并让手机性能提升 50% 以上。）
> * 省电弹窗按钮（`not_now` / `enable2`）：`"NOT NOW"`（暂不） / `"ENABLE"`（启用）
> * 其他并发引导与隐私承诺话术：`"Please find and enalbe Security Antivirus for personal information protection."`（请找到并启用 Security Antivirus，以保护个人信息。） · `"Turn on the usage to ensure proper operation of AppLock."`（开启使用情况访问权限以确保应用锁正常运行。） · `"For full & advanced protection, please enable Security Antivirus's system permission."`（为获得完整且高级的保护，请启用 Security Antivirus 的系统权限。） · `"NO private data will be collected."`（不会收集任何私人数据。）

#### 阶段 3：直跳系统无障碍、1 秒压栈半透明遮罩教学与 500ms 拒权轮询

* **行为序列与强迫交互**：
  1. 用户在 `GrantPermissonsActivity$4.onClick` 点击无障碍卡片或在省电弹窗点击 `ENABLE`（`smbatsavsel.onEnable`）后，应用调用 `ns.ne.a(activity, ACCESS_REQUEST_CODE)`，硬编码执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), ...)`，直接跳入系统无障碍服务列表。
  2. 系统无障碍列表中展示的服务名为 `@string/app_name`（`Security Antivirus`），隐去了真实类名 `BatteryOptimizeService`；其下方 `android:description`（`boost_tag_acc_kill_service_description`）长文案声称仅用于延长电池寿命、保证个人数据绝对安全，并明确教唆用户忽略系统的隐私警告。
  3. 跳转后 `Handler.postDelayed(..., 1000L)` 延迟 1 秒触发 `showAccessibilityToast()`（省电页由 `smbatsavsel$8` 同理延迟 1 秒触发），在系统无障碍设置页上方压栈启动本地 Activity `an.sc.clean.act.smaccessdia`（加载 `accessibility_toast_view.xml`）：以全屏 `translucent_dark` 半透明遮罩覆盖系统设置，显示应用图标、诱导文案、`RecyclerView` 手指点击动画及唯一的 `GOT IT` 按钮（无其他跳过或关闭控件）。
  4. 与此同时，`showAccessibilityToast()` 末尾投递 `checkAcessiblity`，`GrantPermissonsActivity$3.run` 每 `500ms` 轮询检查 `BatteryOptimizeService.a()`：若用户未开启或按返回键退出系统设置，轮询与 `onResume()` 将重新计算安全等级（维持 `basic`）并调用 `jumpBackFrombackgroundSetting` 以 `singleTask` 重新拉起 `GrantPermissonsActivity`，形成“未授权即被反复拉回权限页”的拒权反馈循环。
* **真实诱骗原话 / 界面文案**：

> **【系统设置压栈遮罩与无障碍服务说明原文（`res/values/strings.xml`）】**
> * 遮罩动态传入文案（`accessibility_desc`，刻意使用拼写变体 `enalbe`）：`"Please find and enalbe Security Antivirus for system optimization and phone security."`（请找到并启用 Security Antivirus，以实现系统优化与手机安全。）
> * 遮罩布局默认文案（`accessibility_toast_text`）：`"To prevent apps from restarting and save battery power, please find and enable Security Antivirus."`（为防止应用重新启动并节省电量，请找到并启用 Security Antivirus。）
> * 遮罩关闭按钮（`usage_setting_guide_btn`）：`"GOT IT"`（知道了）
> * 系统无障碍列表服务描述（`boost_tag_acc_kill_service_description`）：`"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability. Security Antivirus only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（无障碍可阻止不想要的应用重新打开，也能延长电池寿命与耐用性。Security Antivirus 仅用于优化设备功能，我们保证您的隐私与个人数据完全安全。您可以忽略隐私警告。）

![阶段 3 实景（同序列 Android 系统设置页顶部跨窗叠加催权参照，原图为 `Install-app` 样本实拍）：对照展示恶意样本在系统无障碍列表页上方并发叠加催权引导与后台运行弹窗的压栈形态（本样本 `ewind` 在跳入设置页 1 秒后压栈的是 `smaccessdia` 全屏半透明遮罩教学页）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后监听系统设置并自动化点击控件

* **行为序列与强迫交互**：
  1. 当用户完成开启 `Security Antivirus` 无障碍服务后，`com.anti.security.service.BatteryOptimizeService`（`ns.ne`）利用 `canRetrieveWindowContent=True` 与 `flagReportViewIds` 监听全局窗口事件。
  2. 在收到包名为 `com.android.settings` 的 `typeWindowStateChanged`（`eventType = 32`）事件且 `smsaverb.a().d()` 为真时，服务通过 `findAccessibilityNodeInfosByViewId` 与 `findAccessibilityNodeInfosByText` 自动检索系统设置页控件节点，并调用 `ns.ne.a(AccessibilityNodeInfo, String[])` 以 `performAction(16)` 自动模拟点击。
  3. 服务还专门识别 `InstalledAppDetailsTop` / `InstalledAppDetailsActivity` 应用详情页，并读取系统资源中的 `force_stop` 字符串对其他应用或系统设置项执行自动化点击操作，远超其所宣称的“省电优化”边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（服务获权后在后台静默对系统设置控件执行自动点击，不额外渲染应用内引导文案）。

---

### 真实样本静态逆向与代码对抗特征

* **全链路明文载体与静态字符规避**：
  * 样本未加壳，`GrantPermissonsActivity`、`smbatsavsel`、`smaccessdia` 及 `res/values/strings.xml` 中所有引导文案与 Intent 均以明文存储；`assets/privacy.html` 与 `assets/terms.html` 为 Google Docs 导出的静态条款页，未参与无障碍引导。
  * 文案中出现刻意拼写错误 `enalbe`（如 `Please find and enalbe Security Antivirus...`），可规避对 `enable` 关键字的简单静态字符串匹配。
* **核心导航、遮罩与轮询代码锚点**：
  * `com.anti.security.view.fragment.NavigationFragment$1#onClick`：主界面进入 `GrantPermissonsActivity` 入口。
  * `com.anti.security.activity.GrantPermissonsActivity#initData` / `updateView` / `$4#onClick`：展示三张权限卡与 `basic` 安全等级，并向 `ns.ne.a` 分发跳转。
  * `an.sc.clean.v.smaccess#onCreate` + `res/layout/dialog_battery_accessibility_layout.xml`（样式 `upgrade_dialog_style`）：省电页弹出不可点外关闭的原生引导弹窗。
  * `ns.ne#a(android.app.Activity, int)`：硬编码调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), ...)`。
  * `com.anti.security.activity.GrantPermissonsActivity#showAccessibilityToast` & `an.sc.clean.act.smaccessdia#onCreate` + `res/layout/accessibility_toast_view.xml`：在跳转后通过 `Handler.postDelayed(..., 1000L)` 启动全屏 `translucent_dark` 遮罩教学页（内含 `ic_launcher`、`tv_content`、`RecyclerView` 手指动画与 `gotItBtn`）。
  * `com.anti.security.activity.GrantPermissonsActivity$3#run` & `jumpBackFrombackgroundSetting`：以 `500ms` 周期轮询 `BatteryOptimizeService.a()`，未授权时以 `singleTask` 重拉权限页。
* **系统设置节点自动点击与服务配置**：
  * `res/xml/top_accessbility.xml`：声明 `flagReportViewIds` 与 `canRetrieveWindowContent=true`，引用 `@string/boost_tag_acc_kill_service_description` 教唆用户忽略隐私警告。
  * `ns.ne#onAccessibilityEvent` / `ns.ne#a(AccessibilityNodeInfo, String[])`：监听 `com.android.settings` 窗口与 `InstalledAppDetailsTop` / `InstalledAppDetailsActivity`，读取系统 `force_stop` 字符串并执行 `performAction(16)` 自动点击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users with Ads, Track Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * SHA-256：`e6b8803a5ca0220b931f69f530916a7941732615d581842badd028d764c92f13`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ewind_e6b8803a5ca0220b.apk`
