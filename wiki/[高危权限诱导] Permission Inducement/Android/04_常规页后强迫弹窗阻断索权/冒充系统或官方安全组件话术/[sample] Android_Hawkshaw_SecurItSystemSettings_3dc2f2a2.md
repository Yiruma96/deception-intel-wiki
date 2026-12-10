# [sample] Android 商业间谍软件 Hawkshaw 隐私外壳「SecurIt」冒名「System Settings」连环索六权与受限设置拆盾案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、隐私工具伪装、不可取消拒绝重弹、应用详情页受限设置分步引导与获权瞬时退场
* **活跃时间与地区**：2021 年（归档于 `MalRadar_2014_2021` 样本池，关联 Check Point 披露的 Hawkshaw / Rogue 远控木马家族） · 面向英语用户分发 · 实样未加壳，APK 体积 `6,120,378` 字节（含 2 个明文 `classes.dex`、`apk_entries=999`，含 `META-INF/CERT.RSA`）
* **涉事软件与样本**：
  * **伪装应用名 / 包名 / 内部空间**：桌面显示名 `SecurIt` / 包名 `se.joscarsson.privify.spitfire`（`targetSdk=22`） / 内嵌核心恶意库 `me.hawkshaw.*`（`hawkshawlib_release`，Manifest 标明 `FIREBASE_ACCOUNT=HAWKSHAW`）
  * **伪装无障碍服务名 / 服务类**：`System Settings`（`@7F0E001C`） / `me.hawkshaw.tasks.Accessibility`
  * **签名证书**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ`（泄露的 AOSP 测试签名密钥）
  * **恶意家族**：`Hawkshaw`
  * **声明高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA`（原档记录总计声明 42 项权限）
  * **样本 SHA-256**：`3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_3dc2f2a200630294.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：隐私安全外壳诱导授权与冷启动隐藏入口登录

* **行为序列与强迫交互**：
  1. 样本以隐私加密工具 `SecurIt`（包名 `se.joscarsson.privify.spitfire`）为外壳，首次运行先经系统权限审查页 `ReviewPermissionsAct` 一次性请求文件与媒体、定位、短信、通讯录、通话记录、麦克风、摄像头及电话权限；进入 `PassphraseActivity` 后若在 Android 新版本运行会触发系统兼容弹窗提示旧版应用警告，随后呈现带锁形图标的 `"Choose passphrase"` / `"Repeat passphrase"` 口令设置界面掩护正常工具表象。
  2. 在后台控制流中，入口 `se.joscarsson.privify.ui.MainActivity`（`LAUNCHER`）会路由至 Manifest 中标记了 `excludeFromRecents`（不在最近任务暴露）的隐藏入口 `me.hawkshaw.HawkshawMainActivity`。
  3. `HawkshawMainActivity#onCreate` 加载 `activity_main_lib` 布局并向全局 `LiveData` 投递 `"activityStarted"`；当 `!isPermissionsGiven()` 或 Intent 携带 `FORCE_OPEN_PERMISSIONS=true` 时，立即执行 `LoginUtils.initLogin()`，在登录成功回调 `HawkshawMainActivity$onCreate$1.invoke(true)` 后直接启动无障碍诱导链，无跳过权限入口。
* **真实诱骗原话 / 界面文案**：

> **【外壳运行时权限与口令伪装界面实采文案（真机 UTG 实采）】**
> * 权限审查页：`"Choose what to allow SecurIt to access"`（选择允许 SecurIt 访问的内容：列出 Files and media、Location、SMS、Contacts、Call logs、Microphone、Camera、Phone 及 Cancel / Continue）
> * 兼容提示弹窗：`"SecurIt / This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（SecurIt / 此应用面向旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）
> * 口令伪装页：`"Choose passphrase"` / `"Repeat passphrase"`（选择口令 / 重复口令）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `3dc2f2a20063` 样本 8 帧真机 UTG 流转，展示 `SecurIt` 权限审查页、旧版兼容警告弹窗、`PassphraseActivity` 口令设置界面，以及静态探测指向的 `HawkshawMainActivity#enableAccessibility`、`SecretDialPadCodeReceiver` 与 `MyDeviceAdminReceiver`](../../../../assets/samples/android/3dc2f2a20063_utg_storyboard.png)

#### 阶段 2：不可取消原生弹窗与冒名「System Settings」无障碍循环逼权

* **行为序列与强迫交互**：
  1. 登录回调触发 `HawkshawMainActivity#a(HawkshawMainActivity, int, int, Object)`（即 `enableAccessibility`），先调用 `b()` 检查 `AccessibilityManager.getEnabledAccessibilityServiceList` 是否已含该服务；若未启用，立即弹出 `setCancelable(false)` 的不可取消原生 `AlertDialog`（引用 `R.string.enable_accessibility_header` 与 `R.string.enable_accessibility_message`），提供 `OK` 与 `Cancel` 按钮。
  2. 点击 `OK` 后，监听器 `HawkshawMainActivity$enableAccessibility$1#onClick` 发起 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 0)`，将用户直接送往系统无障碍服务列表。列表中真实服务类 `me.hawkshaw.tasks.Accessibility` 冒名顶替显示为 `"System Settings"`，并以隐私保护承诺作为服务说明掩盖全量窗口读取能力。
  3. **双重抗拒循环**：若用户未开启服务即返回应用，`onActivityResult(requestCode=0)` 中 `b()` 仍为假，立即再次调用 `a(this, 0, 1, null)` 重弹同一不可取消引导框，形成往复死循环；而若在弹窗点击 `Cancel`（`$enableAccessibility$2#onClick`），流程并不中断，而是直接回调 `onActivityResult` 推进至下一项高危权限。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表冒名与说明文案（`AndroidManifest.xml` / `res/xml/accessibility_service_config.xml`）】**
> * 服务名：`"System Settings"`（“系统设置”）
> * 服务说明：`"Accessibility helps us to secure your device"`（“无障碍功能帮助我们保护你的设备安全”）

#### 阶段 3：运行时重试与六连环串行索权及受限设置拆盾教学

* **行为序列与强迫交互**：
  1. 在 `HawkshawMainActivity#onActivityResult` 的 `requestCode 1 → 7` 分支中，样本串行索取全部系统级高危权限：
     * `onRequestPermissionsResult`：内置 `tries` 计数器（初值 3），任一运行时权限被拒即递减计数并重新触发 `requestPermissions`，最多连续逼迫 3 轮；
     * `case 1`：忽略电池优化；
     * `case 2`：`MediaProjection` 屏幕录制；
     * `case 3`：通知读取权限，弹出 `setCancelable(false)` 的 `"Enable Read Notifications"` 对话框诱导前往设置；
     * `case 4`：设备管理器（`ADD_DEVICE_ADMIN`）；
     * `case 5`：小米 MIUI 权限编辑页（`miui.intent.action.APP_PERM_EDITOR`）；
     * `case 6`：悬浮窗权限（`MANAGE_OVERLAY_PERMISSION`）。
  2. 行至 `case 7` 时，弹出 `setCancelable(false)` 的 `"Additional Permissions"` 分步教学框，点击确定后由 `HawkshawMainActivity$openAppSettings$1#onClick` 跳转至系统应用详情页 `android.settings.APPLICATION_DETAILS_SETTINGS`（小米设备另跳 `com.miui.securitycenter` 权限页），指导受害者手工放开自启动、后台弹出窗口等受限权限，全部走完后写入 `IS_PERMISSIONS_GIVEN=true` 并 `finish()`。
* **真实诱骗原话 / 界面文案**：

> **【通知使用权诱导弹窗（`HawkshawMainActivity#onActivityResult` `case 3` 硬编码）】**
> * 标题：`"Enable Read Notifications"`（“启用通知读取”）
> * 正文：`"Locate System Settings in settings and enable it.\nPush notifications give you a better user experience and promote your learning progress. You can change this at any time in App-Settings"`（“在设置中找到「系统设置」并开启它。推送通知能带来更好的使用体验并促进你的学习进度。你随时可以在应用设置中更改。”）
>
> **【附加权限与受限设置分步引导弹窗（`HawkshawMainActivity#onActivityResult` `case 7` / `R.string.additional_permissions_text`）】**
> * 标题：`"Additional Permissions"`（“附加权限”）
> * 正文：`"Please take a look at settings and provide extra permissions if needed. 1. Enable AutoStart. 2. Allow display pop-up window from Other Permi…"`（“请查看设置并按需提供额外权限：1. 开启自启动。2. 允许来自其他应用的弹出窗口……”）

#### 阶段 4：获权瞬时 `GLOBAL_ACTION_BACK` 退出设置页与自动点击防卸载

* **行为序列与强迫交互**：
  1. 一旦受害者在系统无障碍页开启 `System Settings` 开关，系统触发 `me.hawkshaw.tasks.Accessibility#onServiceConnected`。
  2. 当 `isActivityRunning` 为真时，服务立即调用 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`），并在 `300ms` 后投递 `Accessibility$onServiceConnected$1.run` 再次执行返回动作，在用户尚未看清已授权状态时自动退出设置界面。
  3. 同时，`Accessibility` 类内预置 `grantPermissions`（通过 `Accessibility$grantPermissions$2.run` 调用 `performGlobalAction` 遍历界面节点代点确认）与 `preventUninstall` 方法，配合录屏与虚拟显示原语（`MediaProjection`、`createVirtualDisplay`）持续监控与阻止用户撤权卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（后台自动执行返回与防卸载拦截）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准双 DEX APK（`classes.dex` 与 `classes2.dex` 明文可读，共 `999` 个 ZIP 条目，含 `META-INF/CERT.RSA`，无商业加壳或 VMP 保护；部分字符串字面值位于 `resources.arsc` 资源表）。
* **核心代码与机制锚点**：
  * **外壳与核心分离**：桌面应用名 `SecurIt` 与包名 `se.joscarsson.privify.spitfire` 仅作为伪装外壳，实际控制权由 `excludeFromRecents` 的 `me.hawkshaw.HawkshawMainActivity` 接管，关联 `hawkshawlib_release` 库及 `FIREBASE_ACCOUNT=HAWKSHAW`。
  * **无障碍配置与能力位**：`me.hawkshaw.tasks.Accessibility` 绑定 `res/xml/accessibility_service_config.xml`，服务标签 `@7F0E001C` 为 `"System Settings"`，配置 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，全局通配监听，并命中 `AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay` 与短信收发 API。
  * **循环逼权与瞬间退场**：`HawkshawMainActivity#a`（`setCancelable(false)`）、`HawkshawMainActivity#onRequestPermissionsResult`（`tries` 递减重请求最多 3 轮）、`HawkshawMainActivity#onActivityResult`（`case 0~7` 串行链）及 `Accessibility#onServiceConnected`（瞬时 + 300ms 双次 `GLOBAL_ACTION_BACK`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT (Check Point Research)](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本 SHA-256：`3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_3dc2f2a200630294.apk`
