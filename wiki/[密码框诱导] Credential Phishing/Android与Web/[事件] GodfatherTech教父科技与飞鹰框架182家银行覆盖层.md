# [事件] Godfather Tech（教父科技）与飞鹰（Flying Eagle）框架 182 家银行覆盖层与 AI 选靶攻击

* **攻击类型**：Android 银行木马与远控窃密（动态 WebView/HTML 覆盖层 + 伪造支付 PIN 键盘 + 锁屏 PIN/手势捕获 + 人脸活体录像 + 相册 OCR + 大模型余额估测与黑屏远控）
* **活跃时间与地区**：2025 年 7 月至 2026 年 11 月（源码最早溯源至 2025 年 7 月 `飞鹰` 文件；`章鱼出海` 集中于 2025-12 至 2026-03；`星河 V6` 2026-08-31；`Fisher` 2026-09-28；`雄鹰 2.0` 2026-10；CloudSEK 于 2026-11-27 披露；CVERC 于 2026-09 报告披露其针对我国境内用户活跃） · 全球 56 个国家与地区（含中国大陆及港澳台、印度、葡萄牙、美国、欧洲多国等） · **定量指标**：覆盖 **182 家银行** 与 **38 个加密货币交易所/钱包及支付平台**（含支付宝 Alipay、微信支付 WeChatPay）；内置 **14 家支付服务商** 的仿冒支付 PIN 键盘；包含 **102 套** 下载诱导网页模板（复制自 `esou[.]bond` 编号 1–102 子域）；暴露服务器累计 **149,000+** 文件（其中 **11,856 个** 与 Android RAT 相关）、**33 个 APK**、**47 个 PHP 后端接口**；卖方 Telegram 频道留存 **1,443 条** 贴文（2025-09-03 至 2026-11-09），订阅人数由 2026 年 10 月底 **998 人** 升至 11 月 **1,037 人**，关联 TON 钱包余额 **3.79 GRAM（约 4.49 美元）**。
* **涉事软件与样本**：
  * **黑产运营与分支体系**：中文 Telegram 黑产卖家 `教父科技 / Godfather Tech`（注：与传统知名 Android 银行木马 `Godfather` 并非同一实体，但共享同名品牌并在野存在同类 `GodFather` 实样）及其商业化打包售卖的同源 `飞鹰 (Flying Eagle)` 代码家族（CVERC 研判为 `SpyNote` 变种），衍生品牌包括 `飞鹰 (Flying Eagle)`、`章鱼出海 (Octopus Goes Overseas)`、`星河 V6 (Galaxy V6)`、`Fisher`、`PandaV7`、`雄鹰 2.0 (Mighty Eagle 2.0)`，以及同行竞品/克隆面板 `中国龙 C2 (China Dragon C2)`、`墨影 v2 (Ink Shadow v2 / REF Device Suite)`。
  * **伪装应用与诱饵平台**：仿冒 `Chrome`、`Google Play`、`中国银联 (UnionPay)`、`TradingView`、色情/交友/流媒体/博彩站点、公检法服务、教育培训类与金融类应用；木马化重打包正版应用 `PicsArt`（`migrator_full.apk`）；远控测试实例 `SysService`；本地在野实样伪装土耳其语音乐播放器 `Mar Müzik`（劫持开源短信项目包名 `com.simplemobiletools.smsmessenger`）。
  * **包名与签名证书**：`com.node.quick.pure`（`source.apk` v2.0.7，自签 `CN=Test, O=Dev, C=CN`）、`com.tool.move.good`（`kiss_template.apk` v5.8.7，自签开发者证书）、`com.ninja.magic.safe`（`ghost_template.apk` v557.949.821，Android 公开调试密钥 `android@android.com`）、`com.acjvxogy.dfmtdk`（`migrator_full.apk` v1.6.1，自签 `CN=App, O=Company, C=CN`）、`net.mobile.gateway.sn55`（`パルス.apk` / `"Pulse"` v3.9.85，公开调试密钥）、`com.icontrol.protector`（`apkstub base.apk` v3.31.165，自签）、`com.se.lfi.p00`–`p11`（配置壳）、`com.ref.labagent` v1.0（无签名构建产物）、本地实样 `com.simplemobiletools.smsmessenger`（`Obfuscapk` 测试证书 `META-INF/OBFUSCAT.RSA`）。
  * **C2、域名与开发主机**：`ts5025[.]cc`（`wss://ts5025[.]cc/ws/session`）、`s95[.]cn`、`mc.333[.]autos`、`xfxf.liconsinc[.]top`、`admins.xiongmaodaxia[.]top`、`beta666888[.]cc`、`esou[.]bond`（1–102 号子域）、`alidown3[.]com`、`zj410wtg7.apkdown1[.]lol`、`www.yaxin000[.]com`、`*.blf[.]cc`；竞品主机 `a2.xlopz[.]cn` / `103.43.11[.]143`；暴露开发镜像主机 `14.128.50[.]149`、`14.128.50[.]253`。
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MEDIA_PROJECTION`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`WRITE_SECURE_SETTINGS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 及通知监听权限（`NotificationListener`）。
  * **核心样本 SHA-256**：
    * 本地实样（`GodFather_6e0d01c4c547d235.apk`）：`6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3`（[样本总库路径](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_6e0d01c4c547d235.apk)）
    * CloudSEK 披露构建包与模板：`f55c4621bf09b497b71beb55da8fa16ed1a7c8b5f60b2274f9289f4de4166ffe`（`source.apk`）、`749a7ad0e6135b08ec594a1b909563e850b443bf6a20c3f890b6296bbb77b7ca`（`kiss_template.apk`）、`b5c1612bb553597105ad39c2bdb8f29daf94563c54889731cd0b6ee2aff05a13`（`ghost_template.apk`）、`fd813ab6570c596784b460e8d4006041b0480df29aef6b331c75d47f73d6b4d2`（`migrator_full.apk`）、`136752b4546400eae540bb594173fe1b71938cc607f5ec5e454c510512b7617b`（`migrator.apk`）、`6395097d1684d2e738b7356c7c8f444faccf2252643dc1037525c13897c49a3c`（`com.se.lfi.p01.apk`）、`4a41cbd3afee7bf08f3538f606f454035f04424a1f6174a26bcc47daf75416f0`（`com.se.lfi.p11.apk`）、`93015d97897b2eb2be35c5b9c787515a0531aacaf4f2da3987272dbcdfe689b3`（`apkstub.zip`）、`ac07c0ad02590d74f101072fe7d2ab6625ebade71b15b8fc882978c13f1c04c2`（`apkstubg.zip`）、`b5dd0095e1dd5cf2f770139d9057b037b20c0c56a53c6a0966735243682811df`（`eagle.js`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官网与色情/工具诱饵落地页诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者使用生成器（`api/build-apk.php` / `private/ApkBuilder.php`）自定义应用名称、图标、包名、C2 地址并签名，或借助 `migrator_full.apk` 对正版工具（如 `PicsArt`）进行重打包，同时部署源自 `esou[.]bond`（1–102 号子域）的 **102 套高仿下载落地页模板**。
  2. 落地页伪装为 `Chrome`、`Google Play`、`中国银联 (UnionPay)`、`TradingView`、成人/交友/流媒体/博彩应用、音乐播放器（如 `Mar Müzik`）或针对国内用户的公检法服务、教育培训与金融类 App，引导受害者从 `alidown3[.]com`、`zj410wtg7.apkdown1[.]lol`、`*.blf[.]cc` 等外部域名直接下载 APK 或两阶段释放器（如 `ghost_template.apk` / `パルス.apk`）。
  3. 下载页面顶部或横幅主动提示访客无视系统与安全软件的风险拦截提示，并明确要求**切换至飞行模式或断网状态下完成安装**，以规避云端安装包信誉校验与安装拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 伪装下载页安装阻断绕过提示】**
> * 下载页横幅指导访客忽略系统弹出的安全风险警告，并在安装过程中开启飞行模式、断开网络连接（CloudSEK Figure 1 原文转述：`tells users to ignore security warnings and disconnect from the network during installation`）。

#### 阶段 2：端内保活引导与多维度高危权限收割

* **行为序列与强迫交互**：
  1. 受害者安装并首次打开应用后（如 `PandaV7` 伪装端或本地实样 `Mar Müzik`），木马立即向控制面板注册上线（上报网络制式如 5G、电量百分比、锁屏类型与无障碍开启状态），并优先索取自身存活权限。
  2. 应用内嵌**分品牌分步骤引导图（Step-by-step guide images）**，覆盖 **小米、华为、荣耀、OPPO、vivo、三星、传音（Tecno、Infinix、itel）** 等主流厂商系统，手把手指引受害者进入「电池用量 / 应用启动管理」，手动关闭电池优化并开启「允许后台活动」与「自启动」。
  3. 木马随后连续弹出授权引导，诱导受害者依次授予 **Android 无障碍服务（Accessibility Service）**、**设备管理器（Device Admin）**、**通知监听（Notification Listener）**、**短信读取/接收（READ/RECEIVE_SMS）**、**录屏权限（MediaProjection）** 以及摄像头、麦克风与悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 厂商电池与自启动保活引导】**
> * 负载资源包内置图文教程，指导受害者打开应用的电池设置页面，开启允许后台运行与自启动开关（CloudSEK 原文转述：`Step-by-step images shipped inside the payload resources walk the victim through opening the app's battery settings and switching on background activity and auto-launch`）。

#### 阶段 3：目标应用探测、动态覆盖层窃密与人脸活体录制

* **行为序列与强迫交互**：
  1. 木马通过 `QUERY_ALL_PACKAGES` 枚举手机已安装应用清单并回传面板，服务端据此与内置的 **182 家银行（覆盖 56 国/地区）** 及 **38 个加密货币交易所/钱包与支付平台（含支付宝、微信支付）** 目录进行比对并下发预置覆盖策略；操作员也可随时向在线设备即时推送指定假页面。
  2. 一旦受害者在前台打开目录中的目标银行或加密钱包 App，木马不修改原版应用代码，而是利用无障碍窗口监控与覆盖能力，在原应用正上方瞬间压栈绘制高仿 WebView 登录页（`Webjector` 模块），迫使受害者输入账号、登录密码、银行卡号，并继续弹出与目标平台位数规则一致的 **动态验证码（OTP）** 或 **钱包助记词（Seed Phrase）** 核验提示框。
  3. 针对消费支付环节，木马内嵌 **14 家支付服务商品牌（含国内银行及支付工具、印度 PhonePe / Google Pay、葡萄牙多家支付品牌）的仿冒支付 PIN 键盘**（`RecordPayPassword` 模块），在付款/转账环节截取明文支付密码。
  4. 与此同时，木马通过无障碍键盘记录（`LiveKeysStrok`）全程捕捉输入内容，调用 **相册 OCR 扫描模块** 自动检索受害者相册中的银行卡照片与身份证件（提取姓名、身份证号等字段），并在部分高安全银行流程中触发 **活体人脸视频录制（Face-verification capture）**，将录制的受害者面部动作视频回传至面板，用于绕过银行端的人脸识别核验。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 银行与加密钱包覆盖层索密提示】**
> * 覆盖层伪造银行登录界面以及加密货币钱包「安全验证（verification）」弹窗，精准匹配目标钱包预设的助记词单词数量或短信验证码位数，要求受害者输入账户口令、一次性验证码或钱包恢复助记词（CloudSEK Figure 11 原文转述：`a bank sign-in page and a crypto wallet "verification" page asking for seed words`）。

#### 阶段 4：锁屏口令劫持、大模型余额估测与黑屏静默盗刷

* **行为序列与强迫交互**：
  1. 木马禁用设备生物识别解锁，诱导并记录受害者的 **锁屏 PIN 码或手势图案**，使其在控制台面板具备「一键解锁」已锁屏手机的能力。
  2. 后端控制面板接入 **大语言模型（LLM）分析模块（AI Financial Analysis）**，支持配置模型提供商 API 密钥，将拦截窃取到的银行动账与余额短信自动送入大模型，估算受害者名下资产规模并按财富高低排序筛选，帮助攻击者优先锁定时薪/高净值目标。
  3. 攻击者选定目标后，利用 **黑屏控制或假「系统更新」全屏遮罩** 隐藏设备真实画面（控制台提供三种黑屏模式），在受害者以为手机黑屏或正在系统升级时，通过 **逐设备 FRP 反向隧道（minicap 投屏 + 无障碍手势/输入注入）** 实时操控受害者的真实银行 App，配合短信与通知栏截获的 OTP 验证码及先前录制的人脸活体视频完成转账与资金清洗。
* **真实诱骗原话 / 界面文案**：

> **【黑屏遮罩界面文案】**
> * 伪造全屏「系统更新（`"system update"`）」界面或纯黑屏遮罩，以系统升级假象遮挡后台正在发生的远程转账与资金操作。

#### 阶段 5：抗卸载闭环、隐藏图标、设备转卖与自毁擦除

* **行为序列与强迫交互**：
  1. 盗刷前后，攻击者可在控制面板一键下发「隐藏桌面图标」与「防卸载（Anti-uninstall）」开关——每当受害者试图进入系统设置取消设备管理器或关闭无障碍权限时，木马即借助无障碍全局返回操作将其强制拦截跳出。
  2. 整套商业黑产生态支持 **「设备转卖 / 面板迁移（Device transfer）」** 功能，允许代理商将已控肉鸡设备从一个控制面板转移至另一个服务器继续变现。
  3. 资金转移完毕后，操作员点击面板中的 **「拉黑 / 自毁（"pull black" / "destroy"）」** 指令，远程清除本地痕迹并销毁受控端踪迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心类名与功能模块映射（`飞鹰` 源码主干与面板接口）**：
  * 尽管打包后的发售 APK 经加密加壳隐藏了类符号，但在 `ts5025` 面板自身留存的未保护模板 `apkstub base.apk`（`com.icontrol.protector`）及 `apkstub.zip` 中，仍以明文保留了 `飞鹰` 原始核心类名：`RecordPayPassword`（伪造 14 家支付服务商 PIN 键盘）、`LiveKeysStrok`（无障碍键盘记录）、`Webjector`（WebView 覆盖层与页面注入）、`CameraCap`（摄像头/活体视频捕获）。
  * **服务端技术栈与 PHP 端点**：由 `nginx`、`PHP`、`Node.js WebSocket`、`Mosquitto MQTT`、`Redis`、`MySQL` 及 `Python` 自动封禁服务组成，暴露 **47 个 PHP 接口**，关键路径包括：
    * 登录与分销代理：`api/EaodLogin.php`、`api/login_request.php`、`api/login_decision.php`、`api/SubAccount.php`、`private/Eaod57561.php`、`private/check_expired_accounts.php`
    * 设备控制与定制打包：`api/EaodAllDevices.php`、`api/GetPhoneById.php`、`api/UpdatePhoneStatus.php`、`api/Ping.php`、`api/build-apk.php`、`private/ApkBuilder.php`、`private/Eaod91328.php`
  * **C2 与远程通道**：`wss://ts5025[.]cc/ws/session`、`/api/ws/` WebSocket 信道、MQTT 协议及逐设备 FRP 反向隧道（CVERC 亦观测到部分变种使用持久化 TCP 连接与 GZIP 压缩加密隧道）。随构建器捆绑的 Windows 辅助工具 `EaodEnvCheck.exe`（143,872 字节 x64 可执行文件）内含文件收集与回传字符串，疑似对下游买家存在后门回传。
* **加固、反分析与伪装规避手法（CloudSEK 实测 8 类载荷）**：
  * **加壳与 Native 钩子**：打包工具链整合 `apktool`、`smali/baksmali`、`apksigner` 与 `dpt-shell` 加固壳（`dpt-shell.zip`），主载荷 `source.apk`（6 个 DEX，arm64 + arm32）内嵌 `libshadowhook`（Inline Hook 框架）与 `libkeepalive_engine`（保活引擎）。
  * **假权限堆叠噪声（`ghost_template.apk`）**：基于 Flutter（`libapp.so`、`libloader.so`）构建的释放器声明 **77 项权限**，其中绝大多数为随机生成的伪造自定义权限（如 `CAMERA_HANDLER_QBLUAS`），用以掩盖真正的 `REQUEST_INSTALL_PACKAGES` 侧载意图。
  * **高熵载荷与畸形 ZIP 抗解析（`パルス.apk` / `"Pulse"`）**：59 MB 体积中 `assets/nx0M` 占 56.6 MB（香农熵达极限 `8.0 bits/byte`，无文件头），仅申请 6 项权限并把 `targetSdk` 压低至 `28`；同时将资源路径重命名为不可读组合字符，并在 DEX 条目设置**伪造的 ZIP 加密标志位**，导致常规解压工具报错拒绝打开，但 Android 系统仍可正常安装。
  * **固定配置壳（`com.se.lfi.p00`–`p11`）**：共享完全一致的 397 字节极简 DEX，所有定制参数（C2 地址 `beta666888[.]cc`、隐藏图标、`"black"` 反模拟器模式、防卸载开关及华为/三星/小米/OPPO/vivo 分品牌权限脚本）均写入 `assets/config.json`，无需重新编译代码。
* **本地归档实样 `GodFather`（`6e0d01c4`）静态逆向锚点**：
  * **基本信息**：包名 `com.simplemobiletools.smsmessenger`（劫持知名开源短信应用包名），桌面应用名伪装为土耳其语音乐应用 `Mar Müzik`（含 2 个 Launcher 入口），`minSdk=26` / `targetSdk=31`，文件大小 `4,577,162` 字节，由开源混淆工具 `Obfuscapk` 默认测试密钥签发（`META-INF/OBFUSCAT.RSA`；`CN=Obfuscapk, OU=Obfuscapk, O=Obfuscapk, C=IT`）。
  * **静态能力与边界实测**：`AndroidManifest.xml` 实测声明 15 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；DEX 明文命中 `AccessibilityService`、`dispatchGesture`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay` 以及 `bank` / `cvv` / `password` / `login` / `signin` / `credential` 等凭据界面关键词；该样本静态资源层未内置 HTML 覆盖页文件（`html_assets` 为空），其覆盖层内容需依赖运行期下发或远端驱动。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CloudSEK: 182 Banks, 38 Crypto Platforms - Godfather Tech Arsenal (2026-11-27)](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)
  * [The Hacker News: Android Malware Targets 182 Banks With AI (2026-11-30)](https://thehackernews.com/2026/11/android-malware-targets-182-banks-and.html)
  * [CVERC：《网络空间安全态势分析报告(2026)》飞鹰框架剖析 (2026-09-11)](https://www.cverc.org.cn/head/jishubaogao/wlkjaqtsfxbg2026.pdf)
* **真实下载样本**：
  * MalwareBazaar 来源档案：[https://bazaar.abuse.ch/sample/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3/](https://bazaar.abuse.ch/sample/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3/)
  * 完整 SHA-256：`6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_6e0d01c4c547_6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_6e0d01c4c547d235.apk`
