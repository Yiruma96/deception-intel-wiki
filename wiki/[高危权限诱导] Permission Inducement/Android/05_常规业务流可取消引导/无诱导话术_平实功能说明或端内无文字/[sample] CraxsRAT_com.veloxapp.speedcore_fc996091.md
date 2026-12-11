# [sample] CraxsRAT 伪装「Safe Russia」无障碍与无线调试提权木马（`com.veloxapp.speedcore`）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、通知监听、屏幕共享与无线调试（Wireless ADB）提权（`CraxsRAT`）
* **活跃时间与地区**：2026 年捕获（MalwareBazaar，应用版本编号显示 `2026070301`） · 针对使用「Safe Russia」安全软件诱饵的 Android 15（`targetSdk=35`）终端用户（原档案未披露具体发案数、感染量及涉案金额）
* **涉事软件与样本**：伪装应用名 `Safe Russia`（版本 `2026070301`）、包名 `com.veloxapp.speedcore`、恶意家族 `CraxsRAT`、注册高危服务 `AccessibilityService`（`com.veloxapp.speedcore.YIXjYeUTtu`）与 `NotificationListenerService`（`com.veloxapp.speedcore.ZBUncPVNia`，标签 `Notification Reader`）、声明高危权限 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 及全部文件访问权限（`All files access`，共声明 35 项权限）、SHA-256 `fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_fc9960917291_fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_fc99609172910a8f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全软件语义伪装与会话式侧载落地

* **行为序列与强迫交互**：
  1. 攻击者以安全防护工具 `Safe Russia` 名义分发并引导受害者侧载安装 `com.veloxapp.speedcore`（`targetSdk=35`）。
  2. 样本集成 `PackageInstaller$Session` 安装器能力，作为或配合一阶段释放器落地二阶段主木马，规避 Android 13–15 系统对侧载应用敏感权限的受限设置灰显限制。
* **真实诱骗原话 / 界面文案**：原文未披露一阶段投递页具体聊天或网页话术；包内展示名称为「Safe Russia」，系统「All files access」授权页同步显示该伪装应用名与版本号「2026070301」。

#### 阶段 2：端内权限向导连环诱导（文件访问、无障碍服务与通知监听）

* **行为序列与强迫交互**：
  1. 应用运行后通过授权向导依次跳转系统设置页，诱导用户授予「All files access」（管理所有文件权限）、`AccessibilityService`（`com.veloxapp.speedcore.YIXjYeUTtu`）、`NotificationListenerService`（`com.veloxapp.speedcore.ZBUncPVNia`，标签 `Notification Reader`）及 `MediaProjection` 录屏授权（`createScreenCaptureIntent`）。
  2. 在无障碍服务说明资源中刻意填入无意义占位符 `child_AccessibilitySr` 与 `___________`，以规避基于无障碍描述关键词的静态检测规则，并在界面引导用户点击跳转到 `Settings`。
* **真实诱骗原话 / 界面文案**：

> **【样本资源文件中的伪装无障碍描述与按钮文案】**
> * `accessibility_service_description`：`"child_AccessibilitySr"`（无意义占位符，未提供真实用途说明）
> * `child_accessibility_description_short`：`"___________"`（下划线占位符，用于规避规则扫描）
> * `action_open_settings`：`"Settings"`（设置）

> **【真机实采系统权限页界面文案（Safe Russia）】**
> * `"All files access"`（所有文件访问权限）
> * `"Safe Russia / 2026070301"`
> * `"Allow access to manage all files"`（允许访问以管理所有文件）

![阶段 2 实景 1（本机实拍 · 真机/模拟器动态运行实采）：SHA-256 前缀 fc9960917291 动态运行跳转至 Android 系统「All files access」特殊访问页，显示伪装应用「Safe Russia」红色图标、版本号 2026070301 及「Allow access to manage all files」开关](../../../../assets/samples/android/fc9960917291_emu_step1.png)

![阶段 2 实景 2（同序列机制参照 · 真实真机 UTG 参照）：7 步真机 UTG 流转展示应用引导跳转至 Android Accessibility 列表、进入服务详情并触发「Allow ... to have full control of your device?」系统无障碍授权弹窗](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：无线调试（Wireless ADB）配对码捕获与本机通道提权

* **行为序列与强迫交互**：
  1. 借助已获取的 `AccessibilityService`（`findAccessibilityNodeInfosByText` 与 `dispatchGesture`）与 `NotificationListenerService` 能力，木马引导或自动进入系统开发者选项开启「无线调试」（Wireless Debugging）。
  2. 恶意模块校验并捕获 6 位无线调试配对码与配对端口，同时通过通知监听服务截获系统通知栏银行 OTP 验证码及「无线调试已连接」系统通知并自动消除提示，从而完成本机 ADB 通道建立，绕过银行密码屏的 `FLAG_SECURE` 防截屏限制。
* **真实诱骗原话 / 界面文案**：

> **【样本内置无线调试（Wireless Debugging）配对模块提示字符串】**
> * `error_invalid_pairing_code`：`"Enter a 6-digit number"`（请输入 6 位数字）
> * `error_invalid_port`：`"Pairing port not found"`（未找到配对端口）
> * `error_connect_port_not_found`：`"ADB connect port not found"`（未找到 ADB 连接端口）
> * `notification_connected`：`"Connected"`（已连接）

#### 阶段 4：零亮度黑屏控机与网银静默窃密

* **行为序列与强迫交互**：
  1. 木马结合 `screenBrightness` 将屏幕亮度置零制造假熄屏效果，并通过 `MediaProjection` + `createVirtualDisplay` 创建虚拟屏幕进行远程实时控屏。
  2. 利用 `KeyguardManager`、`dispatchGesture`、`performGlobalAction` 及 `WebView.addJavascriptInterface` 等能力，在受害者误以为手机处于黑屏闲置状态时静默操作设备、读取短信与联系人并执行网银转账窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体前台话术（主要在黑屏或静默背景下执行）。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础结构**：标准未加壳 APK，包含 `1` 个未加壳 DEX（总计 `3,630,804` 字节），无商用加壳器命中特征，`AndroidManifest.xml` 声明 `35` 项权限，适配 `targetSdk=35`（Android 15）。
* **核心注册服务与组件**：
  * `AccessibilityService`：`com.veloxapp.speedcore.YIXjYeUTtu`
  * `NotificationListenerService`：`com.veloxapp.speedcore.ZBUncPVNia`（标签：`Notification Reader`）
* **AndroidManifest 高敏权限清单**：
  * `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **DEX 实测 12 项高危交互 API**：
  * `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`ACTION_NOTIFICATION_LISTENER_SETTINGS`、`createScreenCaptureIntent`（`MediaProjection`）、`createVirtualDisplay`、`screenBrightness`（零亮度黑屏）、`KeyguardManager`、`PackageInstaller$Session`、`WebView.addJavascriptInterface`。
* **资源表（`resources.arsc` / `strings.xml`）对抗特征**：
  * 无线调试配对字符串：`error_connect_port_not_found` / `error_invalid_pairing_code` / `error_invalid_port` / `notification_connected`。
  * 无障碍描述下划线空白占位符对抗：`child_accessibility_description_short` = `"___________"`、`accessibility_service_description` = `"child_AccessibilitySr"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开网页报告 URL（样本源自 MalwareBazaar 本地持久化归档并完成磁盘字节级静态取证与模拟器动态采样）。
* **真实下载样本**：
  * SHA-256：`fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/CraxsRAT_fc9960917291_fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c.zip`
  * 本地 APK 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_fc99609172910a8f.apk`
