# [sample] Android 商业间谍软件 Hawkshaw 伪装「Idea Security」串行六连环逼权与瞬时返回键退出设置页案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、六连环高危权限串行逼权、不可取消拒绝重弹与获权瞬间 `GLOBAL_ACTION_BACK` 强制退场
* **活跃时间与地区**：2021 年（归档于 `MalRadar_2014_2021` 样本池，关联 Check Point 披露的 Hawkshaw / Rogue 远控木马家族） · 证书地域指向印度新德里（`NICFS`） · 实样未加壳，含 1 个明文 DEX（`3,029,400` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名 / 内部空间**：桌面与无障碍列表显示名 `Idea Security`（`strings.xml` 另残留 `hw_app_name="System Settings"`） / 包名 `com.demo.testing` / 内部实际命名空间 `me.hawkshaw.*` 与 `com.hawkshawspy.MainActivity`（`targetSdk=28`）
  * **伪装无障碍服务名 / 服务类**：`Idea Security` / `me.hawkshaw.tasks.Accessibility`
  * **签名证书**：`Common Name: Sharon Isaac John, Organizational Unit: NICFS, Organization: NICFS, Locality: Delhi, State/Province: New Delhi, Country: 91`
  * **恶意家族与后端归属**：`Hawkshaw`（Firebase 项目 `hawkshaw-cae48`）
  * **声明高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA`（实测 Manifest 显式声明 35 项，原档记录总计 42 项权限）
  * **DEX 命中高危原语**：`a11y_find_by_id`、`a11y_global_action`、`device_admin_lock`、`device_admin_reset_pwd`、`device_admin_wipe`、`keyguard_pin_check`、`mediaprojection_capture`、`notif_listener_jump`、`package_installer_session`、`virtual_display`
  * **样本 SHA-256**：`fa7fcbf01a252e1f0d3028512e5d58ab18674bc415d4956e28d1e3fea835d724`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_fa7fcbf01a252e1f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动静默路由与 Firebase 登录门禁

* **行为序列与强迫交互**：
  1. 样本以安全工具 `Idea Security` 名义伪装安装，桌面入口 `com.hawkshawspy.MainActivity#onCreate` 调用 `j()` 检查 `SharedPreferences` 中的 `IS_PERMISSIONS_GIVEN` 标志；若为假，则不提供任何安全检测业务界面，直接跳转至 `me.hawkshaw.HawkshawMainActivity`。
  2. `HawkshawMainActivity` 加载 `activity_main_lib` 布局展示 `Idea Security` 标题栏以及 `Username`、`Password` 输入框和 `REGISTER` / `LOGIN` 按钮；同时尝试使用 Manifest `meta-data` 中经 Blowfish/CBC 解密的预设 `EMAIL` / `PASSWORD` 调用 `fVar.a(str, str3)` 自动登录远控后台（无网环境实测会弹出 `"A network error (such as timeout, interrupted connection or unreachable host) has occurred."` 提示）。
  3. 仅当登录回调 `HawkshawMainActivity$c#b(Boolean=true)` 成功后，才立即进入后续强制权限流水线，不存在未授权使用或跳过入口。
* **真实诱骗原话 / 界面文案**：

> **【登录门禁界面文案（真机 UTG 实采）】**
> * 顶部栏标题：`"Idea Security"`（“Idea 安全”）
> * 表单控件：`"Username"` / `"Password"` / `"REGISTER"` / `"LOGIN"`（“用户名 / 密码 / 注册 / 登录”）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `fa7fcbf01a25` 样本 8 帧真机 UTG 流转，展示 `Idea Security` 登录/注册门禁表单（输入 `user123` 与密码点击 `LOGIN` 后出现网络超时提示），以及静态探测指向的 `Accessibility`、`SecretDialPadCodeReceiver` 与 `MyDeviceAdminReceiver` 高危组件](../../../../assets/samples/android/fa7fcbf01a25_utg_storyboard.png)

#### 阶段 2：不可取消弹窗引导与拒权死循环重弹

* **行为序列与强迫交互**：
  1. 登录成功后，`HawkshawMainActivity#a(this, 0, 1, null)` 先以 `k()` 读取 `AccessibilityManager.getEnabledAccessibilityServiceList` 比对 `"com.demo.testing/me.hawkshaw.tasks.Accessibility"`；若未启用，立即弹出 `setCancelable(false)` 的系统原生样式 `AlertDialog`（点击外部与返回键均无法关闭）。
  2. 对话框正文甚至残留复用模板文字 `"Locate app System Settings and enable accessibility."`（而系统无障碍列表实际服务名称为 `Idea Security`），仅提供 `OK` 与 `Cancel` 两个按钮，无任何「跳过」或「稍后」入口。
  3. 点击 `OK` 后，监听器 `c#onClick` 直接调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 0)` 跳转至真实系统无障碍服务列表页。列表中 `Idea Security` 的服务说明仅写着笼统的安全承诺，完全隐瞒 `typeAllMask` 全窗口读取、模拟点击与全局返回能力。
  4. **拒权回环**：若受害者未开启服务直接从系统页返回，触发 `onActivityResult(requestCode=0)`，`k()` 仍判定为 `false`，立即再次调用 `HawkshawMainActivity#a` 重弹同一不可取消对话框形成往复死循环；而若在弹窗点击 `Cancel`，则将结果置 0 后直接推进至后续 6 项权限索取流程，同样不终止向导。
* **真实诱骗原话 / 界面文案**：

> **【不可取消无障碍引导弹窗文案（`HawkshawMainActivity#a` / `strings.xml`）】**
> * 标题：`"Enable Accessibility Settings"`（“启用无障碍设置”）
> * 正文：`"Locate app System Settings and enable accessibility."`（“找到系统设置应用并开启无障碍功能。”）
>
> **【系统无障碍列表伪装说明（`strings.xml` `accessibility_service_label` / `accessibility_service_description`）】**
> * 服务名：`"Idea Security"`
> * 服务说明：`"Accessibility helps us to secure your device"`（“无障碍功能帮助我们保护您的设备”）

![阶段 2 实景（同序列系统页参照）：系统无障碍设置列表、服务开关详情及「Allow ... to have full control of your device?」高危确认弹窗的真机 UTG 交互流转参照（图示以同类应用 BetterLauncher 系统无障碍页面流转为参照）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 3：获权瞬间 `GLOBAL_ACTION_BACK` 强制关闭设置页与六连环串行逼权

* **行为序列与强迫交互**：
  1. 一旦用户在系统页打开 `Idea Security` 无障碍服务，系统回调 `me.hawkshaw.tasks.Accessibility#onServiceConnected`。服务连接瞬间立即执行 `performGlobalAction(1)`（即 `GLOBAL_ACTION_BACK`），并在 `300ms` 后延迟投递 `Accessibility$c` 再次触发返回动作，强行关闭刚刚打开的系统设置界面，防止用户停留在高危权限页面复核或反悔撤权。
  2. 与此同时，上层 `k()` 判定无障碍已启用，立即调用 `j()` 申请全套运行时危险权限，并沿着 `HawkshawMainActivity#onActivityResult` 的 `case 1 ~ 7` 开关链执行 **6 连环串行逼权**：
     * `case 1`：电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）；
     * `case 2`：屏幕录制授权（`MediaProjection`）；
     * `case 3`：通知监听授权（`setCancelable(false)` 原生弹窗，以促进学习进度为借口要求开启读取通知）；
     * `case 4`：设备管理器激活（`ADD_DEVICE_ADMIN`，具备 `lockNow`、`resetPassword` 与 `wipeData` 权限）；
     * `case 5`：小米自启动页（`miui.intent.action.APP_PERM_EDITOR`）；
     * `case 6`：悬浮窗权限（`MANAGE_OVERLAY_PERMISSION`）。
* **真实诱骗原话 / 界面文案**：

> **【通知使用权诱导弹窗文案（`HawkshawMainActivity#onActivityResult` `case 3` 硬编码）】**
> * 标题：`"Enable Read Notifications"`（“启用读取通知”）
> * 正文：`"Locate System Settings in settings and enable it.\nPush notifications give you a better user experience and promote your learning progress. You can change this at any time in App-Settings"`（“在设置中找到 System Settings 并开启它。推送通知能带来更好的使用体验并促进你的学习进度，你可以随时在应用设置中更改。”）
>
> **【设备管理器激活说明（`strings.xml` `device_admin_explanation`）】**
> * `"Click on Activate button to secure your application."`（“点击「激活」按钮以保护你的应用。”）

#### 阶段 4：附加权限分步教学引导、隐匿图标与全栈监控

* **行为序列与强迫交互**：
  1. 串行链行至 `onActivityResult` `case 7` 时，弹出 `"Additional Permissions"` 对话框，引用 `additional_permissions_text` 列出 4 步清单（其中第 4 项 `"Disable Notifications"` 与前文索取通知监听自相矛盾，系复用模板未清理残留）。点击 `OK` 后由 `d#onClick` 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS` 应用详情页，要求用户手工放开自启动、后台弹出窗口与电池优化限制。
  2. 流程走入 `default` 分支后，向 `SharedPreferences` 写入 `IS_PERMISSIONS_GIVEN=true` 并调用 `finish()`。下次启动时，`com.hawkshawspy.MainActivity#j()` 在 `SDK < 29` 分支直接通过 `setComponentEnabledSetting(..., 2, 1)` 隐藏桌面图标并跳转系统 `android.settings.SETTINGS` 页面掩盖自身存在，同时配合 `WATCH_SETTINGS` 与 `WATCH_PKG_INSTALLER` 监控逻辑阻止用户撤权与卸载。
* **真实诱骗原话 / 界面文案**：

> **【附加权限分步指引弹窗文案（`strings.xml` `additional_permissions_text`）】**
> * 标题：`"Additional Permissions"`（“附加权限”）
> * 正文：`"Please take a look at settings and provide extra permissions if needed.\n 1. Enable AutoStart.\n 2. Allow display pop-up window from \"Other Permissions\".\n 3. Disable any battery saver for the app.\n 4. Disable Notifications."`（“请查看设置并在需要时提供额外权限：1. 开启自启动；2. 在“其他权限”中允许显示弹窗；3. 关闭针对本应用的任何电池优化；4. 关闭通知。”）

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（1 个明文 DEX 共 `3,029,400` 字节，无商业加壳特征）。除 Manifest `meta-data` 中的 `EMAIL` / `PASSWORD` 使用 Blowfish/CBC 解密外，全部无障碍引导弹窗、回调状态机、字串资源与高危远控原语均明文可读。
* **三重身份错配**：应用对外展示名与无障碍服务名均为 `Idea Security`，Manifest 包名为 `com.demo.testing`，而核心包名空间为 `me.hawkshaw.*` / `com.hawkshawspy.*`（Firebase 项目 `hawkshaw-cae48`），且 `strings.xml` 中残留 `hw_app_name="System Settings"` 及 `"Locate app System Settings..."` 等未清洗的仿系统文本。
* **核心代码锚点**：
  * **冷启动与隐藏图标**：`com.hawkshawspy.MainActivity#j()` 校验 `IS_PERMISSIONS_GIVEN`，已授权则在 `SDK < 29` 禁用图标组件并跳转系统设置。
  * **不可取消循环引导**：`me.hawkshaw.HawkshawMainActivity#a(HawkshawMainActivity, int, int, Object)` 构造 `setCancelable(false)` 弹窗；`me.hawkshaw.HawkshawMainActivity#k()` 比对已启用无障碍列表；`onActivityResult` `case 0` 未获权即循环重弹，`case 1~7` 串行推进电池、录屏、通知、设备管理、MIUI 权限、悬浮窗及应用详情页。
  * **瞬时退场与防撤权**：`me.hawkshaw.tasks.Accessibility#onServiceConnected` 在服务连接瞬间调用 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）并在 300ms 后投递 `Accessibility$c`，配合物理键控、锁屏密码检测（`keyguard_pin_check`）与设备管理策略实现抗撤权与远程擦除/锁屏。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT (Check Point Research)](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本 SHA-256：`fa7fcbf01a252e1f0d3028512e5d58ab18674bc415d4956e28d1e3fea835d724`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_fa7fcbf01a252e1f.apk`
