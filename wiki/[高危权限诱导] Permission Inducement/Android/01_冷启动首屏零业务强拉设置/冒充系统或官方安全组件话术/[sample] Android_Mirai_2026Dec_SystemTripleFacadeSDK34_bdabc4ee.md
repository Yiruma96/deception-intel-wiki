# [sample] Android 14 `Mirai` 移动僵尸木马（`bdabc4ee`）四重系统组件名称伪装与无障碍叠加设备管理防卸载样本剖析

* **攻击类型**：高危权限诱导 · Android 14 多重系统组件名称伪装、后台保活弹窗诱导、无障碍与设备管理器叠加防卸载僵尸木马（`Mirai-Android`）
* **活跃时间与地区**：2026-12-03 首次在野捕获（MalwareBazaar 收录 `bot.apk`）· 面向 Android 14（`SDK 34`）移动终端，具体投放区域与感染量未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：界面显示名 `System`（原始交付文件名 `bot.apk`，随机包名 `com.xeps7mcm7.rv8o7rnt`，`targetSdk=34`，体积 `729,936` 字节）
  * **多入口系统伪装名称**：`app_name="System"`、`dream_name="System Screensaver"`、`ime_name="System Keyboard"`、`accessibility_description="System accessibility service"`
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`（Android 调试签名证书）
  * **恶意家族**：`Mirai-Android`
  * **原生载荷与高危权限**：内置原生二进制库 `libbot.so`；Manifest 实测声明 28 项权限（旧摘要记为 26 项），核心高敏权限含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **SHA-256**：`bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e`（加密归档包 SHA-256：`e40bafbff953bfd9b865866fe4da8eb91faf273e559263a2db8828d10d598fdf`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mirai-Android_bdabc4eef28e_bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mirai-Android_bdabc4eef28e4a6d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：四重系统身份外衣伪装与冷启动后台保活索权

* **行为序列与强迫交互**：
  1. 样本以随机包名 `com.xeps7mcm7.rv8o7rnt` 封装 `bot.apk`，并在 `resources.arsc` 资源表中同步注册四重泛化系统组件名称：`System`（应用主名）、`System Screensaver`（系统屏保）、`System Keyboard`（系统输入法）与 `System accessibility service`（系统无障碍服务）。
  2. 无论受害者在应用列表、输入法管理、屏保设置还是无障碍页面排查异常应用，均只能看到疑似操作系统原生的组件名称，大幅降低排查警惕性。
  3. 样本启动后首先在系统桌面上弹出后台运行豁免确认框，利用“以 `System` 身份持续在后台运行”的话术诱导用户点击 `Allow` 放行后台常驻权限。
* **真实诱骗原话 / 界面文案**：

> **【后台常驻保活弹窗文案（真机实拍提取）】**
> * `"Let app always run in background? Allowing System to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？允许 System 始终在后台运行可能会缩短电池续航。您稍后可以在“设置 > 应用和通知”中更改此设置。）
>
> **【系统设置列表四重伪装名称（ARSC 资源提取）】**
> * 应用名称：`System`
> * 屏保名称：`System Screensaver`
> * 输入法名称：`System Keyboard`
> * 无障碍描述：`System accessibility service`

![阶段 1 实景（本机实拍）：粉紫渐变桌面背景上弹出名为 System 的后台常驻权限对话框，提示允许 System 始终在后台运行并提供 Deny 与 Allow 按钮](../../../../assets/samples/android/bdabc4eef28e_emu_step1.png)

#### 阶段 2：诱导开启无障碍服务与设备管理器双重控制权

* **行为序列与强迫交互**：
  1. 在后台常驻权限之外，样本继续引导用户前往系统设置开启其伪装为 `System` / `System accessibility service` 的无障碍服务（`BIND_ACCESSIBILITY_SERVICE`），并叠加请求设备管理器（`BIND_DEVICE_ADMIN`）与通知使用权（`BIND_NOTIFICATION_LISTENER_SERVICE`）。
  2. 一旦用户向该“系统服务”授予无障碍完全控制权并激活设备管理器，木马即可实现屏幕监听、自动化交互以及高强度的防卸载锁定，使普通用户无法在常规应用管理页直接卸载。
* **真实诱骗原话 / 界面文案**：原文未披露无障碍页面额外多语种引导文案（系统设置列表中仅呈现 `System` 与 `System accessibility service`）。

#### 阶段 3：调用原生 `libbot.so` 僵尸网络载荷与通知/存储窃密

* **行为序列与强迫交互**：
  1. 样本后台调用原生二进制库 `libbot.so` 建立僵尸网络控制信道与高频外联发包，执行远控或 DDoS 指令。
  2. 同时联动通知监听服务、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE` 与 `PACKAGE_USAGE_STATS` 权限，全面监控系统通知栏消息、前台应用使用状态与外部存储文件，并具备后续静默下发安装额外载荷的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与字节结构**：未加壳标准 APK（体积 `729,936` 字节），包含 2 个未加密 DEX 文件（合计 `102,036` 字节），无商用加壳特征；核心僵尸网络逻辑下沉至原生动态库 `libbot.so`。
* **TargetSDK 34 与调试签名特征**：样本将 `targetSdk` 提升至 `34` 以适配 Android 14 环境，签名证书却仍使用 `CN=Android Debug, O=Android, C=US` 调试证书，与“系统内置组件”形象形成明显冲突。
* **ARSC 四重系统伪装与高敏权限组合**：
  * 资源文件集中配置 `app_name="System"`、`dream_name="System Screensaver"`、`ime_name="System Keyboard"` 与 `accessibility_description="System accessibility service"`，跨屏保、输入法与无障碍多个系统设置域实施同名掩护。
  * `AndroidManifest.xml` 实测声明 28 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 2026 年在野实样静态与真机实测剖析；关联事件见同目录 `[事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案.md`）
* **真实下载样本**：
  * SHA-256：`bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e`（原始文件名 `bot.apk`；ZIP 归档 SHA-256：`e40bafbff953bfd9b865866fe4da8eb91faf273e559263a2db8828d10d598fdf`）
  * 样本总库归档：[Mirai-Android_bdabc4eef28e...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mirai-Android_bdabc4eef28e_bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip) / [Mirai-Android_bdabc4eef28e4a6d.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mirai-Android_bdabc4eef28e4a6d.apk)
  * Corpus 归档：[bdabc4eef28e4a6d...apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bdabc4eef28e4a6d/bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.apk)
