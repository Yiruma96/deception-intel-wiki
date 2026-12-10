# [sample] Android_Ewind_IgnorePrivacy500ms_5dc15341（Ewind 清理木马 Easy Cleaner 借“忽略隐私警告”话术与 500ms 轮询诱导无障碍权限案）

* **攻击类型**：高危权限诱导 · Android 清理省电木马诱导无障碍与悬浮窗权限（`TopAccessibilityService` 伪装 + `android:description` 教唆忽略系统隐私警告 + 全屏半透明手势遮罩 + 500ms 状态轮询自动回跳）
* **活跃时间与地区**：2018 年样本（收录于 `MalRadar_2014_2021` 数据集，Trend Micro 于 2018 年 1 月披露同系列伪装安全清理工具恶意活动） · 面向英文用户分发 · 单包实样取证（文件体积 `9,805,635` 字节，含 2 个未加壳 DEX 共 `11,478,740` 字节）
* **涉事软件与样本**：伪装应用名 `Easy Cleaner`（应用内另见 `Top_Security`、`Powered by Easy Cleaner Team` 标识）；包名 `com.antivirus.easy.cleaner`（`targetSdk 22`）；恶意家族 `Ewind`（`Ewind-CleanerCluster`）；签名证书 Subject `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`（伪造 `Google Inc.` 证书主体）；无障碍服务类 `com.anti.security.service.BatteryOptimizeService`（实际混淆实现类 `ns.mt`，服务标签复用 `@string/app_name` 即 `Easy Cleaner`）；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`PROCESS_OUTGOING_CALLS` 等（Manifest 实测声明 `35` 项权限，早期汇总口径 `89` 项）；APK SHA-256 `5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ewind-CleanerCluster_5dc1534162d30da9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装清理与安全优化工具冷启动批量索权

* **行为序列与强迫交互**：
  1. 样本以省电、内存清理与隐私保护工具 `Easy Cleaner`（`com.antivirus.easy.cleaner`）为名分发，刻意将 `targetSdk` 设为 `22` 并伪造 `Google Inc.` 证书信息。
  2. 冷启动后首先进入系统权限审阅页 `ReviewPermissionsAct`，一次性请求电话、文件与媒体、联系人、相机、位置、通话记录和身体活动等敏感权限，仅提供 `Cancel` 与 `Continue` 按钮。
  3. 进入启动同意页 `cmstapge` 后，界面先触发旧版 Android 兼容警告弹窗（仅含 `OK` 按钮），关闭后呈现已默认勾选的隐私政策及“自动清理、智能锁、智能滑动、来电结束、WiFi 优化器（可能包含赞助内容）”同意项，点击 `START` 后进入主仪表盘 `CleanMainActivity`（展示 `45% RAM`、`STORAGE 4%` 及 `Scan`、`Junk Clean`、`Battery Saver`、`Cpu Cooler` 四个功能入口）。
* **真实诱骗原话 / 界面文案**：

> **【冷启动权限审阅与启动协议页文案（本样本真机实采）】**
> * `"Choose what to allow Easy Cleaner to access"`（“选择允许 Easy Cleaner 访问的内容”）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（“此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。”）
> * `"I agree to Privacy Policy by starting the app"`（“启动应用即表示我同意隐私政策”）
> * `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（“我同意开启自动清理、智能锁、智能滑动、来电结束、WiFi 优化器（可能包含赞助内容）”）

#### 阶段 2：电池分析与安全恐吓诱导点击优化并弹出无障碍引导弹窗

* **行为序列与强迫交互**：
  1. 用户点击 `Battery Saver` 后，应用先展示 `cmbatsaver` 页面（显示 `100%` 与 `"Analyzing power usage"`），随后进入 `BATTERY SAVED` 结果页（`cmressafe` / `cmshcutani`），页面下方同时混排“捕获隐私入侵者（锁定应用防窥视）”与“存在潜在安全风险（立即扫描避免隐私泄露）”两组恐吓卡片及 `PROTECT` / `SCAN` 按钮。
  2. 当用户在电池优化应用选择页 `cn.sc.sec.act.cmbatsavsel` 点击优化按钮（`tv_optimize`）触发 `trySuperSave()` 时，代码检测到 `BatteryOptimizeService.a()` 返回 `false`，即刻弹出原生引导对话框 `cn.sc.sec.v.cmaccess`（`dialog_battery_accessibility_layout.xml`），宣称使用无障碍停止不必要应用可将续航和手机性能提升 50% 以上，同时保留 `Not now` 取消出口。
* **真实诱骗原话 / 界面文案**：

> **【恐吓卡片与电池优化无障碍引导弹窗文案（实采界面与 APK 资源原文）】**
> * `"Catch your privacy invaders / Lock apps to prevent snooping"`（“捕获您的隐私入侵者 / 锁定应用以防止窥探”）
> * `"Possible security risks / Scan now to avoid privacy leaking"`（“存在潜在安全风险 / 立即扫描以避免隐私泄露”）
> * `"Enable Easy Cleaner"`（“启用 Easy Cleaner”）
> * `"Easy Cleaner use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（“Easy Cleaner 使用无障碍功能帮助您停止不必要的应用。可将电池续航和手机性能提升 50% 以上。”）
> * `"Not now"`（“暂不”）

![阶段 2 实景（本样本真机 UTG 实采）：Easy Cleaner 冷启动批量索权、兼容告警弹窗及电池/隐私安全恐吓引导流转](../../../../assets/samples/android/5dc1534162d3_utg_storyboard.png)

#### 阶段 3：系统无障碍页叠加全屏手势遮罩、教唆忽略隐私警告与 500ms 轮询等待

* **行为序列与强迫交互**：
  1. 用户点击启用按钮后，`cmbatsavsel#onEnable()` 调用 `ns.mt.a(Activity, ACCESS_REQUEST_CODE)` 跳转至系统无障碍列表 `android.settings.ACCESSIBILITY_SETTINGS`。
  2. 在系统列表中，木马将无障碍服务 `BatteryOptimizeService` 的 `android:label` 复用为应用名 `Easy Cleaner`，并在 `android:description` 中直接写入“我们保证您的隐私和个人数据完全安全，您可以忽略隐私警告”来消解 Android 系统安全提醒。
  3. 跳转系统设置页延时 1000ms 后，`showAccessibilityToast()` 拉起全屏半透明深色遮罩 Activity `cn.sc.sec.act.cmaccessdia`（`accessibility_toast_view.xml`），覆盖在系统设置界面之上，通过 `RecyclerView` 手势动画、`handView` 手型指示图和 `GOT IT` 按钮指引用户找到并打开 `Easy Cleaner` 开关。
  4. 与此同时，后台 `Handler` 启动 `checkAcessiblity` 任务（`cmbatsavsel$1`），每隔 **500ms** 轮询检查一次 `BatteryOptimizeService.a()` 状态；若用户未授权即返回应用，轮询在后台持续等待，下次触发优化仍重复弹出该引导弹窗。
* **真实诱骗原话 / 界面文案**：

> **【全屏半透明遮罩引导文案与系统无障碍服务描述原文（`res/values/strings.xml`）】**
> * `"To prevent apps from restarting and save battery power, please find and enable Easy Cleaner."`（“为防止应用重启并节省电量，请找到并启用 Easy Cleaner。”）
> * `"GOT IT"`（“知道了”）
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Easy Cleaner only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（“无障碍功能可防止不必要的应用重新打开，还可延长电池寿命和耐用度。Easy Cleaner 仅用于优化设备功能，我们保证您的隐私和个人数据完全安全。您可以忽略该隐私警告。”）

#### 阶段 4：获权自动回跳连环索要悬浮窗权限并接管全局窗口事件

* **行为序列与强迫交互**：
  1. 当 500ms 轮询检测到 `BatteryOptimizeService.a()` 变为 `true` 后，应用立即调用 `jumpBackFrombackgroundSetting` 以 `operate=true` 自动将界面拉回 `cmbatsavsel`。
  2. 回跳后在 `onCreate()` 中检测到 `!Settings.canDrawOverlays` 时，随即弹出第二轮权限引导窗 `cn.sc.sec.u.cmoverlay`（`dialog_enable_overlay_layout`），点击 `rl_continue` 后跳转系统 `android.settings.action.MANAGE_OVERLAY_PERMISSION`，并启动 `checkOverlay` 以同样 **500ms** 周期轮询悬浮窗授权状态，全部获权后执行 `doSaver()`。
  3. 已开启的无障碍服务启用了 `canRetrieveWindowContent=true` 与 `typeWindowStateChanged` 全局通配监听（未限定 `packageNames`），可在后台通过 `ns.mt` 按文本定位 `com.android.settings:id/force_stop_button` 及多语言“强制停止/确定”按钮，调用 `performAction(16)` 自动点击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增独立对话原话（流程主要由 `dialog_enable_overlay_layout` 引导跳往系统悬浮窗授权页 `MANAGE_OVERLAY_PERMISSION`）。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础结构**：样本总体积 `9,805,635` 字节，包含 2 个未加壳 DEX 文件（合计 `11,478,740` 字节），`packer_hits` 为空，纯静态可读；Manifest 实测声明 `35` 项权限，内嵌 `assets/privacy.html` 与 `assets/terms.html` 2 份 HTML 资产。
* **无障碍配置与身份混淆锚点**：
  * 服务声明：`com.anti.security.service.BatteryOptimizeService`，实际逻辑位于混淆类 `ns.mt`（`TopAccessibilityService`），`android:label="@string/app_name"` 复用应用名掩盖服务真实名称，配置文件为 `res/xml/top_accessbility.xml`（`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`）。
  * 服务说明资源键：`res/values/strings.xml` 中 `boost_tag_acc_kill_service_description` 直接内嵌 `"You can have the privacy warning ignored."` 教唆忽略系统隐私警告。
  * 任务隐藏：多个 Activity 配置 `android:label=""` 与透明主题，规避在系统最近任务列表中暴露。
* **关键代码与布局锚点**：
  * 触发与弹窗：`cn.sc.sec.act.cmbatsavsel#trySuperSave` → `cn.sc.sec.v.cmaccess#onCreate`（布局 `res/layout/dialog_battery_accessibility_layout.xml`，字符串 `enable_dr_security`、`battery_permission_desc`、`not_now`）。
  * 跳转与全屏遮罩：`cn.sc.sec.act.cmbatsavsel#onEnable` → `ns.mt#a(Activity, int)` 跳系统 `ACCESSIBILITY_SETTINGS`；延时 `1000L` 由 `showAccessibilityToast()` 启动 `cn.sc.sec.act.cmaccessdia#onCreate`（布局 `res/layout/accessibility_toast_view.xml`，根节点 `com.anti.security.view.PermissionToastView`，含 `@color/translucent_dark` `maskLayout`、`RecyclerView` 手势动画、`handView` 手型图、`accessibility_toast_text` 与 `usage_setting_guide_btn`）。
  * 500ms 状态轮询与连环索权：`cn.sc.sec.act.cmbatsavsel$1#run`（`checkAcessiblity` 每 500ms 轮询 `BatteryOptimizeService.a()`）→ `jumpBackFrombackgroundSetting` → `cn.sc.sec.u.cmoverlay#onCreate`（`dialog_enable_overlay_layout`）→ `cn.sc.sec.act.cmbatsavsel$2#run`（`checkOverlay` 500ms 轮询）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users' Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf`）：[MalwareBazaar 样本记录](https://bazaar.abuse.ch/sample/5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf/)
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ewind-CleanerCluster_5dc1534162d30da9.apk`
