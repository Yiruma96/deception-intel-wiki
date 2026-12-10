# [sample] Android 商业间谍软件 Hawkshaw 仿「System Settings」借 `onActivityResult` 五连环接力含厂商自启动页与零描述无障碍键录案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、同名系统组件冒充、零描述隐藏说明与 `onActivityResult` 五连环厂商自启动接力
* **活跃时间与地区**：2021 年（归档于 `MalRadar_2014_2021` 样本池，关联 Check Point 披露的 Hawkshaw / Rogue 远控木马家族） · 面向英语与国产/国际主流 OEM Android 设备用户 · 实样未加壳，含 1 个明文 DEX（`2,916,548` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名 / 内部自述**：桌面显示名 `System Settings`（`@7F0E001E`） / 包名 `me.bladpanel`（`targetSdk=21`） / 代码及资源内部自述为 `Bald` / `Bald Quiz` 社交答题面板（`me.baldpanel.*`，关联 `bald-panel.appspot.com`）
  * **伪装无障碍服务名 / 设备管理名 / 服务类**：`System Settings`（`@7F0E001C`，刻意省去 `android:description`） / `Bald Device Admin`（`me.baldpanel.receiver.MyDeviceAdminReceiver`） / `me.baldpanel.tasks.Keylogger`
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`
  * **恶意家族**：`Hawkshaw`
  * **声明高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA`（实测 Manifest 显式声明 35 项，原档记录总计 36 项权限）
  * **DEX 命中高危原语**：`a11y_find_by_text`、`device_admin_lock`、`device_admin_reset_pwd`、`device_admin_wipe`、`keyguard_pin_check`、`mediaprojection_capture`、`package_installer_session`、`virtual_display`
  * **样本 SHA-256**：`cb1cbb2cadb2f265b38fae9bad0d622cdf4d7c071924a0346679fb3decafa95c`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_cb1cbb2cadb2f265.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动静默跳转与不可取消 Firebase 登录门禁

* **行为序列与强迫交互**：
  1. 样本以 `"System Settings"` 作为桌面应用图标名诱导安装，用户点击后 `me.baldpanel.activities.MainActivity#onCreate` 不展示任何页面，直接 `startActivity(HomeActivity)` 并 `finish()`。
  2. `HomeActivity#onCreate` 调用 `p()` 检测 `FirebaseAuth.getCurrentUser() == null` 时，立即弹出 `setCancelable(false)` 的不可取消登录 `AlertDialog`（加载 `res/layout/login_dialog.xml`，含 `login_name` 与 `login_password` 输入框及新建账号/取消按钮），作为控制设备准入与远控回传的前置门禁。
  3. 登录成功回调 `HomeActivity$h.a` / `HomeActivity$m.a` 后立即调用 `q()` -> `r()` / `D()` / `F()`：静默启用 `BootReceiver` 开机自启接收器，生成 `HW-<android_id>` 唯一设备标识并将设备名、用户名、时间戳与 FCM 令牌上报至 Firebase 节点 `users/{uid}/apps/{uuid}`，随即通过 `F()` 禁用 `MainActivity` 隐藏桌面图标。
* **真实诱骗原话 / 界面文案**：

> **【资源内预置应用伪装与假卸载文案（`resources.arsc`，代码外或关联菜单引用）】**
> * 应用标签：`"System Settings"`（“系统设置”）
> * 假卸载提示：`"App Uninstalled!"`（“应用已卸载！”）
> * 内部伪装描述：`"Bald Quiz is an intelligent, colorful and entertaining social quiz game where you can challenge your friends and other quizzers to games of trivia"`（“Bald Quiz 是一款智能、多彩、有趣的社交答题游戏，你可以和朋友及其他答题者进行知识竞赛”）

#### 阶段 2：运行时批量索权与电池优化白名单接力启动

* **行为序列与强迫交互**：
  1. 登录后系统弹出以 `"System Settings"` 署名的运行时权限列表，集中索取位置、短信、通讯录、通话记录、电话、文件与媒体、麦克风及摄像头权限。
  2. `onRequestPermissionsResult` 回调触发 `HomeActivity#t()` -> `u()`，检查 `PowerManager.isIgnoringBatteryOptimizations`；若尚未加入白名单，立即以 `package:me.bladpanel` 发起 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 跳转系统忽略电池优化页（`requestCode=0`），为后台长期保活铺路。
  3. 此外，`res/menu/main_activity.xml` 选项菜单内亦提供 `Enable Accessibility`、`Enable Auto Start` 与 `Enable Device Admin` 三个手动触发入口，分别对应 `v()`、`A()`、`y()`。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限审查页实采文案（以伪装名「System Settings」呈现）】**
> * `"Choose what to allow System Settings to access"`（选择允许 System Settings 访问的内容：列出 Location、SMS、Contacts、Call logs、Phone、Files and media、Microphone、Camera 及 Cancel / Continue 按钮）
>
> **【应用选项菜单入口文案（`res/menu/main_activity.xml`）】**
> * `"Enable Accessibility"` / `"Enable Auto Start"` / `"Enable Device Admin"`（“启用无障碍 / 启用自启动 / 启用设备管理器”）

![阶段 2 实景（本机实拍）：SHA-256 前缀 `cb1cbb2cadb2` 样本模拟器实采，深色模式系统权限审查页显示伪装应用名「System Settings」并集中请求定位、短信、通讯录、通话记录、电话、媒体文件、麦克风与相机权限](../../../../assets/samples/android/cb1cbb2cadb2_emu_step1.png)

#### 阶段 3：`onActivityResult` 跳转无障碍设置与「零描述」系统条目伪装

* **行为序列与强迫交互**：
  1. 电池优化页返回触发 `onActivityResult(requestCode=0)` 后，立即调用 `HomeActivity#v()`。`v()` 先通过 `w()` 读取 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` 判断是否已包含 `me.bladpanel/me.baldpanel.tasks.Keylogger`。
  2. 若未开启，直接发起 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1)` 将用户送往系统无障碍服务列表（不叠加半透明遮罩或高仿页面）。
  3. 在系统无障碍列表中，该服务使用与桌面图标完全相同的名称 `"System Settings"`，且配置文件 `res/xml/accessibility_service_config.xml` **刻意省略 `android:description` 属性**，导致列表项下方不显示任何用途或能力说明。与此前部分样本不同，本样本在无障碍页返回后不设 `onResume` 死循环重弹，而是经 `onActivityResult(1)` 直接接力推进下一环节高危权限。
* **真实诱骗原话 / 界面文案**：

> **【无障碍设置列表项及资源表预置引导文案（`AndroidManifest.xml` / `resources.arsc`）】**
> * 系统服务列表名：`"System Settings"`（“系统设置”；`res/xml/accessibility_service_config.xml` 缺失 `android:description`，列表中无说明文字）
> * 资源表预置文案：`"Enable Accessibility Settings"` / `"Locate app Bald and enable accessibility."`（“启用无障碍设置 / 找到 Bald 应用并启用无障碍。”）

![阶段 3 实景（同序列系统页参照）：系统无障碍设置列表、服务开关详情及「Allow ... to have full control of your device?」高危确认弹窗的真机 UTG 交互流转参照（图示以同类应用 BetterLauncher 系统无障碍页面流转为参照）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：录屏、设备管理器与国产 OEM 厂商自启动白名单五连环逼权

* **行为序列与强迫交互**：
  1. 从无障碍设置页返回后，状态机沿着 `HomeActivity#onActivityResult` 依次串行拉起 4 个高危系统与厂商授权页：
     * `onActivityResult(1)` -> `x()`：当 `SDK_INT >= 21` 时直接调用 `MediaProjectionManager.createScreenCaptureIntent()`（`requestCode=2`）弹出系统屏幕录制授权框；
     * `onActivityResult(2)` -> `y()`：检查 `isAdminActive` 后拉起 `android.app.action.ADD_DEVICE_ADMIN` 引导激活 `MyDeviceAdminReceiver`（`Bald Device Admin`，策略涵盖 `wipe-data`、`reset-password`、`force-lock`、`disable-camera` 与 `encrypted-storage`）；
     * `onActivityResult(3)` -> `z()`：检测 `Build.MANUFACTURER` 含 `xiaomi` 时直接跳转 `com.miui.securitycenter` 的 `PermissionsEditorActivity`（`miui.intent.action.APP_PERM_EDITOR`）；
     * `onActivityResult(5)` -> `A()`：弹出 `setCancelable(false)` 的 `"Enable Auto Start"` 不可取消对话框，通过 `queryIntentActivities` 适配跳转小米（`AutoStartManagementActivity`）、OPPO（`StartupAppListActivity`）与 vivo（`BgStartUpManagerActivity`）自启动白名单页，未找到对应组件则弹出 Toast 要求用户自行去设置开启。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器标签与引导文案（`AndroidManifest.xml` / `resources.arsc`）】**
> * 组件名：`"Bald Device Admin"`（“Bald 设备管理器”）
> * 引导标题：`"Enable Device Admin"`（“启用设备管理器”）
>
> **【不可取消 OEM 自启动诱导弹窗与兜底 Toast（`HomeActivity#A` / `resources.arsc`）】**
> * 弹窗标题：`"Enable Auto Start"`（“启用自启动”）
> * 弹窗正文：`"Locate app Bald and enable autostart."`（“找到 Bald 应用并开启自启动。”）
> * 兜底提示：`"Settings not found, you have to enable auto start from settings for Bald app"`（“未找到相关设置，你需要到系统设置中为 Bald 应用开启自启动”）

#### 阶段 5：隐藏桌面图标退场与全系统击键实时上传

* **行为序列与强迫交互**：
  1. 权限链走到 `onActivityResult(default)` 或菜单 `start` 按钮（`HomeActivity$j.onClick`）时，调用 `HomeActivity#F()` 禁用 `MainActivity` 桌面组件并执行 `onBackPressed()` 退出前台视图，同时向 Firebase 写入 `user-data/{uid}/{uuid}/app/hidden=true`，应用从桌面与最近任务彻底隐身。
  2. 后台服务 `me.baldpanel.tasks.Keylogger#onAccessibilityEvent`（对应内部方法 `a(AccessibilityEvent)`）持续捕获全局 `TYPE_VIEW_TEXT_CHANGED`、`FOCUSED` 与 `CLICKED` 事件文本并打上时间戳，经 `org.a.a.a.a` 异步写入 Firebase Realtime Database，同时配合 `BootReceiver` 与截屏/虚拟显示能力实施长期监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（1 个明文 `classes.dex` 共 `2,916,548` 字节，无商用加壳特征），Manifest 与 DEX 逻辑均明文可读，未使用 WebView 或悬浮引导遮罩。
* **身份错配与零描述设计**：
  * `application@android:label`（`@7F0E001E`）与无障碍服务 `android:label`（`@7F0E001C`）同取 `"System Settings"` 冒充系统设置，而引导文案与设备管理器组件却直接暴露 `"Bald"` / `"Bald Device Admin"` 真实面板名称。
  * `res/xml/accessibility_service_config.xml` 仅配置 `accessibilityEventTypes`、`accessibilityFeedbackType`、`notificationTimeout`、`accessibilityFlags` 与 `canRetrieveWindowContent="true"`，刻意省略 `android:description` 使系统无障碍列表项完全空白。
* **核心代码与机制锚点**：
  * **登录门禁与图标隐身**：`me.baldpanel.activities.HomeActivity#p()` 弹出不可取消登录框；`HomeActivity#q()/r()/D()/F()` 注册 `BootReceiver`、生成 `HW-<android_id>` 并执行 `setComponentEnabledSetting(MainActivity, DISABLED)`。
  * **`onActivityResult` 五连环链**：`t()/u()`（忽略电池优化）-> `v()/w()`（校验 `Settings.Secure` 并跳转 `ACCESSIBILITY_SETTINGS`）-> `x()`（`MediaProjection`）-> `y()`（`ADD_DEVICE_ADMIN`）-> `z()`（MIUI 权限编辑）-> `A()`（小米/OPPO/vivo 自启动管理页跳转）。
  * **键控与外发**：`me.baldpanel.tasks.Keylogger#a(AccessibilityEvent)` 捕获点击与文本事件并经 `org.a.a.a.a` 写入 Firebase。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT (Check Point Research)](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本 SHA-256：`cb1cbb2cadb2f265b38fae9bad0d622cdf4d7c071924a0346679fb3decafa95c`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_cb1cbb2cadb2f265.apk`
