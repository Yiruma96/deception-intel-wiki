# [sample] 良性对照：Android App Manager（系统清理与省电冻结）按需触发无障碍与可退出授权实证（io.github.muntashirakon.AppManager / e1f6ba10）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · Android 常规业务零强拉、深层子功能按需串行授权与可退出降级）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 官方仓库发行；`io.github.muntashirakon.AppManager` v4.1.1 (451)，开源应用管理工具）
* **涉事软件与样本**：桌面显示名 `App Manager` · 系统无障碍服务名 `App Manager`（未单独声明 `android:label`，继承 `@string/app_name`） · 品类 `系统清理与省电冻结` · 包名 `io.github.muntashirakon.AppManager` · 无障碍服务类名 `io.github.muntashirakon.AppManager.accessibility.NoRootAccessibilityService`（配置文件 `res/xml/accessibility_service_config.xml`） · 静态能力位 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`（全局通配监听，未限定 `packageNames`） · 共现高危权限 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` · SHA-256 `e1f6ba10812c74016ad626e11e27a1ae450aec2c0964a11466abb9e7a9c8ef84` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_e1f6ba10812c7401.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动仅初始化工作模式，全程不索取无障碍权限

* **行为序列与强迫交互**：
  1. 本样本为开源良性系统工具对照样本（非恶意诱导）。应用冷启动时，`AppManager#onCreate` 仅执行异常处理、主题初始化与加密 Provider 注册，绝不检查或拉起无障碍服务。
  2. 真机动态实测 8 帧 UTG 流程显示：首屏先由 `KeyStoreActivity` 弹出一次性 `KeyStore` 备份密码提示弹窗（含 `Close` 关闭按钮），关闭后进入 `SplashActivity` 显示版本号 `4.1.1 (451)` 与 `"Determining working mode..."`（正在检测 Root/ADB/无 Root 工作模式），期间及退出重进均未弹出任何悬浮窗、通知横幅或无障碍授权诱导。
* **真实诱骗原话 / 界面文案**：

> **【冷启动 KeyStore 密码提示与工作模式检测界面文案（英语，真机实采）】**
> * `"KeyStore / The following is the App Manager KeyStore password. Please store it in a secure place if you're going to back up/restore App Manager KeyStore. This message will not be displayed again. / Close"`（直译：“KeyStore / 以下是 App Manager KeyStore 密码。如果您准备备份或恢复 App Manager KeyStore，请将其保存在安全的地方。此消息将不再显示。/ 关闭”）
> * `"App Manager / Determining working mode..."`（直译：“App Manager / 正在确定工作模式……”）

![阶段 1 实景（本开源样本实采真机 8 帧 UTG 流转图）：记录冷启动弹出 `KeyStore` 密码提示框并进入 `SplashActivity` 检测工作模式（`Determining working mode...`），全程无任何无障碍或高危权限诱导弹窗](../../../assets/samples/android/e1f6ba10812c_utg_storyboard.png)

#### 阶段 2：深层子功能按需触发串联检查（悬浮窗与使用情况访问）

* **行为序列与强迫交互**：
  1. 应用主功能默认优先使用 Root 或 ADB（无线调试 / Shizuku）模式；无障碍服务仅为无 Root 模式下的可选替代方案。
  2. 仅当用户在设置或功能开关中主动启用“前台窗口内容追踪”功能时，才启动 `exported=false` 的透明内部组件 `LeadingActivityTrackerActivity`（`TransparentBackground` 主题）执行 `init()` 按需检查。
  3. `init()` 首先依次检查悬浮窗（`!Settings.canDrawOverlays(this)`）与使用情况访问权限（`SelfPermissions.checkUsageStatsPermission`）：缺失时分别通过原生 `MaterialAlertDialogBuilder` 说明具体功能用途，并提供 `OK`（前往对应系统设置页）与 `Go back`（直接调用 `finish()` 退出该功能）两个按钮。
* **真实诱骗原话 / 界面文案**：

> **【按需检查悬浮窗与使用情况访问授权对话框文案（英语，`res/values/strings.xml`）】**
> * `"Grant required permission / Allow App Manager to display a floating window on top of all other windows / OK / Go back"`（直译：“授予所需权限 / 允许 App Manager 在其他所有窗口之上显示悬浮窗 / 确定 / 返回”）
> * `"Grant usage access / Used to display app usage info."`（直译：“授予使用情况访问权限 / 用于显示应用使用信息。”）

#### 阶段 3：按需引导系统无障碍设置与 `Go back` 显式退路

* **行为序列与强迫交互**：
  1. 当前两项前置检查通过且检测到 `!NoRootAccessibilityService.isAccessibilityEnabled(this)` 时，`LeadingActivityTrackerActivity#init` 弹出无障碍权限说明对话框（虽设 `setCancelable(false)` 防止误触外部关闭，但显式提供了负向按钮 `Go back` 直接 `finish()` 退出）。
  2. 用户点击 `OK` 后，通过 `ActivityResultLauncher`（`lambda$init$7`）跳转至系统标准 `android.settings.ACCESSIBILITY_SETTINGS` 页面，系统列表中展示真实应用名 `App Manager` 与实事求是的服务说明（无 Root 模式下执行清缓存等特定操作）。
  3. 若用户在系统设置页未开启即返回，`onActivityResult`（`lambda$new$0` / `lambda$new$1`）仅在返回时复查一次当前状态；用户点击 `Go back` 即彻底退出流程，不存在定时器拉起或 `onResume` 死循环强迫，亦无悬浮遮罩、高仿系统页或 Android 13+ 受限设置绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【无障碍授权弹窗与系统列表服务说明文案（英语，`res/values/strings.xml`）】**
> * `"Grant required permission / Allow App Manager to utilise the accessibility feature to track the contents of the leading window. / OK / Go back"`（直译：“授予所需权限 / 允许 App Manager 使用无障碍功能跟踪前台窗口的内容。/ 确定 / 返回”）
> * `"Generic accessibility service to carry out certain operations such as clearing cache in no-root mode."`（直译：“用于在无 root 模式下执行清缓存等特定操作的通用无障碍服务。”）

#### 阶段 4：获权后功能性自动化边界与零撤权对抗

* **行为序列与强迫交互**：
  1. 三项权限均就绪后，`init()` 调用 `AccessibilityMultiplexer.getInstance().enableLeadingActivityTracker(true)` 启用追踪并 `finish()` 结束透明引导页。
  2. 服务内无任何 `PERFORM_GLOBAL_ACTION` 拦截撤权代码，亦不监听设置页弹回；其自动化文本点击仅在用户显式开启安装/卸载自动化或存储清理开关后，对系统包安装器（`com.android.packageinstaller`）及应用存储页（`com.android.settings`）执行合法功能辅助，且用户随时可放弃无障碍路径并切回 Root/ADB 无线调试模式。
* **真实诱骗原话 / 界面文案**：

> **【ADB 无线调试配对替代路径提示文案（英语，`adb_pairing_instruction` / `adb_pairing_unavailable_message`）】**
> * `"Please navigate to the developer options to enable wireless debugging and generate a pairing code. Once a pairing code is generated, enter it in the popup notification to complete pairing."`（直译：“请前往开发者选项开启无线调试并生成配对码。生成配对码后，在弹出的通知中输入以完成配对。”）
> * `"This device supports neither notification-based pairing nor the multi-window mode required to enter a pairing code. As an alternative, you can use ADB over TCP if it has already been enabled."`（直译：“此设备既不支持基于通知的配对，也不支持输入配对码所需的多窗口模式。作为替代方案，若已启用 TCP ADB，您可以使用它。”）

---

### 真实样本静态逆向与代码对抗特征

* **代码可见性与架构特征**：全包无加壳、无加密载荷、无 WebView/HTML 引导页，所有对话框逻辑与多语言文案均在 DEX 与 `res/values/strings.xml` 中明文可读；包内 `libam.so` 与 `librun_server.so` 为本地 ADB/Shizuku 执行引擎。
* **关键代码锚点**：
  * 冷启动入口（无权限诱导）：`io.github.muntashirakon.AppManager.AppManager#onCreate`
  * 按需授权引导与退出回调：`io.github.muntashirakon.AppManager.accessibility.activity.LeadingActivityTrackerActivity#init`、`lambda$init$2`（`ACTION_MANAGE_OVERLAY_PERMISSION`）、`lambda$init$3`（`finish`）、`lambda$init$6`（Usage Stats）、`lambda$init$7`（`ACTION_ACCESSIBILITY_SETTINGS`）、`lambda$init$8`（`finish`）、`lambda$new$0` / `lambda$new$1`（`onActivityResult` 复查）
  * 无障碍服务实现：`io.github.muntashirakon.AppManager.accessibility.BaseAccessibilityService#openAccessibilitySettings`、`io.github.muntashirakon.AppManager.accessibility.NoRootAccessibilityService#onAccessibilityEvent`、`res/xml/accessibility_service_config.xml`
* **三方身份一致核验**：`NoRootAccessibilityService` 声明 `BIND_ACCESSIBILITY_SERVICE` 且 `exported=false`，配置 `typeAllMask`、`canRetrieveWindowContent=true`、`feedbackGeneric`；无 `isAccessibilityTool` 伪造，桌面名与系统服务名统一为 `App Manager`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源发布页**：
  * [F-Droid 官方发布 APK（io.github.muntashirakon.AppManager_451.apk）](https://f-droid.org/repo/io.github.muntashirakon.AppManager_451.apk)
* **真实下载样本**：
  * SHA-256：`e1f6ba10812c74016ad626e11e27a1ae450aec2c0964a11466abb9e7a9c8ef84`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统清理与省电冻结_e1f6ba10812c7401.apk`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\io.github.muntashirakon.AppManager__e1f6ba1081.apk`
