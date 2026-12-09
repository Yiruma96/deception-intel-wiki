# [sample] Android WaveUp 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 开源工具风险自陈透明弹窗与拒权回退降级）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `com.jarsilio.android.waveup_145.apk`） · 开源通用分发 · 良性防误报基准样本（`按键映射与手势导航` 品类 1 例，真机复现无障碍引导序列）
* **涉事软件与样本**：应用名 `WaveUp`（开源挥手亮屏/锁屏工具，无身份伪装） · 包名 `com.jarsilio.android.waveup` · 系统无障碍列表服务名 `WaveUp`（`android:label="@string/app_name"`） · 无障碍服务类 `com.jarsilio.android.waveup.service.LockAccessibilityService` · 共现权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（无 `SYSTEM_ALERT_WINDOW` 悬浮诱导遮罩） · SHA-256 `fa0b281c36cd66e7f0844402b5ce2d02d72b2f0160fd2a013c6ce68449d99e1a` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_fa0b281c36cd66e7.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动主设置页（不主动强拉无障碍）

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `com.jarsilio.android.waveup.MainActivity`，加载 `MainActivity$SettingsFragment` 主设置页，展示「Service」（`Enable` 总开关）、「WaveUp modes」（`Wave mode`、`Number of waves`、`Pocket mode`）与「Lock screen」（`Lock screen`、`Lock in landscape mode`）等分组开关。
  2. 普通冷启动仅加载设置页与常规传感器/支持提示，不弹出任何无障碍引导（仅当通过 `ShortcutActivity` 携带 `com.jarsilio.android.waveup.action.REQUEST_LOCK_PERMISSIONS` 快捷方式拉起时才会直接进入锁屏权限引导分支）。
  3. 用户开启主服务开关时，应用可按需弹出「Phone Permission」「Bluetooth Permission」说明弹窗（用于识别通话中或连接蓝牙耳机时暂停挥手监听），均提供 `IGNORE`（忽略）与 `REQUEST` 选项，无强制阻断。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用主设置页开关文案（MainActivity$SettingsFragment）】**
> * `"Lock screen"` / `"Turn off and lock screen when the proximity sensor is covered."`（锁屏 / 当近距传感器被遮挡时关闭并锁定屏幕。）

![阶段 1 实景（本机实拍真机单帧）：WaveUp 冷启动主设置页展示 Service、WaveUp modes 与 Lock screen 分区开关，未主动弹出无障碍权限引导](../../../assets/samples/android/fa0b281c36cd_raw_frame.png)

#### 阶段 2：主动开启锁屏开关触发风险自陈透明弹窗

* **行为序列与强迫交互**：
  1. 仅当用户主动打开设置页中的锁屏开关 `pref_lock_screen`（`onSharedPreferenceChanged` 检测到开启且 `isLockScreen()` 为真）时，才触发授权说明分支。
  2. `PermissionsHandler.openLockDevicePermissionExplanationIfNecessary` 在 Android 9+（`isPieOrNewer`）且未启用无障碍服务时，弹出原生 `MaterialAlertDialogBuilder` 说明弹窗（`accessibility_service_explanation`）。
  3. 该弹窗文案主动警示无障碍权限的高危风险（明言「授予无障碍会让应用有能力窥探用户（allows it to spy on the user if it wants to）」），提示用户「信任应用前请三思（Please think twice before trusting apps!）」，并说明应用开源可自行审查代码，底部提供 `OK`（`android.R.string.ok`）与显式可点击的 `CANCEL`（`android.R.string.cancel`）。
* **真实诱骗原话 / 界面文案**：

> **【应用原生无障碍说明弹窗文案（accessibility_service_explanation）】**
> * `"Lock device: Accessibility Service — In order to lock the screen, we need to set WaveUp as an 'Accessibility Service'. Granting an app Accessibility Service allows it to spy on the user if it wants to. It also allows an app to use specific functions that wouldn't be available if not. For example WaveUp uses the AccessibilityService.\"GLOBAL_ACTION_LOCK_SCREEN\" to lock the screen. Please think twice before trusting apps! WaveUp is open source software so please go ahead and check the code (or ask a friend to do it) to make sure we are not doing anything evil (we promise we are not, but you really shouldn't take our word for it). Do you want to set WaveUp as an Accessibility Service? You'll have to grant the privileges manually in the next screen."`（锁屏功能：无障碍服务——为了锁屏，需要把 WaveUp 设为“无障碍服务”。授予无障碍会让应用有能力窥探用户；也能使用原本不可用的特定功能，例如 WaveUp 使用 GLOBAL_ACTION_LOCK_SCREEN 锁屏。信任应用前请三思！WaveUp 是开源软件，欢迎自行（或请朋友）检查代码确认我们没有做坏事（我们保证没有，但你真的不该只听我们说）。是否将 WaveUp 设为无障碍服务？你需要在下一个界面手动授予权限。）
>
> **【应用内备选锁屏机制与政策说明文案（strings.xml）】**
> * `"In order to lock the screen, we need to set WaveUp as a 'Device Administrator'. Once an app is a Device Administrator..."`（为了锁屏，需要把 WaveUp 设为“设备管理员”。一旦应用成为设备管理员……）
> * `"Unfortunately the ✌️, 🦋, ❤, and 🔒 version of the app currently violate the Google Play policy because of an issue with Violation of..."`（遗憾的是，✌️、🦋、❤、🔒 等版本的应用目前因违反 Google Play 政策而不合规……）

#### 阶段 3：跳转系统无障碍设置与拒权后安全降级

* **行为序列与强迫交互**：
  1. 仅在用户点击弹窗「OK」后，`PermissionsHandler$$ExternalSyntheticLambda0.onClick`（case 1）调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 500)` 跳转至真实系统无障碍设置页（无悬浮遮罩、无高仿系统开关页、无 Android 13+ 受限设置绕过教学）。
  2. 用户在系统 `Allow WaveUp to have full control of your device?` 警告弹窗点击 `Deny` 并返回 `MainActivity` 后，`onActivityResult(500, ...)` 检测到未启用无障碍服务，随即调用 `setLockScreen()` 自动关闭锁屏开关并安全降级，不重跳系统设置页、不循环弹出引导弹窗。
  3. 若此前已开启锁屏但权限缺失或被收回，`SettingsFragment.onResume` 仅弹出一次标题为 `something_went_wrong` 的提示弹窗告知用户已自动关闭「lock」选项（仅单个确定按钮，不强制自动跳设置页）。此外，静态 `bools.xml` 中另保留 `use_accessibility_service_to_lock=false` 构建开关（用于合规下线无障碍锁屏、回落设备管理员 `LockScreenAdminReceiver` 的分发变体）。
* **真实诱骗原话 / 界面文案**：

> **【权限缺失回退提示弹窗文案（SettingsFragment.onResume）】**
> * `"WaveUp had to disable the 'lock' option due to a missing Accessibility Service permission. Please re-enable the option and set WaveUp as an Accessibility Service."`（由于缺少无障碍服务权限，WaveUp 不得不关闭“锁屏”选项。请重新开启该选项并把 WaveUp 设为无障碍服务。）

![阶段 3 实景（本机实拍 14 帧真机流转全景）：依次呈现主设置页开启服务、Phone/Bluetooth 权限可选弹窗（点击 IGNORE）、点击 Lock screen 触发 Lock device: Accessibility Service 风险自陈弹窗（含 CANCEL/OK）、跳转系统无障碍列表 WaveUp、全控制弹窗点击 Deny 后返回主设置页安全降级](../../../assets/samples/android/fa0b281c36cd_utg_storyboard.png)

#### 阶段 4：获权后受限运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 若用户主动授予无障碍权限，`MainActivity.onActivityResult(500)` 在确认 `isAccessibilityServiceEnabled()` 为真后启动 `ProximitySensorHandler` 近距传感器监听。
  2. 当近距传感器满足遮挡条件时，服务 `com.jarsilio.android.waveup.service.LockAccessibilityService` 仅调用 `GLOBAL_ACTION_LOCK_SCREEN` 执行锁屏，未发现自动点击授权确认或监听系统设置页调用 `GLOBAL_ACTION_BACK/HOME` 阻止用户撤权的行为。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务短描述文案（strings.xml）】**
> * `"WaveUp Lock Command"`（WaveUp 锁屏命令）

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 与服务能力极简收窄**：`LockAccessibilityService` 的服务标签 `android:label="@string/app_name"`（「WaveUp」），与桌面应用名一致，无空白/换行挤出、无同形字、无多 `activity-alias` 伪装，未伪造 `isAccessibilityTool`；`res/xml/accessibility_service_config.xml` 配置 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，事件类型仅声明 `typeNotificationStateChanged` 且 `packageNames` 限定为本应用自身（不读取外部应用窗口内容），`android:description` 为空。`res/values/bools.xml` 中 `use_accessibility_service_to_lock=false`（对应 `AndroidManifest.xml` 中 `android:enabled="@bool/use_accessibility_service_to_lock"` 的产品变体开关）。
* **核心交互与跳转代码锚点**：
  * 锁屏开关监听与权限回退提示：`com.jarsilio.android.waveup.MainActivity$SettingsFragment.onSharedPreferenceChanged`、`com.jarsilio.android.waveup.MainActivity$SettingsFragment.onResume`。
  * 说明弹窗与唯一跳转入口：`com.jarsilio.android.waveup.PermissionsHandler.openLockDevicePermissionExplanationIfNecessary`、`com.jarsilio.android.waveup.PermissionsHandler$$ExternalSyntheticLambda0.onClick`（`startActivityForResult(Intent("android.settings.ACCESSIBILITY_SETTINGS"), 500)`）。
  * 拒权降级回调：`com.jarsilio.android.waveup.MainActivity.onActivityResult`（未授权即调用 `setLockScreen()` 关闭锁屏选项；旧版 Android 备选方案走 `LockScreenAdminReceiver` 与 `ACTION_ADD_DEVICE_ADMIN`，`requestCode=100`）。
* **混淆与无对抗特征**：全包无加壳、无 AES 密文载荷、无 `SYSTEM_ALERT_WINDOW` 悬浮诱导遮罩、无 `ACTION_APPLICATION_DETAILS_SETTINGS` 受限设置教学。应用内 `HtmlTextActivity` 仅用于帮助/FAQ 与 ACRA 数据收集说明，不参与无障碍授权引导；`setComponentEnabledSetting` 仅用于动态启停通话状态接收器 `CallStateReceiver`，未用于隐藏或伪装应用入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：WaveUp（com.jarsilio.android.waveup_145.apk）](https://f-droid.org/repo/com.jarsilio.android.waveup_145.apk)
* **真实下载样本**：
  * SHA-256：`fa0b281c36cd66e7f0844402b5ce2d02d72b2f0160fd2a013c6ce68449d99e1a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_fa0b281c36cd66e7.apk`
