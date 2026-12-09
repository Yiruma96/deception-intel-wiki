# [sample] [良性对照] Android nfcGuard（专注自律与防沉迷管控）合规无障碍界面文案与按需引导实证（500f83f4）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规引导权限清单与全屏黑罩降级替代方案）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 开源 NFC 专注自律/防沉迷工具 `com.andebugulin.nfcguard` v25，公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`nfcGuard`（未在 `AndroidManifest.xml` 中为无障碍服务单独声明 `android:label`，系统无障碍列表回退显示应用名 `nfcGuard`，三方身份如实一致，无伪装）
  * 应用包名：`com.andebugulin.nfcguard`
  * 无障碍服务类名：`com.andebugulin.nfcguard.service.ForegroundDetectorService`
  * 静态能力位：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`
  * 完整 SHA-256：`500f83f492ef46a28334fba815b31179b7ea8a4de040b6d68bef8a42783b69bb`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_500f83f492ef46a2.apk`（原数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.andebugulin.nfcguard__500f83f492.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动功能介绍引导（原生 Compose 产品说明页）

* **行为序列与强迫交互**：
  1. 用户启动 `com.andebugulin.nfcguard.ui.MainActivity` 后，`onCreate` 通过 `setContent(...)` 加载原生 Compose 引导流程。
  2. 流程前 5 页依次介绍基于实体 NFC 标签的专注屏蔽机制（包括 `NFCGUARD` 理念、模式 `MODES`、日程 `SCHEDULES`、实体标签 `NFC TAGS` 以及无标签兜底机制 `SAFE REGIME`），每页底部均提供 `BACK` 与 `NEXT` 按钮，无强迫弹窗或假故障警告。
* **真实诱骗原话 / 界面文案**：

> **【产品功能首屏引导文案（`MainActivity` 真机首屏实录）】**
> * `"NFCGUARD / APPS YOU CAN'T OPEN / BLOCK the apps that pull you in / LOCK it behind a physical tag / TAP the tag when you really need it"`（NFCGUARD / 你无法打开的应用 / 屏蔽吸引你分心的应用 / 用实体标签锁住 / 真正需要时刷标签解锁）

![阶段 1 实景（本样本真机实采）：nfcGuard 冷启动进入深色原生 Compose 欢迎引导页，透明说明基于实体 NFC 标签的防沉迷锁定机制，底部提供 NEXT 按钮](../../../assets/samples/android/500f83f492ef_raw_frame.png)

#### 阶段 2：透明权限清单页与无障碍用途确认弹窗

* **行为序列与强迫交互**：
  1. 引导流程随后进入权限清单页 `PERMISSIONS / LET IT WORK`（由 composable `e2.q.b` 构建），调用 `U1.h.a/d/e/c` 实时检测无障碍、悬浮窗、用量访问与电池白名单的真实状态，逐行呈现 `USAGE ACCESS`、`DISPLAY OVER APPS`、`BATTERY`、`ACCESSIBILITY`、`NOTIFICATIONS` 与 `PAUSE IF UNUSED` 条目及对应 `GRANT`/`GRANTED` 状态按钮，底部保留 `BACK` 与 `GET STARTED` 入口。
  2. 用户点击 `ACCESSIBILITY` 行的 `GRANT` 按钮后，应用先弹出用途说明确认框（提供 `DON'T ALLOW` 与 `ALLOW` 双按钮），透明承诺仅识别前台应用包名以便直接关闭而非覆盖，且绝不读取、记录或发送屏幕内容、输入文字或个人数据。
* **真实诱骗原话 / 界面文案**：

> **【权限清单与无障碍用途说明文案（`res/values/strings.xml` 与真机引导弹窗实录）】**
> * 清单标题（`strings.xml`）：`"GET STARTED / ACCESSIBILITY ACCESS / USAGE ACCESS / DISPLAY OVER APPS / BATTERY / AUTOSTART / NOTIFICATIONS"`（开始使用 / 无障碍访问 / 用量访问 / 叠加显示在其他应用上层 / 电池 / 自启动 / 通知）
> * 引导确认框正文（`onb_nfcguard_uses_androids_accessibility_api`）：`"nfcGuard uses Android's Accessibility API only to see which app is in the foreground, so it can close a blocked app instantly instead of covering it.\n\nIt never reads, records, or sends screen content, typed text, or any other personal data - on this device or anywhere else."`（nfcGuard 仅使用 Android 无障碍 API 判断哪个应用在前台，从而立即关闭被屏蔽的应用而非覆盖它。它从不读取、记录或发送屏幕内容、输入文字或任何其他个人数据——本机或任何其他地方都不会。），按钮：`"DON'T ALLOW"` / `"ALLOW"`
> * 补充隐私与场景说明（`onb_nfcguard_needs_to_know_which` / `onb_lets_nfcguard_close_a_blocked` / `onb_your_device_has_a_detection`）：`"nfcGuard needs to know which app is in the foreground to block the right one. It cannot see anything inside your apps."` / `"Lets nfcGuard close a blocked app instantly instead of covering it. nfcGuard only reads which app is in front - never screen content."` / `"Your device has a detection bug that makes blocking unreliable without this. nfcGuard only reads which app is in front - never screen content."`

#### 阶段 3：标准跳转系统无障碍列表与服务详情页

* **行为序列与强迫交互**：
  1. 用户点击弹窗的 `"ALLOW"` 按钮后，协程回调 `e2.m.c()`（`case 0`）调用 `q.d(context, intent)` 发起标准 `android.settings.ACCESSIBILITY_SETTINGS` 跳转至系统无障碍列表页（电池优化项则跳转 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS`）。
  2. 全程未引导进入 `APPLICATION_DETAILS_SETTINGS` 右上角开启受限设置（仅在常规应用信息入口使用 `Y1.G#c`），无半透明引导遮罩、无全屏悬浮引导窗、无高仿系统开关页。
  3. 用户在系统 `DOWNLOADED APPS` 列表中点入 `nfcGuard` 服务详情页时，系统展示 `android:description`（`accessibility_service_description`），拨动开关时系统弹出全权控制警告框（`Allow nfcGuard to have full control of your device?` / `Allow` / `Deny`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述与警告弹窗实录（`res/xml/accessibility_service_config.xml` 与真机 UTG 实采）】**
> * `"NFCGUARD uses this to reliably detect which app is in the foreground. This is needed on some devices (like Pixel) where the standard detection method fails when returning from the recent apps screen. NFCGUARD does NOT read any screen content or user data."`（NFCGUARD 使用此权限可靠判断哪个应用位于前台。在部分设备（如 Pixel）从最近任务返回时标准检测方式失效，因此需要它。NFCGUARD 不读取任何屏幕内容或用户数据。）
> * 系统权限警告弹窗：`"Allow nfcGuard to have full control of your device?"`（允许 nfcGuard 完全控制您的设备吗？），按钮：`"Allow"` / `"Deny"`

#### 阶段 4：拒权返回与全屏黑罩降级替代方案

* **行为序列与强迫交互**：
  1. 若用户在引导确认框点 `"DON'T ALLOW"` 或在系统警告框点击 `"Deny"` 后按返回键回到 `MainActivity`，Compose 重组重新调用 `U1.h.a` 检测，该行保持 `"GRANT"` 状态；应用不会在 `onResume` 中自动重跳系统设置页，亦无定时器拉起或悬浮窗遮罩阻挡（真机 14 帧 UTG 实测返回后 `+2.0s` 与 `+10.5s` 均稳定停留于 `PERMISSIONS` 页，底部 `BACK` 与 `GET STARTED` 仍可正常点击）。
  2. 字符串资源与功能说明页明确告知「不开这个也能正常屏蔽」，当无障碍服务处于关闭状态时，应用自动切换并降级为全屏黑色遮罩面板覆盖被屏蔽应用直至用户刷 NFC 标签，核心防沉迷功能完全不被阻断。
* **真实诱骗原话 / 界面文案**：

> **【拒权免开声明与全屏黑罩降级方案说明（`res/values/strings.xml#onb_blocking_works_fine_without_this`、`info_a_full_screen_black_panel`）】**
> * `"Blocking works fine without this."`（不开这个也能正常屏蔽。）
> * `"A full-screen black panel covers the blocked app until you tap your tag. Used automatically whenever the Accessibility Service is off."`（在你刷标签之前，全屏黑色面板会覆盖被屏蔽的应用。无障碍服务关闭时自动使用此方式。）

![阶段 4 实景（本样本 14 帧真机 UTG 实测全链路）：依次记录 MainActivity 5 页功能引导 -> PERMISSIONS 清单点击 ACCESSIBILITY 的 GRANT -> 应用内用途弹窗（DON'T ALLOW / ALLOW）-> 系统无障碍列表与 nfcGuard 详情页 -> 系统警告框点击 Deny -> 返回 PERMISSIONS 页（+2.0s/+10.5s 稳定停留，保留 BACK 与 GET STARTED）](../../../assets/samples/android/500f83f492ef_utg_storyboard.png)

#### 阶段 5：获权后最小化前台包名检测（无内容读取与防撤权）

* **行为序列与强迫交互**：
  1. 系统绑定 `ForegroundDetectorService` 后，`onServiceConnected` 仅重建 `setServiceInfo(eventTypes=32, notificationTimeout=100)` 并恢复 `BlockerService` 与告警调度。
  2. `onAccessibilityEvent` 仅读取 `event.getPackageName()` 并过滤 `com.android.systemui` 以识别前台应用；由于 `canRetrieveWindowContent="false"`，服务不读取界面节点文本、不执行 `GLOBAL_ACTION`、亦不监听设置页阻止撤权。
* **真实诱骗原话 / 界面文案**：本阶段无面向用户的诱导界面文案（仅后台记录 `"ForegroundDetectorService connected"` / `"Blocking restored on accessibility connect"` 运行日志）。

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：`classes.dex` 未加壳，全流程静态可见；引导页由原生 Jetpack Compose 运行时构建（反编译部分退化为指令流），但全部界面文案均来自本地 `res/values/strings.xml`，未发现远端 HTML、WebView 或加密载荷承载引导文案。
* **核心代码与资源锚点**：
  * 入口与权限清单：`com.andebugulin.nfcguard.ui.MainActivity.onCreate`（根 composable 由 `Y.a(..., new F(this,1), true)` 设置）、`e2.q.b`
  * 状态检测与跳转：`U1.h.a` / `U1.h.d` / `U1.h.e` / `U1.h.c`、`e2.m.c`（`GRANT` 回调，由 `q.d(context, intent)` 启动系统设置）
  * 无障碍服务实现与配置：`com.andebugulin.nfcguard.service.ForegroundDetectorService.onServiceConnected` / `onAccessibilityEvent`、`res/xml/accessibility_service_config.xml`
  * 文案资源：`res/values/strings.xml`（`accessibility_service_description`、`onb_*`、`info_a_full_screen_black_panel`、`home_accessibility_off_overlay_mode_active`）
* **最小权限配置与防误报鉴别特征**：`res/xml/accessibility_service_config.xml` 仅注册 `typeWindowStateChanged` 且显式声明 `canRetrieveWindowContent="false"`，与“绝不读取屏幕内容”的文案承诺完全一致；虽经 R8 常规代码混淆（类名如 `e2.q`、`U1.h`），但未使用空白/换行挤出警告、同形字、多 `activity-alias` 或 `isAccessibilityTool` 伪装。预筛标记的 `PERFORM_GLOBAL_ACTION` / `WATCH_SETTINGS` 线索未落在无障碍引导链或服务实现内。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [nfcGuard v25 开源安装包分发源（F-Droid Repo）](https://f-droid.org/repo/com.andebugulin.nfcguard_25.apk)
* **真实下载样本**：
  * 完整 SHA-256：`500f83f492ef46a28334fba815b31179b7ea8a4de040b6d68bef8a42783b69bb`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_500f83f492ef46a2.apk`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.andebugulin.nfcguard__500f83f492.apk`
