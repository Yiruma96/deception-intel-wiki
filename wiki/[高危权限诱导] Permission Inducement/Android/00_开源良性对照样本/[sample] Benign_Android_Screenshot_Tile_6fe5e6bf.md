# [sample] [良性对照] Android Screenshot Tile 截屏工具合规显著披露与受限设置引导实证（6fe5e6bf）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规 Google Play 显著披露 + 受限设置教学 + 传统方案降级，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源发行版）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：Screenshot Tile（披露文案自称 `"Screenshot Tile [No root]"` 并主动声明非无障碍工具；桌面显示名与系统无障碍服务列表名均为 `Screenshot Tile`，三方身份真实一致）
  * **包名与组件**：`com.github.cvzi.screenshottile` · 无障碍服务类 `com.github.cvzi.screenshottile.services.ScreenshotAccessibilityService`
  * **静态能力与权限**：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`）· 共现高危权限：`无`
  * **样本 SHA-256**：`6fe5e6bf33dc38de7ed7e04474d9fe8d138cfe68a33766016d58329053b27c2d`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_6fe5e6bf33dc38de.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动主界面展示双截屏模式与按需触发入口

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `com.github.cvzi.screenshottile.activities.MainActivity`（`res/layout/activity_main.xml`），主界面并列提供两种截屏方式：`Legacy Method`（基于 Android 系统 `MediaProjection` 录屏机制，默认开启，无需无障碍权限）与 `Native Method`（模拟 `Home + Power` 按键截屏，默认关闭）。
  2. 主界面 `Native Method` 卡片提前以明文说明该方式需启用无障碍服务，并提供直接跳转按钮 `Accessibility settings`（`buttonAccessibilitySettings`）；仅当用户手动打开 `switchNative`（`"Use native screenshot method"`）或悬浮按钮开关时，才触发 `MainActivity#onCreate$lambda$14` / `lambda$16` 检查授权状态。
* **真实诱骗原话 / 界面文案**：

> **【主界面 Native Method 卡片原生文案（main_native_method_text）】**
> * `"The native method to take screenshots simulates a press of Home+Power button and uses the screenshot method of your device. Before you can take a screenshot you need to enable the accessibility service in the phone settings. Press the button below to open the accessibility settings."`（原生截屏方法模拟按下 Home+电源键并使用设备自带的截屏机制。截屏前您需要在手机设置中启用无障碍服务，请按下方按钮打开无障碍设置。）

![阶段 1 实景（本机实拍）：Screenshot Tile 冷启动主界面展示 Legacy Method（默认启用）与 Native Method（默认关闭）双截屏模式，未主动弹出无障碍引导](../../../assets/samples/android/6fe5e6bf33dc_raw_frame.png)

#### 阶段 2：Google Play 显著披露同意弹窗（含明确拒绝退路）

* **行为序列与强迫交互**：
  1. 当用户打开 `switchNative` 且 `accessibilityConsent` 为 `false`、`SDK >= 28` 时，程序先自动将开关回滚为关闭态，随后由 `MainActivity#askToEnableAccessibility()` 弹出原生 `AppCompat AlertDialog`。
  2. 弹窗按 Google Play 政策要求执行显著披露：首先诚实声明 `"Screenshot Tile [No root]"` **不是无障碍工具**，明确说明请求无障碍 API 仅用于在应用未打开时录制屏幕以生成截图，并承诺不借助无障碍能力收集或共享任何数据。
  3. 弹窗提供明确的双向选择按钮 `"I agree"` 与 `"I refuse"`；若用户点击 `"I refuse"`（`setNegativeButton` 传 `null`），仅关闭对话框，开关保持关闭且 `accessibilityConsent` 维持 `false`，用户可继续使用 `Legacy Method`。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 显著披露原生弹窗原文（googleplay_consent_title / line_0..7）】**
> * 标题：`"Google Play Prominent Disclosure & Consent Requirement"`（Google Play 显著披露与同意要求）
> * 正文关键句：
>   * `"Google Play requires prominent disclosure of the Accessibility Services API’s use for an app that is not an accessibility tool."`（对于并非无障碍工具的应用，Google Play 要求就其使用无障碍服务 API 进行显著披露。）
>   * `"This app - “Screenshot Tile [No root]“ - is not an accessibility tool."`（本应用——“Screenshot Tile [No root]”——不是无障碍工具。）
>   * `"This app requires access to Accessibility Services API in order to take a screenshot when the app is not in use."`（本应用需要访问无障碍服务 API，以便在应用未被使用时截取屏幕。）
>   * `"Access to Accessibility Services API will allow this app to record the screen."`（访问无障碍服务 API 将使本应用能够录制屏幕。）
>   * `"Data is neither collected nor shared by this app using the accessibility capabilities."`（本应用不会通过无障碍能力收集或共享任何数据。）
>   * `"Do you agree to authorize this app to gain access to the Accessibility Services API and to use the accessibility capabilities to record the screen?"`（您是否同意授权本应用访问无障碍服务 API，并使用无障碍能力录制屏幕？）
> * 按钮：`"I agree"` / `"I refuse"`（我同意 / 我拒绝）

#### 阶段 3：Android 13+ 受限设置教学、系统列表跳转与 Toast 提示

* **行为序列与强迫交互**：
  1. 用户点击 `"I agree"` 后，`ScreenshotAccessibilityService$Companion#openAccessibilitySettings` 触发 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳往系统无障碍列表，并在跳转时及延迟 2000ms、4000ms 后各弹出一次标准系统 `Toast`（非悬浮遮罩窗口，不遮挡系统开关）提示启用 `"Screenshot Tile"`。
  2. 系统列表中条目名显示为 `Screenshot Tile`，`android:description` 如实描述其用于模拟 `power+home` 按键截屏；点击开启时弹出系统高危授权确认框 `"Allow Screenshot Tile to have full control of your device?"`（`Allow` / `Deny`）。
  3. 若在 Android 13+（`SDK_INT >= 33`）设备中 `useNative` 已启用但用户返回应用时服务仍未连接，`MainActivity#informAboutRestrictedSettings()` 会弹出带 `@drawable/restricted_settings` 示意图的可取消对话框，指导用户进入系统“应用信息”（`ACTION_APPLICATION_DETAILS_SETTINGS`）手动允许受限设置，同时提供 `Allow restricted settings`、`Open accessibility settings` 与 `Cancel` 三个按钮（未使用 Session 安装器绕过）。
* **真实诱骗原话 / 界面文案**：

> **【Toast 提醒、受限设置弹窗与系统服务描述原文】**
> * Toast 提示（`toast_open_accessibility_settings`）：`"Please activate \"Screenshot Tile\" in the accessibility settings"`（请在无障碍设置中启用“Screenshot Tile”）
> * 受限设置弹窗（`restricted_settings_title / text`）：`"Enable accessibility service — If the accessibility settings are grayed out, you will need to allow the \"restricted settings\" first. The \"restricted settings\" can be found in the \"App info\":"`（启用无障碍服务——若无障碍设置项呈灰色不可选，您需要先允许“受限设置”。“受限设置”可在“应用信息”中找到：） · 按钮：`Allow restricted settings` / `Open accessibility settings` / `Cancel`
> * 系统服务描述（`accessibility_service_description`）：`"If this service is enabled, the app can simulate a power+home button press to take screenshots.\nOn some devices enabling this method may be more stable or faster than the default method.\n\nIf you enable the service here, you also need to enable the native method in the app settings."`（若启用此服务，本应用可模拟“电源键+Home 键”按键来截屏。在某些设备上，启用此方式可能比默认方式更稳定或更快。若您在此处启用了服务，还需在应用设置中启用“原生方法”。）

![阶段 3 实景（本机实拍）：Screenshot Tile 9 步真机 UTG 实测全链路（主界面点击 Native Method 开关 → Google Play 显著披露弹窗点 I AGREE → 系统无障碍列表伴随 Toast 提示 → Screenshot Tile 服务详情与系统授权警告点 Deny → 返回主界面仅显示内联『Accessibility service is disabled』提示，无弹窗死循环）](../../../assets/samples/android/6fe5e6bf33dc_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后正常功能边界

* **行为序列与强迫交互**：
  1. **拒权后无强制重跳**：真机实测在系统授权警告框点击 `Deny` 返回应用后（观测 +2.0s 与 +10.5s），`MainActivity#onResume` 仅调用 `updateSwitches()` 刷新状态，在 `linearLayoutNative` 中动态插入一行可点击的红色内联提示 `"⚠ Accessibility service is disabled"`；应用不自动重跳设置页、无定时器强拉，用户随时可切回 `Legacy Method` 完成截屏。
  2. **获权后正常截屏执行**：服务连接触发 `ScreenshotAccessibilityService#onServiceConnected()` 后，主界面移除警告提示，并按用户设置显示可点击图标式悬浮截屏按钮（`showFloatingButton`）；`PERFORM_GLOBAL_ACTION` 仅用于模拟系统截屏快捷键，无自点确认或 `GLOBAL_ACTION_BACK/HOME` 防撤权行为。
* **真实诱骗原话 / 界面文案**：

> **【主界面状态提示与功能说明页原文】**
> * 内联禁用提示（`use_native_screenshot_unavailable`）：`"⚠ Accessibility service is disabled"`（⚠ 无障碍服务已禁用）
> * 本地说明页（`assets/features.html` 第 114 行）：`"Restricted Settings Bypass: In-app instructions for enabling Accessibility services on Android 13+ devices where they might be restricted."`（受限设置绕过：在 Android 13+ 设备上为可能被限制的无障碍服务提供应用内启用说明。）

---

### 真实样本静态逆向与代码对抗特征

* **全链路静态明文可见**：`MainActivity` 开关回调、显著披露对话构建、受限设置弹窗、`openAccessibilitySettings` 跳转与延迟 Toast 逻辑均以明文存在于 DEX 与 `res/values/strings.xml`；`assets/` 目录仅包含 `features.html`、`license.html`、`open_source_licenses.html` 等本地静态说明文档，无加壳、无密文载荷、无远端 HTML 引导页。
* **关键代码与资源锚点**：
  * `com.github.cvzi.screenshottile.activities.MainActivity#onCreate$lambda$14` / `lambda$16`：响应 `switchNative` 与悬浮按钮开关点击。
  * `com.github.cvzi.screenshottile.activities.MainActivity#askToEnableAccessibility`：构建 Google Play 显著披露 `AlertDialog`（引用 `googleplay_consent_line_0..7`、`yes`、`no`）。
  * `com.github.cvzi.screenshottile.activities.MainActivity#informAboutRestrictedSettings` / `$lambda$0`：针对 Android 13+ 构建受限设置说明框并允许跳转 `ACTION_APPLICATION_DETAILS_SETTINGS`（携带 `package:` 自身包名）。
  * `com.github.cvzi.screenshottile.services.ScreenshotAccessibilityService$Companion#openAccessibilitySettings`：执行 `ACCESSIBILITY_SETTINGS` 跳转并用 `Handler.postDelayed`（2000ms / 4000ms）触发 `toastMessageAccessibility`。
  * `com.github.cvzi.screenshottile.activities.MainActivity#onResume` / `#updateSwitches`：回读服务实例并更新内联警示 TextView。
* **编码与排版痕迹核验**：多数资源字符串前缀带有零宽非连接符 `U+200C`（属排版/翻译处理痕迹，不影响可见文本语义）；全包无空白/换行挤出警告、无同形字、无多 `activity-alias`、无 `isAccessibilityTool` 伪造及悬浮窗遮罩覆盖系统设置开关行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发行包：com.github.cvzi.screenshottile_150.apk](https://f-droid.org/repo/com.github.cvzi.screenshottile_150.apk)
* **真实下载样本**：
  * SHA-256：`6fe5e6bf33dc38de7ed7e04474d9fe8d138cfe68a33766016d58329053b27c2d`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_6fe5e6bf33dc38de.apk`
