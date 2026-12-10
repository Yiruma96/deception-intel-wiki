# [sample] Android 商业间谍软件 Hawkshaw 伪装「System Settings」借不可取消向导与假取消按钮推进连环高危授权案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、商业间谍软件系统身份冒充与“取消仍推进”暗黑模式连环索权
* **活跃时间与地区**：2021 年（归档于 `MalRadar_2014_2021` 样本池，关联 Check Point 披露的 Hawkshaw / Rogue 远控木马家族） · 面向英语用户分发 · 实样未加壳，APK 体积 `3,303,970` 字节（含 1 个明文 `classes.dex`、`apk_entries=1031`，无 `.so` 原生库，含 `META-INF/CERT.RSA`）
* **涉事软件与样本**：
  * **伪装应用名 / 别名 / 包名**：桌面应用名 `System Settings`（`@string/app_name`）、主 Activity 挂载别名 `Hawkshaw`（`@string/app_name_alias`，应用自述为社交问答游戏 `"social quiz game"`） / 包名 `me.hawkshaw`（代码内部真实包空间 `me.baldpanel.*`，`targetSdk=21`）
  * **伪装无障碍服务名 / 服务类**：`System Settings` / `me.baldpanel.tasks.Keylogger`
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`
  * **恶意家族与后端归属**：`Hawkshaw`（通过 Firebase Realtime Database 回传状态 `user-data/<id>/app/hidden`）
  * **声明高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA`（原档记录总计声明 35 项权限）
  * **样本 SHA-256**：`1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_1f5850b3a38df372.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动双名伪装与无界面透明中转路由

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中采用双名并存策略：全局 `application` 标签使用 `System Settings` 冒充系统设置，而入口 Activity 挂载 `app_name_alias="Hawkshaw"`，并在内部 `about_app` 描述中伪称为「社交问答游戏」。
  2. 用户启动桌面入口 `me.baldpanel.ui.activities.MainActivity` 后，`MainActivity#onCreate` 立即执行 `startActivity(IntermediateActivity)` 并调用 `finish()` 退出。
  3. `IntermediateActivity#onCreate` 仅使用一个空白 `TextView` 作为内容视图（用户屏幕上不呈现任何可读界面），静默根据标志位与登录状态将受害者路由至 `LoginActivity` 或直接推进至权限向导 `PermissionsActivity`。
* **真实诱骗原话 / 界面文案**：

> **【应用与无障碍服务伪装名称（`res/values/strings.xml` `app_name` / `accessibility_service_label`）】**
> * `"System Settings"`（“系统设置”）

#### 阶段 2：批量运行时索权与电池优化白名单强推

* **行为序列与强迫交互**：
  1. 进入 `me.baldpanel.ui.activities.PermissionsActivity` 后，`onCreate` 立即触发 `v()` 调用 `requestPermissions(me.baldpanel.utils.a.c.b(), 16)`，一次性向用户弹出系统运行时权限审查列表，索取定位、短信收发、通讯录、通话记录、文件与媒体、麦克风录音、摄像头及拨号控制权限。
  2. 该阶段未提供任何业务跳过入口，`onRequestPermissionsResult` 回调无论用户授权与否均无条件调用 `u()`。
  3. `u()` 随即执行 `z()` 启用开机自启接收器 `BootReceiver` 并拉起文件扫描线程，同时调用 `n()` 检测 `SDK >= 23` 且尚未加入电池优化白名单时，直接通过 `startActivityForResult(intent, 0)` 跳转至系统「忽略电池优化」页（`android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），要求用户放行后台常驻。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限审查页实采文案（以伪装名「System Settings」呈现）】**
> * `"Choose what to allow System Settings to access"`（选择允许 System Settings 访问的内容：列出 Location、SMS、Contacts、Call logs、Files and media、Microphone、Camera、Phone 及 Cancel / Continue 按钮）

![阶段 2 实景（本机实拍）：SHA-256 前缀 `1f5850b3a38d` 样本模拟器实采，系统权限页显示伪装名「System Settings」并批量请求位置、短信、通讯录、通话记录、媒体文件、麦克风、相机与电话权限](../../../../assets/samples/android/1f5850b3a38d_emu_step1.png)

#### 阶段 3：不可取消原生弹窗诱导与「假取消按钮」强推进无障碍及录屏

* **行为序列与强迫交互**：
  1. 电池优化页返回触发 `onActivityResult(requestCode=0)` 后，`PermissionsActivity#o()` 先调用 `x()` 读取 `Settings.Secure` 中的 `accessibility_enabled` 与 `enabled_accessibility_services` 检查服务状态；若未开启，立即弹出 `setCancelable(false)` 的不可取消原生 `AlertDialog`，无法通过点击空白区域或系统返回键关闭。
  2. 弹窗以系统安全保护为由要求点击 `Enable Accessibility`，触发 `me.baldpanel.ui.activities.h#onClick` 构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并调用 `startActivityForResult(intent, 1)`，将受害者送往系统无障碍服务列表。列表中该服务显示为同名 `System Settings`，并附带虚假安全描述 `"Accessibility helps us to secure your device"`，掩盖其 `typeAllMask` 全事件监听与 `canRetrieveWindowContent="true"` 全窗口读取能力。
  3. **暗黑模式（假取消入口）**：即使用户在该弹窗点击 `Cancel` 按钮，监听器 `me.baldpanel.ui.activities.i#onClick` 仅执行 `dialog.cancel()` 后便立即直接回调 `onActivityResult(1, -1, null)`（且在从系统设置页未授权返回时，`resultCode` 同样不被校验），流程非但不会终止，反而立刻触发 `PermissionsActivity#r()` 弹出 `Media Projection` 屏幕录制索取框，并显式教唆用户勾选系统弹窗中的「不再提示（don't show again）」。
* **真实诱骗原话 / 界面文案**：

> **【不可取消无障碍引导弹窗文案（`PermissionsActivity#o` / `strings.xml`）】**
> * 标题：`"Enable Accessibility Settings"`（“启用无障碍设置”）
> * 正文：`"Locate app System Settings and enable accessibility."`（“找到名为 System Settings 的应用并开启无障碍。”）
>
> **【系统无障碍服务列表伪装说明（`res/xml/accessibility_service_config.xml` / `strings.xml`）】**
> * 服务名：`"System Settings"`（“系统设置”）
> * 服务说明：`"Accessibility helps us to secure your device"`（“无障碍功能可帮助我们保护您的设备”）
>
> **【点击取消或未授权返回后强推录屏诱导文案（`PermissionsActivity#r` / `media_projection_message`）】**
> * 标题：`"Media Projection"`（“媒体投影 / 屏幕录制”）
> * 正文：`"Please select **don't show again** ! ! !"`（“请勾选 **不再提示** ！！！”）

![阶段 3 实景（同序列系统页参照）：系统无障碍设置列表、服务开关详情及「Allow ... to have full control of your device?」高危确认弹窗的真机 UTG 交互流转参照（图示以同类应用 BetterLauncher 系统无障碍页面流转为参照）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：设备管理器、通知读取与国产 ROM 自启动串行逼权

* **行为序列与强迫交互**：
  1. 录屏引导结束后，状态机按 `onActivityResult` 请求码继续无退出通道地串行推进后续高危权限，每一步均挂载 `setCancelable(false)` 的原生 `AlertDialog`：
  2. `onActivityResult(2)` 调用 `PermissionsActivity#q()` 拉起系统设备管理器激活页，通过 `EXTRA_ADD_EXPLANATION` 传入安全保护话术要求激活。
  3. `onActivityResult(3)` 调用 `PermissionsActivity#s()` 弹出 `"Enable Read Notifications"` 对话框，以「推送通知能提升体验并促进学习进度」诱导前往设置开启通知使用权。
  4. `onActivityResult(4)` 调用 `w()` 跳转 MIUI 权限编辑页，`onActivityResult(5)` 调用 `p()` 弹出 `"Enable Auto Start"` 引导开启国产 ROM 自启动管理（若跳转失败则弹出 `error_auto_start` 提示）。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器激活说明（`PermissionsActivity#q` / `device_admin_explanation`）】**
> * `"Click on Activate button to secure your application."`（“点击激活按钮以保护你的应用。”）
>
> **【通知使用权诱导弹窗（`PermissionsActivity#s` 硬编码字符串）】**
> * 标题：`"Enable Read Notifications"`（“启用读取通知”）
> * 正文：`"Locate System Settings in settings and enable it.\nPush notifications give you a better user experience and promote your learning progress. You can change this at any time in App-Settings"`（“在设置中找到 System Settings 并开启它。推送通知能带来更好的体验并促进你的学习进度，你可随时在应用设置中更改。”）
>
> **【后台自启动诱导弹窗（`PermissionsActivity#p` / `enable_auto_start_message`）】**
> * 标题：`"Enable Auto Start"`（“启用自启动”）
> * 正文：`"Locate app System Settings and enable autostart."`（“找到名为 System Settings 的应用并开启自启动。”）

#### 阶段 5：禁用桌面图标伪造「已卸载」假象与后台键控窃密

* **行为序列与强迫交互**：
  1. 无论用户前述是否通过所有权限，取消或完成分支最终经 `onActivityResult(5)` 统一落入 `PermissionsActivity#t()` 作为唯一终点，跳转至 `HomeActivity`。
  2. 同时，`t()` 调用 `PackageManager.setComponentEnabledSetting(MainActivity, COMPONENT_ENABLED_STATE_DISABLED, 1)` 彻底禁用桌面启动图标，并向 Firebase 远端路径 `user-data/<id>/app/hidden` 写入 `"true"`，资源内同步预置 `"App Uninstalled!"` 假卸载提示文本，使受害者误以为应用已移除。
  3. 后台服务 `me.baldpanel.tasks.Keylogger` 持续驻留并结合 `BootReceiver`、文件扫描线程、短信与通讯录读取接口执行静默监控。
* **真实诱骗原话 / 界面文案**：

> **【桌面隐藏配套假象文案（`res/values/strings.xml` `app_uninstalled`）】**
> * `"App Uninstalled!"`（“应用已卸载！”）

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（`classes.dex` 可读，共 `1,031` 个 ZIP 条目，无 `.so` 文件，存在 `META-INF/CERT.RSA` 调试签名证书），全部引导逻辑、硬编码话术与回调状态机均以明文存在于 `classes.dex` 与 `res/values/strings.xml` 中，未使用 WebView、本地 HTML 或悬浮遮罩。
* **关键代码与回调锚点**：
  * **无界面中转入口**：`me.baldpanel.ui.activities.MainActivity#onCreate` -> `me.baldpanel.ui.activities.IntermediateActivity#onCreate`（以空白 `TextView` 作为 `ContentView` 静默路由）。
  * **假取消推动机制**：`me.baldpanel.ui.activities.PermissionsActivity#o` 构建 `setCancelable(false)` 对话框，正向按钮 `me.baldpanel.ui.activities.h#onClick` 发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`（`requestCode=1`）；取消按钮 `me.baldpanel.ui.activities.i#onClick` 仅执行 `dialog.cancel()` 并直接回调 `onActivityResult(1, -1, null)`，且 `onActivityResult` 不校验 `resultCode`，直接推进至 `r()`（`MediaProjection`）、`q()`（设备管理）、`s()`（通知监听）、`w()`/`p()`（OEM 权限与自启动）及 `t()`。
  * **隐匿与自检机制**：`PermissionsActivity#x()` 只读检测 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services`；`PermissionsActivity#t()` 执行 `setComponentEnabledSetting(MainActivity, 2, 1)` 隐藏桌面入口并上报 Firebase。
* **无障碍配置与能力声明（`res/xml/accessibility_service_config.xml`）**：
  * 服务实现类为 `me.baldpanel.tasks.Keylogger`，配置文件声明 `typeAllMask`、`feedbackAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，且未限定 `packageNames`（全局通配监听），与 `"Accessibility helps us to secure your device"` 描述严重背离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT (Check Point Research)](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本 SHA-256：`1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_1f5850b3a38df372.apk`
