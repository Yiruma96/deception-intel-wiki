# [sample] Android Tideo Auto Brightness 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 开源工具按需引导与透明能力声明）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `com.tideo.autobrightness_33.apk`） · 开源通用分发 · 良性防误报基准样本（`显示调节、截屏与分屏效率` 品类 1 例，用于无障碍权限诱导误报边界验证）
* **涉事软件与样本**：应用名 `Tideo Auto Brightness`（F-Droid 开源自动亮度替代工具，无身份伪装） · 包名 `com.tideo.autobrightness` · 系统无障碍列表服务名 `Auto Brightness global flashes` · 无障碍服务类 `com.tideo.autobrightness.app.runtime.AabToastAccessibilityService` · 共现权限 `PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`（无 `INTERNET` 远端下发引导或 `SYSTEM_ALERT_WINDOW` 诱导遮罩） · SHA-256 `f7b5c81caba4a06ec5ddcc6af247a2b8df6cae67d4902bf44019fa2011996cbb` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_f7b5c81caba4a06e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与常规权限引导（全程不涉及无障碍）

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `com.tideo.autobrightness.app.MainActivity`（Compose NavGraph），进入 `OnboardingScreen`（「Setup & Permissions」引导页）。
  2. 引导页按步骤列出通知、修改系统设置（`WRITE_SETTINGS`，用于亮度控制）、位置与使用情况访问等权限，底部提供显式可点击的「Skip for now」跳过按钮，不阻断用户进入主功能。
  3. 针对非 Google Play 商店侧载安装场景（`targetSdk 36`），页面内 `RestrictedSettingsCard` 卡片提示用户 `WRITE_SETTINGS` 与「Usage access」开关可能被系统灰化或显示「Restricted setting」，并说明可点击触发解锁提示或前往应用信息右上角菜单允许受限设置，同时提供 ADB/Shizuku 替代通道；该受限设置说明仅针对亮度控制与使用情况访问，全程不涉及也不推销无障碍服务。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用原生引导页文案（OnboardingScreen）】**
> * `"Setup & Permissions / 2. Modify system settings (required) / Grants brightness control. Without this the service runs but cannot change brightness. / Skip for now"`（设置与权限 / 2. 修改系统设置（必需）/ 授予亮度控制能力，否则服务可运行但无法改变亮度。/ 暂时跳过）
>
> **【应用内受限设置说明卡片文案（RestrictedSettingsCard，仅针对 WRITE_SETTINGS 与使用情况访问）】**
> * `"Heads up: restricted settings — Installed outside the Play Store, Android may block the \"Modify system settings\" toggle below (and \"Usage access\", for per-app rules) — it looks greyed out or shows \"Restricted setting\". Tap it anyway; that usually shows the unlock prompt. If not, open App info → ⋮ menu → \"Allow restricted settings\", then return here."`（提示：受限设置——非 Play 商店安装时，下方“修改系统设置”开关（以及按应用规则用的“使用情况访问”）可能被 Android 灰化或显示“受限设置”。可以照常点它，通常会弹出解锁提示；若仍不行，进入应用信息 → ⋮ 菜单 →“允许受限设置”，然后回到这里。）

#### 阶段 2：深层调试功能页按需触发无障碍说明

* **行为序列与强迫交互**：
  1. 用户主动进入应用内的 `Live Debug` 调试页，浏览到 `GlobalFlashCard`（「Global flash (system-wide)」）可选调试浮层卡片。
  2. 卡片渲染时调用 `LiveDebugViewModel.isGlobalToastServiceEnabled()` 只读查询 `Settings.Secure.enabled_accessibility_services` 并展示当前状态 `Off (foreground only)`。
  3. 卡片正文明确说明无障碍浮层属于可选项（optional），仅用于在其他应用之上绘制调试状态提示，并主动界定能力边界「从不读取屏幕内容（it never reads screen content）」；不开启时提示仅在本应用前台显示，亮度控制主链路及全部核心功能不受影响。
* **真实诱骗原话 / 界面文案**：

> **【应用内功能卡片文案（Live Debug · GlobalFlashCard）】**
> * `"Global flash (system-wide)"`（全局闪烁提示（全系统））
> * `"Show debug/context flashes over other apps via an optional Accessibility overlay. It only draws the messages — it never reads screen content."`（通过可选的无障碍浮层在其他应用之上显示调试/场景提示。它只绘制消息——从不读取屏幕内容。）
> * `"Status: Off (foreground only)"`（状态：关闭（仅前台））
> * `"Enable in Accessibility settings"`（在无障碍设置中启用） / `"Open Accessibility settings"`（打开无障碍设置）

![阶段 2 实景（同机制良性对照参考 · 开源工具 SuperFreezZ 8 步真机 UTG）：常规流程先进入欢迎页与冻结模式主界面，仅在用户主动选择自动冻结子功能时弹出透明无障碍说明弹窗并保留 CANCEL 取消按钮](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：用户手动跳转系统无障碍设置与拒权安全降级

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `GlobalFlashCard` 按钮后，应用通过 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK))` 跳转至系统无障碍设置列表；全包仅此 1 处跳转，无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转、无 WebView/HTML 引导页、无悬浮遮罩或高仿系统开关页。
  2. 在系统无障碍列表中，服务条目如实显示为 `Auto Brightness global flashes`，其 `android:description` 说明该可选服务仅绘制消息浮层、从不读取屏幕内容，由用户手动开启（无任何自动点击或代点行为）。
  3. 若用户拒绝授权或直接返回应用，`Lifecycle RESUMED` 仅刷新 `GlobalFlashCard` 状态为 `Off (foreground only)`，安全降级为前台内提示，不存在 `onResume` 循环重跳、定时器拉起或弹窗催促。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明文案（android:description）】**
> * `"Shows Auto Brightness debug flash messages system-wide (over other apps). This optional service only draws the message overlays — it never reads screen content. Enable it only if you want the diagnostic flashes visible while using other apps."`（在整个系统范围内（其他应用之上）显示自动亮度的调试闪烁提示。这个可选服务只绘制消息浮层——它从不读取屏幕内容。仅当你希望在使用其他应用时看到诊断闪烁提示才启用它。）

#### 阶段 4：获权后受限运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 系统绑定 `com.tideo.autobrightness.app.runtime.AabToastAccessibilityService` 后，回调 `onServiceConnected()` 获取 `WindowManager` 并向 `AabFlash` 注册展示器。
  2. `showOverlay()` 通过 `TYPE_ACCESSIBILITY_OVERLAY`（`2032`）在屏幕底部居中（`gravity=BOTTOM`，`y=80dp`）展示本地 `flash_*` 状态短标签，2.5 秒后自动调用 `removeOverlay` 移除，点击亦可立即关闭，不含任何远端下发文本或诱导按钮。
  3. `onAccessibilityEvent()` 为空实现，不读取任何屏幕内容；未调用 `performGlobalAction(GLOBAL_ACTION_BACK/HOME)`，不监听系统设置页，无自授权或阻止用户撤权的行为。
* **真实诱骗原话 / 界面文案**：

> **【获权后本地状态浮层文案（AabToastAccessibilityService）】**
> * `"High Brightness Mode activated"`（高亮模式已激活）
> * `"Adaptive Brightness off — Tideo is back in control"`（自适应亮度关闭——Tideo 重新接管）
> * `"Manual override — auto brightness paused"`（手动覆盖——自动亮度已暂停）

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 与无障碍服务配置透明**：`AndroidManifest.xml` 中服务声明 `android:label="Auto Brightness global flashes"`、`android:exported="false"` 并受 `BIND_ACCESSIBILITY_SERVICE` 保护，无 `activity-alias` 多重身份、无空白/换行挤出、无同形字伪装，也未伪造 `isAccessibilityTool`。`res/xml/aab_accessibility_service.xml` 配置 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，仅监听 `typeWindowStateChanged` 与 `feedbackGeneric`，`android:description` 引用 `res/values/strings.xml` 的 `global_toasts_a11y_description`。
* **唯一跳转入口与只读状态刷新**：
  * 唯一无障碍设置跳转点位于 `com.tideo.autobrightness.app.ui.screens.LiveDebugScreenKt#LiveDebugScreen$lambda$12$lambda$11`（由 `GlobalFlashCard$1$2#invoke` 触发 `android.settings.ACCESSIBILITY_SETTINGS`）。
  * Onboarding 引导逻辑位于 `com.tideo.autobrightness.app.ui.onboarding.OnboardingScreenKt`（含 `$RestrictedSettingsCard$1`，对应 `onboarding_title`、`onboarding_step2_body`、`onboarding_skip`、`onboarding_restricted_title`、`onboarding_restricted_body`）。
  * 授权状态检查位于 `com.tideo.autobrightness.app.state.LiveDebugViewModel#isGlobalToastServiceEnabled`，仅读取 `Settings.Secure.enabled_accessibility_services` 做界面状态回显。
* **运行期服务实现与无对抗特征**：`com.tideo.autobrightness.app.runtime.AabToastAccessibilityService` 仅包含 `onServiceConnected`、`showOverlay` 与空实现 `onAccessibilityEvent`。全包无加壳（`apkid` 预筛 False），`assets/` 仅含 dexopt 产物，native 层仅含 `androidx.graphics.path` 与 `datastore shared counter` 两个标准库，无 AES 密文载荷、无远端 HTML/WebView 引导页及悬浮诱导遮罩。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：Tideo Auto Brightness（com.tideo.autobrightness_33.apk）](https://f-droid.org/repo/com.tideo.autobrightness_33.apk)
* **真实下载样本**：
  * SHA-256：`f7b5c81caba4a06ec5ddcc6af247a2b8df6cae67d4902bf44019fa2011996cbb`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_f7b5c81caba4a06e.apk`
