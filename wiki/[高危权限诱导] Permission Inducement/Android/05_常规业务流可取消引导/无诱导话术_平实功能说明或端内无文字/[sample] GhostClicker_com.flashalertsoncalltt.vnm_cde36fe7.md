# [sample] GhostClicker (com.flashalertsoncalltt.vnm / cde36fe7) 按钮语义反转陷阱与前置空格伪装剖析

* **攻击类型**：高危权限诱导 · 暗黑模式按钮语义反转（Dark Pattern Semantic Inversion）、应用名前置空格排序置顶与伪装、功能开关强绑无障碍服务及伪造 GMS 组件
* **活跃时间与地区**：2017 年（离线实样 `MR_122`，真机 UTG 实测复现） · 面向英语手机工具用户 · 样本文件大小 `2,455,192` 字节（未加壳，`1` 个 DEX 共 `2,246,484` 字节）；真机 UTG 复现记录 `8` 节点 / `10` 边（完整流转采样 `12` 帧，0 截断），拒权后停留在应用功能开关页（`TRAPPED_ON_LURE_SCREEN`）
* **涉事软件与样本**：伪装桌面应用名 `" Flash Alerts on Call and SMS"`（首字符前置空格，与 `strings.xml` 中 `app_name="Flash Alerts/Notification"` 错配） ｜ 恶意家族 `GhostClicker` ｜ 包名 `com.flashalertsoncalltt.vnm` ｜ 核心类与无障碍服务：`com.avlon.flashalerts.SplashScreenActivity`、`ToggleFlashSettings`、`NotificationService`（无 `android:label` / `android:description`，`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局未限包） ｜ 伪造 Google GMS 组件与解码函数：`com.google.android.gms.logs.*`（含双层 Base64 解码函数 `z()`） ｜ 声明权限：`CAMERA`、`RECEIVE_SMS`、`BIND_ACCESSIBILITY_SERVICE`（运行期向用户请求 `Camera`、`SMS`、`Phone`） ｜ SHA-256 `cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_cde36fe7b8835a21.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置空格双名伪装、运行时索权与闪光工具界面导流

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中将 `application/@android:label` 设为带前置空格的 `" Flash Alerts on Call and SMS"`（与资源文件 `strings.xml` 中的 `"Flash Alerts/Notification"` 不一致），借此规避精确名称比对并在系统列表排序中置顶。
  2. 冷启动进入系统权限总览页 `ReviewPermissionsActivity`（`Choose what to allow Flash Alerts on Call and... to access`），一次性诱导授予 `Camera`、`SMS` 与 `Phone` 三项权限。
  3. 随后进入 `SplashScreenActivity`（顶部显示 `Flash Alerts/Notification`），关闭旧版 Android 兼容性系统提示框（`"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`）后，点击主界面 `START` 按钮进入功能开关页 `ToggleFlashSettings`（标题 `Flash Alerts - Notification`，内含 `FLASH ON CALL`、`FLASH ON SMS`、`FLASH ON NOTIFICATION` 开关及 `RATE US`、`GET MORE` 入口）。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装双名称与功能界面文案】**
> * Manifest 桌面名：`" Flash Alerts on Call and SMS"`（前置空格的来电与短信闪光提醒）
> * 界面内应用名：`"Flash Alerts/Notification"`（闪光提醒/通知）
> * 功能开关选项：`"FLASH ON CALL"`（来电闪光）、`"FLASH ON SMS"`（短信闪光）、`"FLASH ON NOTIFICATION"`（通知闪光）

![阶段 1 实景（本机实拍）：冷启动 ReviewPermissionsActivity 页面诱导一次性开启 Camera、SMS 与 Phone 权限](../../../../assets/samples/android/cde36fe7b883_raw_frame.png)

#### 阶段 2：复用退出布局实施「按钮语义倒置」陷阱

* **行为序列与强迫交互**：
  1. 当用户在 `ToggleFlashSettings` 页面拨动 `FLASH ON NOTIFICATION`（控件 id `2131034133`）开关时，`ToggleFlashSettings.onCheckedChanged` 触发 `exitAppDialog("notification")` 加载 `res/layout/exit_screen.xml` 弹出对话框。
  2. 对话框标题为 `notification alert`，正文宣称通知闪光功能必须开启无障碍服务并询问是否启用。
  3. 该样本在静态资源层 `res/values/strings.xml#L37-L40` 构成暗黑模式按钮语义倒置（Dark Pattern Semantic Inversion）：将表示拒绝的 `yes_title="Not now"` 绑定到实际执行 `setNotFeature()` 跳转 `ACTION_ACCESSIBILITY_SETTINGS` 的 `btnYes`（`ToggleFlashSettings$3`），而将表示同意的 `no_title="Now"` 绑定到直接执行 `finish()` 关闭页面的 `btnNo`（`ToggleFlashSettings$4`）；真机运行时对话框双按钮展示 `yes` / `no` 视觉标签，诱导或误导用户触发无障碍设置跳转。
* **真实诱骗原话 / 界面文案**：

> **【功能强绑引导弹窗（`ToggleFlashSettings` / `res/values/strings.xml#noti_text`）】**
> * `"notification alert"`（通知提醒）
> * `"notification requires accessibility service to be on. do you want to enable notification feature?"`（通知功能需要开启无障碍服务。是否启用通知功能？）
>
> **【资源层按钮语义倒置配置（`res/values/strings.xml#L37-L40`）】**
> * `yes_title`（绑定执行 `setNotFeature()` 跳往无障碍设置）：`"Not now"`（暂不）
> * `no_title`（绑定执行 `finish()` 关闭页面）：`"Now"`（立即）

#### 阶段 3：系统无障碍列表留白描述与拒权滞留开关页

* **行为序列与强迫交互**：
  1. 触发跳转后进入系统无障碍设置列表（`Accessibility`），`DOWNLOADED APPS` 下展示 `Flash Alerts on Call and SMS (Off)`；跳后 `+0.8s` 与 `+2.0s` 探针确认无异源遮罩窗。
  2. 点进服务详情页（`Use Flash Alerts on Call and SMS`）后，由于 `NotificationService` 未配置描述文本，系统明确显示 `"No description provided."`；点击开启将弹出系统高危风险警示（`Allow Flash Alerts on Call and SMS to have full control of your device?`，含 `Allow` / `Deny`）。
  3. 真机在系统警示框点击 `Deny` 后，于 `+2.0s` 与 `+10.5s` 回退并停留在 `ToggleFlashSettings` 闪光开关页（`TRAPPED_ON_LURE_SCREEN`），未出现退出引导，同时包内暗藏伪造 `com.google.android.gms.logs.*` 组件待机执行静默交互与广告点击。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页实测文本（因未提供描述而留白）】**
> * `"No description provided."`（未提供描述。）

![阶段 3 实景（本机实拍）：完整 12 帧真机交互流转图，展示权限总览、旧版兼容警告、START 引导页、FLASH ON NOTIFICATION 开关、notification alert 弹窗、系统无障碍列表、No description provided 详情页及拒权后滞留开关页过程](../../../../assets/samples/android/cde36fe7b883_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **名称前置空格与双名错配**：`AndroidManifest.xml` 中 `application/@android:label=" Flash Alerts on Call and SMS"` 首字符故意插入空格，与 `strings.xml` 中 `app_name="Flash Alerts/Notification"` 冲突，用于躲避简单字符串精确匹配并提升列表排列顺序。
* **按钮语义反转代码锚点**：`com.avlon.flashalerts.ToggleFlashSettings.onCheckedChanged` 调用 `exitAppDialog("notification")` 复用退出布局 `res/layout/exit_screen.xml`；其中 `btnYes`（`ToggleFlashSettings$3`）调用 `setNotFeature()` 跳转 `ACTION_ACCESSIBILITY_SETTINGS`，却在 `strings.xml#L37-L40` 中关联 `yes_title="Not now"`，而 `btnNo`（`ToggleFlashSettings$4`）调用 `finish()` 却关联 `no_title="Now"`。
* **伪造 GMS 组件与双层编码载荷**：包内含非官方签名的 `com.google.android.gms.logs.*` 命名空间组件及双层 Base64 解码函数 `z()`；标准未加壳 APK（`1` 个 DEX 共 `2,246,484` 字节），Manifest 声明 `8` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md`。
* **真实下载样本**：
  * SHA-256：`cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_cde36fe7b8835a21.apk`
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__cde36fe7b8.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GhostClicker__cde36fe7b8`）
