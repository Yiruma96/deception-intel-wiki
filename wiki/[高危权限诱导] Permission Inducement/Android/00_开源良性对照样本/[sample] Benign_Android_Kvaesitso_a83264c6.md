# [sample] [良性对照] Android Kvaesitso（极简桌面与双击锁屏）合规无障碍按需引导与安全降级实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍权限按需引导（极简桌面与双击锁屏品类防误报基准）
* **活跃时间与地区**：2025–2026 · F-Droid 开源生态 · 单包静态反编译与真机动态 UTG 实测对照样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`Kvaesitso` · `de.mm20.launcher2.release`（桌面显示名、引导文案与系统服务名三方一致，无伪装、无 `activity-alias` 仿冒）
  * **无障碍服务类名**：`de.mm20.launcher2.globalactions.LauncherAccessibilityService`
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`accessibilityEventTypes=""`、未限定 `packageNames`（未声明 `android:label` 与 `android:description`，系统列表回落显示应用名 `Kvaesitso`）
  * **共现高危权限**：`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`（无 `SYSTEM_ALERT_WINDOW` 悬浮窗权限）
  * **样本 SHA-256**：`a83264c6fb437aad083c61206a4e79dba555300dbd4578fa17c0c43f55798739`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a83264c6fb437aad.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与常规桌面入口（无权限阻塞）

* **行为序列与强迫交互**：
  1. 用户通过系统桌面或点击应用图标启动主入口 `de.mm20.launcher2.ui.launcher.LauncherActivity`（声明为 `HOME/LAUNCHER`，`singleTask` 模式）。
  2. `LauncherActivity` 在 `onCreate` / `onResume` 阶段仅渲染极简桌面主页（搜索栏、时钟与壁纸、右上角菜单含 Wallpaper / Settings / Help），全程不检查无障碍权限、不弹出任何诱导弹窗，也不主动跳转系统设置。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何无障碍权限引导文案（冷启动直接进入常规桌面界面）。

![阶段 1 实景（本机实拍）：Kvaesitso 冷启动后直接进入极简桌面主界面，顶部显示 Search 搜索栏与更多菜单，底部显示时钟与充电状态，无任何无障碍弹窗或遮罩](../../../assets/samples/android/a83264c6fb43_raw_frame.png)

#### 阶段 2：用户主动触发手势或进入设置后的按需引导

* **行为序列与强迫交互**：
  1. **桌面手势触发路径**：用户在桌面主动执行已绑定为锁屏、电源菜单、最近任务、通知栏或快捷设置（`Turn off screen` / `Power menu` / `Recent apps` / `Notifications` / `Quick settings`）的双击或滑动手势，`ScreenOffComponent` / `PowerMenuComponent` / `RecentsComponent` 的手势协程先调用 `checkPermissionOnce(PermissionGroup.Accessibility)` 检查权限状态。
  2. 当检测返回 `false` 时，调用 `LauncherBottomSheetManager.showFailedGestureSheet(currentGesture, action)`，在 `LauncherActivity` 底部弹出原生 Compose 可关闭弹层 `FailedGestureSheet`（`DismissableBottomSheet`），内嵌 `MissingPermissionBanner` 横幅（带 `lock_24px` 图标与前往开启按钮）；用户可随时下滑或点击空白处关闭弹层，无强制停留。
  3. **设置页触发路径**：用户亦可主动点击右上角菜单进入 `de.mm20.launcher2.ui.settings.SettingsActivity` → `Gestures`（`GestureSettingsScreen`），页面中需无障碍支持的手势项被 `GuardedPreference` 包裹，并在上方/内联卡片提示需启用无障碍服务及 `Grant` 按钮，其余无需无障碍的手势（如 `Swipe down` 等）仍可正常浏览与配置。
* **真实诱骗原话 / 界面文案**：

> **【原生底部说明弹层（FailedGestureSheet / MissingPermissionBanner）界面文案】**
> * `"You have performed a \"%1$s\" gesture. This gesture is currently set to trigger a \"%2$s\" action. However, the action could not be performed for the following reason:"`（你执行了「%1$s」手势，该手势当前设置为触发「%2$s」动作，但动作因以下原因无法执行：）
> * `"The launcher's accessibility service needs to be enabled to perform this action."`（需要启用启动器的无障碍服务才能执行此操作。）
> * `"Turn off screen"` / `"Notifications"` / `"Quick settings"`（关闭屏幕 / 通知栏 / 快捷设置）
>
> **【设置-手势页（GestureSettingsScreen）权限守卫提示文案】**
> * `"This action requires the launcher's accessibility service to be enabled."`（此操作需要启用启动器的无障碍服务。）

#### 阶段 3：跳转系统原生无障碍设置与系统警示核验

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `MissingPermissionBanner` 中的按钮（经 `FailedGestureSheetKt$$ExternalSyntheticLambda4` → `FailedGestureSheetVM.requestPermission(Activity)` → `PermissionsManagerImpl.requestPermission` `case 9`）或在 `GestureSettingsScreen` 点击 `Grant` 按钮时，应用才执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统原生无障碍设置列表页，并将 `PermissionGroup.Accessibility` 记入 `pendingPermissionRequests`。
  2. 系统设置页顶部「已下载的应用（DOWNLOADED APPS）」中显示条目 `Kvaesitso`（初始状态为 `Off`）。跳转全程不叠放任何悬浮窗遮罩、不弹出半透明引导图层，也不存在高仿系统无障碍开关页面或 Android 13+ 受限设置（Restricted Settings）教唆步骤。
  3. 用户点入 `Kvaesitso` 服务详情页时，界面显示 `Use Kvaesitso`、`Kvaesitso shortcut` 及 `No description provided.`（因服务未声明 `android:description`）。点击开关后，系统弹出原生敏感权限确认框（`Allow Kvaesitso to have full control of your device?`），提供明确的 `Allow` 与 `Deny` 选项，应用不代点、不拦截。
* **真实诱骗原话 / 界面文案**：

> **【系统原生无障碍设置页实景文本（非应用伪造）】**
> * `"Kvaesitso"` / `"No description provided."`（无障碍服务列表项名称与详情说明回落文案）
> * `"Allow Kvaesitso to have full control of your device?"`（允许 Kvaesitso 全面控制您的设备吗？——系统原生确认弹窗）

![阶段 3 实景（本机实拍）：Kvaesitso 11 帧真机交互流转：主界面 → 更多菜单 → Settings → Gestures 权限提示卡片与 Grant 按钮 → 系统无障碍列表 → Kvaesitso 服务详情与系统原生 Allow/Deny 确认框 → 拒绝后返回 Gestures 页无重跳循环](../../../assets/samples/android/a83264c6fb43_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后最小化行为

* **行为序列与强迫交互**：
  1. **拒权或取消返回行为**：用户在系统警告框点击 `Deny` 或直接按返回键回到 `GestureSettingsScreen` / `LauncherActivity` 后，应用停留在原页面，`Grant` 提示维持静态可见，无 `onResume` 自动重跳、无定时器轮询拉起、无强制阻断弹窗；未授权时仅需无障碍的手势动作保持不可用，搜索、应用抽屉、桌面管理及无需无障碍的手势功能均正常运行。
  2. **获权后行为边界**：若用户在系统页开启开关，系统回调 `LauncherAccessibilityService.onServiceConnected()` 仅记录服务实例并上报状态；`onAccessibilityEvent()` 与 `onInterrupt()` 均为空实现。`GlobalActionsService` 仅在用户执行对应手势时调用 `performGlobalAction(3/4/5/6/8)`（分别对应 Recent apps、通知栏、快捷设置、电源菜单、锁屏），不含 `GLOBAL_ACTION_BACK(1)` 或 `GLOBAL_ACTION_HOME(2)`，不存在自点确认或阻止撤权行为。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何额外权限诱导或恐吓文案，拒权后保持静默安全降级。

---

### 真实样本静态逆向与代码对抗特征

* **引导链静态明文可见**：全部触发点、Compose 弹层文案、跳转 `Intent` 与服务配置均明文位于 DEX 与 `res/xml/accessibility_service.xml`、`res/values/strings.xml`，无加壳、无加密资产、无远端 HTML 或 WebView 参与权限引导。
* **关键代码与资源锚点**：
  * 入口与手势触发：`de.mm20.launcher2.ui.launcher.LauncherActivity`、`de.mm20.launcher2.ui.launcher.scaffold.components.ScreenOffComponent$Component$1$1#invokeSuspend`
  * 底部弹层与权限提示：`de.mm20.launcher2.ui.launcher.sheets.FailedGestureSheetKt#$r8$lambda$M4i3i3Rikxsp2NJejpFJuobC_0E`、`de.mm20.launcher2.ui.component.MissingPermissionBannerKt#MissingPermissionBanner`、`de.mm20.launcher2.ui.launcher.sheets.FailedGestureSheetVM#requestPermission`
  * 设置页与跳转实现：`de.mm20.launcher2.ui.settings.gestures.GestureSettingsScreenKt#GestureSettingsScreen$lambda$4$0$0$0`、`de.mm20.launcher2.permissions.PermissionsManagerImpl#requestPermission`（`case 9` 发起 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`）
  * 无障碍服务实现：`de.mm20.launcher2.globalactions.LauncherAccessibilityService#onServiceConnected`、`de.mm20.launcher2.globalactions.GlobalActionsService#lockScreen`
  * 资源文件：`res/xml/accessibility_service.xml`、`res/values/strings.xml`（键值 `gesture_failed_message`、`missing_permission_accessibility_gesture_failed`、`missing_permission_accessibility_gesture_settings`、`gesture_action_lock_screen`、`gesture_action_notifications`、`gesture_action_quick_settings`）
* **无对抗与无伪装核验**：
  * `res/xml/accessibility_service.xml` 中 `accessibilityEventTypes=""`、`canRetrieveWindowContent="false"`、`isAccessibilityTool="false"`；虽因未声明 `isAccessibilityTool="true"` 而在 Android 13+ 系统页触发系统常规风险提示，但属正常非无障碍辅助工具行为，无空白/换行挤出警告、无同形字欺骗。
  * 无 `TYPE_APPLICATION_OVERLAY` 悬浮窗遮罩，无拒绝后自动重跳逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/de.mm20.launcher2.release_2026091500.apk](https://f-droid.org/repo/de.mm20.launcher2.release_2026091500.apk)
* **真实下载样本**：
  * SHA-256：`a83264c6fb437aad083c61206a4e79dba555300dbd4578fa17c0c43f55798739`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a83264c6fb437aad.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/de.mm20.launcher2.release__a83264c6fb.apk`）
