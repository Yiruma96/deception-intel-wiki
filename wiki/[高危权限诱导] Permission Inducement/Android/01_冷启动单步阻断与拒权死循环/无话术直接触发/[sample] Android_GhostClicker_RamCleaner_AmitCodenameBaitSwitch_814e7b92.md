# [sample] Android GhostClicker 实样 Ram Cleaner：人名代号 amit 掩护无障碍与按钮暗度陈仓跳用量访问案

* **攻击类型**：高危权限诱导 · 不可取消冷启动弹窗、人名代号掩护无障碍服务、意图错位诱导（Bait-and-Switch）及伪 GMS 设备管理器持久化（GhostClicker）
* **活跃时间与地区**：2017 年样本（MalRadar 2014–2021 样本池，对应 Trend Micro 2017 年 8 月披露的 GhostClicker 家族）；具体地理受害地区原文未披露；单包包含 1 个未加壳 DEX（2,301,148 字节）
* **涉事软件与样本**：伪装应用 `Ram Cleaner`（内存清理加速工具；内部代码与市场链接指向 `com.ram.cleanmaster`，联系邮箱 `certitudellc.info@gmail.com`）；外层包名 `dt.ram.cleaner.speed.booster`（`targetSdk=22`）；签名证书主体 `Common Name: chain, Organizational Unit: do, Organization: and, Country: PR`；无障碍服务组件 `com.ram.cleanmaster.WindowChangeDetectingService`（系统列表显示名为 `amit`，描述 `RAM Cleaner`）；伪装 GMS 设备管理器 `com.google.android.gms.logs.b`（标签 `Plus Service`，策略 `@xml/admin`）与透明无历史 Activity `com.google.android.gms.logs.Logger`、`com.ram.cleanmaster.NotificationActivity`；恶意家族 `GhostClicker`；Manifest 声明 13–15 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`GET_TASKS`、`KILL_BACKGROUND_PROCESSES`；APK 实体 SHA-256 `814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_814e7b92fcd2090d.apk`（另归档于 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__814e7b92fc.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动展示清理外壳与不可取消 `amit` 授权弹窗

* **行为序列与强迫交互**：
  1. 应用冷启动首先请求 `Phone` 运行时权限，随后进入主界面 `com.ram.cleanmaster.MainActivity`（配置 `excludeFromRecents=true`、固定竖屏），以环形百分比仪表盘（实测显示 `63%` 与异常负值内存指标 `USED RAM : -2920 MB`、`TOTAL RAM : -1110 MB`、`FREE RAM : 1810 MB`、`Running Task : 1`）及 `BOOST RAM` 按钮呈现清理工具外观，在较新 Android 系统上还会触发旧版应用兼容警告弹窗。
  2. `MainActivity#onCreate()` 调用 `l()` 初始化视图后立即执行 `p()`，通过 `a(Context)` 检查 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` 中是否包含本应用无障碍服务；若未开启，则直接弹出设置为不可通过返回键或点击外部关闭（`.a(false)`）的 AppCompat `AlertDialog`（`android.support.v7.a.p`）。
  3. 弹窗标题沿用 `RAM Cleaner`，但正文仅简单要求开启名为 `Amit` 的服务，未提供任何技术用途解释；按钮仅有 `Yes` 与 `No`。点击 `No` 走 `e.onClick()` 仅执行 `dialog.cancel()` 留在主界面，但每次重新进入 `MainActivity` 触发 `onCreate()` 时均会重弹该弹窗，形成每次启动即阻断的弱循环。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消弹窗与清理主界面文案（`MainActivity.p` / `SettingsActivity` / 实机界面）】**
> * `"RAM Cleaner"`（直译：「RAM 清理器」——不可取消弹窗标题）
> * `"Enable Amit service here"`（直译：「在此启用 Amit 服务」——不可取消弹窗正文）
> * `"Yes"` / `"No"`（直译：「是」/「否」——弹窗按钮）
> * `"Running Task : 0"` / `"Total RAM"` / `"Available RAM"` / `"BOOST RAM"`（实机运行亦见 `"Running Task : 1"`、`"USED RAM : -2920 MB"`、`"TOTAL RAM : -1110 MB"`、`"FREE RAM : 1810 MB"`）
> * `"Auto RAM Booster ON"`（直译：「自动内存加速已开启」——`com.ram.cleanmaster.l.b` 设置开关 Toast）

![阶段 1 实景（本机实拍）：Ram Cleaner 真机 UTG 运行序列，展示系统 Phone 权限确认页、主界面异常负值内存数值与 BOOST RAM 按钮、旧版 Android 兼容警告弹窗，以及静态探针记录的 GMS/Firebase 接收器与 RamCleanerWidget 跳转路径](../../../../assets/samples/android/814e7b92fcd2_utg_storyboard.png)

#### 阶段 2：点击按钮暗度陈仓跳用量访问页与系统列表人名掩护

* **行为序列与强迫交互**：
  1. 当用户点击弹窗的 `Yes` 按钮后，实际执行的是 `com.ram.cleanmaster.f#onClick()`：代码先通过 `Toast.makeText` 在屏幕顶部（`setGravity(49)`）弹出一条未替换模板占位文案（`"Your string here"`），随后却调用 `startActivity(new Intent("android.settings.USAGE_ACCESS_SETTINGS"))`，将用户误导至系统「用量访问权限」设置页，而非无障碍设置页。
  2. 静态全包检索证实 `android.settings.ACCESSIBILITY_SETTINGS` 为零命中，应用既不自动跳转无障碍列表，也未提供图文指引，需要用户自行进入「设置 → 无障碍 → 已安装服务」中寻找。
  3. 在系统无障碍服务列表中，`com.ram.cleanmaster.WindowChangeDetectingService` 的 `android:label` 被设定为与内存清理毫无关系的人名代号 `amit`，而 `res/xml/accessibilityservice.xml` 中 `android:description` 仅引用 `@string/app_name`（`RAM Cleaner`），完全未交代为何读取窗口内容。
* **真实诱骗原话 / 界面文案**：

> **【模板占位提示与系统无障碍列表伪装文案（`f.onClick` / `AndroidManifest.xml` / `res/xml/accessibilityservice.xml`）】**
> * `"Your string here"`（直译：「你的字符串放在这里」——`com.ram.cleanmaster.f.onClick` 顶部自定义 View Toast 未替换占位串）
> * `"amit"`（直译：「阿米特」——`<service android:label="amit">`）
> * `"RAM Cleaner"`（直译：「RAM 清理器」——`android:description="@string/app_name"`）

#### 阶段 3：前台窗口变化监听、伪 GMS 设备管理与两段式载荷预备

* **行为序列与强迫交互**：
  1. 一旦用户手动开启 `amit` 无障碍服务，`WindowChangeDetectingService#onServiceConnected()` 将监听事件设为 `eventTypes=32`（`TYPE_WINDOW_STATE_CHANGED`）、`flags=2`（`FLAG_REPORT_VIEW_IDS`），随后每次前台界面切换都会触发 `onAccessibilityEvent()`，向 Logcat 记录当前前台 Activity 的组件名、包名、应用名与图标资源 ID（`CurrentActivity`、`CurrentActivity--------`、`CurrentActivity Name`、`CurrentActivity---icon`）。
  2. 当前单 DEX 内尚未直接出现 `performGlobalAction`、`dispatchGesture` 或 `findAccessibilityNodeInfosByText` 等主动点击方法，未见通过无障碍阻止撤权逻辑；但应用同时内置透明 `NotificationActivity`（可接收远端/FCM 推送的 `AppLink` 或 `Package`）及借用 GMS 包名段的设备管理器 `com.google.android.gms.logs.b`（标签 `Plus Service`、`@xml/admin`）与 `com.google.android.gms.logs.Logger`，构成典型的“本地监听布点 + 远端下发触发广告点击”两段式结构。
* **真实诱骗原话 / 界面文案**：

> **【伪装设备管理器标签（`AndroidManifest.xml`）】**
> * `"Plus Service"`（直译：「Plus 服务」——`com.google.android.gms.logs.b` 设备管理器标签）

---

### 真实样本静态逆向与代码对抗特征

* **二进制与权限低噪轮廓**：样本未加壳，仅含 1 个 DEX（2,301,148 字节），Manifest 声明 13–15 项权限（明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`），以较少的总权限数量避免触发粗粒度高权限阈值告警。
* **身份错配与模板拼装实证**：外层包名 `dt.ram.cleaner.speed.booster`、内部代码与市场链接 `com.ram.cleanmaster`、无障碍代号 `amit` 以及寄生于 `com.google.android.gms.logs` 的设备管理器四者互不相干；加之硬编码未替换模板串 `"Your string here"`，表明其权限引导模块为批量套壳生成产物。
* **关键代码与资源锚点**：
  * 引导与弹窗逻辑：`com.ram.cleanmaster.MainActivity.onCreate` / `.l` / `.p` / `.a`
  * 按钮错位跳转：`com.ram.cleanmaster.f.onClick`、`com.ram.cleanmaster.e.onClick`
  * 无障碍窗口监听：`com.ram.cleanmaster.WindowChangeDetectingService.onServiceConnected` / `.onAccessibilityEvent`
  * 清单与 XML：`AndroidManifest.xml`、`res/xml/accessibilityservice.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GhostClicker Adware Is a Phantomlike Android Click Fraud](https://www.trendmicro.com/en_us/research/17/h/ghostclicker-adware-is-a-phantomlike-android-click-fraud.html)
* **真实下载样本**：
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_814e7b92fcd2090d.apk`
  * 本地样本、UTG 与审计归档：[GhostClicker__814e7b92fc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__814e7b92fc.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__814e7b92fc/静态审计报告.md)
  * SHA-256：`814e7b92fcd2090d53a7ba590caedc6bc3710d6406bb363e604982b9fa2e2bb4`
