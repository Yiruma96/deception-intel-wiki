# [sample] GhostClicker (com.fashlightalerts.vnm / b5d008ab) 闪光工具按需开关诱开无障碍与伪造 GMS 组件剖析

* **攻击类型**：高危权限诱导 · 实用工具功能按需开关强绑无障碍授权、无说明无障碍服务、伪造 Google GMS 命名空间设备管理器对抗卸载与静默广告点击
* **活跃时间与地区**：2017 年（离线实样 `MR_083`，真机 UTG 实测复现） · 面向英语手机工具用户 · 样本文件大小 `3,418,837` 字节（未加壳，`1` 个 DEX 共 `2,236,340` 字节）；真机 UTG 复现记录 `7` 节点 / `9` 边（完整流转采样 `11` 帧，0 截断），拒权后停留于应用开关主界面（`TRAPPED_ON_LURE_SCREEN`）
* **涉事软件与样本**：伪装桌面应用名 `Flash light alerts` ｜ 恶意家族 `GhostClicker` ｜ 包名 `com.fashlightalerts.vnm` ｜ 核心类与无障碍服务：`com.dhama.international.flashalert.MainActivity`、`SplashActivity`、`NotificationService`（未声明 `android:label` 与 `android:description`，`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，Manifest 全局未限包，运行期 `onServiceConnected` 限定为 WhatsApp / Facebook / GSF） ｜ 伪造 Google GMS 设备管理器：`com.google.android.gms.logs.b`（`label="Plus Service"`，`res/xml/admin.xml` 仅含空 `<uses-policies />`） ｜ 声明高危权限：`CAMERA`、`RECEIVE_SMS`、`BIND_ACCESSIBILITY_SERVICE`（另在运行期向用户请求 `Camera`、`SMS`、`Phone`） ｜ SHA-256 `b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_b5d008ab68e57b2a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工具前置运行时权限总览与旧版兼容警示进入主界面

* **行为序列与强迫交互**：
  1. 样本以 `Flash light alerts`（闪光来电/短信提醒工具）名义诱导安装，冷启动首先进入系统权限总览页 `ReviewPermissionsActivity`（`Choose what to allow Flash light alerts to access`），一次性请求开启 `Camera`（`take pictures and record video`）、`SMS`（`send and view SMS messages`）与 `Phone`（`make and manage phone calls`）三项权限，引导点击 `Continue`。
  2. 随后进入 `SplashActivity`（展示 `FLASH ALERT ON CALL SMS` 启动页并伴随旧版 Android 兼容性系统提示框 `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`），关闭提示后进入 `MainActivity`。
  3. `MainActivity` 主界面展示真实的来电/短信/通知三组闪光提醒开关（`Incoming Call`、`Sms Service`、`Notification`）与底部 AdMob 广告位，**冷启动阶段不主动弹出无障碍授权弹窗**，以此建立工具可信度。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装工具身份与功能开关文案（`MainActivity`）】**
> * 应用名称：`"Flash light alerts"`（闪光提醒）
> * 功能开关项：`"Incoming Call"`（来电提醒）、`"Sms Service"`（短信服务）、`"Notification"`（通知提醒）

![阶段 1 实景（本机实拍）：冷启动 ReviewPermissionsActivity 页面请求一次性授予 Camera、SMS 与 Phone 权限](../../../../assets/samples/android/b5d008ab68e5_raw_frame.png)

#### 阶段 2：拨动通知功能开关触发「按需开启无障碍」原生弹窗

* **行为序列与强迫交互**：
  1. 仅当用户在 `MainActivity` 中主动将 `Notification`（`tglNotification`）开关拨至开启状态时，`MainActivity.onCheckedChanged` 调用 `exitAppDialog1("notification")` 加载 `res/layout/popupscreen.xml`，弹出原生确认对话框。
  2. 对话框标题为 `Notification Alert`，声称启用通知闪光功能必须开启无障碍服务，并询问是否启用通知功能，提供 `Yes` 与 `No` 两个按钮。
  3. 静态资源 `res/values/strings.xml` 中同时预埋了 `yes_title="Not now"` 与 `no_title="Now"` 的按钮语义反转残桩（本样本通知路径被 Java 代码硬编码 `Yes / No` 覆盖，未直接暴露按钮文字反转）。
* **真实诱骗原话 / 界面文案**：

> **【功能强绑引导弹窗（`MainActivity` / `res/values/strings.xml#noti_text`）】**
> * `"Notification Alert"`（通知提醒）
> * `"Notification requires accessibility service to be on. do you want to enable notification feature?"`（通知功能需要开启无障碍服务。是否启用通知功能？）
> * 按钮：`"Yes"`（是） / `"No"`（否）
>
> **【资源层预埋反转按钮文本残桩（`res/values/strings.xml#yes_title` / `no_title`）】**
> * `yes_title`：`"Not now"`（暂不）
> * `no_title`：`"Now"`（立即）

#### 阶段 3：直跳系统无障碍列表与空描述服务详情页

* **行为序列与强迫交互**：
  1. 用户点击 `Yes` 后，`MainActivity.setNotFeature()` 通过 `startActivityForResult(ACTION_ACCESSIBILITY_SETTINGS, 100)` 跳转至系统无障碍设置列表，在 `DOWNLOADED APPS` 下展示 `Flash light alerts (Off)`；跳后 `+0.8s` 与 `+2.0s` 探针确认无第三方悬浮遮罩。
  2. 进入服务详情页（`Use Flash light alerts`）后，由于 `NotificationService` 未配置 `android:label` 与 `android:description`，说明区仅显示系统默认占位文本 `"No description provided."`，刻意隐藏其跨应用监控与静默点击逻辑。
  3. 点击开启开关时系统弹出风险警示框（`Allow Flash light alerts to have full control of your device?`，含 `Allow` / `Deny`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页实测文本（因未提供描述而留白）】**
> * `"No description provided."`（未提供描述。）

#### 阶段 4：拒权回退驻留开关页与暗藏伪造 GMS 设备管理器

* **行为序列与强迫交互**：
  1. 真机在系统风险弹窗点击 `Deny` 后，于 `+2.0s` 与 `+10.5s` 回退并停留在 `MainActivity` 开关页（`Notification` 开关复位为关闭，`TRAPPED_ON_LURE_SCREEN`），未出现强制死循环重弹。
  2. 但样本在同包内暗藏伪装成 Google Mobile Services 的设备管理器组件 `com.google.android.gms.logs.b`（显示名称为 `Plus Service`，配置文件 `res/xml/admin.xml` 仅包含空 `<uses-policies />`），用于在获权后对抗用户卸载并维持后台运行，同时在无障碍服务 `NotificationService.onServiceConnected` 中限定监听 WhatsApp、Facebook 与 GSF 等目标进程以执行隐蔽交互与广告点击。
* **真实诱骗原话 / 界面文案**：

> **【伪造 GMS 设备管理器显示名称】**
> * `"Plus Service"`（冒充 Google 服务组件名称）

![阶段 4 实景（本机实拍）：完整 11 帧真机交互流转图，包含权限总览、旧版兼容警告、FLASH ALERT 主界面、Notification Alert 诱导框、无描述系统无障碍详情页及拒权后停留在主界面过程](../../../../assets/samples/android/b5d008ab68e5_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **关键业务逻辑锚点**：核心诱导链路位于 `com.dhama.international.flashalert.MainActivity.onCheckedChanged` → `exitAppDialog1` → `setNotFeature` → `onActivityResult` / `isNotificationEnabled`；无障碍服务端点为 `com.dhama.international.flashalert.NotificationService.onServiceConnected`，虽 Manifest 未限定包名，但运行期动态将监听范围收缩至 WhatsApp、Facebook 与 GSF。
* **伪造 GMS 命名空间与空策略 DeviceAdmin**：包内声明不属于 Google 官方签名的 `com.google.android.gms.logs.b` 设备管理器组件，标签名冒充 `Plus Service`，且 `res/xml/admin.xml` 策略列表为空（`<uses-policies />`）。
* **Manifest 与 DEX 字节特征**：标准未加壳 APK（`1` 个 DEX 共 `2,236,340` 字节），`AndroidManifest.xml` 声明 `8` 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`RECEIVE_SMS`，且 `NotificationService` 故意省略 `android:label` 与 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md`。
* **真实下载样本**：
  * SHA-256：`b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_b5d008ab68e57b2a.apk`
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__b5d008ab68.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GhostClicker__b5d008ab68`）
