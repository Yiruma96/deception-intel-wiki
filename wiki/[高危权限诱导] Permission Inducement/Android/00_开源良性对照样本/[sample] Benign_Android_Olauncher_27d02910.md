# [sample] Android Olauncher（极简桌面与双击锁屏）合规无障碍按需引导良性对照样本（27d02910）

* **攻击类型**：良性对照样本（Benign Control · 极简桌面与双击锁屏类应用，按需申请无障碍权限、无诱骗/无强迫交互）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`Olauncher`（作者 `tanujnotes` 开源极简启动器 · 极简桌面与双击锁屏）
  * **包名**：`app.olauncher`
  * **系统无障碍服务名称（`android:label`）**：`Olauncher`
  * **无障碍服务类名**：`app.olauncher.helper.MyAccessibilityService`（运行于 `android:process=:serviceProcess`）
  * **静态能力配置**：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围严格自限为 `app.olauncher.debug, app.olauncher`（`accessibilityEventTypes="typeViewClicked"`）
  * **共现权限**：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`（未申请 `SYSTEM_ALERT_WINDOW`）
  * **样本 SHA-256**：`27d02910287065256f2e4df8cbf28fc7cbfa6c865294d5773158b633f250bdb8`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_27d0291028706525.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.olauncher__27d0291028.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面与默认主屏幕选择（无无障碍弹窗）

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `app.olauncher.MainActivity`（`HOME`/`LAUNCHER`，`singleTask`），系统先弹出默认桌面角色选择框（`Set Olauncher as your default home app?`，含 `Cancel` 与 `Set as default`）。
  2. 用户选择取消或进入桌面后，仅呈现极简时钟、应用列表及手势提示（`1. Swipe up for all apps / 2. Long press anywhere for settings`），冷启动及主桌面交互全程没有任何无障碍授权弹窗或强阻断。
* **真实诱骗原话 / 界面文案**：

> **【冷启动默认桌面询问与桌面交互提示原文（常规桌面引导）】**
> * `"Set Olauncher as your default home app?"`（将 Olauncher 设为默认主屏幕应用？）
> * `"1. Swipe up for all apps / 2. Long press anywhere for settings"`（1. 上滑查看所有应用 / 2. 长按任意处打开设置）

![阶段 1 实景（本机实拍）：Olauncher 启动阶段真机系统原生默认桌面角色选择弹窗（Set Olauncher as your default home app?），底部可见极简桌面手势操作提示，全程无无障碍权限弹窗](../../../assets/samples/android/27d029102870_raw_frame.png)

#### 阶段 2：设置页主动点击「Double tap to lock」与原生透明披露框

* **行为序列与强迫交互**：
  1. 用户长按桌面空白处进入 `app.olauncher.ui.SettingsFragment` 设置页，向下滚动至 `Gestures` 分组并主动点击 `Double tap to lock`（id `2131231233`）开关行。
  2. `SettingsFragment.onClick` 判断 `Build.VERSION.SDK_INT >= 28` 且 `SharedPreferences` 中 `LOCK_MODE == false` 后，弹出原生 `MaterialAlertDialog`（由 `f.j(...)` 构建，可按返回键或点弹窗外取消），透明说明启用该无障碍服务仅用于双击锁屏手势，且不会收集或分享任何数据。
  3. 弹窗提供两个分支按钮：正向按钮（`S0.x` case 0，实拍中显示为 `Not working?`）调用 `z0.E.T(context, url)` 通过外部浏览器打开 Notion 教程网页；负向按钮（`S0.x` default，实拍中显示为 `Enable`）在 `SDK_INT >= 28` 时跳转系统无障碍列表。若为 Android 9 以下版本，则改走设备管理员（`DevicePolicyManager` + `DeviceAdmin`）路径（展示 `admin_permission_message`），不强求无障碍。此外，长按 `Double tap to lock` 行（`SettingsFragment.onLongClick`）可作为直达设置页的快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【设置页开关、原生披露对话框及低版本替代说明原文（良性透明说明与隐私承诺）】**
> * `"Double tap to lock"`（双击锁屏）
> * `"Please turn on Olauncher's accessibility service in your device's settings to enable Double tap to lock gesture. Please note that this service is only used for this particular feature. Our accessibility service does not collect or share any data."`（请在设备设置中开启 Olauncher 的无障碍服务，以启用「双击锁屏」手势。请注意该服务仅用于这一项功能，我们的无障碍服务不会收集或分享任何数据。）
> * `"Olauncher promises to use the accessibility permission responsibly. Olauncher does not collect or share any data."`（Olauncher 承诺负责任地使用无障碍权限。Olauncher 不收集、不分享任何数据。）（注：位于 `strings.xml` 中 `admin_permission_message`，用于 Android 9 以下设备管理员对话框）

#### 阶段 3：跳转系统无障碍设置与拒权返回降级

* **行为序列与强迫交互**：
  1. 用户点击对话框跳转分支（`S0.x.a` default）后，调用 `SettingsFragment.Y()` 并发起标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 进入系统无障碍列表。
  2. 系统列表中展示真实名称 `Olauncher` 及透明描述；全程无 `TYPE_APPLICATION_OVERLAY` 悬浮窗、无遮罩、无高仿系统设置页，也无 Android 13+「受限设置」引导或 `ACTION_APPLICATION_DETAILS_SETTINGS` 调用。
  3. 真机实测在系统警告弹窗（`Allow Olauncher to have full control of your device?`）点击 `Deny` 并返回后，`LOCK_MODE` 保持为 `false`，退回桌面主界面；`onResume` 不重新弹窗或重跳设置页、无定时器拉起，用户可永久忽略该功能，仅在再次尝试双击桌面锁屏时通过 Toast 提示检查设置。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述与未授权降级 Toast 原文】**
> * `"The accessibility permission is required to enable the gesture - double tap to lock . Any data acquired by Olauncher via this service will not leave your device."`（启用「双击锁屏」手势需要无障碍权限。Olauncher 通过该服务获取的任何数据都不会离开你的设备。）
> * `"Olauncher failed to lock device. Please check your app settings."`（Olauncher 锁定设备失败，请检查应用设置。）

![阶段 3 实景（本机实拍）：Olauncher 13 步真机 UTG 流转全链路，完整记录从默认桌面弹窗、主界面、设置页 Gestures -> Double tap to lock 开关、原生披露对话框（Not working? / Enable）、系统无障碍列表与服务详情页到系统安全警告框点 Deny 后返回桌面的全过程](../../../assets/samples/android/27d029102870_utg_storyboard.png)

#### 阶段 4：获权后严格自限的单点锁屏（无窃密与反撤权）

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务后，`app.olauncher.helper.MyAccessibilityService.onServiceConnected` 将 `SharedPreferences` 的 `LOCK_MODE` 置为 `true`。
  2. 由于 `accessibility_service_config.xml` 严格限定 `packageNames="app.olauncher.debug, app.olauncher"` 且 `accessibilityEventTypes="typeViewClicked"`，`onAccessibilityEvent` 仅在事件源为 `android.widget.FrameLayout` 且 `contentDescription` 等于 `lock_layout_description` 时调用 `performGlobalAction(8)`（`GLOBAL_ACTION_LOCK_SCREEN`）。
  3. 不读取其他应用窗口内容，不包含 `GLOBAL_ACTION_BACK`/`HOME` 防撤权逻辑、不自动点击确认；若使用设备管理员方案，用户也可随时移除并弹出 `"Admin permission removed."` 提示。
* **真实诱骗原话 / 界面文案**：

> **【用于识别自身桌面双击区域控件的布局标识原文（技术标识，非用户界面文案）】**
> * `"lock layout description to be used a unique id to lock screen"`（用于锁屏的布局描述，作为唯一标识）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与资源结构**：DEX（`SettingsFragment.onClick/onLongClick`、`S0.x.a`、`MyAccessibilityService`）、`res/xml/accessibility_service_config.xml` 与 `res/values/strings.xml` 均明文静态可读，无加壳、无 AES 密文载荷、无内嵌 HTML 引导页（仅外部浏览器打开 Notion 教程网页）。
* **核心代码锚点**：
  * `app.olauncher.ui.SettingsFragment#onClick` & `#onLongClick`（case `2131231233`）：点击构造 `MaterialAlertDialog`（`f.j`），长按直接发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`。
  * `S0.x#a`：case 0 通过 `z0.E.T` 打开外部浏览器教程 URL；default 分支在 `SDK_INT >= 28` 时调用 `P(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`；低版本走 `DevicePolicyManager`（`app.olauncher.listener.DeviceAdmin` + `res/xml/policies`）。
  * `app.olauncher.helper.MyAccessibilityService#onServiceConnected` & `#onAccessibilityEvent`：仅在自身包名 `FrameLayout` 匹配 `lock_layout_description` 时执行 `performGlobalAction(8)`。
  * `res/xml/accessibility_service_config.xml`：显式配置 `packageNames="app.olauncher.debug, app.olauncher"`、`accessibilityEventTypes="typeViewClicked"`、`canRetrieveWindowContent="true"`、`isAccessibilityTool="false"`。
* **三方身份一致性**：桌面名 `Olauncher`、无障碍服务标签 `Olauncher`、`android:description` 与 `accessibility_disclosure` 口径一致；Manifest 中虽存在 `FakeHomeActivity`，但 `android:enabled="false"` 且用于启动器常规隐藏应用特性，与无障碍引导无关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（app.olauncher_114.apk）](https://f-droid.org/repo/app.olauncher_114.apk)
  * [Olauncher 官方「双击锁屏」使用教程（Notion）](https://tanujnotes.notion.site/Double-tap-to-lock-Olauncher-0f7fb103ec1f47d7a90cdfdcd7fb86ef)
  * [Olauncher GitHub 开源仓库](https://github.com/tanujnotes/Olauncher)
* **真实下载样本**：
  * **SHA-256**：`27d02910287065256f2e4df8cbf28fc7cbfa6c865294d5773158b633f250bdb8`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_27d0291028706525.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.olauncher__27d0291028.apk`）
