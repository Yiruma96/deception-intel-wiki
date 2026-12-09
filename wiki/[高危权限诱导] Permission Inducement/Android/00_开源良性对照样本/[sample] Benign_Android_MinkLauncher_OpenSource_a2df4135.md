# [sample] Android MinkLauncher OpenSource（极简桌面与双击锁屏）合规无障碍按需引导良性对照样本（a2df4135）

* **攻击类型**：良性对照样本（Benign Control · 极简桌面与双击锁屏类应用，按需申请无障碍权限、无诱骗/无强迫交互）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`MinkLauncher OpenSource`（Katoa Apps 开源极简桌面，`minklauncher.com` · 极简桌面与双击锁屏）
  * **包名**：`com.katoaapps.openminilaunch`
  * **系统无障碍服务名称（`android:label`）**：`MinkLauncher OpenSource - Double-tap screen lock`
  * **无障碍服务类名**：`com.katoaapps.openminilaunch.platform.LockScreenAccessibilityService`
  * **静态能力配置**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局通配监听（未限定 `packageNames`）
  * **共现权限**：`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`SEND_SMS`（未声明 `SYSTEM_ALERT_WINDOW`）
  * **样本 SHA-256**：`a2df41359b3bdb76c04f3ed247709291936c575f526a0735eb3f3ccc09d581d7`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a2df41359b3bdb76.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.katoaapps.openminilaunch__a2df41359b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面向导与常规功能引导（无无障碍强拉）

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `MainActivity` 5 步引导向导（`Guided setup 1/5` 至 `5/5`），第 1 步仅引导用户通过系统角色选择页（`RequestRoleActivity`）决定是否将 `MinkLauncher OpenSource` 设为默认主屏幕应用；系统弹窗直接显示「`No permissions needed`」（无需权限），并提供明确的 `Cancel` 与 `Set as default` 选项。
  2. 完成或跳过默认桌面设置后，依次进入主题选择（`Home themes`）、联系人快捷呼叫说明（`Keep your people close`，提供 `Allow contact access` 与 `Next` 跳过按钮）及消息快捷发送配置（`Message your way`）等常规桌面业务引导。
  3. 整个冷启动与首次设置流程全程不涉及无障碍权限申请，不存在冷启动强制拦截、弹窗死循环或悬浮窗遮罩。
* **真实诱骗原话 / 界面文案**：

> **【冷启动向导界面文案（良性常规引导，非诱导话术）】**
> * `"Default home app / MinkLauncher OpenSource is built to replace your current Home screen. / Choose Mink Launcher when Android shows the Home app list."`（默认主屏幕应用 / MinkLauncher OpenSource 旨在替换你当前的主屏幕。/ 当 Android 显示主屏幕应用列表时选择 Mink Launcher。）
> * `"Set MinkLauncher OpenSour... as your default home app? / No permissions needed"`（将 MinkLauncher OpenSource 设为默认主屏幕应用？/ 无需权限）
> * `"Keep your people close / Reach friends, family, and colleagues without hunting through apps. Type @ to prepare a message or # to start a call."`（与亲友保持联系 / 无需翻找应用即可联系亲友同事。输入 @ 准备发送消息，或输入 # 发起通话。）

![阶段 1 实景（本机实拍）：MinkLauncher OpenSource 8 步真机 UTG 实测流转图，展示第 1/5 至 4/5 步默认桌面选择（RequestRoleActivity 显示无需权限）、主题选择、联系人按需授权（可直接点 Next 跳过）及消息配置界面，全程未触发无障碍授权引导](../../../assets/samples/android/a2df41359b3b_utg_storyboard.png)

#### 阶段 2：用户主动触发双击锁屏开关与前置透明披露

* **行为序列与强迫交互**：
  1. 仅当用户主动进入桌面设置页并点击/开启 `Double-tap screen lock`（双击锁屏）开关时，才会触发权限说明流程（由 `mt0.a` 与 `g.a` 回调驱动，属于用户按需开启深层子功能）。
  2. 点击开关后不直接跳转系统设置，而是先弹出原生确认对话框（`AlertDialog`），分三段逐条向用户披露：锁屏用途、仅在双击空白 Home 区域时运行且不观察事件/不读取内容/不执行手势/不收集数据的数据边界声明，以及用户可随时在无障碍设置中关闭的提示。
  3. 对话框提供明确的确认与取消/返回路径，用户取消后即留在本页，不产生任何循环弹窗。
* **真实诱骗原话 / 界面文案**：

> **【应用内设置项及原生披露对话框原文（良性透明说明与隐私边界承诺）】**
> * `"Double-tap screen lock"`（双击锁屏）
> * `"Enable double-tap to lock?"`（是否启用双击锁屏？）
> * `"To make double-tap behave like the power button, %1$s uses Android’s accessibility Lock screen action."`（为使双击行为等同电源键，%1$s 会使用 Android 无障碍的锁屏动作。）
> * `"The service runs only when you double-tap empty Home space. It does not observe accessibility events, read screen content, perform gestures, or collect data."`（该服务仅在你双击空白 Home 区域时运行。它不观察无障碍事件、不读取屏幕内容、不执行手势、不收集数据。）
> * `"Android will ask you to enable Double-tap screen lock. You can disable it at any time in Accessibility settings."`（Android 将要求你启用“双击锁屏”。你可随时在无障碍设置中关闭它。）
> * `"Uses Android’s Lock screen action only after you double-tap. It cannot read screen content."`（仅在你双击后使用 Android 的锁屏动作。它无法读取屏幕内容。）

#### 阶段 3：跳转系统无障碍设置与拒权静默降级

* **行为序列与强迫交互**：
  1. 仅当用户在确认对话框中点击确认后，回调 `mt0.a` 才调用 `ni1.T(s80.x())` 并通过 `Context.startActivity` 发起标准 `android.settings.ACCESSIBILITY_SETTINGS` Intent，同时附带 `:settings:fragment_args_key` 参数精确定位到 `LockScreenAccessibilityService` 条目。
  2. 跳转到系统无障碍设置页后，系统页面展示的服务名称（`MinkLauncher OpenSource - Double-tap screen lock`）及服务说明（`android:description`）与桌面显示名、应用内披露文案完全一致；全程无 `SYSTEM_ALERT_WINDOW` 悬浮窗、无半透明遮罩、无 WebView、无高仿系统开关页，也无针对 Android 13+ 受限设置的绕过或诱导教学。
  3. 若用户在系统设置页拒绝开启并直接返回桌面，当用户后续再次双击 Home 空白区域时，`r80.h` case 2 会先调用 `s80.t()` 遍历 `getEnabledAccessibilityServiceList(-1)` 检查服务状态；判定未启用后直接 `return` 静默降级，不弹窗、不重跳设置页、无定时器拉起，用户仍可正常使用桌面及物理电源键锁屏。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项与详情页说明原文（如实声明）】**
> * `"MinkLauncher OpenSource - Double-tap screen lock"`（MinkLauncher OpenSource - 双击锁屏）
> * `"Allows MinkLauncher OpenSource to perform Android’s Lock screen action only after you double-tap empty Home space. It cannot read or interact with screen content."`（允许 MinkLauncher OpenSource 仅在你双击空白 Home 区域后执行 Android 的锁屏动作。它无法读取或交互屏幕内容。）

#### 阶段 4：获权后单点锁屏动作（无窃密与防撤权）

* **行为序列与强迫交互**：
  1. 用户主动授权后，系统绑定 `LockScreenAccessibilityService`，`onServiceConnected` 仅保存静态实例引用 `f`。
  2. `onAccessibilityEvent` 与 `onInterrupt` 均为空实现，不监听设置页，不包含 `GLOBAL_ACTION_BACK` 或 `GLOBAL_ACTION_HOME` 阻止撤权，不包含任何自动点击确认、屏幕内容读取或数据外传逻辑。
  3. 当 `s80.t()` 判定服务已启用且用户在桌面双击空白区时，`s80.y()` 调用 `performGlobalAction(8)`（即 `GLOBAL_ACTION_LOCK_SCREEN`，仅在 Android 9 / SDK_INT >= 28 及以上生效，低版本则通过 `double_tap_lock_requires_android_9` 提示不可用）。
* **真实诱骗原话 / 界面文案**：本阶段为后台系统回调执行锁屏，无额外弹窗或诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与资源结构**：无障碍权限申请链路全部位于明文 DEX 与原生 XML 资源中（`AndroidManifest.xml`、`res/xml/lock_accessibility_service.xml`、`res/values*/strings.xml`），无加壳、无 VMP、无 AES 密文载荷，代码中 `WebView` 零命中、`TYPE_APPLICATION_OVERLAY` 零命中，Manifest 未申请 `SYSTEM_ALERT_WINDOW`。
* **核心代码锚点**：
  * `s80#x`：构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS").putExtra(":settings:fragment_args_key", ComponentName(..., LockScreenAccessibilityService.class).flattenToString())`，经 `mt0.a`（对话框确认按钮回调 case 0/1）及 `g.a`（case 16 设置入口）触发。
  * `s80#t`：通过 `getEnabledAccessibilityServiceList(-1)` 校验本服务是否已启用；`r80#h` case 2 在未启用时直接 `break` 静默跳过。
  * `s80#y`：调用 `LockScreenAccessibilityService.f.performGlobalAction(8)` 执行锁屏动作。
  * `com.katoaapps.openminilaunch.platform.LockScreenAccessibilityService`：`onAccessibilityEvent` 与 `onInterrupt` 均为空实现，`res/xml/lock_accessibility_service.xml` 中配置 `canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`（如实声明非辅助工具，未伪造 `true`）。
* **三方身份与受限设置核验**：桌面显示名 `MinkLauncher OpenSource`、无障碍服务标签 `MinkLauncher OpenSource - Double-tap screen lock`、`android:description` 与 F-Droid 开源发布信息三方一致；不存在空白/换行挤出系统警告、同形字或 `activity-alias` 伪装；`APPLICATION_DETAILS_SETTINGS` 仅用于常规应用详情页，无 Android 13+「受限设置」引导文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.katoaapps.openminilaunch_35.apk）](https://f-droid.org/repo/com.katoaapps.openminilaunch_35.apk)
* **真实下载样本**：
  * **SHA-256**：`a2df41359b3bdb76c04f3ed247709291936c575f526a0735eb3f3ccc09d581d7`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a2df41359b3bdb76.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.katoaapps.openminilaunch__a2df41359b.apk`）
