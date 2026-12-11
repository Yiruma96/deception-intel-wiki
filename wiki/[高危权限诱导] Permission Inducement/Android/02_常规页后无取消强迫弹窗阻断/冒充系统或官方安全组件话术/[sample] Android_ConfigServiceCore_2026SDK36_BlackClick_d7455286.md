# [sample] Android 2026 重型木马「ConfigService Core」冒用三星更新包名、多别名变脸与全屏黑罩自点击案

* **攻击类型**：高危权限诱导 · Android 系统更新组件冒用、多 `activity-alias` 图标变脸、不可取消仿开关弹窗、全屏纯黑遮罩与无障碍 `performAction(CLICK)` 自点击授权
* **活跃时间与地区**：2026 年（归档于 `MalwareBazaar_2022_2026` 样本池） · 全球（证书签署地信息指向意大利巴里） · 实样体积 `4,982,813` 字节（1,027 个条目，含单一未加壳 `classes.dex` 及 4 套 ABI 共 12 个原生库）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 冒用包名**：`ConfigService Core` / `ConfigService Core` / `com.sec.android.app.sysupdate`（`targetSdkVersion=36`，Android 16）
  * **签名证书主题**：`Common Name: By Vzor, Organizational Unit: Peroni, Organization: Peroni, Locality: Bari, State/Province: Bari, Country: IT`
  * **恶意家族**：`ConfigServiceCore-SDK36`（`Unattributed`）
  * **核心组件与多别名伪装**：主 Activity `com.sec.android.app.sysupdate.a.M`（兼挂 `HOME`、`ADMIN_POLICY_COMPLIANCE` 与 `GET_PROVISIONING_MODE`）、3 个 `activity-alias`（`LauncherAlias` 默认启用；`AliasSettings` 伪装 `Settings` / `ic_settings`、`AliasChrome` 伪装 `Chrome`，初始 `enabled="false"` 待运行期切换）、无障碍服务 `com.sec.android.app.sysupdate.s.MK31`（配置 `res/xml/a.xml`）、独立进程 `:system_core` 与 `:isolated_chaos`（`MK74` + `libnative-chaos` 等 `libnative-*.so`）、前台服务 `MK28` 与接收器 `MK55`
  * **核心高危权限声明（初筛标注 84 项权限，清单实测命中）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`SYSTEM_ALERT_WINDOW`、`OPEN_ACCESSIBILITY_DETAILS_SETTINGS`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **样本 SHA-256**：`d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ConfigServiceCore-SDK36_d745528651bb8ba9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒用三星系统更新包名、设置/Chrome 别名与伪装门禁界面启动

* **行为序列与强迫交互**：
  1. 样本直接冒用三星官方系统更新包名 `com.sec.android.app.sysupdate` 与进程名 `:system_core`，桌面默认入口 `LauncherAlias` 显示为 `"ConfigService Core"`，并预置处于停用状态的 `AliasSettings`（`Settings` 图标）与 `AliasChrome`（`Chrome` 入口）以便在运行期切换伪装外观。
  2. 在离线无云控配置下发条件下的真机 UTG 实测中，`LauncherAlias` 首屏呈现青绿色 4 位 PIN 门禁键盘（含字母 `A/B/C` 与数字 `0–9/*/ #` 按键，顶部显示输入进度圆点，无取消或返回入口），探针跳转 `.a.M`、`.AliasSettings` 与 `.AliasChrome` 后均停留在该伪装界面（未拉起后续权限弹窗）。
  3. 当本地条件或配置位 `a.D(MK73.p3, "d")` 与设备管理员激活检测 `MK69.m3(this)` 命中正常投放路径时，主 Activity `a.M#onCreate()` 直接进入下一阶段的强制引导流程。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用及无障碍服务伪装名称（`res/values/strings.xml` `app_name`）】**
> * `"ConfigService Core"`（“配置服务核心”）

![阶段 1 实景（本机实拍）：8 帧真机 UTG 实采流转——离线状态下 `LauncherAlias` 首屏展示青绿色 4 位 PIN 门禁键盘（含字母 A/B/C 与数字键，顶部显示输入圆点进度，界面无取消或返回键），依次输入 1234 并点击确认及探针跳转 `.a.M`、`.AliasSettings`、`.AliasChrome` 后均停留于该门禁伪装界面](../../../../assets/samples/android/d745528651bb_utg_storyboard.png)

#### 阶段 2：弹出不可取消仿开关 `AlertDialog` 并混淆直跳系统设置且从最近任务移除自身

* **行为序列与强迫交互**：
  1. `M.onCreate()` 按 `MK69.m3(this)` 与配置位 `a.D(MK73.p3, "d")` 分流调用 `M.m4()` 或 `M.m5()`，通过 `LayoutInflater.inflate(2131492903)` 弹出自绘 `AlertDialog`。该弹窗内嵌仿系统开关控件 `i3.b` 与唯一正向确认按钮，代码仅绑定 `bVar.c` 一个点击监听，完全不提供取消、跳过或关闭路径。
  2. 弹窗与字符串资源以 `"System background configuration and data service"`、`"Autostart service"`、电池例外及相机与手电筒等“系统配置同步”条目包装权限申请理由，迫使用户拨动仿开关并点击确认。
  3. 随后 `M.onCreate()` 检测 `getIntent().getComponent().getClassName()`，通过 `MK75.m1(byte[])` 运行期字节变换还原出目标 `ComponentName("com.android.settings", ...)` 发起 `ACTION_MAIN` 跳转（失败则回落至 `Uri.parse("package:...")` 应用详情页 Intent），紧接着调用 `finishAndRemoveTask()` 将应用自身从最近任务列表抹除，使受害者孤立停留在系统设置页；`M.onResume()` 返回复核命中后即执行 `setResult(-1)` 并 `finish()`；同期 `M.m1()` 经反射 `DevicePolicyManager` 发起 `ACTION_ADD_DEVICE_ADMIN` 索取设备管理员权限。
* **真实诱骗原话 / 界面文案**：

> **【自绘权限引导条目与系统服务包装文案（`res/values/strings.xml`）】**
> * `"System background configuration and data service"`（“系统后台配置与数据服务”）
> * `"Autostart service"`（“自启动服务”）

#### 阶段 3：以系统稳定性遥测文案诱开无障碍并以设备保护锁恐吓阻拦撤权

* **行为序列与强迫交互**：
  1. 在系统「设置 → 无障碍」列表中，无障碍服务 `com.sec.android.app.sysupdate.s.MK31` 复用 `@string/app_name` 显示为 `"ConfigService Core"`，与桌面名称一致，且 `res/xml/a.xml` 未声明 `isAccessibilityTool`。
  2. 该服务引用的说明文本 `accessibility_description` 伪装为底层系统框架同步与遥测组件，宣称禁用将导致设备遥测同步错误并降低整体子系统性能；同时在 `on_disable_device_admin` 字符串中预置极端系统完整性受损警告，声称停用设备管理员将触发 Android 设备保护锁并永久吊销加密令牌，借恐吓阻断受害者停用（在同类高对抗跨窗催权与驻留序列中，攻击者亦常于设置页顶部并发压栈系统通知并弹出后台常驻授权弹窗）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表详情说明（`res/values/strings.xml` `accessibility_description`）】**
> * `"This core system service provides automated synchronization of background configurations, monitors resource compliance, and manages critical low-level framework stability. It isolates data transport processing loops to significantly reduce CPU overhead, prevent application freezing, and guarantee persistent delivery of automated security maintenance tasks. Disabling this infrastructure may cause device telemetry synchronization errors and degrade overall subsystem performance."`（“本核心系统服务负责后台配置的自动同步、监控资源合规性并管理关键底层框架稳定性。它将数据传输处理循环隔离，显著降低 CPU 开销、防止应用卡死，并保证自动化安全维护任务的持续投递。禁用该基础设施可能导致设备遥测同步错误并降低整体子系统性能。”）
>
> **【设备管理员停用阻拦恐吓文案（`res/values/strings.xml` `on_disable_device_admin`）】**
> * `"WARNING: SYSTEM INTEGRITY COMPROMISED. Disabling this core configuration synchronization service will immediately trigger Android Device Protection Lock. Current cryptographic tokens will be permanently revoked, resulting in restricted access to Android System Core features, automated background optimization termination, and potential hardware attestation storage degradation. To prevent unstable OS state and mandatory device provisioning rollback, maintain administrative compliance."`（“警告：系统完整性已受损。禁用此核心配置同步服务将立即触发 Android 设备保护锁。当前加密令牌将被永久吊销，导致 Android 系统核心功能访问受限、自动后台优化终止，并可能造成硬件认证存储降级。为避免操作系统状态不稳定与强制性设备配置回滚，请保持管理员合规状态。”）

![阶段 3 实景（同序列机制参照）：系统无障碍列表页跨窗通知压栈与后台常驻弹窗参照画面——顶部弹出“Install-app / Update / Attention required”通知卡片，中央弹出“Let app always run in background?”授权框（含 Deny / Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权瞬间全屏纯黑遮罩盲化屏幕并反射 `performAction(CLICK)` 自点击授权

* **行为序列与强迫交互**：
  1. 无障碍服务 `MK31` 一旦获权连接，系统回调 `MK31#onServiceConnected()`，代码依据配置位 `t3.a.a(...)` 反射改写 `eventTypes`、`feedbackType`、`flags` 与 `notificationTimeout`，启用接收器 `MK55` 并拉起前台服务 `MK28` 维持驻留，同时调度 `postDelayed(..., 5000)` / `600` / `300` 定时任务。
  2. 当配置位条件满足时，`MK31#m4(true)` 通过 `WindowManager` 向屏幕叠加高 `1920` 或 `1816` 像素、调用 `setSystemUiVisibility(4102)` 的**全屏纯黑 View** 以及 `alpha=0.01` 的透明触摸拦截层（`setOnTouchListener`），`m22()` 另追加 `TYPE 2032`（`Animation.Toast`）悬浮窗遮挡屏幕与拦截用户触摸操作。
  3. 在纯黑遮罩掩护下，`onAccessibilityEvent` → `m12()` / `m15()` → `m13()` 通过 `getRootInActiveWindow()` 检索系统弹窗节点并反射调用 `performAction(CLICK)`，代替用户自动点击确认后续高危权限弹窗（另在字节码中检出 `PERFORM_GLOBAL_ACTION` 调用能力可用于拦截退出与防撤权）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段以无文本纯黑 View 遮盖画面执行后台自动化点击）。

---

### 真实样本静态逆向与代码对抗特征

* **多别名伪装、字符串字节变换与 `finishAndRemoveTask` 孤立跳转**：
  * `AndroidManifest.xml` 声明 3 个 `activity-alias`：`LauncherAlias`（`enabled="true"`）、`AliasSettings`（`Settings` / `ic_settings`，`enabled="false"`）与 `AliasChrome`（`Chrome`，`enabled="false"`），主 Activity `com.sec.android.app.sysupdate.a.M` 挂接 `HOME` 与 `ADMIN_POLICY_COMPLIANCE` / `GET_PROVISIONING_MODE`。
  * `M#onCreate`、`M#m4` / `M#m5`：弹出不可取消的 `layout 2131492903` 仿开关 `AlertDialog`；所有跳转 action、目标 `ComponentName` 与反射字段名均经 `MK75.m1(byte[])` 字节数组变换内联（例如 `{18,23,23,45,28,12,7,91,27,11,43,14,11,13,113,83,83,70,95,28,23,93,18,50,44,45}`），跳出后调用 `finishAndRemoveTask()` 清除最近任务记录；部分分支由 `t3.a` 配置位门控。
* **无障碍全能权限配置、黑屏遮罩与 `performAction(CLICK)` 自点击**：
  * `res/xml/a.xml` 为服务 `com.sec.android.app.sysupdate.s.MK31` 开启 `typeAllMask`、`canRetrieveWindowContent`、`canPerformGestures`、`canTakeScreenshot`、`flagRequestFilterKeyEvents` 与 `flagRetrieveInteractiveWindows`，但 `isAccessibilityTool` 为 `false`。
  * `MK31#onServiceConnected` / `#m4(boolean)` / `#m22` / `#m13`：叠加全屏纯黑 `WindowManager` View（高 1920/1816，`setSystemUiVisibility(4102)`）、`alpha=0.01` 透明触摸拦截层与 `TYPE 2032` 悬浮窗，随后依托 `getRootInActiveWindow()` + 反射 `performAction(CLICK)` 完成自动点击授权。
  * 原生库与隔离进程：包内携带 4 种 ABI 共 12 个原生库（含 `libnative-chaos`、`files/static-constant`）及 `:isolated_chaos` 进程 `MK74`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机 UTG 实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（[`d745528651bb8ba9...`](https://bazaar.abuse.ch/sample/d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2/)）
  * 样本 SHA-256：`d745528651bb8ba9cc966b479065b9db0911e127ffdd26514f83d07b578c71f2`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ConfigServiceCore-SDK36_d745528651bb8ba9.apk`
