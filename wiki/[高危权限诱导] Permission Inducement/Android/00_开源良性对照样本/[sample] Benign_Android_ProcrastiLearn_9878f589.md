# [sample] Android ProcrastiLearn（专注自律与防沉迷管控）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 专注自律与防沉迷管控）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `ProcrastiLearn`｜开发者：ProcrastiLearn 开源项目（F-Droid 分发）｜包名：`com.procrastilearn.app`｜无障碍服务类名：`com.procrastilearn.app.service.OverlayAccessibilityService`（未声明独立服务 `android:label` 与 `android:description`，系统列表回落显示应用名 `ProcrastiLearn`）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅订阅 `typeWindowStateChanged`）｜共现高危权限：`SYSTEM_ALERT_WINDOW`｜完整 SHA-256：`9878f589db7378b5bfb6fdf5f0d8acfdc70f2d5900879c3202f494cf55ed7a0d`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_9878f589db7378b5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：功能触发与原生 Compose 披露页呈现

* **行为序列与强迫交互**：
  1. 在 `com.procrastilearn.app.MainActivity` 的 Compose 首页或设置页 `Learning gate (Accessibility)` 区块，当用户启用防沉迷学习闸门或点击无障碍入口（`settings_a11y_headline`）时，应用才展示无障碍权限披露页。
  2. 披露页（`a11y_disclosure_*` 文案组）以分节明文标题「Why we need Accessibility」「What we access」「How it's used」逐条告知仅检测当前打开的选定应用以展示学习提示卡片，明确声明不读取密码、消息或屏幕文本，且数据永不离开设备、不出售或共享，并告知用户可随时在设置中关闭。
  3. 底部提供未默认勾选的知情同意复选框，用户未勾选前 `Accept & Continue` 按钮保持灰显禁用状态，同时底部始终提供可点击的 `Not now` 取消按钮以及 `Privacy policy & details` 入口。
* **真实诱骗原话 / 界面文案**：

> **【设置页功能入口与原生无障碍披露页文案（`res/values/strings.xml`）】**
> * `"Learning gate (Accessibility)"` / `"Detects selected apps in foreground to trigger the learning card."`（学习闸门（无障碍）/ 检测前台被选中的应用以触发学习卡片。）
> * `"Why we need Accessibility"`（为什么我们需要无障碍权限）
> * `"This app uses Android Accessibility Service permission to detect when you open selected apps (e.g., TikTok, Reddit or any other app you choose) so it can show a short learning prompt before you continue."`（本应用使用 Android 无障碍服务权限，检测你何时打开所选应用，例如 TikTok、Reddit 或你选择的任何其他应用，以便在你继续之前显示一个简短的学习提示。）
> * `"What we access: • Which app is currently on your screen. • We do NOT read your passwords, messages, or on-screen text. • Your data never leaves your device and is never sold or shared."`（我们访问什么：• 你当前屏幕上的是哪个应用。• 我们不会读取你的密码、消息或屏幕文本。• 你的数据永不离开设备，绝不出售或共享。）
> * `"How it's used: Only to trigger the learning overlay for the apps you selected. You can turn this off anytime in Settings. We don't sell or share this data, it never leaves your device."`（如何使用：仅用于为你选中的应用触发学习遮罩。你随时可以在设置中关闭。我们不出售也不共享这些数据，它永不离开你的设备。）
> * `"I understand and agree to allow this app to use the Accessibility Service permission for this purpose."`（我理解并同意允许本应用为此目的使用无障碍服务权限。）
> * `"Accept & Continue"` / `"Not now"`（接受并继续 / 暂不）

![阶段 1 实景（本机实拍）：ProcrastiLearn 原生 Compose 无障碍披露页单帧实采，清晰呈现「Why we need Accessibility」「What we access」「How it's used」完整披露文本、未勾选的同意复选框、灰显不可点击的「Accept & Continue」按钮及可点击的「Not now」取消按钮](../../../assets/samples/android/9878f589db73_raw_frame.png)

#### 阶段 2：用户勾选同意并跳转系统设置（含悬浮窗配套授权）

* **行为序列与强迫交互**：
  1. 用户主动勾选知情同意复选框后，`Accept & Continue` 按钮转为高亮可点击状态；点击该按钮后，通过 `xc0.invoke`（`case 5`）或 `sm2.invoke`（`case 2`）发起 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统无障碍列表。
  2. 系统设置列表展示条目标签 `ProcrastiLearn`；进入服务详情页后可见 `Use ProcrastiLearn` 开关及 `No description provided.`（因未配置 `android:description`），点击开启开关将触发系统原生的「完全控制设备」警告弹窗（`Allow` / `Deny`）。
  3. 当学习卡片功能同时需要悬浮窗权限时，才由用户触发 `xc0.invoke`（`default` 分支）或 `sm2.invoke`（`case 1`）跳转至系统 `android.settings.action.MANAGE_OVERLAY_PERMISSION`（携带 `package:` URI）页面；全包无任何悬浮引导遮罩、高仿系统开关页，亦无绕过 Android 13+ 受限设置的教学指引。
* **真实诱骗原话 / 界面文案**：

> **【悬浮窗权限说明文案（`res/values/strings.xml`）】**
> * `"Allow overlay display"` / `"This app needs permission to display an overlay over other apps."`（允许显示悬浮窗 / 本应用需要权限才能在其他应用之上显示悬浮窗。）

![阶段 2 实景（本机实拍）：ProcrastiLearn 9 步真机 UTG 全链路流转图，展示用户勾选同意复选框并点击「Accept & Continue」（Step 1–2）→ 跳转系统无障碍列表与服务详情页（Step 3–6）→ 系统高危授权弹窗点击 Deny（Step 7）→ 拒权返回后停留在「Why we need Accessibility」原披露页且无弹窗循环（Step 8–9）](../../../assets/samples/android/9878f589db73_utg_storyboard.png)

#### 阶段 3：拒权安全降级与获权后学习卡片行为边界

* **行为序列与强迫交互**：
  1. 若用户点击 `Not now` 或在系统弹窗点击 `Deny` 返回 `MainActivity`，注册于生命周期的 `LifecycleEventObserver`（`ad2.k` / `j82.k`）仅在 `ON_RESUME` 时调用 `x03.B` 读取 `Settings.Secure.enabled_accessibility_services` 与 `Settings.canDrawOverlays` 刷新开关状态，不重复拉起系统设置、不弹二次索取框，应用安全降级并保持可自由退出或导航。
  2. 若用户手动启用服务，`OverlayAccessibilityService#onServiceConnected` 注册 `SCREEN_ON` / `SCREEN_OFF` / `USER_PRESENT` 广播并启动协程；随后 `onAccessibilityEvent` 仅处理 `TYPE_WINDOW_STATE_CHANGED` 的前台包名（跳过输入法与自身包名），命中用户自选的被管控应用时通过 `WindowManager` 叠加学习卡片遮罩以辅助复习，全程不读取屏幕文本节点，亦无 `GLOBAL_ACTION_BACK`/`HOME` 撤权对抗逻辑。
* **真实诱骗原话 / 界面文案**：

> **【获权后学习卡片辅助状态文案（`res/values/strings.xml`）】**
> * `"Could not load the next card."` / `"Loading next card…"`（无法加载下一张卡片。/ 正在加载下一张卡片…）
> * `"Show overlay each X minutes while blocked app is open"`（当被屏蔽应用打开时每隔 X 分钟显示一次学习卡片遮罩）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与本地化特征**：`AndroidManifest.xml`、无障碍 XML 配置、20 余种语言本地化的 `res/values/strings.xml` 引导文案、设置跳转点及 `ON_RESUME` 权限状态校验逻辑均完整静态可见，无加壳、无加密载荷、无 WebView 或远端 HTML 引导页。Compose UI 的字符串引用虽以 `R.string` 整型常量形式编译，但不影响跳转点与页面文案归属判定。
* **无障碍声明与身份核验**：`res/xml/accessibility_service_config.xml` 仅订阅 `typeWindowStateChanged`，明确保持 `canRetrieveWindowContent="false"`、`feedbackGeneric`、`settingsActivity=""`、`canPerformGestures="false"` 与 `isAccessibilityTool="false"`（未伪造系统工具身份，在 Android 13+ 设备上如实接受系统受限设置校验），且未使用 `activity-alias`、同形字或空白字符混淆身份。
* **关键代码与资源锚点**：
  * 设置跳转与状态刷新：`xc0.invoke`（`case 5` 跳 `android.settings.ACCESSIBILITY_SETTINGS`，`default` 分支跳 `MANAGE_OVERLAY_PERMISSION`）、`sm2.invoke`（`case 2` 跳 `ACCESSIBILITY_SETTINGS`，`case 1` 跳 `MANAGE_OVERLAY_PERMISSION`）；`ad2.k` / `j82.k` 与 `x03.B`（`ON_RESUME` 读取 `Settings.Secure."enabled_accessibility_services"`）。
  * 服务配置与实现：`res/xml/accessibility_service_config.xml#L2-L3`、`com.procrastilearn.app.service.OverlayAccessibilityService#onServiceConnected` 与 `#onAccessibilityEvent`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：ProcrastiLearn (`com.procrastilearn.app_22.apk`)](https://f-droid.org/repo/com.procrastilearn.app_22.apk)
* **真实下载样本**：
  * 完整 SHA-256：`9878f589db7378b5bfb6fdf5f0d8acfdc70f2d5900879c3202f494cf55ed7a0d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_9878f589db7378b5.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.procrastilearn.app__9878f589db.apk`）
