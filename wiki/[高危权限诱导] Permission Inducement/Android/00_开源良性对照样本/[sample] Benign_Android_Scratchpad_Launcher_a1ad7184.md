# [sample] [良性对照] Android Scratchpad Launcher 极简桌面合规按需无障碍锁屏引导实证（a1ad7184）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规深层设置项按需引导无障碍，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源发行版）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：Scratchpad Launcher（F-Droid 开源极简桌面，基于 Olauncher/tanujnotes；桌面显示名、说明弹窗与系统无障碍列表服务名均为 `Scratchpad Launcher`，三方身份真实一致）
  * **包名与组件**：`app.scratchpad.launcher` · 无障碍服务类 `app.olauncher.helper.MyAccessibilityService`（运行于独立进程 `:serviceProcess`）
  * **静态能力与权限**：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围严格限定自身包名（`app.scratchpad.launcher.debug`、`app.scratchpad.launcher`），事件类型仅 `typeViewClicked` · 共现高危权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`
  * **样本 SHA-256**：`a1ad7184a13bfcb2ed8e05606067682ecf7e29c676932c481f68d1e66135eb12`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a1ad7184a13bfcb2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面与设置页主动点击双击锁屏开关

* **行为序列与强迫交互**：
  1. 系统默认主屏选择器（`RequestRoleActivity`）询问是否将 Scratchpad Launcher 设为默认桌面（条目明确标注 `No permissions needed`），确认后进入极简桌面主屏（`MainActivity`，显示便签区、时钟与底部应用列表），冷启动与 `MainActivity.onResume` 均不主动弹窗索取无障碍权限。
  2. 用户长按桌面任意空白处进入 `Scratchpad Launcher` 设置页（`app.olauncher.ui.SettingsFragment`），在 `Gestures` 分组下找到 `Double tap to lock`（view id `2131296828`）开关行并主动点击（或长按触发 `SettingsFragment#onLongClick`），才会进入无障碍授权说明环节；若不点击该开关，桌面搜索、抽屉与便签功能均可正常使用而无需无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【设置页开关行原生文案】**
> * `"Please turn on double tap to lock"`（请开启双击锁屏）

![阶段 1 实景（本机实拍）：Scratchpad Launcher 8 步真机 UTG 实测流转（系统默认主屏角色选择 → 极简桌面主屏长按进设置 → 依次浏览 Home screen / Appearance / Scratchpad 设置项 → 滚动至 Gestures 区域点击『Double tap to lock』开关，冷启动全程未强拉无障碍权限）](../../../assets/samples/android/a1ad7184a13b_utg_storyboard.png)

#### 阶段 2：端内原生说明弹窗与可选外部帮助路径

* **行为序列与强迫交互**：
  1. 用户点击 `Double tap to lock` 开关后，`SettingsFragment#onClick` 检测到 `LOCK_MODE == false` 且 `x0.b.q(N()) == false`（当前未启用无障碍服务），随即弹出非全屏、可取消的原生 `MaterialAlertDialog`（标题 `@string/gestures`）。
  2. 弹窗正文诚实说明开启无障碍服务仅用于实现“双击锁屏”手势，并承诺不收集、不共享任何数据；在 Android 13+（`SDK_INT >= 33`）环境下，正文末尾追加一行受限设置指引，告知若系统开关置灰可前往应用信息右上角菜单允许受限设置。
  3. 弹窗提供三个明确按钮：`Close`（Negative，直接取消关闭）、`Not working?`（Neutral，调用外部浏览器打开帮助网页）、`Enable`（Positive，确认前往系统无障碍设置）。
* **真实诱骗原话 / 界面文案**：

> **【原生 MaterialAlertDialog 授权说明弹窗原文（accessibility_disclosure / restricted_settings_hint）】**
> * 标题：`"Gestures"`（手势）
> * 正文：`"Please turn on Scratchpad Launcher's accessibility service in your device's settings to enable Double tap to lock gesture. \n\nPlease note that this service is only used for this particular feature. Our accessibility service does not collect or share any data."`（请在设备设置中开启 Scratchpad Launcher 的无障碍服务，以启用「双击锁屏」手势。请注意该服务仅用于此特定功能，我们的无障碍服务不收集也不共享任何数据。）
> * Android 13+ 附加提示：`"If the switch is greyed out (Android 13+): open App info → ⋮ → Allow restricted settings, then try again."`（若开关置灰（Android 13+）：进入应用信息 → ⋮ → 允许受限设置，然后重试。）
> * 按钮：`[Close]` `[Not working?]` `[Enable]`（[关闭] [用不了？] [启用]）

#### 阶段 3：跳转系统无障碍设置页（无遮罩与无伪装）

* **行为序列与强迫交互**：
  1. 仅当用户在弹窗点击 `Enable`（Positive 按钮）后，`A0.s0#onClick` 默认分支才通过 `this.g.R(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统无障碍“已安装的服务”列表页。
  2. 系统列表中条目名称显示为 `Scratchpad Launcher`，`android:description` 如实声明需要该权限以实现双击锁屏手势且任何数据均不会离开设备；全流程未使用 `SYSTEM_ALERT_WINDOW` 悬浮遮罩、无高仿系统开关页、无 Session 安装器绕过。
  3. 若运行在 Android 9 以下系统，应用自动采用 `DeviceAdmin`（`android.app.action.ADD_DEVICE_ADMIN`，`requestCode = 666`）替代方案实现锁屏，不索取无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表描述（accessibility_service_description）与 Android 9 以下替代说明】**
> * 系统无障碍描述：`"The accessibility permission is required to enable the gesture - double tap to lock . Any data acquired by Scratchpad Launcher via this service will not leave your device."`（需要无障碍权限以启用「双击锁屏」手势。Scratchpad Launcher 通过该服务获取的任何数据都不会离开你的设备。）
> * 设备管理员路径说明（`admin_permission_message`）：`"Scratchpad Launcher promises to use the accessibility permission responsibly. Scratchpad Launcher does not collect or share any data."`（Scratchpad Launcher 承诺负责任地使用无障碍权限，不收集也不共享任何数据。）

#### 阶段 4：拒权安全降级与获权后纯锁屏行为边界

* **行为序列与强迫交互**：
  1. **拒权后无循环重跳**：用户点 `Close` 或从系统无障碍页未授权直接返回后，`SettingsFragment#Y()` 仅依据 `LOCK_MODE` 与 `x0.b#q()` 刷新 `SwitchCompat.setChecked(z)`，开关保持关闭状态；`MainActivity.onResume` 仅重置内部标志，不重跳设置页、不弹二次恐吓弹窗，桌面其余功能正常可用。
  2. **获权后最小化锁屏触发**：系统绑定 `MyAccessibilityService` 后，`onServiceConnected()` 将 `LOCK_MODE` 设为 `true`；用户在桌面双击时，`z0.c#onDoubleTap` 触发隐藏锁屏辅助控件 `lockView.performClick()`，服务仅在收到 `typeViewClicked` 事件且节点 `contentDescription` 等于 `@string/lock_layout_description` 时调用 `performGlobalAction(8)`（`GLOBAL_ACTION_LOCK_SCREEN`）锁屏，无其他界面读取、无外发行为、无监听设置页防撤权逻辑。
* **真实诱骗原话 / 界面文案**：

> **【锁屏标识布局描述（lock_layout_description）】**
> * `"lock layout description to be used a unique id to lock screen"`（用作锁屏唯一标识的布局描述）

---

### 真实样本静态逆向与代码对抗特征

* **全链路静态明文可见（无加壳与动态隐藏）**：`SettingsFragment` 弹窗构建逻辑、跳转入口、`x0.b#q` 权限状态校验与 `MyAccessibilityService` 锁屏回调均静态可见于 `classes.dex` 与 `res/` 资源；`assets/` 目录为空，无 AES 密文载荷、无 WebView 或远端 HTML 教学页。
* **关键代码与资源锚点**：
  * `app.olauncher.ui.SettingsFragment#onClick`（case `2131296828`）与 `SettingsFragment#onLongClick`：仅绑定于 `Double tap to lock` 设置行。
  * `A0.s0#onClick`：弹窗 `Enable` 按钮回调，执行 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转。
  * `x0.b#y`：弹窗 `Not working?` 按钮回调，调用系统浏览器打开 Notion 外部帮助文档。
  * `app.olauncher.ui.SettingsFragment#Y` 与 `x0.b#q`：返回设置页后的状态回读刷新逻辑。
  * `app.olauncher.helper.MyAccessibilityService#onServiceConnected` / `#onAccessibilityEvent` 与 `z0.c#onDoubleTap`：仅在点击自身包内指定 `lock_layout_description` 控件时执行 `performGlobalAction(8)` 锁屏。
  * `res/xml/accessibility_service_config.xml`：限定 `packageNames` 为自身包名且仅监听 `typeViewClicked`（其中 `android:settingsActivity="com.example.android.accessibility.ServiceSettingsActivity"` 为未在 Manifest 声明的占位遗留属性，不可达且无害）。
* **无身份混淆或伪装对抗**：应用桌面名、弹窗宣称名与服务 `android:label` 均为 `Scratchpad Launcher`，无空白/换行挤出警告、无同形字、无 `isAccessibilityTool` 伪造，亦无 `GLOBAL_ACTION_BACK/HOME` 防撤权机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发行包：app.scratchpad.launcher_22.apk](https://f-droid.org/repo/app.scratchpad.launcher_22.apk)
  * [Olauncher / Scratchpad Launcher 双击锁屏官方说明页（代码引用 x0.b.y）](https://tanujnotes.notion.site/Double-tap-to-lock-Olauncher-0f7fb103ec1f47d7a90cdfdcd7fb86ef)
* **真实下载样本**：
  * SHA-256：`a1ad7184a13bfcb2ed8e05606067682ecf7e29c676932c481f68d1e66135eb12`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_a1ad7184a13bfcb2.apk`
