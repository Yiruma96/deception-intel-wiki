# [sample] AnubisDropper（apps.mustak.sason）冷启动自隐图标、500ms 轮询居中 Toast 强跳无障碍与西里尔字母 ОК 假错防撤权样本分析（9046270d）

* **攻击类型**：高危权限诱导 · 冒充运营商与系统更新的后台高频轮询强跳无障碍、屏幕居中 Toast 催权及不可取消假系统错误框防撤权
* **活跃时间与地区**：2019 年在野样本（Target SDK 27） · 主伪装面向土耳其语用户（`Operatör Güncellemesi`），内置多语言文案表覆盖英语、土耳其语、俄语、中文等 80 余种语言区域
* **涉事软件与样本**：伪装应用名 `Operatör Güncellemesi`（意为“运营商更新”；通知栏另冒充 `Update The Driver System..` 与 `Google / Update Google Play Service`）· 包名 `apps.mustak.sason` · 恶意家族 `AnubisDropper`（关联主事件：Anubis 伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层案）· 无障碍服务类名 `apps.mustak.sason.ServiceAccessibility`（`android:settingsActivity` 指向虚构死链 `com.example.root.myapplication.MainActivity`，且未声明 `android:description`）· 声明权限（Manifest 实测 23 项，包含 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`）· 体积 `263,194` 字节（1 个未加壳 DEX `276,380` 字节）· SHA-256 `9046270d735579bcedb6bb7c0a2ad21f9b5ef9432e46e733b36de964aecd3abc` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AnubisDropper_9046270d735579bc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动自隐桌面图标与系统更新常驻伪装

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `apps.mustak.sason.Activity.MainActivity` 后，`onCreate()` 立即调用 `setComponentEnabledSetting(MainActivity, COMPONENT_DISABLED)` 禁用并隐藏自身桌面启动图标，随即拉起前台常驻服务 `StartWhileGlobal`、设定 10 秒 Alarm 后立刻执行 `finish()`，使用户无法从桌面再次定位或直接打开该应用。
  2. `StartWhileGlobal.onHandleIntent()` 以 `TimeUnit.MILLISECONDS.sleep(1000)` 每秒轮询，在 `StartWhileGlobal.a()` 中通过 `startForeground(9906, ...)` 挂出“驱动系统更新”常驻通知维持进程存活，并在锁屏状态下通过 `c.a(this, "Google", "Update Google Play Service")` 切换为冒充 Google 的更新提示，同时将无障碍、使用情况统计（`USAGE_ACCESS_SETTINGS`）与设备管理等权限申请串成持续循环。
* **真实诱骗原话 / 界面文案**：

> **【通知栏前台常驻与锁屏伪装更新文案（`StartWhileGlobal`）】**
> * `"Info"` / `"Update The Driver System.."`（信息 / 正在更新驱动程序系统..）
> * `"Google"` / `"Update Google Play Service"`（Google / 更新 Google Play 服务）
>
> **【同源统计访问权限故障恐吓弹窗文案（`c.d(Context, String)`）】**
> * `"The system does not work correctly, you need to enable access to the statistics '"`（系统无法正常运行，您需要开启对统计信息的访问权限『……』）
> * `"Sistem düzgün çalışmıyor, istatistiklere erişim etkinleştirmeniz gerekir '"`（系统无法正常运行，您需要开启对统计信息的访问权限『……』[土耳其语硬编码]）
> * `"İzin almak"` / `"Şimdi etkinleştir"`（获取权限 / 立即启用）

#### 阶段 2：无说明中转页直跳无障碍列表与 500ms 轮询居中 Toast 强迫

* **行为序列与强迫交互**：
  1. 后台申请循环 `StartWhileRequest.onHandleIntent()` 正常每 700ms 轮询一次，一旦判定无障碍未开启（`c.g(context)==false`）且配置满足开启条件（`startRequest` 含 `"Access=1"` 或 `a.t` 为 1/5/6），便将休眠间隔压缩至 **500ms**，每累加至 25 轮重置计数器形成无限循环。
  2. 每轮循环首先启动透明无界面中转页 `ActivityAccessibility`（`label=""`，继承 `Theme.Translucent.NoTitleBar`），其 `onCreate()` 直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表，不向用户提供任何说明页、HTML 页面、弹窗或跳过出口。
  3. 与跳转同步，`StartWhileRequest` 启动 `ServiceToast`，由 `ServiceToast.onStartCommand()` 调用 `Toast.makeText(...).setGravity(16, 0, 0)` 在屏幕正中央持续叠加系统级 Toast 催促开启。
  4. 在系统无障碍列表中，服务名显示为 `"Operatör Güncellemesi"` 并使用黄色 SIM 卡芯片样式图标，但刻意不声明 `android:description`（详情页显示系统默认的 `No description provided.`），且 `serviceconfig.xml` 将 `android:settingsActivity` 指向不存在的 `com.example.root.myapplication.MainActivity`；若用户在系统提示框拒绝授权或按返回退出，后台循环在 500ms 后再次强跳并重弹居中 Toast。
* **真实诱骗原话 / 界面文案**：

> **【屏幕正中 Toast 催权文案（`ServiceToast` / 多语言表 `apps.mustak.sason.b` 字段 `i`，可被服务端下发覆盖）】**
> * `"Enable access for 'Operatör Güncellemesi'"`（为‘Operatör Güncellemesi’开启访问权限）
> * `"Aktif edin. "`（请激活。[土耳其语资源位]）
> * `"使访问"`（[中文资源位拼接前缀]）

![阶段 2 实景（本机实拍）：AnubisDropper 系统无障碍列表高清单帧，显示“Operatör Güncellemesi（Off）”及其黄色 SIM 卡芯片伪装图标](../../../../assets/samples/android/9046270d7355_raw_frame.png)

![阶段 2 实景（本机实拍）：AnubisDropper 7 步真机 UTG 实采流程图，包含系统无障碍列表、无描述详情页、系统完整控制警示弹窗、拒权后电池优化拦截框，以及第 7 帧“+10.5s”时屏幕正中叠加的“Enable access for 'Operatör Güncellemesi'”居中 Toast](../../../../assets/samples/android/9046270d7355_utg_storyboard.png)

#### 阶段 3：获权后全量事件接管与西里尔字母 `ОК` 假系统错误框防撤权

* **行为序列与强迫交互**：
  1. 用户一旦在系统无障碍页面开启开关，`ServiceAccessibility.onServiceConnected()` 立即调用 `setServiceInfo(flags=1, eventTypes=-1)` 将监听范围拉满为全局全量事件（包含不重要视图），并向远端回传 `time_start_permission`。
  2. 当检测到用户试图前往系统设置关闭无障碍或卸载应用时，`ServiceAccessibility.a()` 立即先启动 `ACTION_MAIN/HOME` 将用户强制弹回桌面，随后以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 拉起 `ActivityAlert2`（附带参数 `"start=blockDelete"`），弹出 `setCancelable(false)` 不可取消假系统错误框阻断用户操作。
  3. 该假错误弹窗以“系统文件无法移除”相威胁，且唯一的确认按钮文本刻意使用西里尔字母 `"ОК"`（`U+041E U+041A`）而非拉丁字母 `"OK"`；后台同时由 `ReceiverBoot` 监听 `PACKAGE_REMOVED`、`SCREEN_ON`、`USER_PRESENT` 等广播维持重启与驻留。
* **真实诱骗原话 / 界面文案**：

> **【不可取消假系统错误防撤权弹窗（`ActivityAlert2.onCreate`）】**
> * `"HATA!"`（错误！）
> * `"Sistem Dosyaları Kaldırılamaz!"`（系统文件无法移除！）
> * `"ОК"`（确定[单一按钮，使用西里尔字母 О/К]）

---

### 真实样本静态逆向与代码对抗特征

* **无说明服务与虚构设置链接**：`res/xml/serviceconfig.xml` 未声明 `android:description`，且将 `android:settingsActivity` 指向虚构包名 `com.example.root.myapplication.MainActivity`；无障碍服务 `ServiceAccessibility` 静态声明 `canRetrieveWindowContent="true"`，未限定 `packageNames`，获权后动态置 `eventTypes=-1` 全量监听。
* **多语言服务端可覆盖机制**：`apps.mustak.sason.b` 的静态字段 `h–r` 内置 80 余种语言文本，经 `c.b(Context)` 写入 `SharedPreferences`（`StringActivate`、`StringAccessibility`、`StringPermis`、`StringYes`、`uninstall1`、`uninstall2`、`vkladmin`、`straccessibility`），并支持服务端下发覆盖。
* **关键代码锚点**：
  * 冷启动隐匿与保活：`apps.mustak.sason.Activity.MainActivity.onCreate`（`setComponentEnabledSetting` 禁用组件）、`StartWhileGlobal.onHandleIntent` / `StartWhileGlobal.a`（`startForeground(9906, ...)`）。
  * 高频重跳与居中 Toast：`StartWhileRequest.onHandleIntent`（700ms/500ms 休眠与 25 次计数重置）、`ActivityAccessibility.onCreate`（直跳 `ACTION_ACCESSIBILITY_SETTINGS`）、`ServiceToast.onStartCommand`（`setGravity(16, 0, 0)`）。
  * 防撤权阻断：`ServiceAccessibility.onServiceConnected`、`ServiceAccessibility.a()` → `ActivityAlert2.onCreate`（`setCancelable(false)` + 西里尔字母 `"ОК"`）。
  * 离线字节核验：单 DEX（276,380 字节，无加壳、无加密资产与动态 DEX），Manifest 声明 23 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 与 `AccessibilityNodeInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Anubis Android Malware Returns With Over 17,000 Samples (Trend Micro)](https://blog.trendmicro.com/trendlabs-security-intelligence/anubis-android-malware-returns-with-over-17000-samples/)
* **真实下载样本**：
  * SHA-256：`9046270d735579bcedb6bb7c0a2ad21f9b5ef9432e46e733b36de964aecd3abc`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AnubisDropper_9046270d735579bc.apk`
  * 本地 APK 实体路径：[AnubisDropper__9046270d73.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AnubisDropper__9046270d73.apk)
  * 真机 UTG 与静态审计目录：[AnubisDropper__9046270d73](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/AnubisDropper__9046270d73)
