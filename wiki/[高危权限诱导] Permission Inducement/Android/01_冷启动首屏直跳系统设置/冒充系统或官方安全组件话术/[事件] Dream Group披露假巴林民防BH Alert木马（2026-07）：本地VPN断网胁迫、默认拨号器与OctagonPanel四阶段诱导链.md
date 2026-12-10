# [事件] Dream Group披露假巴林民防BH Alert木马（2026-07）：本地VPN断网胁迫、默认拨号器与OctagonPanel四阶段诱导链

* **攻击类型**：战时/应急预警主题侧载诱骗与本地 VPN 断网胁迫链（多阶段 RC4 壳注入 + 本地 VPN 选择性断流胁迫 + 未知来源二次安装 + 默认短信/拨号器/无障碍全量权限收割）
* **活跃时间与地区**：2026 年 7 月（样本分析于 2026 年 7 月 17 日，报告发布于 2026 年 7 月 20 日；正值海湾地区防空警报活跃期） · 巴林 / 中东地区（双语英文/阿拉伯文界面，代码中可见俄语西里尔字符与 `kit`/`kisa` 等俄语开发人员命名痕迹） · 报告记录 4 个仿冒落地页、至少 3 种分发变体，尚未公开感染规模
* **涉事软件与样本**：伪装应用：`BH Alert`（仿冒巴林民防部门 Civil Defence、内政部 Ministry of Interior、信息与电子政务局及联合国减灾署 UNDRR）；恶意家族：`OctagonPanel` / `Ward RAT`（构建 ID `DevLRT`、协议版本 `2`）；外层释放器包名：`com.kit.kitty`（壳类 `com.old.stem.Ematterassist`），SHA-256 `974974cb3771f3511b28056d6170d30536eefe022304eeaac4e47d4b598f76b0`；内嵌二阶段载荷包名：`com.kisa.octagonpanel`（壳类 `biz.rely.melt.Hvoicemanual`、安装包资产 `assets/payload.base`），SHA-256 `c6528aba9265127234f36dab178d1688b541c1878ba3093ddd7d5b84535a9d76`；分发与诱饵基础设施：`playgoogle[.]alertbh[.]com`、`download[.]alert-bh[.]com`、`bh-alert[.]com/assets/BH-Alert[.]apk`、`download[.]alertbh[.]info`、`download[.]bh-security[.]com/BH-Alert[.]apk`（下载文件名 `Alert-Bahrain[.]apk`，加载 `assets/js/app.js?v=3` 及 Meta Pixel `1688111402450882`）、`app[.]alert-bh[.]com/app`、`www[.]murlauncher[.]com/fenrir-launcher`、伪造邮箱 `support[@]bh-alert[.]com`；C2 地址：`209[.]99[.]184[.]50:4444`（密钥口令 `octagon-default-key-change-me`）；高危权限：`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`BIND_ACCESSIBILITY_SERVICE`、默认短信（SMS）与默认拨号器（Dialer）角色、`READ_CONTACTS`、SMS 收发、通知、电池优化豁免与 OEM 自启动

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借战时防空紧急情境打造高仿真官方及应用商店下载页

* **行为序列与强迫交互**：
  1. 2026 年 7 月海湾地区拉响防空警报期间，官方紧急预警应用安装需求激增。攻击者批量搭建高仿域名矩阵（推测经短信钓鱼、社交媒体或即时通讯消息传播）：
     * **变体 A（仿冒 Google Play 商店）**：`playgoogle[.]alertbh[.]com` 与 `download[.]alert-bh[.]com` 完整克隆真实 Google Play 页面，伪造政府开发者标签、`"100K+"` 下载量、虚假用户评价与 Data Safety 声明，并附带虚假 `"Verified by Play Protect"` 标识；`download[.]alertbh[.]info` 同样伪装 Play 商店但直接提供同源 APK 下载。
     * **变体 B/C（仿冒巴林官方门户）**：`download[.]bh-security[.]com` 仿冒巴林政府与 UNDRR 联合门户，页面集成 Meta Pixel (`1688111402450882`) 追踪安装点击为 `Meta Lead` 事件。
  2. 受害者点击 `"Install"` / `"Install BH Alert"` 按钮后，网页触发 11.9 秒的定时伪造安装动画（源码注释直接标注 `"fake-install animation"`），依次展示模拟 `"Installing"` 与 `"Installed"` 状态，随后直接向浏览器投递约 20 MB 的外部 APK 文件（点击伪造的 `"Open"` 按钮还会二次触发下载）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒巴林政府官网 / Google Play 落地页英文原话】**
> * `"Public safety directive · Installation is mandatory for all citizens and residents of the Kingdom of Bahrain"`（公共安全指令：巴林王国所有公民和居民必须安装）
> * `"BH Alert: the national siren alert system for every citizen"`（BH Alert：面向每位公民的国家警报系统）
> * `"When the sirens sound over Bahrain, seconds matter. BH Alert monitors the official Ministry of Interior channel in real time and instantly guides you to the nearest civil defence shelter — with your family, in your language, on any device."`（当巴林响起警报时分秒必争。BH Alert 实时监测内政部官方频道，立即指引您和家人以您的语言在任意设备上前往最近的民防避难所。）
> * `"Two states. One purpose: keep you alive."` / `"No active siren"` / `"Air-raid siren active — Take shelter immediately"`（两种状态，同一目标：保住生命 / 当前无警报 / 空袭警报已触发——立即寻找掩蔽）
> * `"Verified by Play Protect"` / `"Install BH Alert"` / `"Installing"` / `"Installed"`（已通过 Play Protect 验证 / 安装 BH Alert / 正在安装 / 已安装）

![阶段 1 实景（报告原图）：仿冒巴林内政部民防局与联合国减灾署（UNDRR）的 BH Alert 强制安装钓鱼门户界面](../../../../assets/report_screenshots/p1_perm/dreamgroup-com-56d598a69c_9b984530.png)

#### 阶段 2：外层 RC4 壳解包与本地 VPN 选择性断网胁迫二次侧载

* **行为序列与强迫交互**：
  1. 受害者安装并运行外层 APK（`com.kit.kitty`）后，声明为 `Application` 子类的 `com.old.stem.Ematterassist` 在 `onCreate()` 之前抢先触发 `attachBaseContext()`，以 3 MiB 缓冲区读取伪装为字体的加密容器 `item/ZfChs.ttf`，使用硬编码密钥 `ct` 进行 RC4 解密并解压出 `classes.dex` 与 `classes2.dex`，经反射注入当前类加载器 `DexPathList`。
  2. `com.kit.kitty.MainActivity` 创建启用 JavaScript 与本地桥接接口 `WebAppInterface`（挂载为 `Android` 对象）的 WebView，展示双语“警报配置”页面。受害者点击 `"Start setup"` 调用 `Android.onUpdateClick()` 后，若检测 `com.kisa.octagonpanel` 尚未安装，则按序推进强迫流程：
     * 请求通知权限；
     * 请求授予 Android VPN 权限并启动 `FenrirVpnService`。该本地 VPN 配置地址 `10[.]0[.]0[.]1/24` 与 IPv4/IPv6 默认路由及 DNS（`1[.]1[.]1[.]1`、`8[.]8[.]8[.]8`），同时将常见聊天/社交应用以及 `com.kit.kitty`、`com.kisa.octagonpanel` 排除在隧道外，对其余所有应用流量则通过 `processPacket()` 返回 `null` 静默丢弃——造成手机“全面断网”假象，同时在通知栏常驻 `"Complete the installation"` 提醒逼迫用户返回配置（超时 15 分钟自动停止以保留重试借口）；
     * 打开 `MANAGE_UNKNOWN_APP_SOURCES` 授权页并每 300 毫秒轮询 `canRequestPackageInstalls()`；
     * 一旦获批“允许未知来源安装”，立即读取未加密的 `assets/payload.base` 写入 `PackageInstaller` 会话并通过广播 `com.kit.kitty.PACKAGE_INSTALLED` 完成静默安装，随后关闭 VPN 并拉起二阶段应用 `com.kisa.octagonpanel`。
* **真实诱骗原话 / 界面文案**：

> **【安装引导按钮与胁迫期常驻通知原文】**
> * `"Start setup"`（开始配置）
> * `"Complete the installation"`（在本地 VPN 阻断设备其他应用网络期间，状态栏持续挂起“完成安装”提醒以诱导回流完成二阶段 APK 安装）

![阶段 2 实景（报告原图）：BH Alert 四阶段释放与加载架构图（Ematterassist → com.kit.kitty → Hvoicemanual → OctagonPanel）](../../../../assets/report_screenshots/p1_perm/dreamgroup-com-56d598a69c_b6632ae5.png)

#### 阶段 3：嵌套壳解包与八步顺序化系统设置状态机诱导

* **行为序列与强迫交互**：
  1. 新安装的 `com.kisa.octagonpanel` 由嵌套壳 `biz.rely.melt.Hvoicemanual` 启动，采用密钥 `NYrGT` 解密 `walk/ZGdSEl.jar`，释放出 `classes.dex`（约 9.5 MB）与 `classes2.dex`（约 1.5 MB）并注入运行进程。
  2. `MainActivity` 调用 `OctagonConfig.applyDefaultsIfFirstRun()` 从 `res/raw/config.json` 加载默认配置写入 `octagon` SharedPreferences，在后台预加载指向 `hxxps://app[.]alert-bh[.]com/app` 的隐藏诱饵 WebView，随即启动严格跟踪返回状态的**八步顺序权限诱导链**：
     1. 电池优化豁免；
     2. 厂商定制 OEM 电池与自启动设置；
     3. `WardAccessibilityService` 无障碍服务；
     4. 系统默认短信应用角色（Default SMS role）；
     5. 系统默认拨号器角色（Default dialer role）；
     6. `READ_CONTACTS` 通讯录读取权限；
     7. 接收、读取与发送 SMS 权限；
     8. 通知权限。
  3. 在用户跨越多层 Android 系统设置页面授权期间，木马调用 `TreeInspector.suspend` 暂缓激进的 UI 树采集，避免冲突或干扰系统设置界面；待全部权限链闭环后，方才把隐藏的诱饵 WebView 切至前台呈现虚假预警界面，掩护后台监控运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 双语界面将全套高危权限包装为“siren alert”（防空警报推送）配置所必需的基础条件，引导用户依次放行无障碍、默认短信/拨号器及电池自启动权限。

#### 阶段 4：后台高粘性驻留、全量通信与锁屏窃密及银行覆盖层盗刷

* **行为序列与强迫交互**：
  1. `WardForegroundService` 以极为平庸的 `"Updating…"` 前台通知文本启动驻留，申请部分唤醒锁（partial wakelock，在华为/荣耀机型上刻意伪装为系统级标签 `LocationManagerService`）、高性能 Wi-Fi 锁并循环播放静音音频 `R.raw.silence`，同时在独立 `:guard` 进程启动 `GuardService`，配合 `BootReceiver`、伪造同步适配器（fake sync-adapter）与 `ServiceWatchdog`（`AlarmManager` + `WorkManager`）实现防杀自启，并启用 `anti_remover` / `anti_remover_moni` 监控卸载动作。
  2. `WardClient.connectAndServe` 通过 AES-256-GCM 加密的 TCP 会话连接 `209[.]99[.]184[.]50:4444`（每 5 秒发送 `WardPulse` 心跳并支持通过 `GUARDIAN_SET_FALLBACKS` 动态更新备用服务器），持续回传：
     * **全量 UI 监控与锁屏盗密**：`WardAccessibilityService` 定时序列化 `getRootInActiveWindow()` 节点树；`LockscreenPasswordCapture` 捕获锁屏 PIN 键位、图案手势轨迹与遮罩文本（上报 `WARD_PASSWORD_CAPTURE` / `WARD_PATTERN_CAPTURE`）。
     * **默认短信与通信收割**：`SmsReceiver`、`WapPushReceiver` 与 `HeadlessSmsSendService` 实时拦截并批量外传历史短信、一次性验证码与通讯录。
     * **银行覆盖层钓鱼与远控操作**：当检测到前台应用包名命中攻击者下发的 `GUARDIAN_SET_GATE_LIST` 名单时，`WardAccessibilityService.handleForegroundChange` 拉起从最近任务列表隐藏且独立任务栈的 `GateOverlayActivity` 加载 HTML 钓鱼页回传 `WardGateAnswer`；同时支持截屏（无障碍或 `MediaProjection`）、屏幕变暗遮罩（`GUARDIAN_SET_DIM`）及远程自动点击填表（`GUARDIAN_ACTION`）。
* **真实诱骗原话 / 界面文案**：

> **【后台常驻通知伪装文案】**
> * `"Updating…"`（正在更新……——`WardForegroundService` 使用的通用系统风格通知文案）

---

### 真实样本静态逆向与代码对抗特征

* **双层 RC4 壳与伪装资产命名**：外层 `com.old.stem.Ematterassist`（私钥 `ct`）解密字体伪装文件 `item/ZfChs.ttf`，嵌套层 `biz.rely.melt.Hvoicemanual`（私钥 `NYrGT`）解密 `walk/ZGdSEl.jar`，两者均通过 `c.b.a.a.d` 反射修改 `DexPathList` 中的 `dexElements` 实现内存加载；外层壳还包含解析 `ContextImpl` 与 `LoadedApk` 内部字段（`mOuterContext`、`mPackageInfo`、`mApplication`、`mActivityThread`）试图替换可见 `Application` 实例的逻辑（当前构建因传入空字符串 `f("")` 未完成最终替换，但不影响 DEX 加载）。
* **反静态分析与资产混杂**：两个 APK 均构造受损 ZIP 元数据（poisoned ZIP metadata）干扰常规解包分析；资产路径混用俄语西里尔形似字符（Cyrillic lookalike）作分隔符；代码中插入大量无意义整数运算与不透明分支，并捆绑大量未实际执行的 Koolmesh、Superwall、SVG 等商业库代码作为体积诱饵；关键字符串经编码加密。
* **多通道防御规避与认证加密**：针对不同 OEM 定制唤醒标签（如华为/荣耀使用 `LocationManagerService`）；权限诱导期通过 `TreeInspector.suspend` 暂停无障碍节点抓取以防系统界面异常；C2 协议 `Ward/Guardian` 使用由 UTF-8 口令 `octagon-default-key-change-me` 经 SHA-256 派生的 256 位密钥，配合每帧独立 12 字节 nonce 与 128 位认证标签的标准 AES-GCM 加密。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How a Fake Bahrain Civil-Defense App Turns a Phone Into a Listening Post - Dream](https://dreamgroup.com/blog/how-a-fake-bahrain-civil-defense-app-turns-a-phone-into-a-listening-post)
* [Rapid Response: Zimperium Secures Mobile Endpoints Against Octagon Android Malware - Zimperium](https://zimperium.com/blog/rapid-response-zimperium-secures-mobile-endpoints-against-octagon-android-malware)
* [Cyber Threat Monitor Report Q2 2026-27: Octagon BH Alert Lure, VPN Framework & Child APK Accessibility Abuse - K7 Security](https://resources.k7computing.com/wp-content/uploads/2026/10/K7_CTM_Q2_2026-27.pdf)
* 本地真实样本总库归档（SHA-256 `c6528aba9265127234f36dab178d1688b541c1878ba3093ddd7d5b84535a9d76`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_c6528aba9265127234f36dab178d1688b541c1878ba3093ddd7d5b84535a9d76.zip`
* 本地真实样本总库归档（SHA-256 `974974cb3771f3511b28056d6170d30536eefe022304eeaac4e47d4b598f76b0`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_974974cb3771f3511b28056d6170d30536eefe022304eeaac4e47d4b598f76b0.zip`
