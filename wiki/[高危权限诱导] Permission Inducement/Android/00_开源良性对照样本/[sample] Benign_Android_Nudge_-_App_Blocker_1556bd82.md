# [sample] Android Nudge - App Blocker（专注自律与防沉迷管控）合规无障碍按需引导良性对照样本（1556bd82）

* **攻击类型**：良性对照样本（Benign Control · 专注自律与防沉迷管控类应用，按需申请无障碍权限、无诱骗/无强迫交互）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`Nudge - App Blocker`（Nudge 开源防沉迷/应用拦截工具 · 专注自律与防沉迷管控）
  * **包名**：`dev.astraedus.nudge`
  * **系统无障碍服务名称（`android:label`）**：`Nudge - App Blocker`（服务未单独设置 label，回落至应用名）
  * **无障碍服务类名**：`com.astraedus.nudge.service.NudgeAccessibilityService`
  * **静态能力配置**：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局通配监听（未限定 `packageNames`）
  * **共现权限**：`CAMERA`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`（Manifest 未申请 `INTERNET` 联网权限）
  * **样本 SHA-256**：`1556bd82dd2dc9449524002516b39726c65342249c478c36d82dc74a514676e3`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_1556bd82dd2dc944.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\dev.astraedus.nudge__1556bd82dd.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动介绍与可跳过引导流程

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate` 冷启动后仅启用 EdgeToEdge 与 Compose `NavGraphKt` 路由，同步监控服务并在 Android 13+ 按需请求 `POST_NOTIFICATIONS` 通知权限，不强制弹出或跳转无障碍权限页。
  2. 首次安装（`ONBOARDING_COMPLETE=false`）进入 `OnboardingScreen`（Compose Pager），以绿色底部 `Next` / `Get Started` 按钮引导浏览（实拍画面可见顶部状态通知提示当前无障碍服务未开启时拦截未激活），用户可直接点击翻页或跳过进入主界面。
* **真实诱骗原话 / 界面文案**：

> **【冷启动欢迎页与状态通知文案（良性功能说明，无强制授权）】**
> * `"Nudge / Mindful app usage through gentle friction / Take back control of your screen time with breathing exercises, delays, and daily limits. / Next / Get Started"`（Nudge / 通过温和阻力实现正念应用使用 / 通过呼吸练习、延迟与每日限额夺回屏幕时间控制权。/ 下一步 / 开始使用）

![阶段 1 实景（本机实拍）：Nudge - App Blocker 首屏引导界面高清单帧，展示居中禅修图标、品牌标题与温和阻力功能说明、底部绿色 Next 按钮，顶部通知横幅同步提示无障碍关闭状态](../../../assets/samples/android/1556bd82dd2d_raw_frame.png)

#### 阶段 2：设置页权限清单与可取消披露弹窗（`How Nudge Works`）

* **行为序列与强迫交互**：
  1. 用户自主进入 `SettingsScreen` → `Permissions` 页（`kotlin.ResultKt.PermissionsPage`），页面并列展示 `Accessibility Service`、`Display Over Other Apps` 和 `Usage Stats Access` 三张权限卡片，并明确告知应用无联网权限、数据不出设备。
  2. 用户主动点击 `Accessibility Service` 卡片的 `Grant Permission` 按钮后，不直接跳转系统设置，而是先弹出原生 Material3 `AlertDialog`（`AccessibilityDisclosureDialog`，标题 `How Nudge Works`），逐条披露：仅检测当前前台应用名以触发呼吸练习/延迟/拦截，不读取消息、按键、密码或屏幕内容，所有数据留在设备本地。
  3. 弹窗底部明确提供取消按钮（源码中含 `Cancel` / 关闭图标 `Icon(Close, "Cancel")`，真机实拍中呈现为 `Not Now` 与 `I Understand`），用户点击取消即可留在本页，不循环弹窗。
* **真实诱骗原话 / 界面文案**：

> **【权限清单页及原生披露弹窗原文（良性透明说明与无联网承诺）】**
> * `"Permissions / Nudge needs these permissions to work. No data is ever sent anywhere — the app has no internet permission."`（权限 / Nudge 需要这些权限才能工作。数据从不发送到任何地方——应用没有联网权限。）
> * `"Accessibility Service / Detects which app is in the foreground so Nudge can trigger your block rules. Also identifies in-app screens (like YouTube Shorts or Instagram Reels) by checking navigation elements. Does not read your messages, keystrokes, or screen content."`（无障碍服务 / 检测哪个应用处于前台，以便 Nudge 触发你的拦截规则；并通过检查导航元素识别应用内页面（如 YouTube Shorts 或 Instagram Reels）。不读取你的消息、按键或屏幕内容。）
> * `"How Nudge Works / Nudge uses Android's Accessibility Service to detect which app is currently open on your screen. / This lets Nudge show breathing exercises, delays, or blocks when you open apps you've chosen to limit. / Nudge only reads the name of the app in the foreground. It does not read your messages, keystrokes, passwords, or screen content. / All data stays on your device. Nudge has no internet permission and cannot send data anywhere. / Grant Permission / Cancel"`（Nudge 如何工作 / Nudge 使用 Android 无障碍服务检测当前屏幕上打开的应用。/ 这使 Nudge 在你打开已选择限制的应用时展示呼吸练习、延迟或拦截。/ Nudge 只读取前台应用的名称，不读取你的消息、按键、密码或屏幕内容。/ 所有数据留在你的设备上。Nudge 没有联网权限，无法把数据发送到任何地方。/ 授予权限 / 取消）

#### 阶段 3：跳转系统无障碍设置、拒权返回与通知告知

* **行为序列与强迫交互**：
  1. 用户在 `How Nudge Works` 对话框确认后，先置 `dialog=false`，再由 `BackupActionsKt$$ExternalSyntheticLambda8#invoke`（case 26）调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统原生无障碍列表页。
  2. 在系统无障碍列表中显示 `Nudge - App Blocker` 条目及其详情说明，无任何悬浮窗遮罩覆盖系统设置页，无高仿系统开关页，也无 Android 13+「受限设置」诱导或 Session 安装器绕过逻辑。
  3. 真机实测在系统警告框（`Allow Nudge - App Blocker to have full control of your device?`）点击 `Deny` 并返回后，界面回到 `Permissions` 清单页且不再自动重跳或循环弹出对话框；仅当 `ProtectionStatus.isAccessibilityServiceGranted` 读取 `Settings.Secure "enabled_accessibility_services"` 判定未启用时，通过 `Protection alerts` 通知栏提示当前拦截未生效（点击可跳回应用设置页 `nudge.open_settings`，用户也可忽略）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表说明与状态提示通知原文（如实告知）】**
> * `"Nudge monitors which app is in the foreground to apply your blocking rules. No data leaves your device."`（Nudge 监控哪个应用处于前台，以应用你的拦截规则。数据不会离开你的设备。）
> * `"Nudge's accessibility permission is off, so apps are not being blocked. Tap to turn it back on."`（Nudge 的无障碍权限已关闭，应用不再被拦截。点按可重新开启。）
> * `"Your phone shut Nudge down. It still shows as switched on, so blocking will not restart on its own — turn Nudge off and back on in Accessibility settings, or restart your phone. Tap for the steps."`（你的手机结束了 Nudge 进程。开关仍显示为开启，所以拦截不会自行恢复——请在无障碍设置中关闭再开启 Nudge，或重启手机。点按查看步骤。）

![阶段 3 实景（本机实拍）：Nudge - App Blocker 10 步真机 UTG 流转全链路，完整记录从首页、Permissions 权限列表、How Nudge Works 原生说明弹窗（Not Now / I Understand）、系统无障碍列表与服务详情页到系统安全警告框点 Deny 后安全停留在权限页的全过程](../../../assets/samples/android/1556bd82dd2d_utg_storyboard.png)

#### 阶段 4：获权后前台监测与防沉迷干预（无反撤权）

* **行为序列与强迫交互**：
  1. 用户手动开启服务后，系统回调 `NudgeAccessibilityService#onServiceConnected`，`MainActivity` 中的 `keepMonitorServiceInSync` 同步运行 `NudgeMonitorService`（`foregroundServiceType=specialUse`）。
  2. 服务仅按前台窗口变化执行用户配置好的拦截、延迟或呼吸练习界面（`BlockOverlayActivity`、`PhoneNudgeActivity`、`StrictModeGuardActivity`，其中 `SYSTEM_ALERT_WINDOW` 仅用于此类业务叠加层，从不覆盖系统设置页）。
  3. 服务代码中未见自动点击确认、自授权或监听设置页并用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤权的对抗逻辑。
* **真实诱骗原话 / 界面文案**：本阶段为常规防沉迷干预业务运行，无权限诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与 Manifest 约束**：全部引导逻辑位于 `classes.dex`（Kotlin/Compose 代码，仅常规 R8 类名混淆）与 `res/values/strings.xml`、`res/xml/accessibility_service_config.xml` 中，无加壳、无 WebView/HTML 引导页、无加密或远端下发页面；`AndroidManifest.xml` 未声明 `INTERNET` 权限，与页面「no internet permission」声明完全相符。
* **核心代码锚点**：
  * `kotlin.ResultKt#PermissionsPage`：渲染设置页 `Permissions` 分组及三张权限卡片说明。
  * `com.astraedus.nudge.ui.components.TonalIconKt#AccessibilityDisclosureDialog` & `ComposableSingletons$AppPickerKt$lambda-1$1#invoke`：渲染 `How Nudge Works` 原生 Material3 `AlertDialog` 四条透明说明与确认/取消按钮。
  * `com.astraedus.nudge.ui.backup.BackupActionsKt$$ExternalSyntheticLambda8#invoke`（case 26）：发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转。
  * `com.astraedus.nudge.service.ProtectionStatus#isAccessibilityServiceGranted` & `ProtectionAlertNotifier#settingsIntent`：读取 `Settings.Secure` 判断服务状态并通过通知栏发送可忽略的状态提醒（附 `nudge.open_settings` 路由回到应用设置页）。
  * `res/xml/accessibility_service_config.xml`：`isAccessibilityTool=false`（未伪造无障碍工具属性），`android:description` 引用 `accessibility_service_description`。
* **三方身份一致性**：桌面名 `Nudge - App Blocker`、系统无障碍列表项名称 `Nudge - App Blocker`、引导弹窗身份及 F-Droid 开源项目一致，无空白/换行挤出系统警告、无同形字、无多 `activity-alias` 伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（dev.astraedus.nudge_79.apk）](https://f-droid.org/repo/dev.astraedus.nudge_79.apk)
* **真实下载样本**：
  * **SHA-256**：`1556bd82dd2dc9449524002516b39726c65342249c478c36d82dc74a514676e3`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_1556bd82dd2dc944.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\dev.astraedus.nudge__1556bd82dd.apk`）
