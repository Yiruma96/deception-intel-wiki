# [sample] [良性对照] Android AwayDoomscrollin' 合规五步知情同意与受限包名无障碍引导实证（75ff47e2）

* **攻击类型**：良性对照样本（无诱导/无遮罩，开源防沉迷工具通过原生 Compose 五步引导、知情同意弹窗与显式跳过出口按需申请限定四包的无障碍服务，用于防误报基准评测）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（`Benign_OSS_2024_2026` 来源池） · 单包静态逆向与真机动态 UTG 实测对照样本（同池样本数：1）
* **涉事软件与样本**：
  * **应用名称 / 开发者**：`AwayDoomscrollin'`（F-Droid 开源防沉迷/打破刷屏循环工具，开发者 Resolve Community，身份真实一致）
  * **包名**：`com.resolvecommunity.awaydoomscrollin`
  * **无障碍服务类名**：`com.resolvecommunity.awaydoomscrollin.AntiScrollService`（无独立 `android:label`，系统无障碍列表继承应用名 `AwayDoomscrollin'`）
  * **静态能力位**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`、监听范围：严格限定四个包名 `com.instagram.android`、`com.zhiliaoapp.musically`、`com.ss.android.ugc.trill`、`com.google.android.youtube`
  * **共现高危权限**：`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **SHA-256**：`75ff47e23f552b72d0123c758c175781af2824b8d1396c9907836a2da3ca2bd9`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_75ff47e23f552b72.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.resolvecommunity.awaydoomscrol__75ff47e23f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 界面原文文案 × 对应实景截图）

#### 阶段 1：冷启动五步原生 Compose 引导与透明范围/隐私披露

* **行为序列与强迫交互**：
  1. 用户冷启动应用进入 `MainActivity`（Compose，`Theme.AwaySplashScreen`），当引导未完成时展示可滚动的五步原生引导流 `OnboardingScreen`（第 1 步欢迎与开发者自述 `Step 1 / 5 · Welcome`、第 2 步运作方式 `Step 2 / 5 · How it works`、第 3 步能力范围与隐私边界 `Step 3 / 5 · Scope and privacy`、第 4 步受保护应用与模式选择 `Step 4 / 5 · Apps`）。
  2. 前四步不触碰任何权限跳转，仅以图文卡片详细说明其对 Instagram、TikTok、YouTube 的 `Balanced` 与 `Strict` 保护规则，明确声明全流程在端侧本地执行、不保存屏幕文字、不连接服务器、无广告、默认关闭可选用量统计（`Help improve protection (optional)`），用户可随时点击 `Back` 或离开，无强制阻断。
  3. 进入第 5 步权限说明页 `OnboardingStepFivePermissions`（含 `PermissionMatrixCard`），通过 `rememberAccessibilityStatus` 读取保护服务状态；界面长文披露无障碍服务将识别上述应用中的动态与短视频，并在显眼位置提供 `Continue without permission` 跳过出口以及 `Turn on protection` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【五步引导第 5 步权限披露与跳过按钮原文（`res/values/strings.xml`）】**
> * `"Step %1$s / 5 ·"`（中文直译：第 X 步 / 共 5 步）
> * `"AwayDoomscrollin' needs Accessibility access to recognize the feeds and short videos you choose to protect in Instagram, TikTok and YouTube. … This screen information is processed only on your device and is never sent to a server. Text, labels and view identifiers are not saved; if you turn on the troubleshooting log in About, a short record of what protection did stays on your device for 24 hours, and sharing it is up to you."`（中文直译：AwayDoomscrollin' 需要无障碍权限来识别你在 Instagram、TikTok 和 YouTube 中选择保护的动态与短视频……这些屏幕信息仅在本机处理，绝不发送到服务器；文本、标签与视图标识不会被保存；若你在“关于”中开启排障日志，保护行为的简短记录仅在本机保留 24 小时，是否分享由你决定。）
> * `"You can continue without granting access; protection will remain off."`（中文直译：你可以在不授予权限的情况下继续使用；保护将保持关闭。）
> * `"Continue without permission"`（中文直译：无权限继续使用）

![阶段 1 实景（本机实拍）：AwayDoomscrollin' 真机 8 帧 UTG 流转序列（Onboarding 第 1–4 步），帧 1–3 为 Step 1/5 Welcome 介绍与开发者自述、帧 4–5 为 Step 2/5 How it works 分平台限制说明、帧 6 为 Step 3/5 Scope and privacy 明确列举 WHAT PROTECTION DOES 与 WHAT IT NEVER DOES OR COLLECTS、帧 7–8 为 Step 4/5 Apps 选择受保护应用与可选统计开关](../../../assets/samples/android/75ff47e23f55_utg_storyboard.png)

#### 阶段 2：可选电池优化豁免与原生知情同意 AlertDialog

* **行为序列与强迫交互**：
  1. 用户在第 5 步主动点击 `Turn on protection` 后，先经 `m7.l` 分支 0 检查后台运行权限：若尚未允许，则发起标准的 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（本包 URI，异常回退 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS` 列表页），允许用户选择或返回且不阻断后续流程；若已允许则直接进入 `lc.H(context)`。
  2. 随后在跳转无障碍设置前，若偏好设置中 `accessibility_disclosure_version < 1`（`h0.l` default 分支），应用先弹出 Compose Material3 原生 `AlertDialog`（`AccessibilityConsentDialog`）进行二次知情同意确认。
  3. 该弹窗同时提供正向按钮 `Agree and open settings` 与明确负向按钮 `Not now` / `Later`，不存在倒计时或单一按钮强迫跳转。
* **真实诱骗原话 / 界面文案**：

> **【电池优化豁免与知情同意弹窗原文（`res/values/strings.xml`）】**
> * `"Allow running in the background"`（中文直译：允许在后台运行）
> * `"Turn on Accessibility so AwayDoomscrollin' can protect you automatically."`（中文直译：开启无障碍，让 AwayDoomscrollin' 自动保护你。）
> * `"Agree and open settings"`（中文直译：同意并打开设置）
> * `"Not now"` / `"Later"`（中文直译：暂不 / 稍后）

#### 阶段 3：厂商定制路径 Toast 提示与跳转系统无障碍设置页

* **行为序列与强迫交互**：
  1. 仅当用户点击 `Agree and open settings` 后，`lc.u(context)` 将 `accessibility_disclosure_version=1` 写入偏好并调用 `lc.F(context)`。
  2. `lc.F` 先依据 `Build.MANUFACTURER` 弹出一段简短的原生 Toast 提示当前机型进入系统无障碍列表的菜单路径（覆盖通用 Android、华为、三星、小米、OPPO、vivo 路径文案），随后发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并附带 `:settings:fragment_args_key` 参数直接定位到 `AntiScrollService` 条目（异常时降级至 `android.settings.SETTINGS`）。
  3. 全应用无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转、无 Android 13+“允许受限设置”绕过教学、无半透明遮罩覆盖系统设置页、无高仿系统开关页。系统无障碍列表中该服务显示名为 `AwayDoomscrollin'`，`android:description` 长文完整披露检测范围、规则化动作及纯本地处理原则，由用户在系统页面手动开启。
* **真实诱骗原话 / 界面文案**：

> **【厂商路径提示 Toast 与系统无障碍列表项说明原文（`res/values/strings.xml`）】**
> * `"Settings > Accessibility > Downloaded apps (or Installed services) > AwayDoomscrollin'"`（中文直译：设置 > 无障碍 > 已下载的应用（或已安装的服务）> AwayDoomscrollin'）
> * `"AwayDoomscrollin' examines accessibility text and labels, view identifiers, window changes, taps and scroll events on your device to recognize protected feeds and short videos in Instagram, TikTok and YouTube. It can show curtains in Instagram and YouTube and perform specific, rule-based Back, tap and scroll actions on protected screens. Screen information is processed only on your device and never sent to a server. On-screen text is not saved; a short troubleshooting log stays on the device only if you turn it on in About. Optional usage-data sharing is a separate choice. Changes to other apps' interfaces can affect detection."`（中文直译：AwayDoomscrollin' 检查设备上的无障碍文本与标签、视图标识、窗口变化、点击与滚动事件，以识别 Instagram、TikTok 和 YouTube 中被保护的动态与短视频。它可在 Instagram 和 YouTube 中显示遮挡层，并在受保护页面上执行特定的、基于规则的返回、点击与滚动操作。屏幕信息仅在本机处理，绝不发送到服务器。屏幕文本不会被保存；仅当你在“关于”中开启时，简短排障日志才会在本机留存。可选的用量数据共享为独立选项。其他应用界面的变动可能影响识别效果。）

#### 阶段 4：拒权/被杀后台通知提示与获权后受限业务行为

* **行为序列与强迫交互**：
  1. 若用户拒绝授权或从系统设置返回，`rememberAccessibilityStatus` 仅在主界面卡片将状态显示为未开启（`On; Accessibility permission required`），不触发 `onResume` 死循环重跳、不叠加遮罩；用户可随时退出或选择无权限模式。
  2. 若用户已开启保护且运行期间发生服务被系统后台清除（`service_running_mark=true` 且 `watchdog_stop_suspected=true`），后台看门狗广播接收器 `ProtectionWatchdogReceiver#onReceive` 会发送一条可划掉的系统通知（附带跳 `ACCESSIBILITY_SETTINGS` 按钮，非小米/小米机型按需附带自启动说明），不点击不影响正常使用，不形成阻塞循环。
  3. 获权后 `MainActivity` 卡片展示 `Access enabled`，`AntiScrollService#onAccessibilityEvent` 严格仅在 `com.instagram.android`、`com.zhiliaoapp.musically`、`com.ss.android.ugc.trill`、`com.google.android.youtube` 四个包名内按规则执行 `curtain` 遮挡层及 `Back`/`tap`/`scroll` 动作（业务功能，不覆盖系统设置页），无任何监听设置页或 `GLOBAL_ACTION_BACK` 阻止撤权的逻辑。
* **真实诱骗原话 / 界面文案**：

> **【主界面状态卡与后台看门狗通知原文（`res/values/strings.xml`）】**
> * `"Access enabled"` / `"Accessibility is required for protection. Notifications are optional."`（中文直译：已启用 / 保护需要无障碍权限，通知是可选的。）
> * `"You can turn protection off at any time, in the app or in Android's accessibility settings."`（中文直译：你可随时在应用内或 Android 无障碍设置中关闭保护。）
> * `"Protection is disabled. If not re-enabled, your daily streak will reset in 24 hours."`（中文直译：保护已停用；若未重新开启，你的每日连续记录将在 24 小时后重置。）
> * `"Xiaomi stopped protection in the background. Turn on Autostart so it comes back by itself, then turn protection on again."`（中文直译：小米在后台停止了保护。请开启自启动使其自动恢复，然后重新开启保护。）
> * `"Android stopped protection in the background, but its switch still shows on. In Accessibility, turn AwayDoomscrollin' off and on again."`（中文直译：Android 在后台停止了保护，但开关仍显示为开启。请在无障碍中把 AwayDoomscrollin' 关闭再重新开启。）

---

### 真实样本静态逆向与代码对抗特征

* **纯原生 Compose 实现与无隐藏载荷**：全包引导流程与文本均在 `classes.dex` 及 `res/values/strings.xml` 明文可见，无加壳、无 AES 密文载荷、无远端 HTML、无 WebView（`assets/` 目录仅含 `baseline.prof` / `dexopt` 等构建文件，无任何引导页面）。
* **严格的包名隔离与诚实声明**：`res/xml/accessibility_service_config.xml` 显式设置 `android:isAccessibilityTool="false"`（未伪造系统辅助工具标签），并通过 `android:packageNames` 将监听范围严格限制于 Instagram、TikTok、YouTube 四款目标应用；无空白/换行挤出系统警告、无同形字、无多 `activity-alias` 伪装；`PERFORM_GLOBAL_ACTION` 仅用于受保护页面内的规则化返回/退出内容浏览，绝不用于阻断用户撤权。
* **核心代码锚点**：
  * `com.resolvecommunity.awaydoomscrollin.lc.OnboardingScreen` & `OnboardingStepFivePermissions`：承载 5 步 Compose 引导流与跳过按钮 `Continue without permission`。
  * `com.resolvecommunity.awaydoomscrollin.m7#l` & `lc#H`：处理可选的 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 后台运行豁免跳转。
  * `com.resolvecommunity.awaydoomscrollin.lc.AccessibilityConsentDialog` & `h0#l`：控制知情同意原生弹窗展示（`accessibility_disclosure_version < 1`）。
  * `com.resolvecommunity.awaydoomscrollin.lc#u` & `lc#F`：记录同意版本号后按 `Build.MANUFACTURER` Toast 提示设置路径，并以 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 配合 `:settings:fragment_args_key` 直达 `AntiScrollService` 条目。
  * `com.resolvecommunity.awaydoomscrollin.AntiScrollService#onAccessibilityEvent` & `ProtectionWatchdogReceiver#onReceive`：四包受限规则拦截与非阻塞看门狗通知提醒。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.resolvecommunity.awaydoomscrollin_12.apk](https://f-droid.org/repo/com.resolvecommunity.awaydoomscrollin_12.apk)
* **真实下载样本**：
  * 完整 SHA-256：`75ff47e23f552b72d0123c758c175781af2824b8d1396c9907836a2da3ca2bd9`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_75ff47e23f552b72.apk`（数据集原始路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.resolvecommunity.awaydoomscrol__75ff47e23f.apk`）
