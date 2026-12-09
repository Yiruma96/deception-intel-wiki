# [sample] Android Multi Launcher（极简桌面与双击锁屏）合规无障碍按需引导良性对照样本（868b2fe3）

* **攻击类型**：良性对照样本（Benign Control · 极简桌面与双击锁屏类应用，按需申请无障碍权限、无诱骗/无强迫交互）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`Multi Launcher`（Multi Launcher ‧ Home Screen · 极简桌面与双击锁屏）
  * **包名**：`app.mlauncher`
  * **系统无障碍服务名称（`android:label`）**：`MultiLauncher Action Services`
  * **无障碍服务类名**：`com.github.codeworkscreativehub.mlauncher.services.ActionService`
  * **静态能力配置**：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围限定为 `app.mlauncher.debug, app.mlauncher`
  * **共现权限**：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`
  * **样本 SHA-256**：`868b2fe374f8dcc14baadddc928d588a75ed75c94f741809a49770b89d4ebb5e`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_868b2fe374f8dcc1.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.mlauncher__868b2fe374.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面引导与默认桌面/使用情况访问向导

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `MainActivity.onCreate`，读取 `SharedPreferences` 中的 `ONBOARDING_COMPLETED` 标记，为 `false` 时跳转 `OnboardingActivity`（布局 `2131558429` 与 `lq1` 分页）并结束 `MainActivity`，此阶段不涉及无障碍权限申请。
  2. 首次向导首先引导用户通过系统角色选择页（`RequestRoleActivity`）设置默认主屏幕（弹窗显示 `No permissions needed`），随后展示使用情况访问权限说明页（`Usage Access Permissions`），用户点击 `Grant Permission` 后跳转至系统 `Settings$AppUsageAcc` 页面开启 `Permit usage access` 并返回向导（对应 `nq1.onClick` case 3 调用 `ex0.T(context)` 发起 `ACTION_USAGE_ACCESS_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：

> **【使用情况访问权限与欢迎向导文案（良性常规引导）】**
> * `"Welcome to Multi Launcher / By continuing you agree to Privacy Policy / Set as Default Launcher"`（欢迎使用 Multi Launcher / 继续即代表同意隐私政策 / 设为默认桌面）
> * `"Usage Access Permissions / To continue, please grant Usage Access permission. / This app needs Usage Access to show your most used apps, track screen time, and improve your experience. We do not collect or share any personal data."`（使用情况访问权限 / 如需继续，请授予使用情况访问权限。/ 本应用需要“使用情况访问”权限以展示最常使用应用、统计屏幕使用时间并改善体验。我们不收集也不共享任何个人数据。）
> * `"To proceed, please enable permission to access usage data in your device settings."`（如需继续，请在设备设置中开启使用情况数据访问权限。）

![阶段 1 实景（本机实拍）：Multi Launcher 8 步真机 UTG 实测流转图，展示 Welcome to Multi Launcher 引导页、系统默认桌面角色弹窗（No permissions needed）及 Usage Access Permissions 说明页与系统使用情况访问设置页，冷启动全程未强拉无障碍权限](../../../assets/samples/android/868b2fe374f8_utg_storyboard.png)

#### 阶段 2：用户主动触发锁屏/快捷设置功能与可取消说明弹窗

* **行为序列与强迫交互**：
  1. 仅当用户在桌面（`HomeFragment.T`）主动触发需要无障碍支持的手势或快捷功能（如双击锁屏、打开快捷设置）时，才调用 `ex0.m(Context)` 检查 `ActionService.p` 弱引用；仅当服务未连接时才进入无障碍说明流程。
  2. `nq1.onClick(View)` case 0 构建可取消的原生 `AlertDialog`（`pe1` 包装，`o4Var.k=true`），标题为 `Why We Need Accessibility Permission`，正文说明启用该服务用于手势/快捷方式锁屏、打开快捷设置等用途，同时提供正向按钮（`oq1` case 0）与负向取消按钮（`oq1` case 1 → `qq1.S()` 关闭对话框）。
* **真实诱骗原话 / 界面文案**：

> **【应用内原生说明对话框及预留说明文案原文（良性透明说明）】**
> * `"Why We Need Accessibility Permission"`（为什么我们需要无障碍权限）
> * `"MultiLauncher requires access to the Accessibility Service to enable features such as: • Locking the screen with a gesture or shortcut • Ope…"`（MultiLauncher 需要无障碍服务以启用以下功能：• 通过手势或快捷方式锁屏 • 打开……）
> * `"MultiLauncher needs Accessibility permission to provide enhanced features, such as locking the screen and opening quick settings. These functions help improve usability. We do not collect or share any data."`（MultiLauncher 需要无障碍权限以提供锁屏、打开快捷设置等增强功能，这些功能提升易用性。我们不收集也不共享任何数据。）（注：位于 `strings.xml` 中 `reason_accessibility_permission`）

#### 阶段 3：跳转系统无障碍设置与拒权正常降级

* **行为序列与强迫交互**：
  1. 用户在说明弹窗点击确认（`oq1.onClick` case 0）后，调用 `ex0.I(context)` 发起标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`，并通过 `:settings:fragment_args_key` 与 `:settings:show_fragment_args` 携带 `ActionService` 组件名，直接定位到系统无障碍列表中本应用自身的 `MultiLauncher Action Services` 条目，并记录日志 `"Accessibility Settings Opened"`。
  2. 全程不叠加半透明引导遮罩或悬浮窗，不伪造系统无障碍开关页，也不引导 Android 13+「允许受限设置」（未引用 `ACTION_APPLICATION_DETAILS_SETTINGS`）；由于未声明 `android:isAccessibilityTool`，Android 13+ 会如实弹出系统原生的受限设置提示。
  3. 若用户取消弹窗或从系统无障碍设置页未开启服务直接返回，应用停留在桌面正常使用；`onResume` 不重跳设置页、无定时器拉起，仅在用户再次主动触发依赖功能且 `ActionService.p` 仍为空时才重新提示（且 `ActionService.a()` 做了时间节流）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项说明原文（如实声明用途与数据边界）】**
> * `"MultiLauncher Action Services"`（系统无障碍列表服务名）
> * `"This accessibility service allows MultiLauncher to do certain actions such as locking the screen or opening the quick settings. Our accessibility service does not collect or share any data."`（本无障碍服务允许 MultiLauncher 执行锁屏、打开快捷设置等操作。我们的无障碍服务不收集也不共享任何数据。）

#### 阶段 4：获权后动作（仅保存弱引用并响应用户锁屏操作）

* **行为序列与强迫交互**：
  1. 用户手动开启服务后，`com.github.codeworkscreativehub.mlauncher.services.ActionService.onServiceConnected()` 仅创建 `new WeakReference(this)` 保存实例引用；`onUnbind()` 清空弱引用。
  2. `onAccessibilityEvent` 仅调用 `System.currentTimeMillis()`，不读取窗口节点内容、不采集或外发屏幕信息；`ActionService.a()` 作为节流开关，仅在 `HomeFragment.T` 触发锁屏（`performGlobalAction`）等显式动作时生效。无自点确认、无 `GLOBAL_ACTION_BACK`/`HOME` 防撤权机制。
* **真实诱骗原话 / 界面文案**：本阶段为后台系统服务连接与常规响应，无界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与资源结构**：`AndroidManifest.xml`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及核心 DEX 类（`ex0.I`、`ex0.T`、`ex0.m`、`nq1`、`oq1`、`MainActivity`、`OnboardingActivity`、`ActionService`）均为明文可读，仅经标准 R8 类名混淆，无加壳、无 AES 密文载荷、无远端 HTML 引导页。
* **核心代码锚点**：
  * `ex0.I`：构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并写入 `:settings:fragment_args_key` / `:settings:show_fragment_args`（`ComponentName(context.getPackageName(), ActionService.class.getName()).flattenToString()`）。
  * `ex0.m`：检查 `ActionService.p` 弱引用，仅在为空时触发引导；`ex0.T` 对应 `ACTION_USAGE_ACCESS_SETTINGS`（data 为 `package:app.mlauncher`）。
  * `nq1.onClick` / `oq1.onClick`：构建可取消 `AlertDialog`（`title=0x7f110021` `accessibility_service_why_we_need`，`message=0x7f11001f` `accessibility_service_more_info`，负向按钮走 `oq1` case 1 → `qq1.S()` 关闭）。
  * `res/xml/accessibility_service_config.xml`：将 `packageNames` 收窄为 `app.mlauncher.debug, app.mlauncher`；虽声明 `canRetrieveWindowContent="true"`，但 `ActionService.onAccessibilityEvent` 代码中未使用窗口内容；未设置 `android:isAccessibilityTool`。
* **三方身份一致性**：桌面名 `Multi Launcher`、包名 `app.mlauncher`、无障碍服务标签 `MultiLauncher Action Services` 及 `android:description` 说明完全一致；无空白/换行挤出系统警告、无同形字、无多 `activity-alias` 伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（app.mlauncher_1120300.apk）](https://f-droid.org/repo/app.mlauncher_1120300.apk)
* **真实下载样本**：
  * **SHA-256**：`868b2fe374f8dcc14baadddc928d588a75ed75c94f741809a49770b89d4ebb5e`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_868b2fe374f8dcc1.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.mlauncher__868b2fe374.apk`）
