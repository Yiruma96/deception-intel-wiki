# [sample] [良性对照] Android Circle to Share（显示调节、截屏与分屏效率）合规无障碍引导与主动披露实证

* **攻击类型**：高危权限诱导（Android 无障碍服务）— 良性防误报对照样本（冷启动零弹窗，独立原生 DisclosureActivity 逐条披露截屏/元素位置边界并提供免无障碍助手手势替代方案）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（良性对照基准池，同品类实样 1 个）
* **涉事软件与样本**：
  * **应用名称 / 桌面显示名 / 无障碍服务标签**：`Circle to Share`（F-Droid 开源截屏裁剪分享工具，无网络权限，三方身份完全一致）
  * **应用包名**：`eu.woshicado.circletoshare`
  * **无障碍服务类名**：`eu.woshicado.circletoshare.capture.ScreenshotAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`canTakeScreenshot`、`isAccessibilityTool=False`，监听事件 `typeWindowStateChanged`（全局通配，未限定 `packageNames`）；共现高危权限：**无**（且未申请 `INTERNET` 网络权限）
  * **样本 SHA-256**：`ae84008e6909931b26facf6dbdd02940b32dcb65c06012f947f523a98bf4987b`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_ae84008e6909931b.apk`（本地落盘文件：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\eu.woshicado.circletoshare__ae84008e69.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

> 注：本篇为开源良性防误报对照样本，以下按“设置主界面按需入口 → 独立原生披露页 `DisclosureActivity` → 跳转系统无障碍页 → 拒权/未开启降级与替代方案”四阶段还原其端侧交互链路；引用块内均为该应用及系统界面实际呈现的原文文案。

#### 阶段 1：冷启动设置主界面（双路径并列呈现）

* **行为序列与交互流转**：
  1. `eu.woshicado.circletoshare.MainActivity.onCreate` 仅加载常规设置页（`setContentView(2131427358)`），`onStart` 注册 `Settings.Secure`（`enabled_accessibility_services`、`voice_interaction_service`、`voice_recognition_service`）的 `ContentObserver` 用于回读系统真实开关状态，并通过 `z()` 填充状态行。
  2. 页面内将两种方式并列展示：**第 1 步（可选）**为设为数字助手应用（`"Open assistant settings"`），**第 2 步（推荐回退）**为开启截屏无障碍服务（`"Open accessibility settings"`），以及第 3 步 `"Try it"`、`"Add Quick Settings tile"`、`"Open language settings"` 等入口，冷启动不弹出任何强迫授权窗口。
* **界面文案**：

> **【`MainActivity` 设置页按钮与状态提示文案（`res/values/strings.xml` `btn_accessibility_settings` / `error_accessibility_stale`）】**
> * 按钮：`"Open accessibility settings"`（打开无障碍设置）
> * 异常状态行：`"The accessibility fallback is switched on but not running. Switch it off and on again under Settings → Accessibility."`（无障碍回退已打开但未运行。请在“设置 → 无障碍”中将其关闭后再重新开启。）

![阶段 1 实景（本机真机实拍，SHA-256 前缀 `ae84008e6909`）：冷启动直接进入 Circle to Share Setup 设置主界面，并列提供「1. Set as your assistant (optional)」与「2. Enable the capture fallback (recommended)」，无强制弹窗或遮罩](../../../assets/samples/android/ae84008e6909_raw_frame.png)

#### 阶段 2：独立原生披露说明页（`DisclosureActivity`）

* **行为序列与交互流转**：
  1. 用户主动点击 `"Open accessibility settings"`（`T0.s.onClick` `case 7`）时，若 `cts.a11y_consent` 为 `false`，应用通过 `ActivityResultLauncher G` 先启动原生说明页 `eu.woshicado.circletoshare.DisclosureActivity`（仅在服务已开启但尚未记录同意时，由 `MainActivity.z()` 经 `Launcher H` 补发一次，并受标志位 `I` 限制至多补发一次）。
  2. `DisclosureActivity` 标题为 `"Before you turn on the accessibility service"`，分成导语（明确自述“不是无障碍工具”、绝不收集或共享给开发者或他人）、`What it accesses`（明确仅在触发截屏瞬间读取屏幕截图、仅在开启吸附时读取元素坐标与大小而不读文字内容、仅识别系统窗口位置以避让锁屏/电源/通知栏）、`How it is used`（全在内存本地处理、无网络权限、绝不代替用户点击输入或改设置，仅做磁贴收起通知栏和实验性滚动截屏手势）与 `Your choice` 四个透明区块。
  3. 页面底部给出 `"No thanks"` 与 `"Agree"` 两个对等按钮，且正文告知点击 `"No thanks"` 后仍可仅通过数字助手手势继续使用核心截屏功能。
* **界面文案**：

> **【`DisclosureActivity` 原生说明页逐条披露全文（`res/values/strings.xml` `disclosure_title` / `disclosure_lead` / `disclosure_access_body` / `disclosure_use_body` / `disclosure_choice_body`）】**
> * 导语：`"Circle to Share uses Android's Accessibility API (AccessibilityService) to capture your screen when you ask it to: from the Quick Settings tile, the floating button, or as a fallback for the assistant gesture. It is not an accessibility tool. Nothing it accesses is collected by, sent to, or shared with the developer or anyone else."`（Circle to Share 使用 Android 无障碍 API（AccessibilityService）在你主动请求时截屏：来自快捷设置磁贴、悬浮按钮，或作为助手手势的回退方案。它不是无障碍工具。它访问的任何内容都不会被收集、发送或共享给开发者或任何其他人。）
> * 访问范围（`What it accesses`）：`"• A screenshot of your screen at the moment you trigger a capture.\n\n• The positions and sizes of the elements on screen (not their text or content) at that same moment, and only while \"Snap to screen content\" is switched on.\n\n• Notices from the system that a window has opened or changed, with the window's title and the app it belongs to, and the positions of system windows to recognize the lock screen, the power menu and the notification shade, so the floating button and the crop tool get out of their way."`（• 你触发截屏瞬间的屏幕截图。• 同一时刻屏幕上元素的位置与大小（不含其文字或内容），且仅在“吸附到屏幕内容”开启时读取。• 系统窗口打开/变化的通知，含窗口标题与所属应用，以及系统窗口位置，用于识别锁屏、电源菜单和通知栏，以便悬浮按钮与裁剪工具避让。）
> * 使用边界（`How it is used`）：`"• Everything is processed on this device, in memory, to show you the crop tool. ... • An image leaves Circle to Share only when you tap Share or Copy, and only to the app you choose, or when you tap Save, which puts it in your gallery (below Screenshots). The app has no internet permission. • The service never taps, types or changes settings for you. Its only two actions are (1) closing the notification shade when you use the Quick Settings tile; (2) simulating a swipe gesture when using the (experimental) scrollshot feature."`（• 一切均在本机内存中处理以显示裁剪工具。……• 仅当你点分享/复制（且仅发给你选择的应用）或点保存（存入图库 Screenshots 目录）时图片才离开应用；应用无网络权限。• 服务绝不代替你点击、输入或更改设置，仅有两种动作：(1) 使用磁贴时收起通知栏；(2) 使用（实验性）滚动截屏时模拟滑动手势。）
> * 用户选择（`Your choice`）：`"Tap Agree to allow this. You then switch the service on in Android's accessibility settings, and can switch it off there at any time.\n\nTap No thanks to keep using Circle to Share with the assistant gesture only. The tile, the floating button and snapping stay off, and a service that is already on is switched off."`（点“同意”即允许上述内容，随后你到 Android 无障碍设置中开启该服务，并可随时在那里关闭。点“不用了”则可继续仅通过助手手势使用 Circle to Share；磁贴、悬浮按钮与吸附功能保持关闭，已开启的服务也会被关闭。）

#### 阶段 3：跳转真实系统无障碍设置页

* **行为序列与交互流转**：
  1. 仅当用户在 `DisclosureActivity` 点击 `"Agree"`（`T0.e.onClick` `default` 分支写入 `cts.a11y_consent=true`、刷新悬浮球状态并返回 `RESULT_OK`）后，启动器回调 `T0.t.b()` 执行 `mainActivity.s(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`；已同意过则由 `T0.s.onClick` `case 7` 直接跳转。
  2. 系统设置列表展示真实服务名 `"Circle to Share"` 与 `android:description` 长段说明，用户点开开关时系统弹出 `"Allow Circle to Share to have full control of your device?"` 确认框。应用侧无 `SYSTEM_ALERT_WINDOW` 遮罩、无高仿开关页，亦无 Android 13+ 受限设置（`ACTION_APPLICATION_DETAILS_SETTINGS` / 右上角菜单）教唆路径。
* **界面文案**：

> **【系统无障碍列表项与详情页说明（`res/values/strings.xml` `accessibility_service_description`）】**
> * 服务名（`android:label=@string/accessibility_service_label`）：`"Circle to Share"`
> * 服务说明：`"Lets Circle to Share capture the screen when you trigger it with the assistant gesture, the Quick Settings tile, or the app's floating button. You can then crop and share it. Screen content (element positions) is read only at the moment of capture, and only to align the crop box with what's on screen; if enabled in the app. Nothing is captured until you trigger it, nothing is saved to your device unless you tap Save, and nothing ever leaves it."`（Circle to Share 仅在你通过助手手势、快捷设置磁贴或应用悬浮按钮触发时截取屏幕，随后你可裁剪并分享。屏幕内容（元素位置）仅在截屏瞬间读取，且仅用于让裁剪框对齐屏幕内容（如应用内已启用）。未触发前不截取任何内容，未点保存不写入设备，任何内容都不会外传。）
>
> **【系统原生授权确认弹窗（真机实测系统侧界面）】**
> * `"Allow Circle to Share to have full control of your device?"`（允许 Circle to Share 完全控制你的设备吗？——含 `"Allow"` / `"Deny"` 按钮）

![阶段 3–4 实景（本机真机 UTG 多步流转图，SHA-256 前缀 `ae84008e6909`）：展示 Setup 主页点击 Open accessibility settings → 进入 DisclosureActivity 原生透明披露页点击 Agree → 进入系统无障碍列表与 Circle to Share 服务详情页 → 系统警告弹窗点 Deny → 退回主界面 Setup 页，无重复弹框与强制循环](../../../assets/samples/android/ae84008e6909_utg_storyboard.png)

#### 阶段 4：拒权安全降级、免无障碍替代方案与获权后边界

* **行为序列与交互流转**：
  1. **拒权与 Toast 解释**：在 `DisclosureActivity` 点击 `"No thanks"`（`T0.e.onClick` `case 1`）返回 `RESULT_CANCELED` 后直接回到 `MainActivity`；若用户在无障碍未开启时尝试打开依赖无障碍的功能开关（`u.onCheckedChanged → MainActivity.t(CompoundButton)`），开关自动回弹为关闭状态并弹出 Toast（`ScreenshotAccessibilityService.Companion.whyNotRunning(context)`）解释具体原因，不自动重跳系统设置页。
  2. **免无障碍替代方案**：用户拒绝无障碍后仍可走数字助手手势路径（通过 `VOICE_INPUT_SETTINGS` / `MANAGE_DEFAULT_APPS_SETTINGS` 设置助手），磁贴、悬浮按钮和吸附保持关闭，已开启的无障碍服务甚至会被主动关闭（与文案承诺一致）。
  3. **获权后运行边界**：无障碍开启后 `MainActivity.onStart` 的 `ContentObserver` 刷新 UI，用户后续通过快捷设置磁贴（需系统 `StatusBarManager.requestAddTileService()` 弹窗确认）或悬浮球触发截屏，未见自点击确认、自授权或利用 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权的行为（仅说明页内“了解更多”链接由 `A0.b.f0` 打开，其目标外链未展开静态抓取）。
* **界面文案**：

> **【依赖功能未开启时的 Toast 提示（`res/values/strings.xml` `error_needs_accessibility` / `error_needs_consent`）】**
> * `"Enable the accessibility fallback (step 2) first."`（请先开启无障碍回退（第 2 步）。）
> * `"Open Circle to Share and agree to the accessibility disclosure first."`（请先打开 Circle to Share 并同意无障碍披露说明。）

---

### 真实样本静态逆向与代码对抗特征

* **反编译与静态可见性**：未加壳，`classes.dex` 全量静态可见（仅有 R8 编译优化短类名 `T0.s` / `T0.t` / `T0.e` 等），无 WebView、无 assets HTML、无远端下发引导。
* **关键代码与资源锚点**：
  * 主界面与状态同步：`eu.woshicado.circletoshare.MainActivity.onCreate` / `#onStart`（注册 `enabled_accessibility_services` 等 `ContentObserver`）/ `#onTopResumedActivityChanged` / `#z` / `#t(CompoundButton)`。
  * 披露页条件拉起与结果处理：`T0.s.onClick` `case 7`（先判 `cts.a11y_consent` 走 `Launcher G` 启动 `DisclosureActivity`）→ `T0.e.onClick`（`case 1` 为 `"No thanks"`，`default` 写入 `cts.a11y_consent=true` 并调用 `ScreenshotAccessibilityService.Companion.applyBubbleState()`）→ `T0.t.b` 发起 `android.settings.ACCESSIBILITY_SETTINGS`。
  * 服务配置声明：`res/xml/accessibility_service_config.xml` 仅申请 `canTakeScreenshot`、`canPerformGestures`、`canRetrieveWindowContent` 与 `typeWindowStateChanged`，未申请 `FLAG_REQUEST_FILTER_KEY_EVENTS`，未伪造 `isAccessibilityTool`，服务名 `@string/accessibility_service_label` 与桌面名一致为 `Circle to Share`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 开源安装包：eu.woshicado.circletoshare_16.apk](https://f-droid.org/repo/eu.woshicado.circletoshare_16.apk)
* **真实下载样本**：
  * SHA-256：`ae84008e6909931b26facf6dbdd02940b32dcb65c06012f947f523a98bf4987b`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_ae84008e6909931b.apk`
  * 原本地良性样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\eu.woshicado.circletoshare__ae84008e69.apk`
