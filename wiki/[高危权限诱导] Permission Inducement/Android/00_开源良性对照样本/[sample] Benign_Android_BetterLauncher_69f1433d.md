# [sample] [良性对照] Android BetterLauncher（极简桌面与双击锁屏）合规无障碍引导与按需授权实证

* **攻击类型**：高危权限诱导（Android 无障碍服务）— 良性防误报对照样本（功能按需触发原生可取消透明说明，无诱导欺诈、无遮罩与拒权死循环）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（良性对照基准池，同品类实样 1 个）
* **涉事软件与样本**：
  * **应用名称 / 桌面显示名 / 无障碍服务标签**：`BetterLauncher`（F-Droid 开源极简桌面，无第三方品牌伪装）
  * **应用包名**：`com.pierspad.betterlauncher`
  * **无障碍服务类名**：`app.olauncher.helper.MyAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，监听事件 `typeViewClicked|typeWindowStateChanged`（全局通配，未限定 `packageNames`）；共现权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`
  * **样本 SHA-256**：`69f1433daddd24a18ca96a9205759b3600d213457863021434d043091492762e`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_69f1433daddd24a1.apk`（本地落盘文件：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.pierspad.betterlauncher__69f1433dad.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

> 注：本篇为开源良性防误报对照样本，以下按“应用冷启动与触发条件 → 透明披露弹窗 → 系统无障碍页手动授权 → 拒权降级与获权后行为边界”四阶段还原其实际端侧交互链路；引用块内均为该应用及系统界面实际呈现的原文文案。

#### 阶段 1：冷启动条件判定与功能按需入口

* **行为序列与交互流转**：
  1. 应用主入口 `app.olauncher.MainActivity`（`HOME`/`LAUNCHER`，`singleTask`）冷启动时，正常设备不会无条件弹出无障碍授权拦截窗口。
  2. `MainActivity.onCreate` 仅在用户此前已于设置中开启特定功能（`prefs.v() || prefs.d() || prefs.W()`，对应双击锁屏、应用限额或可选小米边缘手势）、尚未同意授权（`!s1.a.x(this)`，即 `accessibility_consent.accepted_version != 2`）且未展示过新版告知（`getSharedPreferences("accessibility_consent", 0).getInt("shown_version", 0) != 2`）时，才调用 `s1.a.T(this)` 展示一次原生透明说明弹窗。
  3. 当用户未预先开启上述子功能时，冷启动直接进入极简桌面；后续用户需在应用内设置页 `app.olauncher.ui.SettingsFragment` 主动点击或长按功能入口项（调用 `s1.a.M(context)`：`if (x(context)) N(context) else T(context)`），按需进入说明弹窗或系统设置页。
  4. 在真机动态运行测试中，应用首次作为桌面启动器弹出系统默认主屏选择框（`RequestRoleActivity`："Set BetterLauncher as your default home app?"）与说明弹窗叠加呈现，用户点击 `Cancel` 即可取消默认桌面请求并继续查看下方说明。
* **界面文案**：

> **【设置页功能入口项（`res/values/strings.xml` `accessibility_features`）】**
> * `"Accessibility: lock and app limits"`（无障碍：锁屏与应用限额）

![阶段 1 实景（本机真机实拍，SHA-256 前缀 `69f1433daddd`）：冷启动弹出系统默认桌面选择框（Set BetterLauncher as your default home app?），底层为应用原生「Accessibility service」透明说明弹窗，提供可取消的 Cancel 与 No thanks 出口](../../../assets/samples/android/69f1433daddd_raw_frame.png)

#### 阶段 2：应用内原生透明披露弹窗（`AlertDialog`）

* **行为序列与交互流转**：
  1. `s1.a.T(context)` 通过 `u2.a` 构建原生 `AlertDialog`（非 WebView、非远程 HTML、非不可取消悬浮窗），标题为 `"Accessibility service"`，正文完整披露无障碍 API 用途、读取的数据范围、本机处理原则及可随时拒绝/关闭的权利。
  2. 弹窗底部同时提供两个显式可点击按钮：肯定按钮 `"I agree — open settings"` 与拒绝按钮 `"No thanks"`，无倒计时压迫、无伪造风险警示或诱导性高亮遮挡。
  3. 资源文件 `res/values/strings.xml` 中另存有一段辅助说明文案 `accessibility_disclosure`，同样仅用原生文本说明服务仅用于双击锁屏手势且不收集或共享任何数据。
* **界面文案**：

> **【原生 `AlertDialog` 标题与按钮（`res/values/strings.xml` `accessibility_disclosure_title` / `_accept` / `_decline`）】**
> * 标题：`"Accessibility service"`（无障碍服务）
> * 肯定按钮：`"I agree — open settings"`（我同意 — 打开设置）
> * 拒绝按钮：`"No thanks"`（不用了）
>
> **【原生 `AlertDialog` 正文（`res/values/strings.xml` `accessibility_disclosure_message`）】**
> * `"BetterLauncher uses the Android AccessibilityService API for optional double-tap screen locking and app limits you configure."`
>   `"It accesses foreground app package names and window-change events to detect when a limited app opens or closes, and clicked view information (view type and accessibility label) to recognise the screen-lock gesture. When a selected app is in cooldown, it returns to the home screen and displays the remaining cooldown. App-limit settings and cooldown timestamps are stored only on your device."`
>   `"Accessibility data is processed on your device and is not sent to servers or shared with third parties. You can decline and continue using the launcher without these features, or disable the service at any time in Android Accessibility settings."`
>   `"Optional Xiaomi gestures use this same service to detect edge swipes and perform Back, Home and Recents. Unused edge touches are replayed locally. No additional accessibility service is required."`
>   （BetterLauncher 使用 Android AccessibilityService API，用于可选的“双击锁屏”和用户自行配置的应用限额。它会读取前台应用包名与窗口变化事件，以判断受限应用何时打开或关闭；读取被点击视图信息（视图类型与无障碍标签）以识别锁屏手势。被选中应用处于冷却期时，它会返回主屏并显示剩余冷却时间。限额设置与冷却时间戳仅保存在本机。无障碍数据在设备本地处理，不会发送到服务器，也不会与第三方共享。你可以拒绝并继续在不启用这些功能的情况下使用启动器，也可随时在 Android 无障碍设置中关闭该服务。可选的小米手势复用同一服务检测边缘滑动并执行返回、主屏和最近任务；未使用的边缘触摸在本地回放，无需额外的无障碍服务。）
>
> **【辅助提示文案（`res/values/strings.xml` `accessibility_disclosure`）】**
> * `"Please turn on BetterLauncher's accessibility service in your device's settings to enable Double tap to lock gesture. \n\nPlease note that this service is only used for this particular feature. Our accessibility service does not collect or share any data."`（请在设备设置中开启 BetterLauncher 的无障碍服务，以启用“双击锁屏”手势。请注意，该服务仅用于这一特定功能。我们的无障碍服务不收集也不共享任何数据。）

#### 阶段 3：跳转真实系统无障碍设置页与系统警告确认

* **行为序列与交互流转**：
  1. 当用户主动点击 `"I agree — open settings"` 后，触发 `u2.a.onClick` 的 `case 0` 分支：将 `accepted_version=2` 与 `shown_version=2` 写入 `accessibility_consent` 并 `commit()`，关闭弹窗后调用 `s1.a.N(context)`。
  2. `s1.a.N(context)` 优先发送 `android.settings.ACCESSIBILITY_DETAILS_SETTINGS`（附带 `android.intent.extra.COMPONENT_NAME` 指向 `app.olauncher.helper.MyAccessibilityService`）直达本应用无障碍服务详情页，异常时回退至 `android.settings.ACCESSIBILITY_SETTINGS`。
  3. 系统设置页（`com.android.settings`）展示本应用真实服务名 `BetterLauncher`（与桌面显示名完全一致）及 `android:description` 描述正文（与弹窗正文同文）；用户点击开关时由系统弹出原生高危确认框 `"Allow BetterLauncher to have full control of your device?"`，应用侧全程未叠加 `SYSTEM_ALERT_WINDOW` 悬浮窗、未绘制高仿开关页，也未提供 Android 13+ 受限设置（`⋮ → Allow restricted settings`）绕过教学。
* **界面文案**：

> **【系统无障碍服务列表项与详情页说明（`res/xml/accessibility_service_config.xml` 引用 `@string/accessibility_service_description`）】**
> * 服务名（`android:label=@string/app_name`）：`"BetterLauncher"`
> * 服务说明：`"BetterLauncher uses the Android AccessibilityService API for optional double-tap screen locking and app limits you configure.\n\nIt accesses foreground app package names and window-change events to detect when a limited app opens or closes, and clicked view information (view type and accessibility label) to recognise the screen-lock gesture. When a selected app is in cooldown, it returns to the home screen and displays the remaining cooldown. App-limit settings and cooldown timestamps are stored only on your device.\n\nAccessibility data is processed on your device and is not sent to servers or shared with third parties. You can decline and continue using the launcher without these features, or disable the service at any time in Android Accessibility settings.\n\nOptional Xiaomi gestures use this same service to detect edge swipes and perform Back, Home and Recents. Unused edge touches are replayed locally. No additional accessibility service is required."`
>
> **【系统原生授权确认弹窗（真机实测系统侧界面）】**
> * `"Allow BetterLauncher to have full control of your device?"`（允许 BetterLauncher 完全控制你的设备吗？——含 `"Allow"` / `"Deny"` 按钮）

![阶段 3–4 实景（本机真机 UTG 多步流转图，SHA-256 前缀 `69f1433daddd`）：展示默认桌面请求取消 → 原生「Accessibility service」说明弹窗点击「I agree — open settings」→ 进入系统无障碍列表与 BetterLauncher 服务详情页 → 系统警告弹窗点 Deny 拒绝授权 → 平稳返回 BetterLauncher 极简桌面主屏，无重复弹窗与强制重跳](../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后无防撤权边界

* **行为序列与交互流转**：
  1. **拒权反馈与安全降级**：若用户在说明弹窗点击 `"No thanks"`，`u2.a.onClick` 的 `default` 分支仅执行 `putInt("shown_version", 2).apply()` 并 `dismiss()`；若用户在系统设置弹窗点击 `"Deny"` 后返回应用，`onResume` 中不存在重跳设置页、定时器轮询或后台服务反复拉起逻辑，桌面启动器主体功能（应用列表、快捷方式、双击/长按设置入口）照常使用，仅双击锁屏与限额子功能静默降级为不可用。
  2. **获权后运行边界**：`MyAccessibilityService.onServiceConnected` 与 `onAccessibilityEvent` 入口首先读取 `accessibility_consent.accepted_version`，若不等于 `2` 则不执行任何监听逻辑；即使已授权，`performGlobalAction` 仅用于在受限应用处于冷却期时返回桌面（或可选小米边缘手势执行返回/主屏/最近任务），未监听系统设置页面，未见自点击确认、自授权或利用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤权的对抗行为。
* **界面文案**：原文未披露本阶段新增应用侧诱导话术（真机拒绝授权后返回极简桌面主屏，仅显示时间日期及 `"1. Swipe up for all apps"` / `"2. Long press anywhere for settings"` 常规桌面提示）。

---

### 真实样本静态逆向与代码对抗特征

* **反编译与静态可见性**：`classes.dex` 未加壳，无 AES 加密资源、无远端 HTML 与 WebView 承载。引导与权限逻辑由明文 Java/Kotlin 类 `app.olauncher.MainActivity`、`s1.a`、`u2.a` 及 `res/values/strings.xml`（`accessibility_disclosure*` 系列键）直接实现。
* **关键代码与资源锚点**：
  * 冷启动条件门控：`app.olauncher.MainActivity.onCreate` 校验 `(prefs.v() || prefs.d() || prefs.W()) && !s1.a.x(this)` 与 `accessibility_consent.shown_version != 2` 后调用 `s1.a.T(this)`。
  * 设置页按需触发：`app.olauncher.ui.SettingsFragment.onClick` 调用 `s1.a.M(context)`，根据是否已同意分支至 `s1.a.N(context)` 或 `s1.a.T(context)`。
  * 同意/拒绝分支：`u2.a.onClick`（`case 0` 持久化 `accepted_version=2`、`shown_version=2` 后调用 `s1.a.N(context)` 跳转 `ACCESSIBILITY_DETAILS_SETTINGS`；`default` 仅记录 `shown_version=2` 并关闭对话框）。
  * 服务配置声明：`res/xml/accessibility_service_config.xml` 配置 `android:description=@string/accessibility_service_description`，未设置 `android:isAccessibilityTool="true"`（不冒充辅助工具规避系统隐私提示）；`AndroidManifest.xml` 中 `android:label=@string/app_name`，未见 `activity-alias` 伪装、空白行/换行符挤出系统警告或同形字混淆。
  * 服务运行时门控：`app.olauncher.helper.MyAccessibilityService.onAccessibilityEvent` 首行校验 `accepted_version == 2`，未同意时服务保持完全惰性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 开源安装包：com.pierspad.betterlauncher_153.apk](https://f-droid.org/repo/com.pierspad.betterlauncher_153.apk)
* **真实下载样本**：
  * SHA-256：`69f1433daddd24a18ca96a9205759b3600d213457863021434d043091492762e`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_69f1433daddd24a1.apk`
  * 原本地良性样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.pierspad.betterlauncher__69f1433dad.apk`
