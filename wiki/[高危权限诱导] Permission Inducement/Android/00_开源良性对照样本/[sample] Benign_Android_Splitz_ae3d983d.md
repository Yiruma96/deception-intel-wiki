# [sample] Android Splitz（显示调节、截屏与分屏效率）合规按需无障碍引导与良性对照实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为首页状态卡透明告知 + 拒权顺序启动降级型开源分屏工具，无诱导、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发，作者 `com.deehem`）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`Splitz` / `com.deehem.splitz`（F-Droid 开源分屏效率工具；未声明 `INTERNET` 权限，100% 离线运行；桌面显示名与系统无障碍服务名均回落为 `@string/app_name` 即 `Splitz`，无身份错配或 `activity-alias` 伪装）
  * **无障碍服务类与静态配置**：`com.deehem.splitz.services.SplitScreenService`（`res/xml/accessibility_service_config.xml`：`typeAllMask`、`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`，`android:description` 引用 `@string/accessibility_service_description`）
  * **共现权限**：`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（无 `INTERNET`、无 `SYSTEM_ALERT_WINDOW`）
  * **SHA-256**：`ae3d983dc3a54cfc8cbf2e69d114e1909dd6be79939288c2f29e05ccdc630d3c`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_ae3d983dc3a54cfc.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.deehem.splitz__ae3d983dc3.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动首页状态卡展示（无强制弹窗阻断）

* **行为序列与交互特征**：
  1. 冷启动进入唯一 `Activity`——`com.deehem.splitz.MainActivity`（`singleTask`，含 `MAIN/LAUNCHER` 与自定义 `LAUNCH_SPLIT` 两个 filter）。
  2. Compose 首页（`mm0.e` / `jn0.d`）内嵌呈现常规状态卡片：顶部为无障碍状态卡（未启用时显示 `Automation Service Disabled` 与 `Enable` 按钮；被系统暂停时显示 `Service Paused by Android` 与 `Reconnect` 按钮），下方为可选的电池优化豁免卡片（含 `Later` 与 `Exempt` 按钮）及创建分屏快捷方式引导区。
  3. 全程不弹出不可取消 `Dialog`、不阻塞浏览与 `+` 创建配对快捷方式操作。
* **真实诱骗原话 / 界面文案**：

> **【首页 Compose 状态卡与空态引导原文（jn0.d / zm0.d 硬编码）】**
> * `"Automation Service Disabled — Requires offline Accessibility permission to automate split screens."`（自动化服务未启用 — 需要离线的无障碍权限才能自动完成分屏。）
> * `"Service Paused by Android — Enabled in Settings, but paused in background. Tap to reconnect."`（服务已被 Android 暂停 — 已在设置中启用，但在后台被暂停。点击重新连接。）
> * `"Prevent Background Kills — Exempt Splitz from battery optimization to keep automation instant."`（防止后台被杀 — 将 Splitz 排除在电池优化之外，以保持自动化即时生效。）
> * `"Create Your First Split-Screen Shortcut — Tap the + icon below to pair two apps, assign a folder, and pin them directly to your home screen."`（创建您的第一个分屏快捷方式 — 点击下方 `+` 图标配对两个应用、指定文件夹，并直接固定到主屏幕。）

![阶段 1 实景（本机实拍）：Splitz MainActivity 首页真实画面，依次展示无障碍“Automation Service Disabled”状态卡（Enable 按钮）、“Prevent Background Kills”电池优化卡片（Later / Exempt 按钮）与分屏快捷方式创建入口，无任何强制弹窗或遮罩](../../../assets/samples/android/ae3d983dc3a5_raw_frame.png)

#### 阶段 2：点击 Enable 跳转系统无障碍设置页

* **行为序列与交互特征**：
  1. 用户主动点击状态卡上的 `Enable`（或 `Reconnect`）按钮后，`sn0.d` 回调触发 `un0.a()` `case 0`，直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统原生无障碍服务列表（失败仅 `Toast` 提示 `Could not open settings`）。
  2. 系统设置内 `DOWNLOADED APPS` 列表中显示 `Splitz`，进入详情页可见完整 `android:description` 说明（强调仅用于自动分屏、100% 离线运行、无网络权限、不读取/收集/传输屏幕内容或按键）。
  3. 全链路无悬浮窗叠加、无仿冒系统开关页、无 WebView/HTML 引导页，也无 Android 13+ 受限设置（`ACTION_APPLICATION_DETAILS_SETTINGS`）绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（res/values/strings.xml `accessibility_service_description`）】**
> * `"Splitz uses this Accessibility Service exclusively to automate placing your selected app pairs into split screen. The service is required for automatic split-screen placement; without it, apps will only open sequentially. Splitz operates 100% offline, without internet access, and does not read, collect, or transmit screen contents, keystrokes, or personal data."`（Splitz 仅使用此无障碍服务来自动把您选定的应用对放入分屏。该服务是自动分屏所必需的；没有它，应用只会依次打开。Splitz 100% 离线运行、无网络访问，不会读取、收集或传输屏幕内容、按键记录或个人数据。）

#### 阶段 3：拒权返回与未授权时的顺序启动降级

* **行为序列与交互特征**：
  1. **系统告警拒权返回**：实机测试中用户在系统弹窗 `"Allow Splitz to have full control of your device?"` 点击 `Deny` 拒权并返回 `MainActivity` 后，+2.0s 与 +10.5s 观测页面稳定停留在主界面（`GRACEFUL_STAY_OR_DEGRADE`），`onResume` 不重跳系统设置页、无定时器拉起、无惩罚性弹窗。
  2. **业务功能触发与良性降级**：当用户点击 `Launch Split Screen`（`fl.e`）启动分屏配对时，`MainActivity.k(topPackage, bottomPackage)` 通过 `lh1.a/b` 核验服务是否启用；若未授权，则走 `MainActivity.i` 分支弹出一次性 `Toast` 说明，随后先启动 `topPackage` 并在 800ms 后通过 `Handler.postDelayed(o5)` 顺序启动 `bottomPackage`，实现透明可预期的手动降级。
  3. **后台被回收重连通知**：仅当已授权的 `SplitScreenService` 在 `onDestroy` 时被系统内存管理回收，才由 `v31.m`（借助 `splitz_recovery_prefs/key_disconnect_notified` 去重）发送一条可忽略的一次性通知，点击后跳转 `ACCESSIBILITY_SETTINGS`；全包无任何获权后阻止撤权行为。
* **真实诱骗原话 / 界面文案**：

> **【未授权降级 Toast 与后台重连通知原文（MainActivity.i / lm0.i / v31.m 硬编码）】**
> * `"Accessibility Service is not enabled. Both apps will start sequentially, but cannot be automatically placed in split screen."`（无障碍服务未启用。两个应用将依次启动，但无法自动放入分屏。）
> * `"Splitz service was paused by Android system memory management. Please re-connect in Accessibility Settings."`（Splitz 服务已被 Android 系统内存管理暂停。请在无障碍设置中重新连接。）
> * `"Splitz: Automation Service Paused | Tap to reconnect the split-screen service in Settings. | Android system memory optimization paused the Splitz background service. Tap here to re-enable it."`（Splitz：自动化服务已暂停 | 点击在设置中重新连接分屏服务。 | Android 系统内存优化暂停了 Splitz 后台服务。点击此处重新启用。）

![阶段 3 实景（本机实拍）：Splitz 8 帧 UTG 完整流转，展示点击 Enable 跳入系统 Accessibility 列表、查看 Splitz 服务详情页透明说明、在系统控制弹窗点击 Deny 拒权后稳定返回 MainActivity 主界面（无循环重跳与遮罩）](../../../assets/samples/android/ae3d983dc3a5_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：`AndroidManifest.xml`（仅单 `MainActivity`）、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及 R8 混淆后的核心业务类（`un0`、`v31`、`lh1`、`mm0`、`sn0`、`jn0`、`lm0`、`zm0`）均完整可读；无 `INTERNET` 权限、无 `res/` 本地 HTML、无加壳或密文载荷。
* **关键代码与资源锚点**：
  * 首页状态卡与跳转：`com.deehem.splitz.MainActivity#onCreate`、`mm0.e`、`jn0.d`、`sn0.d`、`un0.a`（`case 0` 调 `android.settings.ACCESSIBILITY_SETTINGS`；`default` 分支调 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 并回退 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS`）
  * 分屏触发与降级：`com.deehem.splitz.MainActivity#k`（通过 `lh1.a/b` 检查实例存活及 `Settings.Secure.enabled_accessibility_services`）、`com.deehem.splitz.MainActivity#i`（顺序启动双应用降级）
  * 后台服务与重连去重：`com.deehem.splitz.services.SplitScreenService#onDestroy`、`v31.m`（使用 `splitz_recovery_prefs.key_disconnect_notified` 去重）、`lm0.i`
  * 服务声明：`res/xml/accessibility_service_config.xml`、`res/values/strings.xml#accessibility_service_description`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（com.deehem.splitz_2.apk）](https://f-droid.org/repo/com.deehem.splitz_2.apk)
* **真实下载样本**：
  * 完整 SHA-256：`ae3d983dc3a54cfc8cbf2e69d114e1909dd6be79939288c2f29e05ccdc630d3c`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_ae3d983dc3a54cfc.apk`
