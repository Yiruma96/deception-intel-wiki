# [事件] Android 14特性与Activity安全API总览：getLaunchedFromPackage溯源调用方、应用商店后台延后安装与单应用共享演进

* **攻击类型**：高危权限诱导与跨应用唤起/安装链对抗 · 任务栈劫持与隐蔽深链伪装溯源（`Activity.getLaunchedFromPackage`）、仿冒商店后台静默释毒识别（`PackageInstaller` 延后安装与更新所有权）及单应用屏幕共享隐私边界演进
* **活跃时间与地区**：Android 14（API level 34）及后续 Android 14 QPR1 / QPR2 持续演进 · 全球范围 Android 生态（含超过 6 亿台支持 Google Play 系统更新 Project Mainline 的设备）
* **涉事软件与样本**：针对性遏制恶意钓鱼或广告应用通过任务栈劫持、隐蔽深链伪装来源拉起正版金融/授权 Activity，以及仿冒应用商店 Dropper 利用后台安装会话分批释毒的对抗模式；涉及核心系统接口包括 `android.app.Activity`（`getLaunchedFromPackage()`、`getLaunchedFromUid()`、`registerScreenCaptureCallback()`、`unregisterScreenCaptureCallback()`、`requestFullscreenMode()`）、`PackageInstaller`（`requestUserPreapproval()`、`setRequestUpdateOwnership()`、`InstallConstraints`、`commitSessionAfterInstallConstraintsAreMet()`、`setDontKillApp()`）、`Credential Manager` 及 Android 14 QPR2 单应用屏幕共享（App screen sharing）；未关联单一具体恶意家族或本地样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨应用恶意跳转伪装与假商店分批释毒企图

* **行为序列与强迫交互**：
  1. **任务栈劫持与隐蔽深链唤起**：在 Android 14 之前，恶意钓鱼或广告应用常借助任务栈劫持或隐蔽深链（Deep Link）直接拉起正版银行、支付或系统授权 `Activity`，试图在交互界面上伪装成合法业务流程发起的跳转；被拉起的目标 `Activity` 难以仅凭常规 Intent 参数准确验证真正发起本次启动的源头应用包名与 UID。
  2. **仿冒商店后台分批释毒**：在应用安装链路中，攻击者开发的 Dropper 载荷企图诱导用户授予一次安装许可后，模仿合规应用商店的后台下载与分包安装流程，在用户无感知的情况下在后台延后拉取或分批释放恶意 APK / Split APK 载荷。
  3. **全屏共享泄露系统敏感信息**：早期录屏与屏幕共享默认捕获整个物理屏幕内容，当用户在屏幕共享期间切换应用或弹出状态栏通知（含验证码、私密消息）时，远端协作者或恶意控屏方会一并捕获所有系统 UI 信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 14 引入调用方溯源 API 与人机界面防误导加固

* **行为序列与强迫交互**：
  1. **Activity 调用方精确溯源**：Android 14（API level 34）在 `android.app.Activity` 类中正式新增 `getLaunchedFromPackage()` 与 `getLaunchedFromUid()` 方法，使被拉起的敏感 `Activity`（如网银转账确认、支付授权、第三方登录或权限同意页）能够直接查询并校验真正发起本次启动的调用方包名与 UID 签名，从而识破并拒绝来自未知侧载应用或非授权来源的异常唤起。
  2. **屏幕截图感知回调**：`android.app.Activity` 同步新增 `registerScreenCaptureCallback(Executor, ScreenCaptureCallback)` 与 `unregisterScreenCaptureCallback(ScreenCaptureCallback)` 标准化截图检测 API（按 Activity 粒度注册），当 Activity 可见且用户执行系统截屏时触发回调并向用户弹出提示（回调本身不提供截图图像内容），辅助金融与隐私应用感知敏感界面是否正被留存。
  3. **无障碍字体非线性缩放与界面可辨识度基线**：Android 14 在 `Settings > Accessibility > Display size and text` 中支持最高达 **200%** 的非线性字体缩放曲线（大字号与小字号按不同速率缩放，避免大字截断或界面错位挤出关键安全提示），并要求开发者使用 `sp` 单位及 `TypedValue.applyDimension()`/`deriveDimension()`，防止因高倍字号下文本被遮挡或截断导致用户误触高危确认按钮。

![阶段 2 实景（报告原图）：Android 14 系统“显示大小和文字（Display size and text）”设置界面，展示最高 200% 非线性字体缩放预览与调节滑块](../assets/report_screenshots/p1_perm/developer-android-com-9695766858_0d5782f2.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：应用商店预批准后台安装与更新所有权机制演进

* **行为序列与强迫交互**：
  1. **下载前预批准与无打扰后台提交**：在 `PackageInstaller` 中新增 `requestUserPreapproval()`，允许安装器在将 APK 写入安装会话（install session）并提交（commit）**之前**先行请求用户批准；一旦用户首次批准安装，应用商店即可将 APK 下载延后并在后台完成静默安装而不再次打断用户。配合 `InstallConstraints` API 与 `commitSessionAfterInstallConstraintsAreMet()`，安装器还可等待用户停止与目标应用交互后再提交更新；配合 `setDontKillApp()`，可在安装可选拆分包（Split APKs）时不杀掉正在运行的应用进程。
  2. **更新所有权强制锁定（Update Ownership）**：新增 `setRequestUpdateOwnership()` 接口，允许应用商店在首次安装应用时向系统声明自身为该应用的「更新所有者（update owner）」。此后仅该指定更新所有者有权为该应用执行自动更新；任何其他安装器（即便持有 `INSTALL_PACKAGES` 权限）试图覆盖更新该应用时，必须额外获得用户的显式批准弹窗（若用户执意选择其他来源更新，则原更新所有权失效），有效遏制第三方仿冒商店或恶意软件劫持正版应用的更新通道。
  3. **统一凭据管理器（Credential Manager）**：Android 14 将 `Credential Manager` 纳入平台原生 API（并通过 Jetpack 库配合 Google Play services 向下兼容至 Android 4.4 / API 19），在一个统一接口中整合用户名/密码、通行密钥（Passkeys）与联合登录（如 Sign-in with Google），减少碎片化登录弹窗带来的钓鱼仿冒空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：单应用屏幕共享落地与端侧双重检测边界确立

* **行为序列与强迫交互**：
  1. **单应用屏幕共享隔离系统 UI（Android 14 QPR2+）**：自 Android 14 QPR2 起推出应用级屏幕共享（App screen sharing），允许用户在录制或投屏时仅选择共享单个应用窗口而非整个设备屏幕；在此模式下，系统状态栏、导航栏、通知弹窗（含 OTP 短信与安全告警）及其他系统 UI 元素均被排除在共享画面之外，从系统层大幅收窄屏幕共享期间的跨应用隐私泄露面。
  2. **确立端侧双重检测边界**：针对恶意跳转，金融与认证类应用通过校验 `getLaunchedFromPackage()` / `getLaunchedFromUid()` 即可阻断非预期调用方；针对安装侧对抗，由于官方商店获得了 `requestUserPreapproval()` 延后后台安装与 `setDontKillApp()` 热插拔拆分包的能力，端侧安全防御必须严格校验 `PackageInstaller` 会话发起者的签名与更新所有权归属，重点识别并拦截非官方可信商店的侧载 Dropper 在后台分批触发静默安装会话或劫持已有应用更新的行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `android.app.Activity` API Level 34 核心安全与界面变更（源自 API 34 Diff）**
  * **调用方包名与 UID 溯源**：
    * `String getLaunchedFromPackage()`
    * `int getLaunchedFromUid()`
  * **Activity 级截屏感知回调**：
    * `void registerScreenCaptureCallback(Executor, ScreenCaptureCallback)`
    * `void unregisterScreenCaptureCallback(ScreenCaptureCallback)`
  * **全屏模式与过渡动画控制**：
    * `void requestFullscreenMode(int, OutcomeReceiver<Void, Throwable>)`（含常量 `FULLSCREEN_MODE_REQUEST_ENTER`、`FULLSCREEN_MODE_REQUEST_EXIT`）
    * `void overrideActivityTransition(int, int, int)` / `void overrideActivityTransition(int, int, int, int)`（含 `OVERRIDE_TRANSITION_OPEN`、`OVERRIDE_TRANSITION_CLOSE`）与 `void clearOverrideActivityTransition(int)`；旧版 `overridePendingTransition(...)` 标记为废弃。
* **2. `PackageInstaller` 核心新增机制与安全含义（Android 14）**
  * `requestUserPreapproval()`：在写入 APK 并提交会话前提前请求用户预授权，授权后支持延后下载并后台完成安装（须严格核验发起安装器的可信来源身份，防止恶意 Dropper 仿效）。
  * `setRequestUpdateOwnership()`：建立更新所有权绑定，非所有者（含持 `INSTALL_PACKAGES` 的其他安装器）强行更新将触发显式用户确认，对抗跨渠道替换投毒。
  * `InstallConstraints` 与 `commitSessionAfterInstallConstraintsAreMet()`：延迟至目标应用非前台交互窗口期再提交更新。
  * `setDontKillApp()`：支持在不终止宿主进程的前提下无缝安装可选 Split APK，同时支持在安装器提交应用数据安全元数据捆绑包（App metadata bundles）。
* **3. 非线性字体缩放与预测性返回（Predictive Back）安全兼容性接口**
  * 字体缩放高达 200% 时，`Configuration.fontScale` 与 `DisplayMetrics.scaledDensity` 因非线性曲线而不再准确；须改用 `TypedValue.applyDimension()` 与 `TypedValue.deriveDimension()`，且 `android:lineHeight` 应使用 `sp` 单位。
  * 预测性返回动画支持按 Activity 在清单中单独配置 `android:enableOnBackInvokedCallback=true`，并在 `OnBackPressedCallback` / `OnBackAnimationCallback` 中提供 `onBackStarted`、`onBackProgressed`、`onBackCancelled` 等生命周期回调，防止恶意拦截返回手势锁死界面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Features and APIs Overview (Android 14) - Android Developers](https://developer.android.com/about/versions/14/features)
  * [android.app.Activity API 34 Diff - Android Developers](https://developer.android.com/sdk/api_diff/34/changes/android.app.Activity)
