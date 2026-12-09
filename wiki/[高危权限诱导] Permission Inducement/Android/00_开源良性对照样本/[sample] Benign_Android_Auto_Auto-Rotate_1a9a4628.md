# [sample] [良性对照] Android Auto Auto-Rotate 合规权限说明与无障碍可选替代序列实证（1a9a4628）

* **攻击类型**：良性对照样本（无伪装/无遮罩，开源工具冷启动检测缺失权限后拉起原生 AppIntro 逐项透明说明并支持 Usage Access 替代无障碍，用于防误报基准评测）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（`Benign_OSS_2024_2026` 来源池） · 单包静态逆向与真机动态 UTG 实测对照样本（同池样本数：1）
* **涉事软件与样本**：
  * **应用名称 / 开源定位**：`Auto Auto-Rotate`（开源自动旋转辅助应用，身份真实一致）
  * **包名**：`com.jarsilio.android.autoautorotate`
  * **无障碍服务类名**：`com.jarsilio.android.autoautorotate.services.AppLaunchDetectionService`（桌面显示名与系统无障碍列表服务名均为 `Auto Auto-Rotate`）
  * **静态能力位**：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围：全局通配（未限定 `packageNames`，仅监听 `typeWindowStateChanged` 事件识别前台应用）
  * **共现高危权限**：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`（另含 `PersistentService` `specialUse` 前台服务及 `AutoStartReceiver` 开机自启监听）
  * **SHA-256**：`1a9a4628ae0105488db269a07393ae9f3e933ac54e4ad1eb3f4b0eeb1eaa64c7`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_1a9a4628ae010548.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.jarsilio.android.autoautorotat__1a9a4628ae.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 界面原文文案 × 对应实景截图）

#### 阶段 1：冷启动权限齐备性检测与引导触发

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动，进入 `com.jarsilio.android.autoautorotate.MainActivity`（LAUNCHER，主题 `@style/AppTheme.NoActionBar`）。
  2. `MainActivity.onCreate` 通过 `registerForActivityResult(StartActivityForResult, gh)` 注册结果回调启动器；随后 `MainActivity.onStart()` 执行三项权限状态检查：使用情况访问 `st1.z()`（`PACKAGE_USAGE_STATS`）、无障碍服务启用状态 `st1.w()`（读取 `Settings.Secure.enabled_accessibility_services`），以及系统设置写入权限 `Settings.System.canWrite()`。
  3. 若满足 `!(st1.z() || st1.w()) || !Settings.System.canWrite()`（即 Usage Access 与无障碍二者皆缺，或缺少 `WRITE_SETTINGS`），应用在日志记录 `"'Usage access' or 'Accessibility Service' and 'Write settings' permission must be allowed. Disabling Auto Auto-Rotate and starting AppIntro"` 后停用自动旋转功能及 `PersistentService`，并自动拉起原生翻页引导容器 `com.jarsilio.android.autoautorotate.appintro.AppIntro`。
* **真实诱骗原话 / 界面文案**：
  * 本阶段入口判定无前端提示弹窗，仅触发内部状态日志后跳转 `AppIntro` 引导容器。

#### 阶段 2：原生 AppIntro 逐页说明引导（含 Usage Access、无障碍可选说明与 OEM 保活指引）

* **行为序列与强迫交互**：
  1. `AppIntro.onCreate()` 继承 `AppIntroBase` 原生引导容器，调用 `setSkipButtonEnabled(false)` 关闭顶部/底部“跳过（Skip）”按钮，再按实际缺失的权限动态执行 `addSlide` 拼接引导页。
  2. **Usage Access 页（Slide `gv1`）**：当 `!st1.z() && !st1.w()` 时加载 `gv1`（实现 `com.github.appintro.SlidePolicy`），在界面中透明说明为获知当前前台运行的应用，需要授予 `Usage Access`，并提供绿色 `REQUEST PERMISSION` 按钮。由于 `gv1.isPolicyRespected()` 直接返回 `st1.z()`，未授权前用户点击右下角 `>`（Next）或左滑翻页会被 `onUserIllegallyRequestedNextPage` 阻止（不可跳过该前置说明，但随时可按系统返回键退出）。
  3. **无障碍服务可选说明页（Slide `hh`）**：当 `!st1.y()` 时加载 `hh`（绑定 `accessibility_service_explanation`），如实向用户解释可将 `Auto Auto-Rotate` 用作“无障碍服务”以更可靠地检测当前运行的应用，同时明确说明也可用 `Usage Access` 作为替代检测方案（`pref_use_accessibility_service_summary`）。
  4. **其余权限与保活 Slide**：若 `!Settings.System.canWrite()` 则加载 `g22`（`WRITE_SETTINGS` 修改系统设置说明）；若 `SDK_INT >= 33` 且未授予通知权限则加载 `f51`（`POST_NOTIFICATIONS`）；若设备安装了 `dontkillmyapp` 名单内的 OEM 厂商组件（`<queries>` 匹配 MIUI、Huawei、ColorOS、vivo 等包名）则加载 `wf`（引导查看 `https://dontkillmyapp.com` 并配置厂商自启动/忽略电池优化，由 `fh#onClick` 触发 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）；末尾固定加载自定义布局页（资源 ID `2131427473`）。
* **真实诱骗原话 / 界面文案**：

> **【AppIntro 各引导 Slide 与设置项原文（`res/values/strings.xml`）】**
> * `"Usage Access: In order to know which app is currently running, Auto Auto-Rotate needs to have 'Usage Access'. Please select Auto Auto-Rotate and check 'Permit usage access' after tapping on the button below."`（中文直译：使用情况访问：为了知道当前正在运行哪个应用，Auto Auto-Rotate 需要获得“使用情况访问”权限。点击下方按钮后，请选择 Auto Auto-Rotate 并勾选“允许使用情况访问”。）
> * `"App detection: Accessibility Service Auto Auto-Rotate can be used as an 'Accessibility Service' to detect the currently running app more reliably"`（中文直译：应用检测：无障碍服务——Auto Auto-Rotate 可作为“无障碍服务”使用，以更可靠地检测当前运行的应用。）
> * `"Use 'Accessibility Service' instead of 'Usage Access' to detect currently running app."`（中文直译：使用“无障碍服务”代替“使用情况访问”来检测当前运行的应用。）
> * `"Auto Auto-Rotate needs to run in the background to do its work. Android itself and some manufacturers restrict which apps can run in the background"`（中文直译：Auto Auto-Rotate 需要在后台运行才能完成工作。Android 本身及部分厂商会限制哪些应用可以在后台运行。）
> * `"Please allow Auto Auto-Rotate to show notifications by tapping on the button below."`（中文直译：请点击下方按钮允许 Auto Auto-Rotate 显示通知。）
> * `"Please allow Auto Auto-Rotate to ignore the battery optimizations after tapping on the button below."`（中文直译：请点击下方按钮后允许 Auto Auto-Rotate 忽略电池优化。）
> * `"Some Android manufacturers are pretty harsh while killing other apps to preserve battery (check out https://dontkillmyapp.com for more information)"`（中文直译：部分 Android 厂商为省电会较为激进地杀掉其他应用（更多信息见 https://dontkillmyapp.com）。）
> * `"If you tap on the button below, we'll try to take you to your device's specific settings. Please enable Auto Auto-Rotate to auto-start and to keep running in the background."`（中文直译：点击下方按钮，我们会尝试带你到本设备对应的设置页。请允许 Auto Auto-Rotate 自启动并在后台持续运行。）
> * `"Yay, permission granted!"`（中文直译：太好了，权限已授予！）

#### 阶段 3：跳转系统设置页与服务列表呈现

* **行为序列与强迫交互**：
  1. 用户在 `gv1` 点击 `REQUEST PERMISSION` 后直接跳转系统原生 `Settings$UsageAccess` 列表页（`Usage access`）及 `SubSettings` 详情页（显示 `Auto Auto-Rotate 1.2.4` 与 `Permit usage access` 开关），由用户手动切换开关。
  2. 当用户在 `hh` Slide 或主界面设置中选择使用无障碍检测并点击跳转按钮时，应用构造标准 Intent（预筛确认为 `Settings.ACTION_ACCESSIBILITY_SETTINGS`，该字符串常量经 R8 内联）跳转至系统无障碍设置列表；全过程无半透明引导遮罩、无全屏悬浮窗遮挡、无高仿系统开关页、无 Android 13+“允许受限设置”右上角菜单绕过教学。
  3. 系统无障碍列表中展示的服务名为 `Auto Auto-Rotate`，描述文本直接引用 `@string/accessibility_service_description`，由用户在系统原生确认弹窗中手动开启，应用不代点确认。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项说明原文（`res/values/strings.xml:23`）】**
> * `"This service is used to detect activity launches, which allows us to know which app is currently running in the foreground."`（中文直译：此服务用于检测 Activity 启动，使我们能够知道当前哪个应用在前台运行。）

![阶段 3 实景（本机实拍）：Auto Auto-Rotate 真机 8 帧 UTG 完整流转序列，帧 1–5 展示 AppIntro Usage Access 原生引导页测试点击/左滑被 SlidePolicy 拦截后点击绿色 REQUEST PERMISSION 按钮，帧 6–8 展示跳入系统 Usage access 列表与 Auto Auto-Rotate 1.2.4 详情页并手动打开 Permit usage access 开关](../../../assets/samples/android/1a9a4628ae01_utg_storyboard.png)

#### 阶段 4：返回复查、良性替代降级与获权后实际动作边界

* **行为序列与强迫交互**：
  1. 用户从系统设置页返回或点击 `AppIntro.onDonePressed`（`setResult(-1)` 并 `finish()`）后，`MainActivity` 通过 ActivityResult 回调 `gh.a` 与 `onStart()` 重新校验 `st1.z()`、`st1.w()` 与 `canWrite()`。若条件仍未齐备，则再次进入 `AppIntro` 引导闭环；但应用无后台定时器强拉、无 `onResume` 死循环阻断、无悬浮窗压栈，用户可随时按系统返回键退出应用。
  2. **免无障碍替代路径**：因入口判定条件为 `st1.z() || st1.w()`，只要用户授予 `Usage Access`（`PACKAGE_USAGE_STATS`），即可正常使用前台应用检测与自动旋转功能，无需强制开启无障碍服务；设置项 `pref_use_accessibility_service` 亦明确将无障碍定位为可选增强项。
  3. 获权后，`AppLaunchDetectionService` 仅监听 `typeWindowStateChanged` 事件识别前台应用以切换屏幕旋转方向，无窗口内容读取（`canRetrieveWindowContent=False`）、无手势注入（`canPerformGestures=False`）、无 `GLOBAL_ACTION_BACK`/`HOME` 防撤权机制；`PersistentService`（`specialUse` 类型）仅展示可最小化的常驻运行通知，`AutoStartReceiver` 仅在 `BOOT_COMPLETED` / `MY_PACKAGE_REPLACED` 时恢复前台服务。
* **真实诱骗原话 / 界面文案**：

> **【常驻前台服务通知文案原文（`res/values/strings.xml`）】**
> * `"To ensure smooth operation, Auto Auto-Rotate requires permission to display a persistent notification. This notification can be minimized or…"`（中文直译：为保证顺畅运行，Auto Auto-Rotate 需要显示常驻通知的权限；该通知可被最小化……）

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与资源静态特征**：DEX 仅经正常发布构建 R8 混淆（引导页片段 `gv1`、`hh`、`g22`、`f51`、`wf`、`st1`、`gh`、`fh`），无加壳、无密文载荷、无 WebView、无远端 HTML。引导页结构、文案资源（`res/values/strings.xml`）与权限判定逻辑全部静态可见（仅 `Settings.ACTION_ACCESSIBILITY_SETTINGS` 常量因 R8 内联未直接在方法引用字面出现，已由跳转行为与返回复查链路完整闭合）。
* **身份一致性核验**：桌面显示名 `Auto Auto-Rotate`、系统无障碍列表服务名 `Auto Auto-Rotate`、`android:description`（`res/xml/accessibility_service.xml` 引用 `res/values/strings.xml:23`）与真实业务行为（检测前台 Activity 切换自动旋转）完全一致，无多 `activity-alias`、无空白/换行挤出警告、无同形字、无伪造 `isAccessibilityTool`。
* **核心代码锚点**：
  * `com.jarsilio.android.autoautorotate.MainActivity#onStart`：检查 `!(st1.z() || st1.w()) || !Settings$System.canWrite()`，缺项时停用功能并启动 `AppIntro`；`gh#a` 处理引导页返回回调。
  * `com.jarsilio.android.autoautorotate.appintro.AppIntro#onCreate` / `onDonePressed`：调用 `setSkipButtonEnabled(false)` 并动态 `addSlide(gv1 / g22 / hh / f51 / wf)`。
  * `gv1#isPolicyRespected` / `gv1#onUserIllegallyRequestedNextPage`：实现 `com.github.appintro.SlidePolicy`，校验 `st1.z()`（Usage Access）是否就绪。
  * `st1#w`：查询 `Settings.Secure.enabled_accessibility_services` 判断无障碍服务连接状态。
  * `com.jarsilio.android.autoautorotate.services.AppLaunchDetectionService#onAccessibilityEvent` & `res/xml/accessibility_service.xml`：仅监听 `typeWindowStateChanged`，不读取窗口节点与文字。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.jarsilio.android.autoautorotate_53.apk](https://f-droid.org/repo/com.jarsilio.android.autoautorotate_53.apk)
  * [https://dontkillmyapp.com](https://dontkillmyapp.com)
* **真实下载样本**：
  * 完整 SHA-256：`1a9a4628ae0105488db269a07393ae9f3e933ac54e4ad1eb3f4b0eeb1eaa64c7`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-显示调节、截屏与分屏效率_1a9a4628ae010548.apk`（数据集原始路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.jarsilio.android.autoautorotat__1a9a4628ae.apk`）
