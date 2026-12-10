# [sample] Android Hiddad（Guardian Antivirus）假 50% 提速手势遮罩与自动强停防卸载样本

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 / 伪 `Google Inc.` 签名清理集群 / 全屏手势动画遮罩教学与多语言自动强停防卸载）
* **活跃时间与地区**：2018 年在野样本（源自 Trend Micro 2018 年 1 月披露的假安全工具恶意软件研究集群）
* **涉事软件与样本**：伪装桌面名与无障碍列表服务名 `Guardian Antivirus` · 包名 `com.antivirus.guardian.cleaner.security`（`targetSdkVersion=22`，体积 `11,473,271` 字节） · 伪造签名证书 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` · 恶意家族 `Hiddad-CleanerCluster`（`Hiddad` 家族；与同源另外两份清理/杀毒马甲共同构成伪 `Google Inc.` 签名分发簇） · 无障碍服务类 `com.antivirus.guardian.cleaner.security.svc.BatteryOptimizeService`（底层逻辑位于 `ns.afc` / `TopAccessibilityService.java`） · 核心界面与视图 `ReviewPermissionsAct`、`StartPageActivity`、`MainActivity`、`ResultSafetyActivity`、`GrantPermissonsActivity`、`PermissionToastView` · 声明 `91` 项权限（高敏命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`READ_CONTACTS`、`PROCESS_OUTGOING_CALLS`；无障碍配置 `canRetrieveWindowContent=true`、`isAccessibilityTool=false`、全局通配监听） · SHA-256 `d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-CleanerCluster_d57d8523bf537369.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置批权、赞助内容捆绑同意与“214MB 释放 / 隐私偷窥”恐吓扫描

* **行为序列与强迫交互**：
  1. 真机启动首先进入系统权限总览页 `ReviewPermissionsAct`，一次性列举电话、文件媒体、通讯录、相机、定位、通话记录与身体活动权限，引导点击 `Continue` 继续。
  2. 随后在 `StartPageActivity` 弹出旧版 Android 兼容性提示弹窗（点击 `OK` 关闭），并展示两项同意复选框，将隐私政策同意与实时防护、自动清理、智能锁、Wifi 优化等含赞助广告内容的功能捆绑，点击 `START` 进入橙红色杀毒伪装主界面 `MainActivity`。
  3. 主界面标示 `SCAN / Virus & Privacy` 与 `Risky / Never scanned before`，点击扫描或加速后进入 `ResultSafetyActivity`，先显示过渡结果 `"214MB released"`，再呈现 `"Memory Use:46%"`、防隐私偷窥宣传卡片（`"Catch your privacy invaders"` / `PROTECT` 按钮）及底部 `"Possible security risks"`（`SCAN` 按钮），反复催促用户开启深度防护权限。
* **真实诱骗原话 / 界面文案**：

> **【实测运行期启动与扫描结果页文案】**
> * `"Choose what to allow Guardian Antivirus to access"`（选择允许 Guardian Antivirus 访问的内容）
> * `"I agree to open Realtime Protect,Auto Clean,Smart Lock,Smart Swipe,Call End,Wifi Optimizer(May contain sponsored contents)"`（我同意开启实时防护、自动清理、智能锁、智能划屏、通话结束、Wifi 优化（可能包含赞助内容））
> * `"SCAN"` / `"Virus & Privacy"` / `"Risky"` / `"Never scanned before"`（扫描 / 病毒与隐私 / 有风险 / 从未扫描过）
> * `"Memory Use:46%"` / `"214MB released"`（内存占用：46% / 已释放 214MB）
> * `"Catch your privacy invaders"` / `"Lock apps to prevent snooping"`（抓出隐私窥探者 / 锁定应用以防偷窥）
> * `"Possible security risks"` / `"Scan now to avoid privacy leaking"`（潜在安全风险 / 立即扫描以避免隐私泄露）

![阶段 1 实景（本样本实拍）：Guardian Antivirus（d57d8523bf53）8 步真机运行流转，依次完成前置权限放行、兼容弹窗与赞助功能捆绑同意，随后在 ResultSafetyActivity 以“214MB released”及防偷窥/防泄露恐吓卡片持续拉起权限授权流程](../../../../assets/samples/android/d57d8523bf53_utg_storyboard.png)

#### 阶段 2：权限集中引导列表与“性能提升 50%”夸张话术诱导

* **行为序列与强迫交互**：
  1. 引导链路进入原生权限集中列表页 `GrantPermissonsActivity`，其在 `onCreate` 中记录埋点 `grant_page_show` 并调用 `h()` 逐项读取悬浮窗、通知使用权与无障碍服务的开启状态（页内左上角保留返回箭头）。
  2. 应用在资源字符串 `battery_permission_desc` 与 `accessibility_desc` 中将无障碍功能夸大包装为“帮您停止不必要应用、改善电池续航并将手机性能提升 50% 以上”的系统优化特性，诱导用户点击未勾选的无障碍权限项。
  3. 若用户从系统设置页未授权返回，`onResume` 与 `onActivityResult` 会再次执行 `h()` 重读 `enabled_accessibility_services`，保持条目未勾选并持续呈现引导。
* **真实诱骗原话 / 界面文案**：

> **【应用内省电提速与系统安全引导文案（`res/values/strings.xml`）】**
> * `"Guardian Antivirus use accessibility features to help you stop unnecessary app(s).Can improve battery life and boost phone performance more than 50%."`（Guardian Antivirus 使用无障碍功能帮您停止不必要的应用，可改善电池续航并将手机性能提升 50% 以上。）
> * `"Please find and enalbe Guardian Antivirus for system optimization and phone security."`（请找到并启用 Guardian Antivirus，以进行系统优化和手机安全保护 —— 含拼写变异 `enalbe`）

#### 阶段 3：全屏手势动画遮罩教学与“忽略隐私警告”系统说明教唆

* **行为序列与强迫交互**：
  1. 当用户点击无障碍条目（`mResId == 2130837588`）且服务未启用时，`GrantPermissonsActivity$4.onClick()` 触发 `ns.afc.a(Activity, int)`，置静态标志 `k = true` 并调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), i2)` 跳转系统无障碍列表。
  2. 引导过程中样本配备全屏半透明遮罩视图 `PermissionToastView`（`res/layout/accessibility_toast_view.xml`，背景色 `translucent_dark`），内嵌应用图标、`accessibility_toast_text` 文案、`RecyclerView` 循环演示动画、`hand` 手势指示图与确认按钮 `usage_setting_guide_btn`，以动态手指轨迹教唆用户在系统设置中找到并开启服务开关。
  3. 在系统无障碍列表中，服务对外名称为 `Guardian Antivirus`，其 `android:description`（`boost_tag_acc_kill_service_description`）除了宣称可防自启、延长电池寿命并保证隐私绝对安全外，更直接写入教唆话术，诱导用户无视系统的隐私风险警告。
* **真实诱骗原话 / 界面文案**：

> **【全屏手势遮罩引导文案（`accessibility_toast_text`）】**
> * `"To prevent apps from restarting and save battery power, please find and enable Guardian Antivirus."`（为防止应用重新启动并节省电池电量，请找到并启用 Guardian Antivirus。）
>
> **【系统无障碍列表服务说明（`boost_tag_acc_kill_service_description`）】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability. Guardian Antivirus only in use of optimizing device functionality, we assure you your privacy and personal data is total safe. You can have the privacy warning ignored."`（无障碍功能可阻止不需要的应用重新打开，也能延长电池寿命与耐用度。Guardian Antivirus 仅用于优化设备功能，我们保证您的隐私和个人数据完全安全。您可以让隐私警告被忽略。）

#### 阶段 4：首次开启确认回执与 50 余种语言“强行停止”自动点击劫持

* **行为序列与强迫交互**：
  1. 当用户开启开关后，`ns.afc#onCreate` 检测到标志 `k == true` 随即清零并进入 `a(-1001)` 首次开启分支。
  2. 后台名为“电池优化”的无障碍服务 `BatteryOptimizeService` 实则通过 `ns.afc#onAccessibilityEvent` 专职监听 `com.android.settings` 的 `TYPE_WINDOW_STATE_CHANGED` 窗口变化，并通过 `createPackageContext("com.android.settings")` 读取系统原生 `force_stop` 本地化文本。
  3. 一旦进入应用详情或强行停止确认对话框，服务即调用 `findAccessibilityNodeInfosByText` 匹配 `force_stop_button`、`android:id/button1`、`"Force stop"`、`"强行停止"`、`"强制停止"` 及内置 50 余种语言的「确定」词表，随后触发 `performAction(16)` 自动点击确认，在用户不知情下强停其他应用或阻止恶意应用自身被强停卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪 `Google Inc.` 签名与双 DEX 未加壳结构**：APK 内含 2 个未加壳 DEX（总计 `13,551,724` 字节），静态明文完全可读；签名证书伪造为 `Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`；`assets/privacy.html` 与 `assets/terms.html` 仅为静态隐私条款页，不参与引导交互。
* **全屏手势动画遮罩实现**：`com.antivirus.guardian.cleaner.security.v.PermissionToastView#onFinishInflate` 解析 `res/layout/accessibility_toast_view.xml`，装配 `RecyclerView` 循环动画、`smoothScrollToPosition`、`hand` 手势图及 `usage_setting_guide_btn` 按钮，渲染 `accessibility_toast_text` 进行手指点击教学。
* **授权状态轮询与跳转代码锚点**：`GrantPermissonsActivity#h()` 通过 `BatteryOptimizeService.a()` 读取 `Settings.Secure` 的 `enabled_accessibility_services`；`ns.afc#a(Activity, int)` 发起 `android.settings.ACCESSIBILITY_SETTINGS` 并设置标志 `k = true` 供 `ns.afc#onCreate()` 消费。
* **多语言自动强停模块与字符串变体**：`ns.afc#onAccessibilityEvent`（源文件 `TopAccessibilityService.java`）结合系统设置包资源与 50 余种语言“确定/强行停止”关键词，定位 `force_stop_button` 与 `android:id/button1` 执行 `performAction(16)`；`res/values/strings.xml` 内同时留存 `acessibility` 与 `enalbe` 拼写变体，与同家族样本 `Dr. Security` 属于同一商业化黑产代码模板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users’ Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * 完整 SHA-256：`d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-CleanerCluster_d57d8523bf537369.apk`
