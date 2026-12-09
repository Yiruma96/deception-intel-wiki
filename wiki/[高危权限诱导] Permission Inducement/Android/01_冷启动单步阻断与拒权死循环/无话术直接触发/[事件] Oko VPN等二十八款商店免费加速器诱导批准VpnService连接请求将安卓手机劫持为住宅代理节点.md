# [事件] Oko VPN等二十八款商店免费加速器诱导批准VpnService连接请求将安卓手机劫持为住宅代理节点

* **攻击类型**：移动应用供应链投毒与高危权限诱导（伪装免费 VPN 及桌面/工具应用，静默加载原生代理库并滥用后台保活机制将用户终端劫持为住宅代理出口节点）
* **活跃时间与地区**：2023 年 3 月至 2024 年 7 月（仍在第三方商店余波扩散） · 全球范围 · Google Play 累计查获并下架 **28 款**涉事应用（其中 Malwarebytes 统计 **17 款**为免费 VPN，Kaspersky 列出 **18 款**免费 VPN，其余为键盘、桌面启动器与工具应用；`Run VPN` 单款下载量达 **100K+**，`Oko VPN` 达 **10K+**）；第三方 APK 仓库另检出**数百款**集成 `LumiApps` SDK 的改版应用（mods）；关联住宅代理平台 `Asocks` 代理列表返回逾 **150,000** 组 IP/端口记录（HUMAN 归并核心入口约 **170 个**独立 IP）。（注：Kaspersky 同步对比提及 2024 年 5 月被 FBI 捣毁的另一同类免费 VPN 代理僵尸网络 `911 S5` / `CloudRouter`，覆盖 190 余国约 1,900 万独立 IP、非法获利 9,900 万美元，以佐证“免费 VPN 变现为代理节点”的黑色产业链模式。）
* **涉事软件与样本**：
  * **恶意代理库与变现基础设施**：Golang 原生代理库 `PROXYLIB`（v1 / v2，核心动态库 `libgojni.so`）、伪装变现 SDK `LumiApps`（`app_pro.aar`，官网 `lumiapps[.]io`，配置接口 `api[.]lumiapps[.]io/api/v1/clients`，论坛推广账号 `newxomia`）、住宅代理交易平台 `Asocks`（`asocks[.]com`）、关联历史域名 `bproxy[.]one`、已知 C2 接口与节点示例 `api.yellowflashvpn.com/api/v1/register`、`nsignal[.]net`（TCP 端口 `1334`）。
  * **Google Play 下架的 28 款涉事应用包名及已知商店信息**：
    * **VPN 类（18 款）**：`Oko VPN`（`com.okovpn.app`，开发者 `Ezzaria STM`，网站 `https://bc6d81b92.app-ads-txt.com/app-ads.txt`，邮箱 `yejakob@outlook.com`，隐私政策 `https://elosnocyalpmobile.wordpress.com/vpn-policy/`）、`Run VPN`（`run.vpn`，开发者 `Worldwide Adartis LLP`）、`Lite VPN`（`app.litevpn.android`）、`Byte Blade VPN`（`com.bytebladevpn`）、`BlazeStride`（`com.blazestride`）、`FastFly VPN`（`com.fastflyvpn`）、`FastFox VPN`（`com.fastfoxvpn`）、`FastLine VPN`（`com.fastlinevpn.android`）、`Quick Flow VPN`（`com.quickflowvpn`）、`Sample VPN`（`com.samplevpn`）、`Secure Thunder`（`com.securethunder`）、`ShineSecure VPN`（`com.shinesecure`）、`SpeedSurf`（`com.speedsurf`）、`SwiftShield VPN`（`com.swiftshield.android`）、`TurboTrack VPN`（`com.turbotrackvpn`）、`TurboTunnel VPN`（`com.turbotunnelvpn`）、`YellowFlash VPN`（`com.yellowflashvpn`）、`VPN Ultra`（`io.vpnultra`）。
    * **桌面、键盘及工具类（10 款）**：`com.anims.keyboard`、`com.captaindroid.android12.launcher`、`com.captaindroid.android13.launcher`、`com.captaindroid.android14.launcher`、`com.captaindroid.feeds`、`com.captaindroid.free.old.classic.movies`、`com.captaindroid.phone.comparison`、`com.funnychar.ginganimation`、`com.limo.edges`、`com.phone_app.launcher`。
  * **核心高危权限**：`FOREGROUND_SERVICE`、接收 `BOOT_COMPLETED` 广播以实现开机自启与后台常驻；结合 VPN 类应用自身的网络连接与状态栏持续通知运行（样本哈希：原始公开报告未披露具体 APK SHA-256/MD5 哈希）。

---

### 攻击链路完整还原

#### 阶段 1：商店伪装上架与黑产 SDK 生态招募

* **行为序列与强迫交互**：
  1. 攻击者将集成 `PROXYLIB v1` 的 `Oko VPN`、`Run VPN` 等 28 款应用上架 Google Play 官方商店，主体伪装成“免费、高速、无广告、一键连接”的 VPN 工具，并辅以键盘、桌面启动器与影视资讯应用扩大覆盖面（`Oko VPN` 的 iOS 版本经核查不含恶意代码，仅 Android 版内嵌 `PROXYLIB`）。
  2. 2023 年 3 月 `Oko VPN` 被发现并下架后，黑产团队自 2023 年 5 月起在 Blackhat Forums、Facebook 及 X 等渠道推广升级版 `LumiApps` 变现平台（`lumiapps[.]io`），宣称开发者无需展示广告即可按设备转发流量获得 PayPal 或加密货币分成，同时提供“免源码在线封装”工具——任何人上传第三方 APK 即可自动打包注入 `PROXYLIB v2` 并在 APKPure 等非官方商店分发改版应用（mods）。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店页面与应用宣传图话术（Oko VPN / Run VPN）】**
> * Oko VPN 宣传图：`"One-click connection"`（一键连接）、`"Free unlimited VPN"`（免费无限量 VPN）、`"Locations over the world"`（全球多地节点）、`"High speed"`（高速连接）。
> * Run VPN 宣传图：`"Use the internet safely with the RUN VPN app"`（使用 RUN VPN 应用安全上网）、`"Connect with just one click, without starting the app"`（无需打开应用即可一键连接）、`"Complete anonymity and no speed limits with RUN VPN"`（使用 RUN VPN 享受完全匿名与无限速体验）、`"There is no advertising. Just connect and use a secure internet"`（无任何广告，即连即用安全网络）。

> **【原文转述话术（LumiApps 面向开发者的合法化招募话术）】**
> * `lumiapps[.]io` 将自身定位为“替代应用内广告的流量变现 SDK”，声称会根据经由用户设备路由的流量规模向开发者支付现金报酬，并在文档中展示所谓“征求用户代理服务同意”的示例弹窗界面以营造合规假象。

![阶段 1 实景（报告原图）：Oko VPN 与 Run VPN 在 Google Play 下架前的商店详情页与宣传卖点截图](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-7774abfc9a_d0ef27e6.png)

#### 阶段 2：诱导安装与知情同意机制的刻意剥离

* **行为序列与强迫交互**：
  1. 受害者在 Google Play 搜索免费 VPN 或在第三方仓库下载热门应用改版（mods），因“免费不限速、无广告、一键开启隐私保护”的宣传点击安装并启动连接功能。
  2. 尽管 `LumiApps` 官方接入文档示例工程 `MainActivity` 中包含用于向终端用户展示代理条款告知的 `showTermsDialog` 方法，但 HUMAN Satori 团队在野外捕获的恶意应用及使用其“免源码自动打包服务”生成的测试 APK 中，均未发现该知情同意类——自动注入流程直接跳过告知界面，仅植入后门代码，使受害者在毫不知情的情况下完成代理节点注册。
* **真实诱骗原话 / 界面文案**：原文未披露野外实样中存在终端用户知情告知弹窗（相关告知代码在实发包中被刻意省略）；Run VPN 商店截图所示运行状态通知栏文案为 `"Run VPN - VPN Connected to Berlin..."`（Run VPN - VPN 已连接至柏林……）。

#### 阶段 3：后台静默保活与住宅代理通道注册

* **行为序列与强迫交互**：
  1. 应用启动后，由组件 `AppProWorker` 触发首次运行逻辑，并由广播接收器 `AppProReceiver` 监听 `BOOT_COMPLETED` 实现重启自启，结合 `FOREGROUND_SERVICE` 权限维持进程长期存活。
  2. 在 `PROXYLIB v1` 中，应用访问如 `api.yellowflashvpn.com/api/v1/register` 等注册接口获取 C2 信息；在 `PROXYLIB v2`（`LumiApps`）中，则由 `AppProService` 请求 `api[.]lumiapps[.]io/api/v1/clients` 下的 `app-sdk-reg` 或 `app-sdk-poll` 接口，将返回的 C2 域名自 JSON 键 `"signaling"` 提取并持久化至本地 `SharedPreferences`。
  3. 应用随即加载 Golang 编译的原生动态库 `libgojni.so`，调用 `proxylib.Proxylib.startServer`（传入 C2 地址如 `nsignal[.]net`），在 TCP `1334` 端口建立双向套接字连接；客户端每 10 秒通过 `client.NewServer` 维护连接，并持续执行基于 `"ping pong"` 消息的心跳保活（`client.handlePing`），确认在线后开始接收转发指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端文字交互（全程在后台服务与原生库中静默完成）。

#### 阶段 4：住宅 IP 流量劫持与黑产商业变现

* **行为序列与强迫交互**：
  1. 攻击者通过关联住宅代理销售平台 `Asocks`（`asocks[.]com`）向付费黑产客户按国家/城市节点出售访问权限（注册 `LumiApps` 的确认邮件头包含历史关联域名 `bproxy[.]one`，后者存档页面曾指向无样式版 `Asocks` 站点，证实两者为同一幕后团伙关联运营）。
  2. 黑产买家发起的恶意流量通过 `Asocks` 入口节点路由至受害者的 Android 手机，经由 `libgojni.so` 转发至外部目标（涵盖视频流媒体平台、社交网站、电商与邮箱服务等），用于实施大规模程序化广告欺诈、撞库（credential stuffing）、密码喷洒、账号接管（ATO）及恶意爬虫。
  3. 受害设备不仅持续消耗自身网络带宽与电量（表现为网速明显变慢），还因出口 IP 被大量关联恶意请求而遭第三方网站与服务封禁。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增前端诱骗文案。

---


![阶段 4 实景（报告原图）：同类先例 911 S5 商业代理平台面向犯罪客户的住宅代理套餐价目表](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-7774abfc9a_cc074a34.png)

![阶段 4 实景（报告原图）：911 S5 关联免费 VPN 站点 paladinvpn.com 被 FBI 联合执法查封通告页](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-7774abfc9a_ed57041f.png)

### 真实样本静态逆向与代码对抗特征

* **关键模块与静态/架构特征（依据 HUMAN Satori 逆向分析摘要）**：
  * **Android 组件与持久化架构**：`LumiApps` SDK（`app_pro.aar`）向宿主工程注入三个核心类：`AppProWorker`（首次启动调度）、`AppProReceiver`（监听 `BOOT_COMPLETED` 维持重启持久化）与 `AppProService`（负责向控制端拉取信令配置并加载原生载荷），配合 `FOREGROUND_SERVICE` 权限规避系统后台查杀。
  * **原生库与通信协议机制**：核心代理逻辑封装于 Golang 编译的 `libgojni.so`，Java 层通过 `proxylib.Proxylib.startServer(c2Url)` 将 C2 地址传入原生层；原生层 `client.StartServer` 与控制端（如 `nsignal[.]net:1334`）建立双向代理隧道，`client.handlePing` 维持 `"ping pong"` 心跳后由 HTTP 请求处理模块中继外部第三方流量。
  * **合规掩护与实发包反差对抗**：SDK 示例文档虽构造了包含 `showTermsDialog` 的 `MainActivity` 用于对外声称“取得用户授权”，但在线自动打包工具会剥离该告知组件，确保普通用户或第三方改版应用（mods）安装者在无任何知情提示的前提下静默入网。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Free VPN apps turn Android phones into criminal proxies - Malwarebytes](https://www.malwarebytes.com/blog/news/2024/04/free-vpn-apps-turn-android-phones-into-criminal-proxies)
  * [How using free VPNs could land you in a botnet - Kaspersky](https://www.kaspersky.com/blog/what-is-wrong-with-free-vpn-services/51721)
  * [Satori Threat Intelligence Alert: PROXYLIB and LumiApps Transform Mobile Devices into Proxy Nodes - HUMAN Security](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-alert-proxylib-and-lumiapps-transform-mobile-devices-into-proxy-nodes)
