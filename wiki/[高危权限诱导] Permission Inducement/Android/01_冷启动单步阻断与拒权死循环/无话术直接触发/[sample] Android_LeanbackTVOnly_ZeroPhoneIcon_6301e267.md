# [sample] System Update（`com.update.system.important` / `6301e267`）仅注册 Leanback 入口实现手机桌面零图标与 3 秒电池白名单循环强迫索权样本剖析

* **攻击类型**：高危权限诱导 · Android 隐藏桌面入口伪装系统更新、3 秒循环强迫电池白名单及无描述无障碍保活间谍样本（`SystemUpdate-LeanbackSpy`）
* **活跃时间与地区**：2021 年捕获（关联 `System Update` 伪装间谍木马系列）· 面向 Android 社交通信（WhatsApp / Facebook Messenger）用户的监控与通信窃取，具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`System Update`（包名 `com.update.system.important`，`targetSdk=21`，体积 `611,837` 字节）
  * **无障碍服务与核心组件**：无障碍列表名 `Android Service`（类名 `com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService`，`android:description` 缺失）；入口 `MainActivity`、`Main2Activity` 与 `LeanbackLauncherActivity`；后台核心服务 `GoogleServices`
  * **签名证书**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`（泄露的 AOSP 公开测试密钥）
  * **恶意家族**：`SystemUpdate-LeanbackSpy`
  * **高危权限**：清单实测声明 35 项权限（旧档案摘要记为 34 项），核心高敏权限包括 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`CAMERA`、`RECORD_AUDIO`
  * **SHA-256**：`6301e2673e7495ebdfd34fe51792e97c0ac01221a53219424973d851e7a2ac93`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SystemUpdate-LeanbackSpy_6301e2673e7495eb.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨形态 Leanback 入口隐匿桌面图标与透明冷启动

* **行为序列与强迫交互**：
  1. 样本将自身显示名称伪装为 `System Update`，包名伪装为 `com.update.system.important`，在清单中刻意不为 `MainActivity` 与 `Main2Activity` 注册常规手机桌面 `LAUNCHER` 类别，而是仅在 `LeanbackLauncherActivity` 声明电视端 `LEANBACK_LAUNCHER` 入口。
  2. 普通手机用户安装后桌面不显示应用图标，从而绕过常见通过代码调用 `setComponentEnabledSetting` 隐藏图标的静态检测；同时三个核心 Activity 均配置 `Theme.Translucent.NoTitleBar.Fullscreen`、`excludeFromRecents` 与 `autoRemoveFromRecents`，启动即呈全透明界面且不在最近任务栈留下卡片。
  3. 在真机动态复测中（可见于 UTG 实采前 3 帧与第 5 帧），手机桌面不显示目标图标；当通过静默探针拉起运行后，在旧版兼容性提示下系统界面短暂弹出 `System Update` 兼容提醒框，应用自身无任何可见引导页面或取消按钮。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统列表伪装显示名（`res/values/strings.xml`）】**
> * 应用名称（`app_name`）：`"System Update"`（系统更新）
> * 无障碍服务名称（`accessibility_service_label`）：`"Android Service"`（安卓服务）
>
> **【真机运行时系统兼容提示弹窗（真机 UTG 实采第 5 帧）】**
> * `"System Update: This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（System Update：此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

#### 阶段 2：全透明壳页 3 秒死循环强迫跳转电池优化白名单与全量权限复核

* **行为序列与强迫交互**：
  1. `MainActivity#onCreate` 首次启动后即调用 `b()`，在 `SDK_INT >= 23` 且 `PowerManager.isIgnoringBatteryOptimizations(pkg)` 返回 `false` 时，不提供任何应用内用途解释或悬浮遮罩，直接 `startActivity` 强拉系统「忽略电池优化（`android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）」授权页面。
  2. 为防止用户点击拒绝或按返回键退出，`MainActivity#onCreate` 通过 `java.util.Timer` 调度 `MainActivity$a` 任务（首次延迟 `500ms`，此后每 `3000ms` 周期执行），持续重复调用 `b()` 强行重跳系统白名单授权页，形成无逃逸出口的拒权死循环，直至用户点选允许（`w5` 置 `true`）。
  3. 因样本采用 `targetSdk=21` 适配旧版权限模型，在较新 Android 系统上运行时，系统还会拉起 `ReviewPermissionsActivity` 权限复核页，默认全选 `Contacts`、`Camera`、`Location`、`Microphone`、`Phone`、`Call logs`、`SMS` 与 `Files and media` 共 8 类高敏权限诱导用户点击 `Continue` 一键放行。
  4. 用户通过电池白名单授权后，代码立即调用 `b.c.a.a.p.j.C()` 再次拉起 `MainActivity` 与后台服务 `GoogleServices`，随后执行 `finishAndRemoveTask()` 彻底抹除前台可见任务痕迹。
* **真实诱骗原话 / 界面文案**：

> **【系统权限复核弹窗默认全选界面（真机 UTG 实采第 4 帧）】**
> * `"Choose what to allow System Update to access"`（选择允许 System Update 访问的内容）
> * 默认开启条目：`Contacts (access your contacts)`、`Camera (take pictures and record video)`、`Location (access this device's location)`、`Microphone (record audio)`、`Phone (make and manage phone calls)`、`Call logs (read and write phone call log)`、`SMS (send and view SMS messages)`、`Files and media (access photos, media, and files on your device)`

![阶段 2 实景（本机实拍）：真机 UTG 8 帧全链路实采，前 3 帧桌面无图标并探针 LeanbackLauncherActivity，第 4 帧系统 ReviewPermissionsActivity 列出 8 项默认全选权限诱导点击 Continue，第 5 帧出现 System Update 旧版兼容警告弹窗，第 6–8 帧后台组件及电池广播静默驻留](../../../../assets/samples/android/6301e2673e74_utg_storyboard.png)

#### 阶段 3：静默无描述无障碍服务驻留与通信窃取自愈保活

* **行为序列与强迫交互**：
  1. 与常见弹窗诱导型木马不同，该样本静态代码中完全不存在 `ACTION_ACCESSIBILITY_SETTINGS` 跳转、`com.android.settings` 字符串及任何应用内无障碍引导弹窗或 HTML 教学页；其选择在 `AndroidManifest.xml` 中注册名为 `Android Service` 且完全省略 `android:description` 的无障碍服务 `MyAccessibilityService`，在系统无障碍列表中伪装成系统固有组件静默等待外部或用户手动开启。
  2. 一旦无障碍服务获权，服务配置将监听目标精准限定为 `com.whatsapp` 与 `com.facebook.orca`（Messenger），在 `onAccessibilityEvent` 中调用 `getRootInActiveWindow()` 抓取聊天会话节点交由采集器 `MyAccessibilityService$a` 窃取。
  3. 每次事件处理完成后，服务以 `800ms` 节流频率再次触发 `b.c.a.a.p.j.C()` 重拉 `MainActivity` 与 `GoogleServices`，配合 `GoogleServices#onCreate` 中 `j.v()` 重注册启动入口及广播接收器 `b.c.a.a.l.a`，在服务被清理或撤权后实现后台自愈拉活，并同步通过 `ContentObserver`、剪贴板监听与 FCM 通道持续采集联系人、通话记录、短信与音视频文件。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务条目（`res/values/strings.xml`）】**
> * 服务名称：`"Android Service"`（安卓服务），`android:description` 字段为空（无任何功能说明）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与字节可读性**：标准未加壳 APK，内含 1 个未加密 `classes.dex`（`1,106,148` 字节），静态可见全部控制流，无 `assets/` 本地 HTML 或远端下发引导页。
* **跨形态隐匿入口与透明栈**：
  * `MainActivity` 与 `Main2Activity` 均无 `MAIN/LAUNCHER` 声明，仅 `LeanbackLauncherActivity` 声明 `LEANBACK_LAUNCHER`，使手机端桌面不出现应用图标。
  * 三个 Activity 均设为 `Theme.Translucent.NoTitleBar.Fullscreen` 并启用 `excludeFromRecents` 与 `autoRemoveFromRecents`，避免在系统最近任务切换栏曝光。
* **3 秒周期循环控制流锚点**：
  * `com.update.system.important.MainActivity#onCreate` 与 `MainActivity#b` 判定电池优化白名单状态；
  * `com.update.system.important.MainActivity$a#run` 通过 `Timer.scheduleAtFixedRate(new MainActivity$a(this), 500L, 3000L)` 周期性重拉 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
* **无障碍与自愈保活锚点**：
  * 服务类 `com.update.system.important.collector.socialmessages.accessibility.MyAccessibilityService` 绑定 `res/xml/accessibility_service_config.xml`，能力位为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，目标包名仅监听 `com.facebook.orca`、`com.whatsapp`；
  * `MyAccessibilityService$a#run` 与广播接收器 `b.c.a.a.l.a#onReceive` 均汇聚调用 `b.c.a.a.p.j#C` 实现跨组件自愈唤醒。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包静态审计与真机 UTG 实测归档；关联主事件见同目录 `[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md`）
* **真实下载样本**：
  * SHA-256：`6301e2673e7495ebdfd34fe51792e97c0ac01221a53219424973d851e7a2ac93`
  * 样本总库归档：[SystemUpdate-LeanbackSpy_6301e2673e7495eb.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SystemUpdate-LeanbackSpy_6301e2673e7495eb.apk)
  * 原始样本与实测审计目录：[SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SINGLETON_dd2c4abe20185af37b453aec__6301e2673e.apk) / [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SINGLETON_dd2c4abe20185af37b453aec__6301e2673e/静态审计报告.md)
