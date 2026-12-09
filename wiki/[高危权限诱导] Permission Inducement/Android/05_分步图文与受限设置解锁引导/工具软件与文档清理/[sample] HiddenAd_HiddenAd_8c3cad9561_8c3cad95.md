# [sample] HiddenAd（com.sstfsk.cleanmaster / 8c3cad95）仿冒 Clean Master 隐蔽无图标入口与 moduleshell 运行期模块诱开无障碍样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用 + HiddenAd 隐蔽弹窗广告木马（无桌面图标静默自启 + 红字垃圾恐吓通知拉起透明代理页 + 「点右上角+绝不收集隐私」诱开无障碍 + 运行期动态模块下发）
* **活跃时间与地区**：2020 年在野样本（源自 Malwarebytes 披露通过美国 Lifeline 补助计划预装恶意软件供应链案，收录于 `MalRadar_2014_2021` 同池 12 份样本之一；本机分析日期 2026-12-06）· 美国低收入补贴机型供应链预装场景，具体单包感染量未在样本档案中披露
* **涉事软件与样本**：伪装桌面名与系统无障碍列表服务名 `Clean Master`（冒用知名清理工具品牌 `com.cleanmaster.mguard`，真实恶意包名 `com.sstfsk.cleanmaster`，`targetSdkVersion=22`）；家族 `HiddenAd`；无障碍服务类 `com.superman.moduleshell.cleanmaster.AccessibilityDetectService`（`res/xml/sa__detection_service_config.xml`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_INSTALL_PACKAGES`、`CALL_PHONE`、`CAMERA`；原生库 `libdaemon`、`libleomodule`、`libleoyahfa`；SHA-256 `8c3cad9561d3f0f0e86d53ab5cb75936ff611296a85993b72411a5aa89d014d3`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/HiddenAd_8c3cad9561d3f0f0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无桌面图标隐蔽入口与后台定时自启

* **行为序列与强迫交互**：
  1. `AndroidManifest.xml` 中完全不声明 `android.intent.category.LAUNCHER` 主入口，应用安装后不在桌面生成可供用户主动启动或察觉的常规应用图标。
  2. 唯一外部入口为响应自定义 Action `com.sthnsqqwel.cleanmaster.act` 的透明主题 Activity `com.sthnsqqwel.cleanmaster.aa`；其 `onCreate` 在调用 `startService` 拉起 `com.sthnsqqwel.cleanmaster.MainService` 后立即 `finish()` 退出，对用户完全无感知。
  3. 后台通过 `BoostEventReceiver`、`CleanMasterReceiver`、`ModuleXTaskReceiver`、`FlightTaskReceiver`、`HearingTaskReceiver` 等接收器监听开机广播（`BOOT_COMPLETED`）及定时唤醒事件，持续维持进程存活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（透明 Activity `aa` 瞬间退出，无用户可见界面）。

#### 阶段 2：红字手机故障恐吓通知与透明权限代理页唤起

* **行为序列与强迫交互**：
  1. 后台任务触发后，通过通知栏或 `Translucent.NoTitleBar` 透明无标题全屏主题活动（`BoostTempActivity`、`BoostProcessingMonitorActivity`、`BoostFinishTempActivity`，均设 `excludeFromRecents` 与 `singleInstance`/`singleTask`）向受害者推送手机异常缓慢、内存爆满与大量垃圾文件告警。
  2. 通知仅提供 `Boost`、`Clean` 等立即清理动作按钮而无跳过清理出口；受害者点击通知后，随即被 `moduleshell` 框架反射拉起透明权限代理页 `PermissionProxyActivity`（`index=6`）、`UsageProxyActivity`（`index=9`）或 `SettingTipsActivity`。
  3. 在真机 UTG 实测中，冷启动桌面均未见目标应用图标；探针静态拉起权限流程后，系统先呈现多权限勾选页 `ReviewPermissionsAct`（申请定位、电话、相机、文件媒体与身体活动权限），点击 `Continue` 进入 `PermissionProxyActivity` 时弹出旧版 Android 兼容性警告框，随后持续停留在空白透明代理页并向 `UsageProxyActivity`、`BoostEventReceiver`、`ShkReceiver` 流转。
* **真实诱骗原话 / 界面文案**：

> **【通知栏清理恐吓文案（`res/values/strings.xml#L4-L16, L31`，含 `#ff0606` 红字渲染）】**
> * `"Your phone is abnormally slow"`（您的手机异常缓慢）
> * `"Click here to clean up the background apps"`（点击此处清理后台应用）
> * `"Found a lot of junk files in the phone,<font color=#ff0606>Clean up now! </font>"`（手机中发现大量垃圾文件，立即清理！）
> * `"Excessive phone memory usage / Press for instant speed increase, and free memory"`（手机内存占用过高 / 按下立即提速并释放内存）
>
> **【权限总引导代理页提示文案（`res/values/strings.xml#L38, L56-L57`）】**
> * `"Please turn on permission"`（请开启权限）
> * `"Please authorized to %1$s"`（请授权给 %1$s）
> * `"Granting permissions"`（正在授予权限）
>
> **【旧版系统兼容提示框（真机 UTG `PermissionProxyActivity` 实采）】**
> * `"Clean Master: This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Clean Master：此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：SHA-256 前缀 8c3cad9561d3 真机 UTG 8 帧实采图谱，依次记录桌面无应用图标入口、ReviewPermissionsAct 敏感权限确认页、PermissionProxyActivity 旧版 Android 兼容警告弹窗以及透明代理页连续跳转隐藏接收器的执行过程](../../../../assets/samples/android/8c3cad9561d3_utg_storyboard.png)

#### 阶段 3：分步跳转系统「使用情况 / 悬浮窗 / 无障碍」页与悬浮遮罩指引

* **行为序列与强迫交互**：
  1. 当权限检测未通过时，`RTemplateActivity` 壳通过运行期下发的 `moduleshell` 模块动态拼接并发送系统设置 Intent，依次引导用户手动打开「使用情况访问权限」（`UsageProxyActivity`）与「显示在其他应用上层」（`SYSTEM_ALERT_WINDOW` 悬浮窗权限）。
  2. 点击 `Enable Accessibility` 后跳转至系统「无障碍 -> 已下载的服务 -> Clean Master」条目，同时已申请的 `SYSTEM_ALERT_WINDOW` 权限配合无障碍配置中的 `flagIncludeNotImportantViews` 与 `flagReportViewIds` 具备按控件 ID 定位系统设置按钮并在设置页上方叠加半透明遮罩引导点击右上角开关的技术能力。
  3. 界面提供 `Cancel` / `Continue` 字符串，但拒绝或返回后会由后台服务与定时 Receiver（`ModuleXTaskReceiver`、`BoostEventReceiver`、`CleanMasterReceiver` 等）重新拉起引导页并重弹恐吓通知形成催权循环。
* **真实诱骗原话 / 界面文案**：

> **【分步权限与假更新引导文案（`res/values/strings.xml`）】**
> * `"Please turn on usage rights"`（请开启使用情况访问权限 — `sa__usage_stat_permission_title`）
> * `"Grant Floating Window permission"`（授予悬浮窗权限 — `sa__permission_float_window`）
> * `"Enable Accessibility"`（启用无障碍 — `sa__permission_open_accessibility`）
> * `"Please click to install"` / `"Download completed"`（请点击安装 / 下载完成 — `sa__click_to_install` / `sa__download_completed`）

#### 阶段 4：隐私零收集虚假承诺诱开无障碍与动态模块接管

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表展开的 `Clean Master` 说明栏中（`android:description` 引用 `@string/sa__detection_service_des`），样本把「点右上角按钮」的操作指令、「强力清理内存」伪装理由与「绝不收集任何个人数据」的虚假承诺以双换行分段混排，掩盖其实际申请的 `canRetrieveWindowContent="true"` 全屏读屏与 `flagRequestFilterKeyEvents` 按键事件过滤高危能力。
  2. 用户开启开关触发 `AccessibilityDetectService#onServiceConnected`（独立进程 `:lsb_e`）后，静态壳 `RTemplateAccessibilityService#onAccessibilityEvent` 本身为空实现，实际窗口事件（`typeWindowStateChanged` / `typeWindowContentChanged`）监听、读屏取词及运行期防撤权/广告弹窗任务全部移交运行期动态下发的 `moduleshell` 模块执行。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明原文（`res/xml/sa__detection_service_config.xml` -> `sa__detection_service_des`）】**
> * `"Please turn on the button in the top-right corner. \n\nPowerful clean the background apps that use memory.\n\nNotice: We will NOT collect any personal data."`（请打开右上角的按钮。强大的清理占用内存的后台应用。注意：我们不会收集任何个人数据。）

---

### 真实样本静态逆向与代码对抗特征

* **一阶段模块化外壳（`moduleshell` 动态委托架构）**：
  * `AndroidManifest.xml` 无障碍服务声明（`com.superman.moduleshell.cleanmaster.AccessibilityDetectService`）、`res/xml/sa__detection_service_config.xml` 能力配置与 `res/values/strings.xml` 引导文案全部静态明文可见。
  * 但 `AccessibilityDetectService#getIndex()` 仅返回整数 `10`，父类 `com.superman.module.api.template.RTemplateAccessibilityService#onAccessibilityEvent()` 为空壳实现；`PermissionProxyActivity`（index `6`）、`UsageProxyActivity`（index `9`）、`SettingTipsActivity` 均为 `RTemplateActivity` 模板壳，`onCreate` / `onResume` 通过反射委托给 `mFActivity`。
  * 宿主 `classes.dex` 与 `assets/core.dex` 中完全不存在 `ACTION_ACCESSIBILITY_SETTINGS`、`android.settings.ACCESSIBILITY_SETTINGS`、`APPLICATION_DETAILS_SETTINGS` 或 `MANAGE_OVERLAY_PERMISSION` 等字面量，具体跳转 Intent 与遮罩绘图逻辑由运行期加载或下发的模块动态拼接。
* **命名空间割裂与透明宿主栈隐藏**：包名 `com.sstfsk.cleanmaster` 与内部类命名空间 `com.superman.moduleshell.*`、`com.sthnsqqwel.cleanmaster.*`、`com.android.impl.*` 相互割裂；大量活动页复用同一 `taskAffinity`（`com.superman.moduleshell.nhk.install.SettingTipsActivity`）并采用 `Translucent.NoTitleBar.Fullscreen` 隐藏任务栏与界面切换痕迹；附带 `libdaemon`、`libleomodule`、`libleoyahfa` 原生守护与 Hook 引擎库。
* **关键代码与资源锚点**：
  * `com.sthnsqqwel.cleanmaster.aa#onCreate`
  * `com.superman.moduleshell.cleanmaster.AccessibilityDetectService#getIndex`
  * `com.superman.module.api.template.RTemplateAccessibilityService#onAccessibilityEvent`
  * `com.superman.moduleshell.cleanmaster.PermissionProxyActivity#getIndex`
  * `com.superman.moduleshell.cleanmaster.UsageProxyActivity#getIndex`
  * `res/xml/sa__detection_service_config.xml`（`canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、未限定 `packageNames` 全局通配监听）
  * `res/values/strings.xml#L4-L16, L23-L27, L31, L35-L42, L56-L57`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://blog.malwarebytes.com/android/2020/07/we-found-yet-another-phone-with-pre-installed-malware-via-the-lifeline-assistance-program](https://blog.malwarebytes.com/android/2020/07/we-found-yet-another-phone-with-pre-installed-malware-via-the-lifeline-assistance-program)
* **真实下载样本**：
  * `HiddenAd` APK（`MalRadar_2014_2021` 样本池 · SHA-256：`8c3cad9561d3f0f0e86d53ab5cb75936ff611296a85993b72411a5aa89d014d3`）：
    * 样本总库归档（APK）：[HiddenAd_8c3cad9561d3f0f0.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/HiddenAd_8c3cad9561d3f0f0.apk)
    * 原始样本文件：[HiddenAd__8c3cad9561.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/HiddenAd__8c3cad9561.apk)
