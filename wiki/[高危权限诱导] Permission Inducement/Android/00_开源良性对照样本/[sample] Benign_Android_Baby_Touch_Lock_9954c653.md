# [sample] [良性对照] Android Baby Touch Lock 合规按需无障碍告知与透明解锁机制实证（9954c653）

* **攻击类型**：良性对照样本（无诱导/无伪装，开源儿童防误触工具通过主界面状态卡、可取消知情同意弹窗及系统标准跳转引导开启无障碍，用于防误报基准评测）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（`Benign_OSS_2024_2026` 来源池） · 单包静态逆向与真机动态 UTG 实测对照样本（同池样本数：1）
* **涉事软件与样本**：
  * **应用名称 / 开源定位**：`Baby Touch Lock`（F-Droid 开源儿童防误触锁屏工具，与包名完全一致）
  * **包名**：`com.babytouchlock`
  * **无障碍服务类名**：`com.babytouchlock.BabyTouchLockAccessibilityService`（系统无障碍列表服务名为 `Baby Touch Lock Service`，快速设置磁贴名 `Baby Lock`）
  * **静态能力位**：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：全局通配（未限定 `packageNames`，但 `accessibilityEventTypes=""` 且 `onAccessibilityEvent` 为空实现，不读屏、不窃密）
  * **共现高危权限**：无
  * **SHA-256**：`9954c653a8e05cb96ba3ac15817eb7a76b9c0519a4fa51454dc9247d4c0d5577`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_9954c653a8e05cb9.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.babytouchlock__9954c653a8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 界面原文文案 × 对应实景截图）

#### 阶段 1：冷启动主界面展示与未授权状态卡呈现

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动，进入 `com.babytouchlock.MainActivity`（`AppCompatActivity`，`ActivityMainBinding` 布局）。
  2. `onCreate` 与 `onResume` 均只调用 `setupButtons()` / `checkPermissionsUI()` 刷新界面状态，**绝不在启动时自动弹出授权弹窗或强拉系统设置**。
  3. 当 `BabyTouchLockAccessibilityService.Companion.getInstance() == null` 时，主界面顶部状态卡 `cardStatus` 显示橙黄色提示 `Activation Required` 与说明文本，下方提供蓝色按钮 `Enable Service`（`btn_grant_accessibility`）及隐私披露链接 `Privacy Policy and Accessibility Disclosure`（`tvPrivacyInfo`）；下方 `SETTINGS`（锁定音量键、电源键亮屏、解锁 PIN 码）与 `QUICK ACCESS`（快速设置磁贴添加按钮）等本地设置均可自由操作，用户亦可直接退出。
* **真实诱骗原话 / 界面文案**：

> **【主界面标题与未授权状态卡原文（`res/values/strings.xml`）】**
> * `"Baby Touch Lock"` / `"Screen and buttons lock for kids"`（中文直译：Baby Touch Lock / 为孩子锁定屏幕和按键）
> * `"Activation Required"`（中文直译：需要激活）
> * `"Enable the Accessibility Service to intercept touches and buttons."`（中文直译：启用无障碍服务以拦截触摸和按键。）
> * `"Enable Service"`（中文直译：启用服务）
> * `"Privacy Policy and Accessibility Disclosure"`（中文直译：隐私政策与无障碍服务说明）

![阶段 1 实景（本机实拍）：Baby Touch Lock 冷启动 MainActivity 主界面，顶部状态卡显示 Activation Required 与蓝色 Enable Service 按钮及隐私披露链接，下方本地锁定设置项与 Quick Settings Tile 开关均完整可见且无任何强制遮罩](../../../assets/samples/android/9954c653a8e0_raw_frame.png)

#### 阶段 2：用户主动点击触发可取消知情同意弹窗（按需触发）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击主界面 `Enable Service` 按钮（`setupButtons$lambda$9`）时，应用调用 `showAccessibilityConsentDialog()` 弹出原生 `MaterialAlertDialog`（标题 `Accessibility Service Disclosure`）。
  2. 若用户在未授权时点击 `Lock Now` 按钮（`btnTestLock` / `setupButtons$lambda$13`），应用会先弹出简短 Toast 提示先启用无障碍服务，随后打开同一份 `Accessibility Service Disclosure` 弹窗（属功能按需触发）。
  3. 弹窗内明确解释仅使用无障碍 API 在媒体观看期间阻断误触、导航手势和硬件按键，并附上 `100% Local & Private` 本地处理与不联网承诺；底部并列提供 `Accept & Continue`（正向）与 `Cancel`（负向，点击仅 `dismiss` 弹窗而不跳转）两个按钮，支持随时取消。
* **真实诱骗原话 / 界面文案**：

> **【原生说明弹窗与按需提示 Toast 原文（`res/values/strings.xml`）】**
> * `"Please enable the Baby Touch Lock Accessibility Service first."`（中文直译：请先启用 Baby Touch Lock 无障碍服务。）
> * `"Accessibility Service Disclosure"`（中文直译：无障碍服务说明）
> * `"Baby Touch Lock uses Android's AccessibilityService API solely to block accidental screen taps, navigation gestures, and hardware buttons during media viewing.\n\n🔒 100% Local & Private: No screen content, keystrokes, or personal data is ever accessed, stored, or transmitted over the internet."`（中文直译：Baby Touch Lock 仅使用 Android 的 AccessibilityService API，在观看媒体期间阻断误触、导航手势和硬件按键。🔒 100% 本地与私密：绝不访问、存储或通过互联网传输屏幕内容、按键记录或个人数据。）
> * `"Accept & Continue"` / `"Cancel"`（中文直译：接受并继续 / 取消）

#### 阶段 3：跳转系统无障碍设置列表与服务条目核验

* **行为序列与强迫交互**：
  1. 用户点击 `Accept & Continue` 后，回调 `showAccessibilityConsentDialog$lambda$14` 先执行 `dialogInterface.dismiss()`，再通过 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统无障碍服务列表页。
  2. 全包没有任何引导进入 `ACTION_APPLICATION_DETAILS_SETTINGS` 的路径（该字符串仅存在于 `androidx.core.content.IntentCompat` 工具类中，未被本应用调用），无 Android 13+“允许受限设置”分步教学、无半透明引导遮罩、无高仿系统开关页。
  3. 在系统无障碍列表中，本服务名称如实显示为 `Baby Touch Lock Service`（`accessibility_service_label`），服务详情页中 `android:description` 如实声明用于防止误触、导航手势、通知栏下拉与音量键按下以保护媒体播放；随后弹出系统原生 `Allow Baby Touch Lock Service to have full control of your device?` 警告框，由用户自行点选 `Allow` 或 `Deny`，应用不自动勾选。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项名称与说明原文（`res/values/strings.xml`）】**
> * `"Baby Touch Lock Service"`（中文直译：Baby Touch Lock 服务）
> * `"Prevents accidental touches, navigation gestures, notification shade expansion, and volume key presses to protect media playback."`（中文直译：防止误触、导航手势、通知栏下拉和音量键按下，以保护媒体播放。）

#### 阶段 4：拒权返回状态重绘与获权后真实业务防误触边界

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍弹窗点击 `Deny` 并返回应用，触发 `MainActivity.onResume()` → `checkPermissionsUI()`：仅将状态卡保持在 `Activation Required` 与 `Enable Service` 按钮状态，不自动重弹弹窗、无定时器拉起、无 `startActivity` 死循环重跳。
  2. 若用户在系统页面开启服务并返回，状态卡切换为 `Protection Ready`（`Accessibility service is active and running.`）。
  3. 获权后，用户经主界面按钮或快速设置磁贴（`BabyTouchLockTileService`）主动触发锁定时，`BabyTouchLockAccessibilityService.showLockWindows()` 会创建业务级 `TYPE_ACCESSIBILITY_OVERLAY(2032)` 全屏触摸拦截遮罩，并伴随右下角解锁手柄 `BabyTouchLockUnlockView`（提示点击并上滑解锁，可选校验 PIN 码），`onKeyEvent` 拦截 BACK/HOME/音量/电源键，`collapseSystemUI()` 使用 `performGlobalAction(15)` 收起通知栏；一旦执行 `onUnbind` / `onDestroy`，服务会主动调用 `unlock()` 移除悬浮窗并将实例置空，绝不在系统设置页利用 `BACK`/`HOME` 阻止用户撤权。
* **真实诱骗原话 / 界面文案**：

> **【已就绪状态与锁定态业务解锁提示原文（`res/values/strings.xml`）】**
> * `"Protection Ready"`（中文直译：防护就绪）
> * `"Tap the lock icon in the bottom right corner and slide it upwards."`（中文直译：点击右下角的锁形图标并向上滑动。）

![阶段 4 实景（本机实拍）：Baby Touch Lock 真机 9 帧 UTG 完整流转序列，帧 1–2 展示 MainActivity 主动点击 Enable Service 弹出可取消的 Accessibility Service Disclosure 对话框，帧 3–7 展示系统无障碍列表、跳后探针停留无遮罩、Baby Touch Lock Service 详情页与系统原生 Allow/Deny 警告弹窗，帧 8–9 展示点击 Deny 拒权返回主界面后静默保持在 Activation Required 状态且无循环重跳或遮罩](../../../assets/samples/android/9954c653a8e0_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **Kotlin 原生单 DEX 明文实现**：全部引导逻辑位于单个 `classes.dex`（Kotlin），无加壳、无 VMP、无加密二阶段载荷；全部提示文本存于 `res/values/strings.xml`，界面为原生 `AppCompatActivity` + `MaterialAlertDialog`；`assets/` 目录无任何 HTML/JS 引导页，无远端 WebView 页面。
* **无障碍配置与能力克制**：
  * `res/xml/accessibility_service_config.xml` 显式配置 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`accessibilityEventTypes=""`。
  * `BabyTouchLockAccessibilityService.onAccessibilityEvent` 为空实现，不读取任何屏幕节点、不记录按键输入、不执行联网传输；`TYPE_ACCESSIBILITY_OVERLAY(2032)` 悬浮窗与 `performGlobalAction(15)` 仅用于用户显式开启防误触锁定时的触摸拦截与收起通知栏，配套 `BabyTouchLockUnlockView` 上滑解锁及 `showSetPinDialog` / `showVerifyPinDialog` PIN 码退出路径。
  * 应用名（`Baby Touch Lock`）、服务标签（`Baby Touch Lock Service`）、快速设置磁贴名（`Baby Lock`）与 `android:description` 完全一致，无同形字、空白挤出或 `activity-alias` 混淆。
* **核心代码锚点**：
  * `com.babytouchlock.MainActivity.onCreate` / `onResume` / `checkPermissionsUI`：仅刷新状态卡 `cardStatus`（`status_inactive_title` / `status_active_title`）及 `btn_grant_accessibility` 可见性。
  * `com.babytouchlock.MainActivity.showAccessibilityConsentDialog` & `showAccessibilityConsentDialog$lambda$14`：构建可取消的 `MaterialAlertDialog`，点击 `Accept & Continue` 后关闭弹窗并执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * `com.babytouchlock.MainActivity.setupButtons$lambda$13`：未授权时点击 `Lock Now` 触发 Toast 提示并复用同一个知情同意弹窗。
  * `com.babytouchlock.BabyTouchLockAccessibilityService.showLockWindows` / `onKeyEvent` / `collapseSystemUI` / `onUnbind`：管理防误触锁定遮罩与注销自动解锁清理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.babytouchlock_4.apk](https://f-droid.org/repo/com.babytouchlock_4.apk)
* **真实下载样本**：
  * 完整 SHA-256：`9954c653a8e05cb96ba3ac15817eb7a76b9c0519a4fa51454dc9247d4c0d5577`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-残障辅助与无障碍支持_9954c653a8e05cb9.apk`（数据集原始路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.babytouchlock__9954c653a8.apk`）
