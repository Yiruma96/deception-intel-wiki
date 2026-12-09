# [sample] [良性对照] Android MidnightBeam（远程协助与跨设备互联）可选无障碍全黑调光引导实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍可选增强引导（远程协助与跨设备互联品类防误报基准）
* **活跃时间与地区**：2025–2026 · F-Droid 开源生态 · 单包静态反编译与真机动态 UTG 实测对照样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`MidnightBeam`（界面 wordmark 为 `MIDNIGHTBEAM`）· `dev.midnightbeam`（桌面名、引导页品牌与系统服务名三方一致，无伪装）
  * **无障碍服务类名**：`dev.midnightbeam.DimAccessibilityService`（`.DimAccessibilityService`）
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`typeWindowStateChanged`、`feedbackGeneric`、未限定 `packageNames`；`android:description` 如实声明仅用于在状态栏与导航栏之上绘制调光遮罩且不拦截触摸、不读取屏幕或输入内容
  * **共现高危权限**：`SYSTEM_ALERT_WINDOW`（作为第 1 步 `Required` 核心悬浮窗调光权限；无障碍仅为第 2 步 `Recommended` 可选增强权限）
  * **样本 SHA-256**：`3657b9fd963eae4d84ae2408683d2b35c4661d80a1ceec1561e762508b59e141`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_3657b9fd963eae4d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动设备分流与首页功能入口

* **行为序列与强迫交互**：
  1. 应用启动入口 `dev.midnightbeam.MainActivity`（TV/Leanback 启动器）在 `onCreate` 中调用 `Compat.isTv(this)` 判断设备类型：若为非 TV 手机端设备，直接 `startActivity(PhoneActivity)` 并结束自身。
  2. 手机端 `PhoneActivity` 加载包内本地静态 HTML 资源 `assets/app.html`，落地页展示 `MIDNIGHTBEAM` 标识以及「在本机使用（`Use on this device`）」与「连接电视或投影仪（`Connect a TV or projector`）」两个功能入口；TV 端则在 `MainActivity` 原生 `ScrollView` 内展示调光控制项。冷启动入口本身无强制弹窗或阻塞。
* **真实诱骗原话 / 界面文案**：本阶段首页仅展示产品功能入口（`"Less blue light. More comfortable movie nights."` / `"Use on this device"` / `"Connect a TV or projector"`），未触发强制权限引导。

#### 阶段 2：分级权限向导（悬浮窗必需 / 无障碍可选）与一次性提示

* **行为序列与强迫交互**：
  1. **手机端 `SET UP THIS DEVICE` 引导页**：用户点击 `Use on this device` 进入设置向导（`setup` 视图），第 1 步为 `Display over other apps`（明确标为 `Required`，用于绘制暖色滤镜/调光悬浮层，未授权时无法开启调光），点击黄色 `Allow` 按钮跳转系统悬浮窗权限页完成授权；第 2 步卡片（`id=su-s2`）才放置 `Accessibility` 项并明确标注为 `recommended`（可选增强）。
  2. **一次性条件弹窗（`permissionPopup()`）**：在手机端首次加载 `home` 视图且满足 `app.sdk >= 31 && !app.accessibility && !store('mb_a11y_tip')` 时，弹出一次性提示窗，标题 `For full darkness`，正文透明说明在 Android 12+ 上若不启用无障碍，滤镜暗度上限为 80% 且无法覆盖系统导航栏，**明确声明该项为可选（optional）且不会读取屏幕上的任何内容**，并提供 `Enable` 与 `Later` 两个按钮。
  3. **TV 端原生入口**：在 TV 端 `MainActivity` 原生 `ScrollView` 中，仅当 `DimAccessibilityService.instance == null` 时显示 `accessibilityHint` 文本与可选 `Enable` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【手机端本地 WebView（assets/app.html）一次性弹窗与引导卡片原文】**
> * `"For full darkness"`（为了全黑——弹窗标题，意大利语本地化为 `"Per il buio totale"`）
> * `"On this Android version the filter stops at 80% darkness and does not cover the navigation bar unless MidnightBeam is enabled in Accessibility. It is optional and it reads nothing on the screen."`（在此 Android 版本上，除非在无障碍中启用 MidnightBeam，调光最高只能到 80% 且不会覆盖导航栏。该项为可选，且不会读取屏幕上的任何内容。）
> * `"Without it, Android 12 and later cap the filter at 80% darkness and leave the navigation bar uncovered. In Accessibility, open MidnightBeam (it may be under Installed apps or Downloaded apps) and turn it on. It reads nothing on the screen."`（若不启用，Android 12 及以后调光被限制在 80% 且导航栏不被覆盖。请到无障碍中打开 MidnightBeam（可能位于「已安装的应用」或「已下载的应用」下）并开启。它不会读取屏幕内容。）
> * `"Android 12+ limits overlays to 80% darkness. For full darkness and to cover the system bars, enable MidnightBeam in Accessibility (optional, it reads nothing)."`（Android 12+ 将悬浮窗限制在 80% 暗度。要实现全黑并覆盖系统栏，请在无障碍中启用 MidnightBeam（可选，它不读取任何内容）。）
>
> **【TV 端原生界面（MainActivity.onCreate）引导原文】**
> * `"To cover the screensaver and the system bars too (and for full darkness), enable MidnightBeam in Accessibility"`（为了同时覆盖屏保和系统栏（并实现全黑），请在「无障碍」中启用 MidnightBeam）

![阶段 2 实景（本机实拍）：MidnightBeam 8 帧真机交互流转：WebView 落地页（Use on this device / Connect a TV or projector）→ SET UP THIS DEVICE 向导页仅要求第 1 步 Required 的 Display over other apps 悬浮窗权限 → 系统悬浮窗列表与开关授权页，全程未强拉无障碍权限](../../../assets/samples/android/3657b9fd963e_utg_storyboard.png)

#### 阶段 3：按需跳转系统无障碍设置与服务描述核验

* **行为序列与强迫交互**：
  1. 仅当用户在 TV 端点击 `Enable`（`onClick(view == accessibility)`）或在手机端点击 WebView 链接 `midnightbeam-app://accessibility`（经 `AppWebClient.shouldOverrideUrlLoading` 识别自定义 scheme 并调用 `PhoneActivity.appAction("accessibility")`）时，才会进入 `Compat.enableOrOpenAccessibility`。
  2. `Compat.enableOrOpenAccessibility` 先检测 `checkSelfPermission(WRITE_SECURE_SETTINGS)`：若用户通过 ADB 等方式预先授予该权限，则静默写入 `enabled_accessibility_services`；否则通过 `Compat.accessibilitySettings` 发起 `Intent.ACTION_ACCESSIBILITY_SETTINGS`（`FLAG_ACTIVITY_NEW_TASK`）直接打开系统「设置 → 无障碍」页。
  3. 系统页内展示应用真实名称 `MidnightBeam` 与来自 `@string/accessibility_description` 的服务说明；应用不在系统页之上叠加任何自绘悬浮引导窗，也未跳转 `ACTION_APPLICATION_DETAILS_SETTINGS` 教唆开启受限设置。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项描述（res/values/strings.xml#accessibility_description）】**
> * `"Only used to draw the dimming overlay above everything, including the status and navigation bars, without blocking touches. It does not read the screen, your input or any app content, and it sends nothing anywhere."`（仅用于在所有内容（包括状态栏和导航栏）之上绘制调光遮罩，且不拦截触摸。它不读取屏幕、你的输入或任何应用内容，也不向任何地方发送数据。）

#### 阶段 4：拒权不循环降级与获权后遮罩层级提升

* **行为序列与强迫交互**：
  1. **拒权与安全降级**：若用户在一次性弹窗点击 `Later`（写入 `store('mb_a11y_tip')` 后永久不再弹出）或从系统无障碍页返回而未开启服务，`MainActivity.onResume` 与一次 1500ms 延迟的 `AccessibilityCheck.run` 仅刷新 `accessibilityHint` 显隐，不重新跳转设置、无弹窗循环。未开启无障碍时，应用仍可通过普通 `SYSTEM_ALERT_WINDOW` 悬浮窗正常工作（仅在 Android 12+ 受 80% 暗度与不覆盖系统栏限制），且支持通过手机端远程控制电视端或 ADB/Root 等替代方案。
  2. **获权后行为边界**：用户在系统页启用后，`DimAccessibilityService.onServiceConnected()` 仅保存实例并调用 `startForegroundService(DimService, refresh=true)` 将调光遮罩绘制于系统栏之上；`onAccessibilityEvent()` 为空实现，返回应用后自动隐藏设置页第 2 步卡片。代码中的 `performGlobalAction(8)` 仅用于 `DimService.powerAction` 的定时休眠/关机返回动作，不监听设置页回退，无阻止撤权或自点确认逻辑。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何额外的诱导、恐吓或挽留文案。

---

### 真实样本静态逆向与代码对抗特征

* **本地 WebView 与原生双端静态可见**：手机端引导逻辑全部位于包内本地静态文件 `assets/app.html` 的内联 JS（`permissionPopup()`、`renderSetup` 及本地化文本对象 `L`）中，无远端 HTML 下发、无加壳、无 AES 密文；TV 端为 `MainActivity.onCreate` 原生 View 硬编码双语文本（`t("en", "it")`）。
* **关键代码与资源锚点**：
  * 分流与原生页面：`dev.midnightbeam.MainActivity#onCreate`、`dev.midnightbeam.MainActivity#refreshAccessibility`、`dev.midnightbeam.MainActivity$AccessibilityCheck#run`
  * 本地 WebView 桥接与逻辑：`dev.midnightbeam.PhoneActivity#appAction`、`dev.midnightbeam.AppWebClient#shouldOverrideUrlLoading`、`assets/app.html`（`permissionPopup()` 第 1350–1364 行、`setup` 卡片第 282–289 行、`renderSetup` 第 1333–1345 行、本地化字符串第 530/534/540/597 行）
  * 系统跳转与服务：`dev.midnightbeam.Compat#enableOrOpenAccessibility`、`dev.midnightbeam.Compat#accessibilitySettings`、`dev.midnightbeam.DimAccessibilityService#onServiceConnected`、`dev.midnightbeam.DimAccessibilityService#onAccessibilityEvent`（空方法体）、`dev.midnightbeam.DimService#powerAction`
  * 资源与配置：`res/xml/accessibility_service.xml`、`res/values/strings.xml#accessibility_description`
* **无对抗与无伪装核验**：服务声明 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，无 `flagRequestFilterKeyEvents`，无空白字符/同形字/多 `activity-alias` 伪装；未见 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或「受限设置」教唆。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/dev.midnightbeam_39.apk](https://f-droid.org/repo/dev.midnightbeam_39.apk)
* **真实下载样本**：
  * SHA-256：`3657b9fd963eae4d84ae2408683d2b35c4661d80a1ceec1561e762508b59e141`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-远程协助与跨设备互联_3657b9fd963eae4d.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/dev.midnightbeam__3657b9fd96.apk`）
