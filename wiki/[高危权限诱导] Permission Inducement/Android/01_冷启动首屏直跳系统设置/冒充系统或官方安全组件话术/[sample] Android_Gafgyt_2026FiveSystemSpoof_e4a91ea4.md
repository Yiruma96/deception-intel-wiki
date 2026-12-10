# [sample] Android Gafgyt 2026 五重系统组件伪装与无障碍事件唤醒 libbot.so 案

* **攻击类型**：高危权限诱导 · 零界面（Zero-UI）多系统入口伪装、无障碍服务滥用及原生二进制僵尸网络持久化（Gafgyt）
* **活跃时间与地区**：2026 年捕获（MalwareBazaar 2022–2026 样本池）；具体地理受害地区原文未披露；单包实测体积 282,717 字节（含 2 个未加壳 DEX 共 87,856 字节）
* **涉事软件与样本**：伪装应用与系统入口显示名分别为 `System`（桌面图标、快捷设置磁贴及无障碍服务名）、`System Keyboard`（输入法）、`System Screensaver`（互动屏保）、`System Security`（信任代理）；包名 `com.chingusapk.juan`（`targetSdk=34`，Android 14）；签名证书主体 `Common Name: Android Debug, Organization: Android, Country: US`；恶意家族 `Gafgyt`，内置原生僵尸网络二进制 `libbot.so`；核心组件 `com.chingusapk.juan.MainActivity`、`com.chingusapk.juan.AccessibilityService`、`com.chingusapk.juan.KyorijService`；Manifest 声明 26–28 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；APK 实体 SHA-256 `e4a91ea474b3e1f751bd4467feca7d28b20e08819f9f05c4b95151397584b073`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Gafgyt_e4a91ea474b3e1f7.apk`（另归档于 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Gafgyt__e4a91ea474.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动零界面隐匿与后台拉起

* **行为序列与强迫交互**：
  1. 该样本以调试证书（`CN=Android Debug`）签名，安装后在设备桌面注册名为 `System` 的应用图标。
  2. 当用户触发启动入口 `com.chingusapk.juan.MainActivity` 时，`onCreate()` 全程不调用 `setContentView()`，直接执行 `startService(KyorijService)` 并紧接着调用 `finish()` 退出界面，表现为“一闪即退、零 UI”。
  3. 全包静态排查确认不存在任何引导说明页、`assets/` 目录、HTML 页面、Dialog 弹窗、悬浮窗遮罩，也无 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 程序化跳转逻辑。
* **真实诱骗原话 / 界面文案**：应用内不展示任何界面或诱导文字，所有伪装文本均寄生于系统配置清单中。

#### 阶段 2：五大系统入口伪装与无障碍授权诱导

* **行为序列与强迫交互**：
  1. 应用利用 `res/values/strings.xml` 将自身同时伪装为五类 Android 系统核心组件，包括系统应用名、无障碍服务、输入法、屏保、信任代理与快捷磁贴，使普通用户在系统设置中难以将其与操作系统原生功能区分。
  2. 由于应用自身不主动跳转无障碍设置页，用户需自行进入「设置 → 无障碍 → 已安装服务」列表。在列表中，该服务以 `System` 命名并附带系统化描述，诱导用户将其视为系统自带服务而手动开启。
  3. 无障碍配置 `res/xml/accessibility_service_config.xml` 声明 `typeAllMask`、`canRetrieveWindowContent=true`、`flagRequestFilterKeyEvents` 与 `flagRetrieveInteractiveWindows`（全局通配监听窗口，未限定 `packageNames`），未声明 `isAccessibilityTool`，亦未使用空白换行或同形字对抗。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务、桌面与快捷磁贴伪装文案（`res/values/strings.xml` / `res/xml/accessibility_service_config.xml`）】**
> * `"System"`（直译：「系统」——分别用作 `app_name`、`qs_tile_name` 及无障碍服务 `android:label`）
> * `"System accessibility services"`（直译：「系统无障碍服务」——用作 `accessibility_description`）
>
> **【输入法、屏保与信任代理伪装文案（`res/values/strings.xml`）】**
> * `"System Keyboard"`（直译：「系统键盘」——`ime_name`，对应 `res/xml/method.xml`）
> * `"System Screensaver"`（直译：「系统屏保」——`dream_name`）
> * `"System Security"`（直译：「系统安全」——`trust_agent_name`，对应 `res/xml/trust_agent.xml`）

#### 阶段 3：无障碍事件驱动执行 `libbot.so` 载荷与撤权自重启

* **行为序列与强迫交互**：
  1. 一旦用户在系统设置中开启 `System` 无障碍服务，系统回调 `com.chingusapk.juan.AccessibilityService#onServiceConnected()`。该类没有任何实际的辅助功能或节点点击逻辑，而是直接调用 `startForegroundService(KyorijService)`（创建通知渠道 `kyorij_channel`，`NOTIFICATION_ID=1`，含 `[AUTO]` / `[BOT]` 前缀日志）。
  2. `com.chingusapk.juan.KyorijService#doWork()` 通过 `getBotBinary()` 从 `nativeLibraryDir` 定位内置原生二进制 `libbot.so`，以 `ProcessBuilder(bin, "apk")` 作为独立进程启动；一旦子进程退出，即按照 2 秒至 60 秒退避策略无限循环重启。
  3. `AccessibilityService` 内的 `onServiceConnected()`、`onAccessibilityEvent()` 与 `onDestroy()` 三个回调方法体完全相同，均执行 `startForegroundService(KyorijService)`：每当收到系统无障碍事件，甚至当用户主动在系统设置中关闭该无障碍服务触发 `onDestroy()` 时，都会在关闭瞬间重新拉起前台服务进程，以此实现不依赖 `GLOBAL_ACTION_BACK/HOME` 拦截的后台驻留与复活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段仅通过前台服务通知及后台进程循环运行）。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳校验**：APK 体积 282,717 字节，包含 2 个未加壳 DEX（共 87,856 字节），无商用加壳特征；解包目录不含 `assets/`、HTML 或加密载荷，全包静态可见（仅原生可执行文件 `libbot.so` 内部 C2 与僵尸网络指令逻辑未作函数级逆向）。
* **AndroidManifest 与高危权限声明**：`targetSdk=34`（`com.chingusapk.juan`），以 `CN=Android Debug` 调试证书自签；Manifest 声明 26–28 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
* **关键代码与资源锚点**：
  * 零界面闪退入口：`com.chingusapk.juan.MainActivity#onCreate`
  * 无障碍保活触发器：`com.chingusapk.juan.AccessibilityService#onServiceConnected` / `#onAccessibilityEvent` / `#onDestroy`
  * 原生僵尸进程拉起：`com.chingusapk.juan.KyorijService#doWork` / `#getBotBinary`
  * 伪装配置资源：`res/values/strings.xml`、`res/xml/accessibility_service_config.xml`、`res/xml/method.xml`、`res/xml/trust_agent.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案基于本地恶意安装包静态取证分析形成）。
* **真实下载样本**：
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Gafgyt_e4a91ea474b3e1f7.apk`
  * 本地样本与审计归档：[Gafgyt__e4a91ea474.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Gafgyt__e4a91ea474.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Gafgyt__e4a91ea474/静态审计报告.md)
  * SHA-256：`e4a91ea474b3e1f751bd4467feca7d28b20e08819f9f05c4b95151397584b073`
