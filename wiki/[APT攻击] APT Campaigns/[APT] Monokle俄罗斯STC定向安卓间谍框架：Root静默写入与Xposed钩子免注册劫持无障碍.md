# [APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍

* **攻击类型**：国家级 APT 移动间谍套件（官方主流加密通讯软件重打包木马化 + 伪造系统安全组件名 + Root Shell 静默改写 `Settings.Secure` + 后台连续拉起系统授权页 + Xposed 钩子在 `AndroidManifest.xml` 零声明下伪造无障碍启用状态实现全设备键盘记录）
* **活跃时间与地区**：2019 年 Lookout 公开披露并收录于 MalRadar 样本集 · 归因于俄罗斯特种技术中心（Special Technology Center, STC），定向监控中亚及特定语种目标（如乌兹别克语社交用户 `UzbekChat` 等） · 同源实测样本池涵盖 25 个关联样本，具体受害人数与资金规模原始报告未披露
* **涉事软件与样本**：
  * **样本 1：`Ultra GPS Logger`（Root 写库优先 + XOR 二阶段 DEX）**：包名 `com.flashlight.ultra.gps.logger`（`2019`），桌面名 `Ultra GPS Logger`，系统无障碍服务名 `AndroidSecurity`（无 `android:description`），通知监听服务名 `AndroidNotificationSecure`；内部伪系统命名空间 `com.system.security_update`、`com.smartagents.system_service`；APK 体积 `11,702,097` 字节（内含 1 个未加壳主 DEX `5,617,840` 字节 + 加密载荷 `assets/data.d` `2,588,572` 字节）；SHA-256：`ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd`
  * **样本 2：重打包 `Signal`（79 项权限 + 后台三连拉起设置页 + 伪 Microsoft 证书）**：盗用官方包名 `org.thoughtcrime.securesms`（`2019`，`targetSdk=26`），桌面名 `Signal`，无障碍服务名 `AndroidSecurity`，通知监听服务名 `AndroidNotificationSecure`，内部模块包名 `com.system.security_update`；自签伪造证书 Subject：`CN=Devid Mur, OU=Devoloper, O=Microsoft, L=CA, ST=CA, C=01`（`Devoloper` 拼写错误）；APK 体积 `40,632,703` 字节（3 个 DEX）；SHA-256：`61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7`
  * **样本 3：重打包 `BBM`（Manifest 零无障碍声明 + Xposed 钩子自授权）**：盗用包名 `com.bbm`（`2019`，`targetSdk=23`，声明 62 项权限），桌面名 `BBM`，真实载荷 `com.system.security_update` / `com.smartagents.system_service` 与 `HideApp` 模块；自签占位证书 Subject：`EMAILADDRESS=en@en.en, CN=en, OU=en, O=en, L=en, ST=en, C=en`；APK 体积 `39,479,875` 字节（3 个 DEX 共 `17,727,188` 字节）；SHA-256：`14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63`
  * **样本 4：重打包 `Telegram` / `UzbekChat`（Manifest 零无障碍声明 + Xposed 钩子自授权）**：包名 `com.wUzbekChat1`（`2019`，`targetSdk=23`，声明 49 项权限），桌面名 `UzbekChat`，重打包 `org.telegram.messenger` 客户端并嵌入 269 个明文恶意类（`com.system.security_update`）；自签占位证书 `en@en.en / en`；APK 体积 `24,454,974` 字节（3 个 DEX 共 `18,137,236` 字节）；SHA-256：`6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22`
  * **样本 5：重打包 `Skype`（Manifest 零无障碍声明 + 微软 MSA 外壳 + Xposed 钩子自授权）**：盗用正版包名 `com.skype.raider`（`2019`），桌面名 `Skype`，携带真实微软在线身份 SDK（`com.microsoft.onlineid.*`、`assets/msa/signup.live.com`）作为掩护外壳；恶意模块命名空间 `secupd` / `com.system.security_update` / `com.smartagents.system_service`；APK 体积 `39,621,945` 字节（3 个 DEX 共 `17,586,032` 字节）；SHA-256：`024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096`
  * **共现高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：主流通讯与工具应用重打包投递及双层身份伪装

* **行为序列与强迫交互**：
  1. **主流即时通讯软件重打包掩护**：俄罗斯 STC 将 Monokle 间谍模块（`com.system.security_update` / `com.smartagents.system_service` / `secupd`）植入正版即时通讯客户端外壳中，完整覆盖 **Signal**（`org.thoughtcrime.securesms`）、**BBM**（`com.bbm`）、**Telegram**（`com.wUzbekChat1` / `UzbekChat`）与 **Skype**（`com.skype.raider`，含真实微软 MSA 登录 SDK 页面 `assets/msa/signup.live.com`），并在部分样本中使用错拼的伪造微软证书（`O=Microsoft, OU=Devoloper, CN=Devid Mur`）或全 `en` 占位自签证书重签名分发。
  2. **常规工具壳 + XOR 二阶段解密投递（`Ultra GPS Logger`）**：在 `ccc5736b` 样本中，外壳采用良性工具 `Ultra GPS Logger`，将真实间谍代码加密存放于 `assets/data.d`（`2,588,572` 字节）；任意组件启动触发 `LoaderApp.onCreate()` 后，立即以 `assets/data.e`（`512` 字节）作为循环密钥进行异或解密，释放 `payload_stage2.dex` 并通过 `DexClassLoader` 反射调用 `com.system.security_update.App.init(Context)` 激活木马。
  3. **Telegram `UzbekChat` 冷启动批量索权**：用户启动 `UzbekChat` 进入 `com.system.security_update.MainActivity` 后，应用在 `Build.VERSION.SDK_INT >= 23` 且非 Root 环境下直接调用 `RequestUserPermissions()`（`requestCode=101`），通过系统原生运行时权限对话框一次性索要短信（`RECEIVE_SMS`/`READ_SMS`/`SEND_SMS`）、日历、相机、联系人、精确定位、录音、存储、通话状态与通话记录等 16 项高危权限，为后续间谍活动铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对无障碍权限的面向用户宣传或诱导弹窗文案（重打包外壳展示各自正版通讯工具的正常登录/聊天或功能帮助页面，如 `Skype` 使用标准 `Google Play services` 缺省提示，与恶意无障碍路径无关）。

#### 阶段 2：零 UI 引导绕过授权——Root 静默写库、后台连环拉页与 Xposed 免注册自授权

Monokle 针对不同设备权限环境演化出三条差异化授权绕过路径，均跳过常规“应用内图文说明/诱导弹窗”环节：

* **行为序列与强迫交互**：
  1. **路径 A：开机/解锁广播触发 Root Shell 静默自授权 + 无文案降级直跳（`Ultra GPS Logger` `ccc5736b`）**：
     * 恶意广播接收器 `StartBroadcastReceiver` 监听 `BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`MY_BOOT_COMPLETED` 与 `USER_PRESENT`（声明最高优先级 `priority=2147483647`），触发 `BackgroundService.onCreate()`。
     * `ULCabEmpty_string.ULEquiprobableaL()` 首先通过 `ULMedicationtK()` 轮询等待 Root 检测（最多 `30×200ms`），一旦获得 Root 权限，直接执行 `settings put secure enabled_accessibility_services %accessibility:com.flashlight.ultra.gps.logger/com.system.security_update.accessibility.services.AccessibilityService`、`accessibility_enabled 1`、`enabled_notification_listeners` 以及批量 `appops` 命令静默授予短信、通话、通讯录、录音、相机、悬浮窗与 `WRITE_SETTINGS` 权限，用户全程无任何感知。
     * 仅当 Root 静默写库失败、且 `AccessibilityService.ULCatalogingVE()` 判定未启用时，`ULProduct_portabilitywB()` 在没有任何前置说明弹窗的情况下直接 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 拉起系统无障碍设置页；若用户拒绝或返回，下次开机/解锁广播会再次触发拉起。
  2. **路径 B：后台服务配置驱动连续拉起三项受限系统设置页（`Signal` `61f9f376`）**：
     * 独立进程后台服务 `BackgroundService.onCreate()` 广播 `CLIENT_SERVICE_START` 并启动后台线程 `wQLKWN.INSTANCE`；当加密下发配置开关 `wQuqU.getInstance().wQlkkq()` 为真时，调用 `wQqBQ.wQnm()` 无任何解释文案直接连续跳转系统受限权限页：
       - `wQlMupM()`：`SDK >= 23` 且未授悬浮窗权限时拉起 `android.settings.action.MANAGE_OVERLAY_PERMISSION`（定向 `package:org.thoughtcrime.securesms`）；
       - `wQQiP()`：未启用无障碍时拉起 `android.settings.ACCESSIBILITY_SETTINGS`（`FLAG_ACTIVITY_NEW_TASK`）；
       - `wQNILMU()`：`SDK >= 22` 且未授通知监听时拉起 `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS`。
     * 后台线程 `wQLKWN.run` 持续回调检测 `AccessibilityService.wQqp()` 状态；用户按返回键退出设置页且未授权时，会被后台线程再次拉回系统设置页，应用不提供“取消”或降级路径。
  3. **路径 C：Manifest 零无障碍声明 + Xposed 钩子篡改系统返回值自授权（`BBM` `14aa69e6` / `Telegram` `6eae6ac1` / `Skype` `024beb65`）**：
     * 三款重打包 IM 样本在 `AndroidManifest.xml` 中**完全不声明 `<service>` 无障碍组件、不申请 `BIND_ACCESSIBILITY_SERVICE` 权限、不含 `res/xml` 无障碍配置文件**，也不存在任何 `ACCESSIBILITY_SETTINGS` 跳转逻辑。
     * 样本利用 `XposedEntryPoint.initZygote()` 与 `KeyLogger.handleLoadPackage()` 在 Zygote/应用加载阶段注入 Xposed 钩子（`hookContextAttach` / `hookAccessibility0`）：当系统或目标进程读取 `Settings.Secure.getStringForUser` 或调用 `AccessibilityManager.onAccessibilityEvent` / `readComponentNamesFromSettingLocked` 时，`KeyLogger$10.afterHookedMethod()` 与 `KeyLogger$11.afterHookedMethod()` 拦截键名 `enabled_accessibility_services` 与 `accessibility_enabled`，强制将返回值篡改为 `"com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService"`（或 `ComponentName.unflattenFromString("com.system.security_update")`）及 `"1"`。
     * 在 `Skype`（`024beb65`）中，导出的 `secupd.BackgroundService` 还会同步调用 `ServiceEngine.GrantAllPermissions()`，在 Root/NaNo 条件下执行 `pm grant` 与 `appops set ... system_alert_window allow` / `write_settings allow` 静默提权。
* **真实诱骗原话 / 界面文案**：原文未披露面向用户的应用内诱导弹窗文案（`Ultra GPS Logger` 与 `Signal` 仅在调试日志与 Shell 命令中出现内部字符串，三款 Xposed 样本则通过系统数据层钩子完全跳过界面交互）。

> **【样本调试日志与 Shell 自授权命令原文（非面向用户文案）】**
> * `"Try to enable accessibility"`（`Ultra GPS Logger` 内部日志：尝试启用无障碍）
> * `"settings put secure enabled_accessibility_services %accessibility:com.flashlight.ultra.gps.logger/com.system.security_update.accessibility.services.AccessibilityService"`（Root Shell 静默写入已启用无障碍列表命令）
> * `"com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService"`（Xposed 钩子硬编码伪造的 `enabled_accessibility_services` 返回值）

#### 阶段 3：系统设置列表伪装与反排查隐藏机制

* **行为序列与强迫交互**：
  1. **系统无障碍/通知列表空描述伪装（`Ultra GPS Logger` / `Signal`）**：在进入系统设置页后，系统无障碍列表中出现的服务项 `android:label` 被统一伪装为 `"AndroidSecurity"`，通知使用权列表项伪装为 `"AndroidNotificationSecure"`；同时样本刻意省略 `android:description`（描述区完全留空）且不配置 `isAccessibilityTool`，使受害者无法看到“读取全屏内容”的功能说明，从而误将其当作系统原生安全组件手动开启。
  2. **系统设置列表彻底隐身与界面隐藏（`BBM` / `Telegram` / `Skype`）**：由于未在 Manifest 注册无障碍服务，系统“无障碍 > 已下载的服务”列表中**完全不会出现本应用条目**，用户既无法感知服务存在，也无法通过系统设置关闭开关；同时载荷配套 `com.system.security_update.xposed.HideApp.ActivityHider`、`FileConstructorModule`、`RuntimeModule` 及 `LockScreenCtrl` 隐藏应用组件与文件，或利用 `AccessibilityReceiver`（伪 action `"just.a.filter"`）及 `setComponentEnabledSetting` 逃避排查。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装服务名称（`Ultra GPS Logger` / `Signal` `AndroidManifest.xml`）】**
> * `"AndroidSecurity"`（系统无障碍列表项显示名称，安卓安全——伪装为系统安全组件，描述区为空）
> * `"AndroidNotificationSecure"`（系统通知使用权列表项显示名称，安卓通知安全——伪装为系统通知安全组件）

#### 阶段 4：全局屏幕内容抓取、全应用键盘记录与情报外发

* **行为序列与强迫交互**：
  1. **全能无障碍事件捕获**：`Ultra GPS Logger` 与 `Signal` 的 `accessibility_service_config.xml` 配置了 `typeAllMask`、`flagIncludeNotImportantViews`、`flagReportViewIds` 与 `canRetrieveWindowContent="true"`，监听全设备所有应用。一旦启用，`onServiceConnected()` 启动后台消费线程，`onAccessibilityEvent()` 持续将无障碍事件与 `getRootInActiveWindow()` 节点树入队（`wQii` 等队列），实时采集屏幕可见文本、控件信息并支持后续模拟操作。
  2. **跨应用静默键盘记录与广播外发**：在 `BBM`、`Telegram`、`Skype` 等 Xposed 变种中，`AccessService`（内部日志 TAG：`RecorderService`）在 `onServiceConnected()` 设置 `info.eventTypes = -1`、`info.flags = 1`，随后在 `onAccessibilityEvent()` 监听 `TYPE_VIEW_TEXT_CHANGED`（`16`）、`TYPE_WINDOW_STATE_CHANGED`（`32`）及 `8/16384/1` 事件，实时跟踪前台包名 `sForegroundPackage` 并按应用归类缓存输入文本（`sAppToAccessBuffer` / `sAppToOntextchangeBuffer`），通过自定义广播 `com.system.security_update.xposed.ontextchanged` 及后台通道外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（数据采集与键盘记录在后台无界面运行）。

---

### 真实样本静态逆向与代码对抗特征

* **XOR 二阶段加密载荷释放（`Ultra GPS Logger` `ccc5736b`）**：
  * 外壳 `com.flashlight.ultra.gps.logger.MyApplication_` 继承 `com.system.security_update.LoaderApp`；`LoaderApp.onCreate()` 调用 `bDDiagonalsB(File)`，读取 `assets/data.e`（`512` 字节循环密钥）对 `assets/data.d`（`2,588,572` 字节）逐字节异或解密生成 `payload_stage2.dex`（头部魔数 `dex\n035`），再用 `DexClassLoader` 反射执行 `com.system.security_update.App.init(Context)`。
  * 无障碍配置 `res/xml/accessibility_service_config.xml` 开启 `typeAllMask`、`flagIncludeNotImportantViews`、`flagReportViewIds`、`canRetrieveWindowContent="true"`，未配置 `android:description`。
* **Xposed 钩子伪造 `Settings.Secure` 核心逻辑（`BBM` `14aa69e6` / `Telegram` `6eae6ac1` / `Skype` `024beb65`）**：
  * **入口与注入链**：`com.system.security_update.xposed.XposedEntryPoint#initZygote` → `KeyLogger#handleLoadPackage` → `hookContextAttach`（钩 `Application.attach`）/ `hookAccessibility0`（`XposedHelpers.findAndHookMethod(accessibilityManager, "onAccessibilityEvent", ...)`）。
  * **返回结果篡改点**：`KeyLogger$10#afterHookedMethod` 与 `KeyLogger$11#afterHookedMethod` 拦截 `Settings.Secure.getStringForUser` 及 `readComponentNamesFromSettingLocked`：
    * 当键名为 `"enabled_accessibility_services"` 时，将返回值覆盖为 `"com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService"`（或通过 `ComponentName.unflattenFromString("com.system.security_update")` 写入 `param.args[2]`）；
    * 当键名为 `"accessibility_enabled"` 时，将返回值覆盖为 `"1"`。
  * **键盘记录类**：`AccessService`（未写入 `AndroidManifest.xml`）维护 `sForegroundPackage`、`sAppToAccessBuffer`、`sAppToOntextchangeBuffer` 及方法 `getEventText`、`getCurrentStack`、`getForegroundPackage`，外发广播常量 `ONTEXTCHANGED_BROADCAST_FILTER = "com.system.security_update.xposed.ontextchanged"`。
* **后台多设置页连环跳转与证书伪造（`Signal` `61f9f376`）**：
  * **代码控制流**：`BackgroundService#onCreate` → 线程 `wQLKWN.INSTANCE` → `BackgroundService#wQqpwMU` 校验加密配置 `wQuqU.getInstance().wQlkkq()` → `wQqBQ#wQnm()` 顺序调用 `wQlMupM()`（`MANAGE_OVERLAY_PERMISSION`）、`wQQiP()`（`ACCESSIBILITY_SETTINGS`）、`wQNILMU()`（`ACTION_NOTIFICATION_LISTENER_SETTINGS`）。
  * **签名与伪装错配**：宿主包名盗用 `org.thoughtcrime.securesms`，但自签证书 `META-INF/MY.RSA` 伪造为 `O=Microsoft, CN=Devid Mur, OU=Devoloper`，内部真实代码包为 `com.system.security_update`（权限声明多达 79 项）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Report: Lookout Discovers Monokle (PDF)](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
* **真实下载样本**：
  * **Monokle `Ultra GPS Logger`（Root 静默写入 + XOR 二阶段 DEX）**：SHA-256：`ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle_ccc5736b1eb71a77.apk`
  * **Monokle 重打包 `BBM`（Manifest 零声明 + Xposed 自授权）**：SHA-256：`14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_14aa69e661332da6.apk`
  * **Monokle 重打包 `Signal`（79 权限 + 伪 Microsoft 证书 + 连环拉页）**：SHA-256：`61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_61f9f376728b19a9.apk`
  * **Monokle 重打包 `Telegram` / `UzbekChat`（Manifest 零声明 + Xposed 自授权）**：SHA-256：`6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_6eae6ac151c5366b.apk`
  * **Monokle 重打包 `Skype`（Manifest 零声明 + 微软 MSA SDK + Xposed 自授权）**：SHA-256：`024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096` | 本地实样路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__024beb6513.apk`
