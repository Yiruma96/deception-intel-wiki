# [事件] 国产手机系统拆盾话术与 5 秒无障碍开启无线调试 ADB 及 Shizuku 接管（RedHook / 威胁猎人样本簇）

* **攻击类型**：高危权限诱导 · 借无障碍权限 5 秒自动开启 Android 原生无线调试（ADB）与 Shizuku 提权接管，配合多品牌 ROM 拆盾指引、全屏黑屏遮罩、零恶意代码合规 RTC 屏幕共享及膨胀壳免杀
* **活跃时间与地区**：2025 年 7 月 – 2026 年 11 月（持续演进） · 中国大陆、越南、印度尼西亚及东南亚（代码层面覆盖 Google、华为、魅族、OPPO、三星、vivo、小米等 ROM 定制流程） · **披露定量指标**：
  * **威胁猎人 `TH-STR-2026-07`（2026 年 9 月下旬 – 11 月下旬）**：基于 7 个独立情报源与 11 份一线逆向/私域追踪档案；银行线上开户与凭证协同黑产线报从单月 **33 条** 跃升至 **243 条**（增长约 7 倍），覆盖 **58 个** 加密频道与群组；广告话术中「需短信回传」出现 **127 次**；单个担保记账群记录关联入款达 **322 笔、合计约 839 万元**；2026 年 10 月涉诈群组中主流商业视频会议、远程协作与投屏软件累计被点名 **9,276 次**。
  * **Group-IB `RedHook`（2026-07）**：服务端支持 **53 条** 远控指令，由越南扩展至印度尼西亚及东南亚多国。
  * **工信部网络安全管理局（2026-10）**：分两批公开通报涉诈情况突出的小众通联与远控类 App 名单（共 57 款）。
* **涉事软件与样本**：
  * **威胁猎人样本族 A（无线调试跳板重型远控）**：伪装加密视频会议客户端（约 25 MB，`minSdk 24` / `targetSdk 33`，仅支持 `arm64-v8a`，基于 Flutter、商业实时音视频组件与内置本地 ADB 客户端构建）
  * **威胁猎人样本族 B（零木马特征合规 RTC + 膨胀壳钱包）**：外层 `classes.dex` 膨胀填充至 **330 MB**（真实加载器仅 16 KB）、`AndroidManifest.xml` 零宽字符填充至 **66 MB**，脱壳释放 **51 个载荷**（6 个 DEX 共 73 MB、29 个 `.so` 库、45 MB 资源包，仅支持 `arm64-v8a`），Dart 层暴露 **145 个业务接口（含 34 个资金接口）** 与 20+ 个原生桥接通道
  * **RedHook Android RAT（Group-IB 2026-07）**：
    * APK SHA-256：`453333bffdd1850ea2e0647f7c805530b578919978a01b1e2be52d6eb2add946`
    * 捆绑原生特权服务端：`libmx.so`（借鉴开源工具 `Shizuku` 架构，以 `uid 2000` 运行 `mx_server`）
    * C2 基础设施：`hxxps://api.3n7wj[.]com`、`wss://skt.3n7wj[.]com`、`wss://sktv.3n7wj[.]com`（`/ws/device?menberId=`，及并行 RTMP 屏幕流）
    * 高危能力：无障碍自动点击开启开发者选项与无线调试、`WRITE_SECURE_SETTINGS`、`Settings.Global` / `Settings.Secure` 修改、RTMP 绕过 `MediaProjection` 弹窗截屏、跨进程互拉与 `BOOT_COMPLETED` 重启恢复 ADB
  * **关联本地实测落盘样本（同形字伪装与「隐藏请求」拆盾实样）**：
    * 伪装应用名 / 包名：`Oбнoвлeниe Мinеcraft...`（西里尔与拉丁同形字混排）/ `com.vuji.luzudomi`（`targetSdkVersion=33`）
    * 签名证书：`CN=Hurifiso Juqehabe, OU=Nexus Inc, O=Global Solutions, L=Berlin, ST=NY, C=ES`
    * 核心组件：`GoniyulujufoActivity_a12f`、`DagadizexoService_a186`（进程 `:vnc_Svc_68e27311`，伪造 `android:isAccessibilityTool="true"`）、`ViwexixubuReceiver_5a4e`（设备管理员）、`assets/bglwnb/{iypitkpj.db,mmsvczyt.db,pmnprcvk.bin}`、`libldpnddb.so`、`libreality_transport.so`
    * SHA-256：`9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MinecraftUpdate-A11y-2026_9e57476abdac74d0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：私域引流、假商店分发与多品牌系统拆盾侧载

* **行为序列与强迫交互**：
  1. **客服话术与私域落地页分发**：在威胁猎人追踪案例中，黑产在私域频道与加密群组配合「需短信回传」协同链，引导受害者通过非官方私域落地页侧载伪装为“加密视频会议”的约 25 MB 样本（样本族 A）或 330 MB 膨胀壳样本（样本族 B）。在 `RedHook` 案件中，攻击者通过电话或即时通讯软件冒充可信机构或客服人员，引导受害者访问高仿 `Google Play Store` 的钓鱼网站，从 **AWS S3 存储桶** 或 **GitHub 仓库** 下载伪装政务或金融服务 APK。
  2. **绕过云查杀与手机系统拦截（国产 ROM 拆盾 / 膨胀壳对抗）**：
     * **国产 ROM 系统拆盾引导**（旧案记录与多厂商适配）：面对国产定制系统（如华为鸿蒙纯净模式/增强防护、小米安全守护/电诈防护、OPPO/vivo 安装拦截），诈骗客服会在落地页或语音通话中分品牌下发拆盾图文指引，教唆受害者开启飞行模式断网安装，或手动点击单次授权/关闭风险安装拦截。
     * **膨胀壳与环境检测规避（样本族 B）**：部分样本将真实仅 16 KB 的加载器塞入 330 MB 膨胀 `classes.dex` 与 66 MB 零宽字符填充的 `Manifest` 中直接击穿云查杀体积上限，同时执行 7 类环境检测（Root / Xposed / Frida / 模拟器 / 代理 / VPN / 调试）阻断自动化沙箱分析。
     * **同形字与无桌面图标伪装（本地实样 `9e57476a`）**：本地实样采用西里尔/拉丁同形字 `Oбнoвлeниe Мinеcraft...`（内部同时储备 `"Google Services Framework"`、`"System Core"`、`"Network Interface"` 假系统标识），仅声明 `LEANBACK_LAUNCHER` 与 `excludeFromRecents="true"` 隐藏桌面图标，静默跳转 `QewohequyuAuthbc6d` 显示 `"Loading..."` 等待原生库解密载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（私域/客服分品牌拆盾与降级引导）】**
> * 诈骗客服通过话术指导受害人侧载伪装会议客户端，并针对国产手机安装拦截引导开启飞行模式断网安装、关闭或单次授权系统风险安装防护；样本族 B 在应用界面直接内置话术提示，引导受害人换用主流正规商业会议软件以降低手机银行风控拦截。
>
> **【本地实样 `9e57476a` 假系统更新诱导原话（`res/values/strings.xml`）】**
> * `"Oбнoвлeниe Мinеcraft..."`（西里尔与拉丁字母混排：Minecraft 更新…）
> * `"Installing system update…"`（“正在安装系统更新…”）
> * `"Do not restart or use your device during the update to avoid data loss and system errors."`（“更新期间请勿重启或使用设备，以免数据丢失与系统错误。”）

![阶段 1 实景（本机实拍）：本地实样 9e57476abdac 动态运行流转，桌面不留常规启动入口并静默跳转渲染白底“Loading...”加载页](../../../../assets/samples/android/9e57476abdac_utg_storyboard.png)

#### 阶段 2：假冒安全认证与页内模拟插画诱导开启无障碍 / 拆解「隐藏请求」拦截

* **行为序列与强迫交互**：
  1. **引导开启一次无障碍权限（`RedHook` / 样本族 A）**：`RedHook` 伪装政务或金融服务页面要求输入个人凭据与验证码后，以“启用完整功能所必需的步骤”为由展示分步教学引导开启无障碍服务；威胁猎人样本族 A 则在客服语音/文字话术指引下，诱使受害者短暂勾选开启一次无障碍权限。
  2. **本地实样 `9e57476a` 的页内模拟插画与「隐藏请求」拆盾**：
     * 载荷加载 `activity_coral_cobra.xml`，顶部标注锁图标与 `"INSTALLING SECURE APP"`、`"ACTIVATION OF PROTECTION"`，声称“为防止个人数据泄露需激活无障碍功能”，并在页内渲染高仿手机设置列表插画（`12:00` 状态栏 + `"Accessibility"` + 伪装应用名 + 开关图标）配合三步文字指引与单一 `"OPEN SETTINGS"` 按钮；
     * 同时在 `acc_service.xml` 中伪造 `android:isAccessibilityTool="true"` 企图绕过 Android 13+「受限设置（Restricted Settings）」封锁，并将服务标题与描述全部伪装为应用名；
     * 当系统触发防劫持保护弹出「隐藏请求（hidden request）」禁止授权时，页面立即弹出 `cc_hidden_request_hint` 提示，**直接教唆受害者关闭悬浮窗、侧栏并停止屏幕录制后重试**。
  3. **前置 5 秒人脸录影强化“实名认证”信任（样本族 B）**：样本族 B 在注册阶段强制调用前置摄像头录制 **5 秒活体人脸视频**，一方面营造“官方正规实名认证”假象，另一方面收集人脸素材用于后续身份冒用。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `9e57476a` 隐私保护诱导、页内模拟步骤及反系统拦截拆盾原话】**
> * `"INSTALLING SECURE APP"` / `"ACTIVATION OF PROTECTION"`（“正在安装安全应用” / “启用保护”）
> * `"To protect your personal data from leaks, the app needs to activate the \"Accessibility\" feature. Follow the instructions below to open settings."`（“为防止您的个人数据泄露，本应用需要开启‘无障碍’功能。请按下方说明打开设置。”）
> * `"1. Tap 'OPEN SETTINGS' below."`（“1. 点击下方‘打开设置’。”）
> * `"2. On the opened screen, find %1$s."`（“2. 在打开的页面中找到 %1$s。”）
> * `"3. Enable the switch next to it."`（“3. 打开它右侧的开关。”）
> * `"Waiting for accessibility…"`（“正在等待无障碍…”）
> * `"If you see an error about a hidden request — close floating windows, side panels, and stop screen recording, then try again."`（“如果你看到关于‘隐藏请求’的错误——请关闭悬浮窗、侧栏并停止屏幕录制，然后重试。”）
>
> **【原文转述话术（`RedHook` 诱导开启无障碍说辞）】**
> * 恶意应用通过分步操作指引诱骗用户开启无障碍服务，将其伪装为启用应用完整功能的必需步骤；在旧案国内事件中，亦伴随弹出「已通过国家相关部门认证」提示引导在应用信息页点击「允许受限制的设置」完成解锁。

#### 阶段 3：5 秒「借桥拆桥」自动开启无线调试 ADB、本地回环配对 Shizuku 并主动关闭无障碍

* **行为序列与强迫交互**：
  1. **全屏黑屏遮罩掩护后台自动化操作**：一旦短暂获得无障碍权限，样本族 A 与 `RedHook` 立即在屏幕最上层投射全屏遮罩（如提示系统同步中请勿触碰屏幕；`RedHook` 服务端通过命令 `10043` 下发黑屏遮罩或 `10052/10053` 下发系统更新/升级覆盖层），稳住受害者不触碰屏幕。
  2. **5 秒内自动连点激活无线调试并抓取 6 位配对码**：恶意代码利用无障碍手势模拟在数秒内自动执行系统设置序列（`RedHook` 代码中还预置了 Google、华为、魅族、OPPO、三星、vivo、小米 7 个品牌的专属 ROM 手势路径）：
     * 连续点击系统版本号 **7 次**开启「开发者选项」；
     * 跳转「开发者选项 → 无线调试（Wireless Debugging）」并打开总开关；
     * 点击「使用配对码配对设备（Pair device with pairing code）」，通过无障碍节点读取弹窗中的 **6 位配对码与动态端口**。
  3. **本地 `127.0.0.1` 回环配对启动 `Shizuku`（`uid 2000`）**：恶意应用驱动内置的本地 ADB 客户端，通过本机回环地址 `127.0.0.1` 连接手机自身的 ADB 守护进程完成加密配对；随后拉起借鉴 `Shizuku` 框架的原生特权服务端 `libmx.so`（以 `shell` 用户 `uid 2000` 运行）并通过 Binder IPC 连接，借此赋予自身 **`WRITE_SECURE_SETTINGS`**、任意 `uid 2000` shell 命令执行、静默安装/卸载应用及底层触摸注入能力。
  4. **主动关闭自身无障碍开关毁迹（错开权限期与交易期）**：无线调试配对成功后，木马立即自动关闭自身无障碍服务权限（如 `RedHook` 命令 `10028`）。至此，银行应用在启动与大额转账时点执行的常规风控扫描全部显示「设备无木马特征、无活跃无障碍服务、无异常通话」，实现风控日志「全绿放行」。
* **真实诱骗原话 / 界面文案**：

> **【样本族 A 黑屏遮罩防触碰欺骗文案】**
> * 遮罩界面显示「系统同步请勿触碰」（使受害者误以为手机处于系统同步或更新状态，掩护后台约 5 秒的无线调试自动配对与后续划款）。
>
> **【本地实样 `9e57476a` 设备管理员与全屏更新进度覆盖层原话（权限阶梯对照）】**
> * `"SYSTEM PROTECTION"` / `"ACTIVATE PROTECTION"`（“系统保护” / “启用保护”）
> * `"To protect diagnostic data and prevent unauthorized access, administrator rights are required."`（“为保护诊断数据并防止未授权访问，需要管理员权限。”）
> * `"Without this permission, the app cannot work"`（“没有此权限，应用无法运行”）
> * `"Unpacking system update…"` / `"Verifying packages…"` / `"Applying system patches…"` / `"Update installed!"`（“正在解包系统更新…” / “正在校验安装包…” / “正在应用系统补丁…” / “更新已安装！”）

#### 阶段 4：无障碍零开启状态下静默控屏划款、RTMP 绕过录屏弹窗与二次追款收割

* **行为序列与强迫交互**：
  1. **原生 `uid 2000` 通道绕过 `MediaProjection` 录屏提示与银行无障碍风控**：
     * 在 `RedHook` 与样本族 A 中，即使无障碍服务已完全关闭，只要无线调试会话保持存活，攻击者即可通过 `uid 2000` shell 权限**直接捕获屏幕像素并经 RTMP 协议实时推流**（彻底绕过 Android `MediaProjection` API 的系统录屏确认弹窗），同时在黑屏遮罩下通过 ADB 底层注入点击、滑动与文本输入指令，结合截获的短信验证码横幅静默操作手机银行完成转账。
     * 重启保活：`RedHook` 注册 `BOOT_COMPLETED` 广播接收器，重启后自动通过 `Settings.Global` 重新启用无线调试并重载已存储的 ADB 密钥，在开机数秒内无交互恢复 `uid 2000` 权限，同时叠加 1×1 像素透明 Activity、`MediaSession` 静音音频、双进程 `BIND_AUTO_CREATE` 互拉复活、每 5 分钟闹钟巡检、`oom_score_adj = -1000` 与 `mlock()` 内存锁定防杀。
  2. **合规 RTC 屏幕共享 + 语音指挥 + 站内 34 接口闭环洗钱（样本族 B）**：
     * 零恶意代码的样本族 B 通过游客免注册房间与 VoIP 网络语音（绕过仅监听运营商通话 `TelephonyManager` 的银行风控）实时观看受害人屏幕上的短信验证码横幅，并语音催促受害人亲手刷脸核身、在内置涵盖 **34 个资金接口**（充值、转账、发红包、资金密码）的封闭钱包内直接完成资金归集与清洗。
     * 面对对公业务，黑产甚至演化出引导企业持户人携带 U 盾线下陪同操作以绕过「U 盾在位检测」的变种。
  3. **二次精准追款收割（样本族 B 关联黑产网络）**：受害者在屏幕共享或远程接管遭遇盗刷后，同一黑产网络还会通过私域账号冒充「官方反诈中心追款专员」主动联系受害者，以“冻结涉案账户需缴纳核验金”为由实施二次诈骗收割。
* **真实诱骗原话 / 界面文案**：

> **【黑产私域广告与二次追款伪装身份原话】**
> * 黑产私域协同广告高频出现「需短信回传」（单周期监测出现 127 次）。
> * 样本族 B 关联黑产网络实施二次诈骗时，私域账号冒充「官方反诈中心追款专员」，以「冻结涉案账户需缴纳核验金」为由诱骗受害人再次转账。

---

### 真实样本静态逆向与代码对抗特征

* **`RedHook` 无线调试与 Shizuku 提权及持久化技术细节（Group-IB 2026-07）**：
  * **本地 ADB 回环与 `libmx.so` 提权**：应用内嵌 ADB 客户端经 `127.0.0.1` 连接本机 `adbd`，利用无障碍读取的系统 6 位配对码完成配对后启动 `libmx.so`（`Shizuku` 衍生服务端 `mx_server`，运行于 `uid 2000`），通过 Binder IPC 借用 `shell` 身份执行受保护系统 API、授予 `WRITE_SECURE_SETTINGS` 写入 `Settings.Secure` 并捕获底层触摸事件。
  * **双通道推流与 53 条 C2 指令**：未提权时走 WebSocket（`wss://sktv.3n7wj[.]com/ws/device?menberId=`），获取 `uid 2000` 后并行启用 RTMP 绕过 `MediaProjection` 授权弹窗；支持 `10023`（前置摄像头假人脸核验）、`10028`（关闭无障碍）、`10043`（黑屏遮罩）、`10047`（防卸载）、`10050`（ADB 配置）、`10054`（自授权限清单）及 `99999`（卸载 `mx_server`）等 53 条指令。
  * **七重进程保活栈**：1×1 像素不可见 `Activity` 欺骗前台优先级、`MediaSession` 播放静音音频、`WakeLock` 防休眠、双服务跨进程 `bindService(..., BIND_AUTO_CREATE)` + `onServiceDisconnected()` 互拉死循环 + 5 分钟闹钟巡检、`BOOT_COMPLETED` 自动写 `Settings.Global` 重连 ADB、写入 `/proc/<pid>/oom_score_adj` 为 `-1000`、分配内存调用 `mlock()` 钉住物理页。
* **威胁猎人样本族 B 极端膨胀壳与零木马对抗（`TH-STR-2026-07`）**：
  * **330 MB 膨胀 DEX + 66 MB 畸形清单**：外层 `classes.dex` 填充至 330 MB（真实加载器仅 16 KB），`AndroidManifest.xml` 填充大量 Unicode 零宽字符至 66 MB，突破云查杀大小上限；运行时脱壳释放 51 个载荷（6 个 DEX 共 73 MB、29 个 `.so` 库、45 MB 资源包），并仅编译 `arm64-v8a` ABI 阻断 x86 云沙箱。
  * **7 类环境检测**：启动时校验 Root、Xposed、Frida、模拟器、代理、VPN 与调试状态，命中即静默退出；业务层（Flutter/Dart）暴露 145 个接口（含 34 个资金接口）与 20+ 原生桥接通道，完全不含传统注入或无障碍窃密代码。
* **本地实样 `MinecraftUpdate-A11y-2026`（`9e57476abdac...`）静态逆向特征**：
  * **诱饵 DEX 与加密载荷分离**：标准 `classes.dex` 仅 11,344 字节（5 个类），`TalavovuFactory58e8#instantiateProvider` 返回 `NoOpProvider`；实际载荷藏于高熵加密文件 `assets/bglwnb/{iypitkpj.db,mmsvczyt.db,pmnprcvk.bin}`，由 `libldpnddb.so` 加载，控制信道由内置 Rust `ring 0.17.14` 与 `curve25519-dalek` 的 `libreality_transport.so` 加密。
  * **伪造辅助工具与跨脚本同形字**：`res/xml/acc_service.xml` 强行声明 `android:isAccessibilityTool="true"`、`typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"` 与 `flagRequestFilterKeyEvents`，并将 `android:label` 与 `android:description` 均指向混合西里尔/拉丁同形字的 `@string/app_name`（`Oбнoвлeниe Мinеcraft...`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [安全内参·启明星辰 ADLab：移动金融木马新型对抗技术剖析 (2026-01)](https://www.secrss.com/articles/87289)
  * [Group-IB: RedHook Android Banking RAT Upgraded with Shizuku & Multi-Vendor Bypass (2026-07)](https://www.group-ib.com/blog/redhook-android-rat-upgraded)
  * [安全内参：工信部反诈专班通报涉诈远控与通联软件名单 (2026-10)](https://www.secrss.com/articles/94947)
  * [威胁猎人 ThreatHunter：零木马特征屏幕共享与无障碍 5 秒开启 ADB 接管手机银行研究报告 TH-STR-2026-07 (2026)](https://www.threathunter.cn/research/zero-malware-mobile-banking-screen-sharing-adb-takeover)
* **真实下载样本**：
  * **同形字更新伪装与「隐藏请求」拆盾实样（`MinecraftUpdate-A11y-2026`，`com.vuji.luzudomi`）**
    * [MalwareBazaar: 9e57476abdac74d0](https://bazaar.abuse.ch/sample/9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a/) | APK SHA-256：`9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MinecraftUpdate-A11y-2026_9e57476abdac74d0.apk`
