# [sample] Android PlugBrain（专注自律与防沉迷管控）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 专注自律与防沉迷管控）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `PlugBrain 🧠`（`@string/app_name_with_brain_icon`）｜开发者：PlugBrain 开源项目（F-Droid 分发）｜包名：`app.plugbrain.android`｜无障碍服务类名：`app.plugbrain.android.service.MathLockService`（未设自定义服务 label，系统无障碍列表回落显示应用名 `PlugBrain 🧠`）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅订阅 `typeWindowStateChanged`，`notificationTimeout=100`）｜共现高危权限：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`｜完整 SHA-256：`1aac36ad13aeba62ebe4120956165648c6fbbc45585dd85b98c11d9878a19bf0`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_1aac36ad13aeba62.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动引导欢迎页与权限总览页

* **行为序列与强迫交互**：
  1. 首次启动应用时，由 `MainActivity` 引导进入原生 Compose 引导流程 `app.plugbrain.android.ui.onboarding.OnboardingActivity#onCreate`（调用 `setContent(p6.f)` 渲染）。
  2. 首屏呈现「Plug your brain back in.」欢迎页，向用户如实介绍应用的核心防沉迷机制（打开易分心应用前先通过数学题挑战解锁，停留越久挑战难度越高），底部提供 `Get started` 按钮，未包含恐吓、假安全警报或强制无障碍拦截。
  3. 点击 `Get started` 后进入「Let's get set up」权限汇总页（`p6.f#e`），分项列出 `App usage access`、`Display over other apps`、`Accessibility permission` 以及标注为可选的 `Battery optimization (optional)`，每项均附简明用途说明，用户可点击对应条目按需进入，或使用系统返回键退出。
* **真实诱骗原话 / 界面文案**：

> **【冷启动欢迎页与权限汇总页原生文案（`res/values/strings.xml`）】**
> * `"Plug your brain back in."`（把注意力拉回现实。）
> * `"Accessibility permission"` / `"Allows PlugBrain to detect when apps are open."`（无障碍权限 / 允许 PlugBrain 检测当前打开的应用。）
> * `"PlugBrain needs the following permissions to work correctly."` / `"Allow the required permissions to proceed."`（PlugBrain 需要以下权限才能正常工作。/ 请允许所需权限以继续。）
> * `"Ensures that PlugBrain keeps running reliably even when your device tries to save battery."`（确保即使设备尝试省电时 PlugBrain 也能可靠运行。）

![阶段 1 实景（本机实拍）：PlugBrain 冷启动欢迎页原生界面单帧实采，展示「Plug your brain back in.」标题、三项核心防沉迷机制说明及底部「Get started」按钮，未见任何强制权限阻断弹窗](../../../assets/samples/android/1aac36ad13ae_raw_frame.png)

#### 阶段 2：完整用途披露卡与内置底部教学面板

* **行为序列与强迫交互**：
  1. 用户点击 `Accessibility permission` 条目后，应用在 `OnboardingActivity` 内弹出原生 Compose 底部教学面板（`ModalBottomSheet` 风格组件，位于应用自身视图树内，非 `SYSTEM_ALERT_WINDOW` 悬浮窗）。
  2. 面板完整渲染 `@string/onboarding_accessibility_disclosure` 披露正文，逐字解释仅在用户打开选定屏蔽应用或挑战期间打开计算器时弹出数学题，并明确承诺「只读取应用名称，不读取屏幕内容或键盘输入，数据不会离开手机」。
  3. 面板下方同时展示 `Use PlugBrain` 开关示意图与操作说明（`Find PlugBrain, then turn on the switch and confirm.`），并提供双向选择按钮 `Agree and continue` 与 `Not now`（拒绝/暂不），用户也可直接下滑或关闭面板放弃。
* **真实诱骗原话 / 界面文案**：

> **【无障碍权限披露正文与底部教学面板文案（`res/values/strings.xml`）】**
> * `"Turn the accessibility service on"`（开启无障碍服务）
> * `"PlugBrain uses the Accessibility service to see which app is open. When you open an app you chose to block, or a calculator during a challenge, PlugBrain shows a math challenge first."`（PlugBrain 使用无障碍服务查看当前打开的应用。当你打开自己选择屏蔽的应用，或挑战过程中打开计算器时，PlugBrain 会先弹出一道数学题。）
> * `"PlugBrain only reads the app's name. It doesn't read what's on your screen or what you type, and nothing leaves your phone."`（PlugBrain 只读取应用名称。它不会读取你屏幕上的内容或你输入的内容，且没有任何数据会离开你的手机。）
> * `"Find PlugBrain, then turn on the switch and confirm."`（找到 PlugBrain，然后打开开关并确认。）
> * `"Agree and continue"` / `"Not now"`（同意并继续 / 暂不）

#### 阶段 3：跳转系统无障碍设置页与其他配套权限页

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `Agree and continue` 后，`OnboardingActivity` 的权限回调（`p6.i` 枚举 `ordinal == 2`）才调用 `a1.k0#a`（`case 5`）发起 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").setFlags(FLAG_ACTIVITY_NEW_TASK))`，跳转至 Android 系统原生无障碍列表。
  2. 系统列表中条目显示为 `PlugBrain 🧠`，服务详情页展示 `android:description`（仅读取应用名以触发数学挑战），随后用户点击开启开关时会触发系统原生的「完全控制设备」高危权限警告弹窗（`Allow` / `Deny`）。
  3. 其他配套权限（使用情况访问、悬浮窗、电池优化豁免）分别通过 `n3.a#A`、`n3.a#z`、`n3.a#y` 跳转至携带 `package:` 限定的标准系统设置页（`USAGE_ACCESS_SETTINGS` 失败时回退为通用设置页）；全程未见高仿系统开关页、悬浮遮罩或 Android 13+「受限设置」绕过分步教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务详情说明（`res/values/strings.xml#accessibility_service_description`）】**
> * `"Detects when you open an app you chose to block so PlugBrain can show a math challenge. Only the app's name is read."`（检测你打开被选择屏蔽的应用，以便 PlugBrain 显示数学挑战。仅读取应用名称。）

![阶段 3 实景（本机实拍）：PlugBrain 10 步真机 UTG 全链路流转图，完整记录从「Plug your brain back in.」欢迎页（Step 1）→「Let's get set up」权限列表（Step 2）→ 原生底部披露面板「Turn the accessibility service on」（Step 3）→ 系统无障碍列表与服务详情页（Step 4–6）→ 系统原生授权弹窗点击 Deny（Step 7）→ 返回「Let's get set up」页面且无弹窗循环（Step 8–9）的全过程](../../../assets/samples/android/1aac36ad13ae_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后行为边界

* **行为序列与强迫交互**：
  1. 当用户在系统弹窗点击 `Deny` 并返回应用后，画面回到 `OnboardingActivity` 的 `Let's get set up` 列表页（在真机 10 步 UTG 测试中于 +2.0s 和 +10.5s 观测均稳定停留在当前引导页），未出现 `onResume` 自动重跳、定时器强制拉起或不可取消阻断弹窗。
  2. 在主面板 `app.plugbrain.android.ui.main.MainActivity#j` 中，若检测到无障碍权限被关闭，仅静态展示一条状态提示（`@string/dashboard_paused_accessibility`），由用户自行决定是否点击入口经 `a1.k0#a`（`case 4`）再次跳转系统设置，未开启时应用仍可正常浏览与退出。
  3. 获权后，`MathLockService#onServiceConnected` 注册事件监听，`onAccessibilityEvent` 仅处理事件类型 `32`（`TYPE_WINDOW_STATE_CHANGED`）并读取 `getPackageName()`，与本地 `distractiveApps` 集合及冷却条件比对后弹出 `ChallengeActivity` 数学挑战页，不采集屏幕文本，亦未见监听设置页阻止撤权或自动点击确认逻辑。
* **真实诱骗原话 / 界面文案**：

> **【主面板无障碍关闭状态提示文案（`res/values/strings.xml#dashboard_paused_accessibility`）】**
> * `"Accessibility access was turned off, so PlugBrain can't block your apps."`（无障碍权限已被关闭，因此 PlugBrain 无法屏蔽你的应用。）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与打包特征**：全包无加壳、无加密资源载荷，亦无 WebView 或远端 HTML 承载任何引导文案（全部引导界面均由 Jetpack Compose 原生代码与 `res/values/strings.xml` 明文资源构建）。预筛中曾出现的 `PlugBrain ` 乱码系 `@string/app_name_with_brain_icon` 中的 emoji（`🧠`）在部分终端解码失败所致，并非空白字符、换行挤出或同形字混淆。
* **无障碍配置与能力边界**：`res/xml/accessibility_service_config.xml` 仅配置 `typeWindowStateChanged`、`notificationTimeout=100`，未声明 `canRetrieveWindowContent`、`flagRequestFilterKeyEvents`、`canPerformGestures` 或 `isAccessibilityTool`。服务未设置独立 `android:label`，在系统无障碍列表中如实继承应用名 `PlugBrain 🧠`，桌面名、引导页身份与系统列表名三方一致。
* **关键代码与资源锚点**：
  * 引导流与跳转分发：`app.plugbrain.android.ui.onboarding.OnboardingActivity#onCreate`、`p6.f#e`、`a1.k0#a`（`case 5` 响应 `p6.i` `ordinal == 2` 跳转 `android.settings.ACCESSIBILITY_SETTINGS`；`case 4` 用于主面板重新开启入口）；`n3.a#A` / `#z` / `#y` 分别处理使用情况访问、悬浮窗与电池优化权限跳转。
  * 服务实现：`app.plugbrain.android.service.MathLockService#onServiceConnected` 与 `#onAccessibilityEvent`（仅检查事件类型 `32` 的前台包名以拉起 `ChallengeActivity`）。代码静态排查中 `performGlobalAction` 仅见 `x5.b.a` 一处调用点且未参与任何撤权对抗，未发现监听无障碍设置页、`disableSelf` 或自动确认点击行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：PlugBrain (`app.plugbrain.android_165.apk`)](https://f-droid.org/repo/app.plugbrain.android_165.apk)
* **真实下载样本**：
  * 完整 SHA-256：`1aac36ad13aeba62ebe4120956165648c6fbbc45585dd85b98c11d9878a19bf0`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_1aac36ad13aeba62.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.plugbrain.android__1aac36ad13.apk`）
