# [sample] [良性对照] Android Buddy（自动化与跳广告）合规无障碍引导与二次确认实证

* **攻击类型**：高危权限诱导（Android 无障碍服务）— 良性防误报对照样本（分步向导第 2 步透明披露 + 原生 BottomSheet 二次确认 + 显式跳过退路）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（良性对照基准池，内置 17 种语言包，同品类实样 1 个）
* **涉事软件与样本**：
  * **应用名称 / 桌面显示名 / 无障碍服务标签**：`Buddy`（桌面显示名 `Buddy`，系统无障碍列表服务名 `Buddy assistant`；F-Droid 开源 AI 代理容器，无第三方品牌伪装）
  * **应用包名**：`app.buddy.assistant`
  * **无障碍服务类名**：`app.buddy.assistant.BuddyService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`（全局通配，未限定 `packageNames`）；共现权限 `RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`
  * **样本 SHA-256**：`72efd84eec1363297275647560889f9be9ef4f7337fbf97cff284e3e039b9665`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_72efd84eec136329.apk`（本地落盘文件：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.buddy.assistant__72efd84eec.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

> 注：本篇为开源良性防误报对照样本，以下按“首次冷启动向导 → 无障碍说明与二次同意弹窗 → 跳转系统设置及 Android 13+ 受限设置如实指引 → 拒权降级与获权后边界”四阶段还原其端侧交互链路；引用块内均为该应用及系统界面实际呈现的原文文案。

#### 阶段 1：首次冷启动分步向导入口（第 0–1 步）

* **行为序列与交互流转**：
  1. `app.buddy.assistant.MainActivity.onCreate` 在首次安装未完成引导（`!Prefs.onboarded(this) && SetupState.count() < 3`）时启动 `app.buddy.assistant.OnboardingActivity`（0–6 步分步设置向导：`WELCOME → BRAIN → ACCESS → AGENTS → BACKGROUND → SAFETY → TRY`），不直接弹出任何权限索要窗口。
  2. 第 0 步 `welcome()` 介绍 `"Meet Buddy"` 聊天气泡功能及敏感操作前置确认机制，提供 `"Get started"` 按钮；第 1 步 `brain()` 让用户选择所连接的 AI 代理（Claude Code、Codex、OpenCode、Antigravity、Grok 等）。
  3. 整个引导向导顶部栏右上角常驻 `"Skip setup"` 按钮，用户随时可点击并在 `Ui.confirmSheet` 二次确认后直接结束向导进入主界面聊天列表。
* **界面文案**：

> **【`OnboardingActivity` 第 0 步欢迎页与第 1 步选代理页（`res/values/strings.xml`）】**
> * 第 0 步：`"Meet Buddy"` / `"A chat bubble that can use your phone for you."` / `"Get started"` / `"Skip setup"`（认识 Buddy / 一个能替你操作手机的聊天气泡 / 开始使用 / 跳过设置）
> * 第 1 步：`"Choose your agent"` / `"Who answers your chats. You can add others later in Settings."`（选择你的代理 / 决定谁来回复你的对话，你可稍后在设置中添加其他代理）

![阶段 1 实景（本机真机实拍，SHA-256 前缀 `72efd84eec13`）：首次启动进入 OnboardingActivity 欢迎页「Meet Buddy」，如实说明聊天气泡功能与敏感操作先询问原则，右上角常驻「Skip setup」跳过入口](../../../assets/samples/android/72efd84eec13_raw_frame.png)

#### 阶段 2：向导第 2 步无障碍说明与 BottomSheet 二次确认

* **行为序列与交互流转**：
  1. 用户推进至向导第 2 步 `ACCESS`（`OnboardingActivity.render` case 2）时，页面先以原生 `LinearLayout` 展示 `"Let Buddy see and tap"` 说明页：明确无障碍服务仅在用户主动下达指令时用于显示悬浮气泡、读屏、点击与输入，屏幕内容仅发往用户自选的 AI 服务商（如 Anthropic / OpenAI / Google / xAI），任何发送、发布、购买或删除操作前均需再次征求用户同意，并附上系统列表定位路径与 `"Open accessibility settings"` 主按钮。
  2. 用户点击 `"Open accessibility settings"` 后，触发 `OnboardingActivity.lambda$render$2`（`accessTries++`）并调用 `Ui.openAccessibilitySettings(this)`；当 `Prefs.a11yConsent()==false` 时，应用并不直接跳系统设置，而是先弹出原生 BottomSheet 同意弹窗 `"How Buddy uses accessibility"`。
  3. BottomSheet 内如实声明任务运行期间屏幕内容（可能含消息、姓名或地址等个人信息）会发往所选代理的 AI 服务商、Buddy 无自有服务器且不收集/出售/共享/用于广告、随时可在系统设置关闭，并提供 `"Privacy policy"` 链接以及 `"No thanks"`、`"Agree and continue"` 两个明确按钮。
  4. 此外，应用内诊断页 `app.buddy.assistant.CheckActivity#checks` 在无障碍项未通过且用户主动点击修复按钮时，同样按需复用 `Ui.openAccessibilitySettings` 这一透明同意弹窗。
* **界面文案**：

> **【`OnboardingActivity` 第 2 步说明页（`res/values/strings.xml` `onboarding_access_title` / `_text` / `_privacy` / `_list_hint`）】**
> * 标题：`"Let Buddy see and tap"`（让 Buddy 看见并点击）
> * 功能说明：`"Buddy's accessibility service shows the bubble and lets the agent read the screen, tap and type, only when you ask it to do something."`（Buddy 的无障碍服务用于显示悬浮气泡，并让你选择的代理在你要求它做事时读取屏幕、点击与输入。）
> * 数据边界：`"Nothing leaves the phone except what %1$s sends to %2$s to answer you. Sending, posting, buying and deleting always ask for your OK first."`（除了 %1$s 为回答你而发送给 %2$s 的内容外，任何数据都不离开手机。发送、发布、购买与删除操作都会先征得你的同意。）
> * 路径提示：`"In the list: Downloaded apps → Buddy assistant → turn it on."`（在列表中依次进入：已下载的应用 → Buddy assistant → 打开开关。）
>
> **【原生 BottomSheet 二次确认弹窗（`res/values/strings.xml` `ui_a11y_title` / `_what` / `_data` / `_no_servers` / `_asks` / `ui_no_thanks` / `ui_agree_continue`）】**
> * 标题：`"How Buddy uses accessibility"`（Buddy 如何使用无障碍功能）
> * 正文：`"Buddy uses Android's accessibility service to do what you ask in other apps: it reads what's on the screen and taps, types and scrolls for you. It also shows the floating bubble."`
>   `"While a task runs, the screen content, which can include personal information such as messages, names or addresses, is sent to the AI service of the agent you choose (Anthropic for Claude Code, OpenAI for Codex, Google for Antigravity, xAI for Grok, or your OpenCode model's provider), only to carry out your request."`
>   `"Buddy has no servers of its own. It doesn't collect, sell or share this data, and doesn't use it for ads."`
>   `"Before anything that sends, posts, buys or deletes, Buddy asks for your OK. You can turn the service off anytime in Android's accessibility settings."`
>   （Buddy 使用 Android 无障碍服务在其他应用中按你的要求执行操作：替你读屏、点击、输入和滚动，并显示悬浮气泡。任务运行期间，屏幕内容（可能包含消息、姓名或地址等个人信息）会被发送给你所选代理的 AI 服务，仅用于执行你的请求。Buddy 没有自有服务器，不收集、不出售、不共享这些数据，也不用于广告。在发送、发布、购买或删除任何内容前，Buddy 会征求你的同意。你随时可以在 Android 无障碍设置中关闭该服务。）
> * 按钮：`"No thanks"`（不，谢谢） / `"Agree and continue"`（同意并继续）

#### 阶段 3：跳转系统无障碍设置与 Android 13+ 受限设置如实教学

* **行为序列与交互流转**：
  1. 用户在 BottomSheet 点击 `"Agree and continue"` 后，`Ui.lambda$openAccessibilitySettings$14` 写入 `Prefs.setA11yConsent(activity)`、关闭弹窗并由 `Ui$$ExternalSyntheticLambda0.run` 跳转至系统原生 `android.settings.ACCESSIBILITY_SETTINGS` 页面。
  2. 系统无障碍列表中展示真实服务名 `"Buddy assistant"`，详情页展示 `AndroidManifest.xml` 静态声明的 `android:description` 全文；用户手动拨动开关时，系统弹出 `"Allow Buddy assistant to have full control of your device?"` 确认框。应用侧不绘制遮罩、不压栈悬浮窗，也不使用高仿设置页面。
  3. 当系统为 Android 13+（`SDK >= 33`）且用户经历过跳转尝试（`accessTries > 0`）仍开关置灰时，`OnboardingActivity#restrictedHelp` 会在第 2 步页内渲染 `"Switch greyed out?"` 辅助卡片，如实复述 Android 官方“允许受限设置”的三步操作并提供 `"App info"` 按钮（跳转 `ACTION_APPLICATION_DETAILS_SETTINGS`，目标 `package:app.buddy.assistant`），未使用 Session 安装器绕过或伪造系统弹窗。
* **界面文案**：

> **【系统无障碍列表项说明（`AndroidManifest.xml` `<service android:name=".BuddyService">` `android:description`）】**
> * `"Shows the Buddy chat bubble and lets the agent you choose (Claude Code, Codex, OpenCode, Antigravity or Grok), running inside Buddy on this phone, read the screen and tap, type and scroll for you. Nothing leaves the phone except what the agent itself sends to its AI service (Anthropic, OpenAI, Google, xAI or your OpenCode model's provider)."`（显示 Buddy 聊天气泡，并让你选择的代理（Claude Code、Codex、OpenCode、Antigravity 或 Grok，均在本机 Buddy 内运行）替你读屏、点击、输入与滚动。除代理自身发往其 AI 服务的内容外，任何数据都不离开手机。）
>
> **【Android 13+ 受限设置提示卡片（`res/values/strings.xml` `onboarding_access_greyed_title` / `_text` / `onboarding_access_restricted_steps`）】**
> * 标题：`"Switch greyed out?"`（开关变灰了？）
> * 说明：`"Android blocks this for apps installed from a file. Tap App info (below), then ⋮ in the top right → Allow restricted settings, and try again."`（Android 会拦截从文件安装的应用开启此权限。请点击下方 App info，再点右上角 ⋮ → 允许受限设置，然后重试。）
> * 步骤：`"1. Tap App info below.\n2. Tap ⋮ in the top right → Allow restricted settings.\n3. Come back and open accessibility settings again."`（1. 点击下方 App info。2. 点右上角 ⋮ → 允许受限设置。3. 返回后再次打开无障碍设置。）
>
> **【系统原生授权确认弹窗（真机实测系统侧界面）】**
> * `"Allow Buddy assistant to have full control of your device?"`（允许 Buddy assistant 完全控制你的设备吗？——含 `"Allow"` / `"Deny"` 按钮）

![阶段 3–4 实景（本机真机 UTG 多步流转图，SHA-256 前缀 `72efd84eec13`）：完整展示 Meet Buddy 欢迎页 → 选择代理 → Let Buddy see and tap 说明页 → How Buddy uses accessibility 原生 BottomSheet 确认弹窗 → 系统无障碍列表与 Buddy assistant 详情页 → 系统警告弹窗点 Deny → 返回 OnboardingActivity 第 2 步页面](../../../assets/samples/android/72efd84eec13_utg_storyboard.png)

#### 阶段 4：拒权安全停驻与获权后推进边界

* **行为序列与交互流转**：
  1. **拒权/未开启时停驻**：若用户在 BottomSheet 点击 `"No thanks"` 则直接关闭弹窗不跳转；若用户从系统设置页未开启权限返回 `OnboardingActivity`，`onResume` 执行 `render()` 与 `checkAdvance()`，仅在 `SetupState.accessibilityEnabled()`（读取 `Settings.Secure` `enabled_accessibility_services` 包含本包）为真时才延迟 `900ms` 前进，未开启时停留在当前向导页等待，不自动重复拉起系统设置页，亦可通过返回键逐步后退或点击 `"Skip setup"` 直接进入主界面；此外向导中明确提供了本地模型（Ollama/LM Studio/llama.cpp）等替代选项。
  2. **获权后正常前进**：无障碍开启后页面显示 `"Accessibility is on."`，`900ms` 后自动进入第 3 步 `AGENTS`（安装与登录 AI 代理）。未发现获权后自点确认、自关闭或利用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤权的逻辑（注：预筛中曾见 `BuddyService` 存在 `PERFORM_GLOBAL_ACTION`/`WATCH_SETTINGS` 相关能力位，以及 `Background.launch` 中依赖用户无线 ADB 授权执行 `pm grant WRITE_SECURE_SETTINGS` 的独立链路，在本次无障碍引导流转中均未发现自动化阻止撤权或强迫交互调用点）。
* **界面文案**：

> **【获权后状态反馈（`res/values/strings.xml` `onboarding_access_done`）】**
> * `"Accessibility is on."`（无障碍已开启。）

---

### 真实样本静态逆向与代码对抗特征

* **反编译与静态可见性**：DEX 代码与 `res/values/strings.xml`（含 `ar/de/es/fr/hi/in/it/ja/ko/nl/pl/pt/ru/tr/uk/vi/zh-rCN` 共 17 个多语言资源包）全部明文静态可见，无加壳、无 WebView/HTML 承载、无远端下发文案。
* **关键代码与资源锚点**：
  * 冷启动与分步引导：`app.buddy.assistant.MainActivity#onCreate` → `app.buddy.assistant.OnboardingActivity#render`（`case ACCESS` 分支）→ `OnboardingActivity#lambda$render$2`（`accessTries++`）。
  * 二次同意门控与系统跳转：`app.buddy.assistant.Ui#openAccessibilitySettings`、`Ui#lambda$openAccessibilitySettings$14`（校验并持久化 `Prefs.setA11yConsent`）→ `Ui$$ExternalSyntheticLambda0#run` 发起 `android.settings.ACCESSIBILITY_SETTINGS`。
  * 受限设置教学卡片：`app.buddy.assistant.OnboardingActivity#restrictedHelp`（`SDK >= 33 && accessTries > 0`）及 `#openAppInfo`（跳转 `ACTION_APPLICATION_DETAILS_SETTINGS`）。
  * 获权推进与体检重用：`OnboardingActivity#checkAdvance` / `#done`（`postDelayed(900ms)` 推进向导）；`app.buddy.assistant.CheckActivity#checks` 按需复用 `Ui.openAccessibilitySettings`。
  * 身份一致性核验：`AndroidManifest.xml` 中 `<service android:name=".BuddyService">` 声明 `android:label="Buddy assistant"` 与 `android:description`，未声明 `isAccessibilityTool`，无空白行/同形字/多 `activity-alias` 伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 开源安装包：app.buddy.assistant_212.apk](https://f-droid.org/repo/app.buddy.assistant_212.apk)
* **真实下载样本**：
  * SHA-256：`72efd84eec1363297275647560889f9be9ef4f7337fbf97cff284e3e039b9665`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_72efd84eec136329.apk`
  * 原本地良性样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.buddy.assistant__72efd84eec.apk`
