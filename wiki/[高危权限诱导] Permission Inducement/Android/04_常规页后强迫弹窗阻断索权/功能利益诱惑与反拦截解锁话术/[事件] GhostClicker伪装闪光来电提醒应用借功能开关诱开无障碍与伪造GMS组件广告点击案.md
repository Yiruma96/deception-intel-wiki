# [事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案

* **攻击类型**：高危权限诱导 · 伪装实用工具（来电闪光/悬浮球/内存清理）+ 功能开关按需触发 / 按钮语义反转（`Not now` 跳转设置）+ 伪造 `com.google.android.gms.logs` 设备管理器持久化 + 隐蔽广告点击欺诈（`GhostClicker`）
* **活跃时间与地区**：2017 年 8 月由 Trend Micro 公开披露并在野长期活跃（对应 MalRadar 2014–2021 样本地带样本池） · 全球 Android 终端 · 本案归档 4 枚同家族在野实样（涵盖“按需触发”“按钮语义反转”“免无障碍悬浮窗逼权循环”“人名代号与意图错位”四种实测变体）
* **涉事软件与样本**：
  * **恶意家族**：`GhostClicker`（共性寄生伪装组件：`com.google.android.gms.logs.b` 设备管理器且 `android:label="Plus Service"` 搭配空策略 `res/xml/admin.xml`、`com.google.android.gms.logs.c`、`com.google.android.gms.logs.Logger`）。
  * **样本 1（按需开关诱开无障碍变体）**：伪装应用 `Flash light alerts`，包名 `com.fashlightalerts.vnm`，无障碍服务 `com.dhama.international.flashalert.NotificationService`（无 `label`/`description`，`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`），共现权限 `CAMERA`、`RECEIVE_SMS`，APK 大小 `3,418,837` 字节（1 DEX `2,236,340` 字节），SHA-256 `b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_b5d008ab68e57b2a.apk`。
  * **样本 2（按钮语义反转 + 前置空格伪装变体）**：伪装应用 `" Flash Alerts on Call and SMS"`（首字符前置空格，内部 `app_name="Flash Alerts/Notification"`），包名 `com.flashalertsoncalltt.vnm`，无障碍服务 `com.avlon.flashalerts.NotificationService`（无 `label`/`description`），共现权限 `CAMERA`、`RECEIVE_SMS`，APK 大小 `2,455,192` 字节（1 DEX `2,246,484` 字节），SHA-256 `cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_cde36fe7b8835a21.apk`。
  * **样本 3（免无障碍悬浮窗逼权循环 + 伪 GMS 设备管理器变体）**：伪装应用 `Assistive Touch`，外层包名 `dto.assistivetouch.touch`（业务命名空间 `zxc.studio.assistivetouch`，`targetSdk=23`），签名证书主体 `CN=which, OU=do, O=device., C=MS`，无 `AccessibilityService` 声明，共现权限 `SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`WRITE_SETTINGS`、`DISABLE_KEYGUARD`、`CALL_PHONE`、`CAMERA` 等，含 `googleads.g.doubleclick.net` MRAID 资源与 `com.google.android.gms.b.w#l` 动态加载器，APK 大小 `1,774,896` 字节，SHA-256 `4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_4dd7e249e5202c8f.apk`。
  * **样本 4（人名代号 `amit` 掩护 + 意图错位跳转用量访问变体）**：伪装应用 `Ram Cleaner`，外层包名 `dt.ram.cleaner.speed.booster`（内部 `com.ram.cleanmaster`，联系邮箱 `certitudellc.info@gmail.com`，`targetSdk=22`），签名证书主体 `CN=chain, OU=do, O=and, C=PR`，无障碍服务 `com.ram.cleanmaster.WindowChangeDetectingService`（服务显示名 `amit`，描述 `RAM Cleaner`），共现权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`GET_TASKS`、`KILL_BACKGROUND_PROCESSES`（1 DEX `2,301,148` 字节），SHA-256 `814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_814e7b92fcd2090d.apk`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：实用工具外壳伪装与初始运行时权限获取

* **行为序列与强迫交互**：
  1. **闪光提醒变体（`b5d008ab` / `cde36fe7`）**：应用以高频实用工具“来电/短信/通知闪光提醒”形态诱导安装，其中 `cde36fe7` 刻意在 Manifest 应用名前插入前置空格（`" Flash Alerts on Call and SMS"`）以在列表中置顶并规避精确名称比对。冷启动首先进入系统 `ReviewPermissionsActivity` 请求 `Camera`、`SMS`、`Phone` 运行时权限，随后进入提供真实闪光开关（`Incoming Call`/`FLASH ON CALL`、`Sms Service`/`FLASH ON SMS`、`Notification`/`FLASH ON NOTIFICATION`）及 AdMob 广告位的主界面，**冷启动阶段不直接弹出无障碍申请框**。
  2. **悬浮球变体（`4dd7e249` / `Assistive Touch`）**：冷启动即直接检测 `CAMERA` 与 `Settings.canDrawOverlays()`，未经任何前置解释直接将用户裸跳至系统「显示在其他应用上层」（`MANAGE_OVERLAY_PERMISSION`）授权页；若用户未开启开关并返回，`MainActivity#onActivityResult()` 立刻无条件重拉同一授权页形成无法跳过的重跳循环，直至授予悬浮窗权限后才进入 `Start` 主菜单。
  3. **内存清理变体（`814e7b92` / `Ram Cleaner`）**：冷启动申请 `Phone` 权限后进入带环形仪表盘（实机显示 `63%` 与异常负值 `USED RAM : -2920 MB`）的 `BOOST RAM` 清理界面；`MainActivity#p()` 检查无障碍未启用即弹出不可通过返回键或外部点击取消的 `AlertDialog`（`.a(false)`），标题为 `RAM Cleaner`、正文仅要求开启名为 `Amit` 的服务。
* **真实诱骗原话 / 界面文案**：

> **【冷启动权限页及 `Ram Cleaner` 不可取消弹窗文案（实机与 DEX 源码）】**
> * `"Choose what to allow Flash light alerts to access"` / `"Choose what to allow Flash Alerts on Call and... to access"`（直译：「选择允许 Flash light alerts / Flash Alerts on Call and... 访问的内容」——系统运行时权限总览页）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（直译：「此应用专为旧版 Android 构建，可能无法正常运行……」——真机启动旧版兼容性弹窗）
> * `"RAM Cleaner"` / `"Enable Amit service here"` / `"Yes"` / `"No"`（直译：「RAM 清理器 / 在此启用 Amit 服务 / 是 / 否」——`814e7b92` 不可取消冷启动弹窗）
> * `"Running Task : 1"` / `"USED RAM : -2920 MB"` / `"TOTAL RAM : -1110 MB"` / `"FREE RAM : 1810 MB"` / `"BOOST RAM"`（`814e7b92` 伪造清理仪表盘实机文案）

![阶段 1 实景（本机实拍）：样本 b5d008ab（Flash light alerts）冷启动系统权限总览页，请求授予 Camera、SMS 与 Phone 权限以建立工具类可信外壳](../../../../assets/samples/android/b5d008ab68e5_raw_frame.png)

![阶段 1 实景（本机实拍）：样本 cde36fe7（Flash Alerts on Call and SMS）冷启动系统权限总览页，请求授予 Camera、SMS 与 Phone 权限](../../../../assets/samples/android/cde36fe7b883_raw_frame.png)

#### 阶段 2：按需功能开关触发与按钮语义倒置 / 意图错位诱导

* **行为序列与强迫交互**：
  1. **按需开关弹窗（`b5d008ab`）**：仅当用户在 `MainActivity` 主动拨动 `Notification`（`tglNotification`）开关时，代码触发 `exitAppDialog1("notification")` 弹出原生对话框 `"Notification Alert"`，声称通知闪光功能需要开启无障碍服务，提供 `Yes` 与 `No` 按钮。
  2. **暗黑模式按钮语义倒置（`cde36fe7`）**：在 `ToggleFlashSettings` 拨动 `FLASH ON NOTIFICATION` 开关后，弹出 `res/layout/exit_screen.xml` 对话框 `"notification alert"`；`res/values/strings.xml` 却将 `yes_title="Not now"` 绑定到执行 `setNotFeature()` 跳转 `ACTION_ACCESSIBILITY_SETTINGS` 的 `btnYes`，而将 `no_title="Now"` 绑定到直接退出弹窗的 `btnNo`——用户以为点击 `"Not now"` 是拒绝，实际却被拖入无障碍授权流程（在 `b5d008ab` 中资源文件亦残留相同 `yes_title="Not now"` / `no_title="Now"` 串，但通知路径被硬编码 `Yes`/`No` 覆盖）。
  3. **按钮错位跳转用量访问（`814e7b92`）**：用户点击不可取消弹窗中的 `Yes` 后，`com.ram.cleanmaster.f#onClick()` 先在顶部弹出未替换的模板占位 Toast `"Your string here"`，随后却执行 `startActivity(new Intent("android.settings.USAGE_ACCESS_SETTINGS"))` 把用户导向系统「用量访问权限」设置而非无障碍页（全包零命中 `ACCESSIBILITY_SETTINGS`），诱导用户在系统设置中自行寻找到名为 `amit` 的服务开启。
* **真实诱骗原话 / 界面文案**：

> **【功能按需触发弹窗与按钮语义倒置文案（`strings.xml` / `MainActivity` / `ToggleFlashSettings`）】**
> * `"Notification Alert"` / `"Notification requires accessibility service to be on.\ndo you want to enable notification feature?"`（直译：「通知提醒：通知功能需要开启无障碍服务。您想要启用通知功能吗？」——`b5d008ab` `res/values/strings.xml#noti_text`）
> * `"notification alert"` / `"notification requires accessibility service to be on. do you want to enable notification feature?"`（`cde36fe7` 全小写通知提示文案）
> * `"Not now"`（绑定到跳转 `ACTION_ACCESSIBILITY_SETTINGS` 的 `btnYes`） / `"Now"`（绑定到 `finish()` 的 `btnNo`）（`cde36fe7` `res/values/strings.xml#yes_title / #no_title` 语义倒置按钮）
> * `"Your string here"`（直译：「你的字符串放在这里」——`814e7b92` 点击 `Yes` 后顶部 Toast 残留模板占位串）

#### 阶段 3：跳转系统无障碍列表与“无说明”服务或伪 GMS 设备管理器诱导

* **行为序列与强迫交互**：
  1. 在 `b5d008ab` 与 `cde36fe7` 中点击确认跳转后进入系统 `Accessibility` 设置页。由于恶意 `NotificationService` 刻意省略 `android:label` 与 `android:description`，服务详情页仅显示系统默认留白提示 `"No description provided."`；而其静默配置中 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，表面权限轮廓极低。真机在系统完全控制确认弹窗点击 `Deny` 后，于 +2.0s / +5.5s / +10.5s 退回主开关界面且不进入死循环重拉。
  2. 在 `814e7b92` 中，无障碍服务在系统列表里使用与内存清理毫无关系的代号 `"amit"`，服务描述仅为 `@string/app_name`（`"RAM Cleaner"`），完全未解释读取窗口原因。
  3. 在免无障碍的 `4dd7e249`（`Assistive Touch`）中，当用户点击锁屏功能时应用展示 `err_do_not_have_admin` 提示，引导用户前往激活藏身于伪造 Google 包名空间 `com.google.android.gms.logs.b` 下的设备管理器（在系统激活页显示为 `"Plus Service"` 并复用系统控件图标）。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装与设备管理器诱导文案（实机页面 / `strings.xml` / `AndroidManifest.xml`）】**
> * `"No description provided."`（直译：「未提供描述。」——`b5d008ab` / `cde36fe7` 系统无障碍详情页实测显示）
> * `"amit"` / `"RAM Cleaner"`（`814e7b92` 无障碍服务系统显示名与说明）
> * `"To use lock screen feature go to advanced settings and ACTIVE Device Admin"`（直译：「要使用锁屏功能，请进入高级设置并激活设备管理员」——`4dd7e249` `err_do_not_have_admin`）
> * `"Plus Service"`（直译：「Plus 服务」——4 枚样本共用的伪装 GMS 设备管理器 `com.google.android.gms.logs.b` `android:label`）

![阶段 3 实景（本机实拍）：样本 b5d008ab（Flash light alerts）真机 11 帧 UTG 实录，完整记录拨动 Notification 开关触发“Notification Alert”弹窗、跳转系统 Accessibility 列表及显示“No description provided.”详情页、在完全控制警告框点 Deny 后返回主界面停留的完整路径](../../../../assets/samples/android/b5d008ab68e5_utg_storyboard.png)

![阶段 3 实景（本机实拍）：样本 cde36fe7（Flash Alerts on Call and SMS）真机 12 帧 UTG 实录，展示带前置空格的“ Flash Alerts on Call and SMS”在系统无障碍列表中“No description provided.”详情及“notification alert”弹窗流转](../../../../assets/samples/android/cde36fe7b883_utg_storyboard.png)

![阶段 3 实景（本机实拍）：样本 4dd7e249（Assistive Touch）真机 8 帧 UTG 实录，记录从系统“Display over other apps”列表授权悬浮窗、相机权限框、Start 主菜单到静态探测 com.google.android.gms.logs.b 与 AdminReceiver 的过程](../../../../assets/samples/android/4dd7e249e520_utg_storyboard.png)

![阶段 3 实景（本机实拍）：样本 814e7b92（Ram Cleaner）真机 8 帧 UTG 实录，展示 Phone 权限框、主界面异常负值内存数值（-2920 MB / -1110 MB）、BOOST RAM 按钮及 GMS/Firebase 隐藏组件跳转路径](../../../../assets/samples/android/814e7b92fcd2_utg_storyboard.png)

#### 阶段 4：伪 GMS 空策略设备管理抗卸载、定时唤醒与两段式广告点击欺诈

* **行为序列与强迫交互**：
  1. **伪 GMS 寄生与空策略抗卸载**：4 枚实样均在包内隐藏冒充 Google Play Services 的组件命名空间 `com.google.android.gms.logs.*`，其中 `com.google.android.gms.logs.b` 注册为 `DeviceAdminReceiver`（标签 `Plus Service`），但其策略文件 `res/xml/admin.xml` 仅包含空的 `<uses-policies />`，不声明任何实际锁屏或擦除需求，纯粹借设备管理器身份阻碍常规卸载与维持后台存活。
  2. **监听上下文与远端加密载荷唤醒**：
     * 在 `b5d008ab` 中，`NotificationService#onServiceConnected` 在运行期将目标监听范围动态限定为 WhatsApp、Facebook 及 GSF 等应用；`cde36fe7` 与 `b5d008ab` 均内置双层 Base64 解码辅助逻辑及隐蔽组件。
     * 在 `814e7b92` 中，`WindowChangeDetectingService` 监听 `TYPE_WINDOW_STATE_CHANGED`（`eventTypes=32`, `flags=2`）持续采集前台应用 Activity/包名/图标并配合透明 `NotificationActivity` 接收 FCM 推送指令实现两段式广告点击投递。
     * 在 `4dd7e249` 中，收到 `CONNECTIVITY_CHANGE` 或 `DEVICE_ADMIN_ENABLED` 广播时，`com.google.android.gms.logs.b#onReceive()` 使用 Base64 混淆键记录状态并通过 `AlarmManager` 按 6 小时（`21,600,000 ms`）周期唤醒 `com.google.android.gms.logs.c`，再由 `com.google.android.gms.b.w#l` 解密释放临时 `.jar` 经 `DexClassLoader` 动态反射加载 13 个类执行后台广告点击与静默持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **“良性低噪外壳 + 按需触发”避检策略**：
  * 与冷启动 0 步强阻断的银行木马截然不同，`b5d008ab` 与 `cde36fe7` 的无障碍配置中 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，Manifest 总权限仅 8 项，且仅在用户拨动具体功能开关时才按需弹窗、拒权后也不陷入死循环重拉，仅依赖单维规则极易发生漏检。
* **暗黑模式按钮语义倒置与元信息留白/空格混淆**：
  * `cde36fe7` 在 `AndroidManifest.xml` 中将应用 `android:label` 设为带前置空格的 `" Flash Alerts on Call and SMS"`（与 `strings.xml` 内 `app_name="Flash Alerts/Notification"` 错配），并在 `strings.xml` 中故意倒置 `yes_title="Not now"`（绑定跳无障碍设置）与 `no_title="Now"`（绑定关闭对话框），形成行为与按钮文本的显式背离；同时 `NotificationService` 省略 `android:label` 与 `android:description` 以隐藏能力说明。
* **跨样本同源寄生 GMS 组件与动态加载锚点**：
  * 全部 4 枚实样均包含未加壳单 DEX（`1.77 MB–3.42 MB`），并在独立于业务包名（`com.dhama.international.*` / `com.avlon.*` / `zxc.studio.*` / `com.ram.cleanmaster`）之外寄生 `com.google.android.gms.logs.b`（`Plus Service` 空策略设备管理器）、`com.google.android.gms.logs.Logger`（透明无历史 Activity）；`4dd7e249` 另含 `com.google.android.gms.b.w#l` 加密 JAR `DexClassLoader` 动态加载器与 `doubleclick.net` MRAID 资源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GhostClicker Adware Is a Phantomlike Android Click Fraud - Trend Micro](https://www.trendmicro.com/en_us/research/17/h/ghostclicker-adware-is-a-phantomlike-android-click-fraud.html)
* **真实下载样本**：
  * 本地样本 1 剖析报告：[GhostClicker_com.fashlightalerts.vnm_b5d008ab.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20GhostClicker_com.fashlightalerts.vnm_b5d008ab.md)
    * 完整 SHA-256：`b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_b5d008ab68e57b2a.apk`
  * 本地样本 2 剖析报告：[GhostClicker_com.flashalertsoncalltt.vnm_cde36fe7.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20GhostClicker_com.flashalertsoncalltt.vnm_cde36fe7.md)
    * 完整 SHA-256：`cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_cde36fe7b8835a21.apk`
  * 本地样本 3 剖析报告：[Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[sample]%20Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249.md)
    * 完整 SHA-256：`4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_4dd7e249e5202c8f.apk`
  * 本地样本 4 剖析报告：[Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[sample]%20Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92.md)
    * 完整 SHA-256：`814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_814e7b92fcd2090d.apk`
