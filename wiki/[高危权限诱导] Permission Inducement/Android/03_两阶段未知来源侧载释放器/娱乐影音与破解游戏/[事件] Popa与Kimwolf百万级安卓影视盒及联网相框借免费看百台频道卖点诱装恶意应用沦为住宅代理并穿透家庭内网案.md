# [事件] Popa与Kimwolf百万级安卓影视盒及联网相框借免费看百台频道卖点诱装恶意应用沦为住宅代理并穿透家庭内网案

* **攻击类型**：高危权限诱导与隐蔽代理劫持（非认证硬件预植/盗版流媒体应用静默注册住宅代理 / 绕过 RFC-1918 私网限制穿透家庭局域网 / 商业代理变现与 DDoS）
* **活跃时间与地区**：Popa 持续活跃约 4 年（2025 年 7 月关联的 Badbox 2.0 遭打击后迅速更换域名，2026 年 5–6 月由 Qurium、Synthient、Spur 与 KrebsOnSecurity 联合披露）；Kimwolf 于 2025 年 10 月 24 日首获样本，2025 年 12 月至 2026 年 1 月由奇安信 XLab、Synthient 与 SANS 披露 · 波及全球 222 个国家和地区（Kimwolf 头部区域为巴西 14.63%、印度 12.71%、美国 9.58%、阿根廷 7.19%） · Popa 日活独立 IP 约 150 万–250 万个（Qurium 观测到单次抓取波及逾 140 万 IP）；Kimwolf 累计观测逾 366 万个感染 IP、单日峰值 1,829,977 个（保守估计感染逾 180 万–200 万台终端），C2 域名热度一度超越 Google 登顶 Cloudflare 全球第一，96.5% 指令为代理转发，并曾于 2025 年 11 月 19–22 日三天内下发 17 亿条 DDoS 指令、峰值攻击能力逼近 30 Tbps；同期 Spur 实测 LG webOS 与 Samsung Tizen 商店中分别有逾 42% 和逾 25% 的应用内嵌住宅代理 SDK，Infoblox 监测到 65% 的企业客户存在住宅代理域名查询（2025 年月均逾 5,000 亿次）。
* **涉事软件与样本**：
  * **Popa 生态**：关联 `Vo1d` 僵尸网络与 `Badbox 2.0`，波及 X96 Mini、X96Q、X98K、Transpeed、TV98、Q8 等白牌电视盒/电视棒，以及 `CRICFy`、`DooFlix`、`Sprozfy`、`RTS Tv`、`Flixoid`、`CyberFlix`、`Rapid Streamz`、`TvMob`、`HD/OceanStreams`、`RoboVPN` 等盗版流媒体或免费工具应用；核心控制域名含 `gmslb[.]net`、`safernetwork[.]io`、`tera-home[.]com`、`ninjatech[.]io`（研究机构 Synthient 与 Qurium 指出其出向代理流量流向以色列上市公司 Alarum Technologies 旗下住宅代理商 NetNut；相关方对“僵尸网络”定性及当前控制权予以否认）。
  * **Kimwolf 生态**：与 `Aisuru` 僵尸网络同源（共享签名证书 SHA-1 `182256bca46a5c02def26550a154561ec5b2b983` 及下载服务器 `93.95.112.59`）；波及 SuperBOX、TV BOX、HiDPTAndroid、P200、X96Q、SmartTV、MX10 及联网数码相框等非认证 Android 设备；代表性载荷包名 `com.n2.systemservice0644` / `063`，附带 Rust 代理客户端与变现组件 ByteConnect SDK；代表性 C2 域名含 `14emeliaterracewestroxburyma02132[.]su`、`rtrdedge1.samsungcdn[.]cloud` 及以太坊域名 `pawsatyou[.]eth`；代表性样本 MD5 为 `b688c22aabcd83138bba4afb9b3ef4fc`（APK 加载器）与 `3e1377869bd6e80e005b71b9e991c060`（ARM ELF 载荷）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“免费畅看数百付费频道”诱购白牌硬件或安装盗版应用

* **行为序列与强迫交互**：
  1. 供应链与电商渠道大量兜售非认证白牌 Android 电视盒（如 X96、TV98、SuperBOX 等）及联网数码相框，以“一次性低价买断、永久免订阅费观看数百个付费流媒体频道”为核心卖点吸引家庭用户购买。
  2. 部分设备出厂固件即预植代理后门，另一些则引导用户侧载 `CRICFy`、`DooFlix`、`CyberFlix` 等盗版影视或免费 VPN/工具应用；在正规智能电视商店（LG webOS、Samsung Tizen）中，亦有大批免费游戏与小工具静默捆绑住宅代理 SDK，且仅在遥控器难以翻阅的隐私条款小字中含糊披露，Synthient 分析的 20 余家 Popa 发行方均未请求用户授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 白牌流媒体电视盒在主流电商平台统一宣传“只需一次性预付费用，即可免费观看数百个付费订阅视频频道”，以此诱导消费者购置并接入家庭宽带。
> * 捆绑于智能电视免费游戏与工具中的代理组件，仅在难以通过电视遥控器滚动阅读的冗长条款小字中声明“将使用用户网络连接下载数据并可随时退出”，未向家庭成员明示其宽带将被对外售卖。

![阶段 1 实景（报告原图）：涉事白牌 Android 电视盒与电视棒代表机型（含 X96 Mini、X96Q、X98K、Transpeed、TV98 与 Q8），购入联网后即被纳入商业住宅代理池](../../../../assets/report_screenshots/p1_perm/krebsonsecurity-com-ff72ef348f_5f352554.png)

#### 阶段 2：开机自启与无感静默驻留

* **行为序列与强迫交互**：
  1. 设备接入家庭 Wi-Fi（甚至访客携带已感染移动设备连入家庭无线网）后，预装或侧载的恶意 APK 借开机广播接收器自启，从应用资源中释放原生二进制载荷并尝试以特权上下文持久运行，进程名伪装为 `netd_services` 或 `tv_helper`。
  2. 载荷在用户毫不知情下与控制端建立长连接加密通道（Kimwolf 后台以 `"Welcome to Android Support Center"` 伪装设备管理入口），并将设备静默注册为住宅代理出口节点，同时捆绑 ByteConnect 等商业变现 SDK 进一步榨取带宽收益。
* **真实诱骗原话 / 界面文案**：

> **【Kimwolf 后端伪装提示原话】**
> * "Welcome to Android Support Center"（欢迎来到安卓支持中心）
>
> **【原文转述话术】**
> * 配套商业变现组件 ByteConnect SDK 对外宣称其“轻量、安全、易于集成、无广告且不挖矿，不影响性能，用户甚至察觉不到其存在”。

#### 阶段 3：住宅代理流量对外转售、AI 爬虫滥用与超大规模 DDoS

* **行为序列与强迫交互**：
  1. 受害者的家庭宽带公网 IP 被批量注入商业住宅代理网络（如 Synthient 观测到 Popa 节点以 `pool_id: flixview_gms` 转发 NetNut 出口流量，下游代理商与转售商进一步白标分发，甚至无需严格 KYC 即可用加密货币低价购入）。
  2. 外部买家借受害者住宅 IP 规避数据中心风控，大规模实施 AI 训练数据抓取（导致学术库与非营利站点瘫痪）、账号撞库接管、广告欺诈及 DNS 劫持；Kimwolf 节点中 96.5% 的指令用于代理中继，余下则用于发动逼近 30 Tbps 级别的 DDoS 攻击（2025 年 11 月 19–22 日三天喷射 17 亿条攻击指令），按 ByteConnect 计费公式测算，180 万规模仅靠单一 SDK 月收益即可达 88,200 美元。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Synthient 捕获的 Popa 节点出向代理遥测日志，显示经由 `star-layer.com:6000` 转发 `flixview_gms` 池与 NetNut 出口代理流量](../../../../assets/report_screenshots/p1_perm/krebsonsecurity-com-ff72ef348f_6a5358e7.png)

#### 阶段 4：绕过 RFC-1918 私网限制反向穿透家庭路由器与内网

* **行为序列与强迫交互**：
  1. 常规住宅代理网络通常会拦截指向 `RFC-1918` 私有局域网段（如家庭路由器后的内网主机）的转发请求；但 Kimwolf 与相关代理滥用链专门绕过了这一私网访问限制。
  2. 外部攻击者得以借助受控电视盒或代理节点建立的反向隧道，直接穿透家用 NAT 路由器与防火墙，向上游扫描并感染同一家庭或企业局域网内的其他 Android 终端与暴露调试接口（ADB）的联网设备（IPIDEA 与 Oxylabs 在研究团队 2025 年 12 月披露后修补了相关私网穿透缺陷）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **抗封禁通信与以太坊区块链 C2（EtherHiding）**：Kimwolf 采用 NDK 编译的 ARM 架构 ELF 载荷（经 UPX 加壳），利用栈异或（Stack XOR）混淆敏感配置，通过 DNS-over-TLS（DoT）向公共 DNS 加密查询并结合异或解码还原真实 C2 地址；其通信层基于 TLS 与 wolfSSL 椭圆曲线数字签名实施双向身份校验以防止僵尸网络被第三方劫持。在 2025 年 12 月连续遭遇三次域名封禁后，攻击者引入以太坊域名服务（ENS，`pawsatyou[.]eth`）将加密 C2 配置隐藏于链上文本记录中实现去中心化抗打击更新，并附带挑衅文案 `"we have 100s of servers keep trying LOL!"`。
* **商业变现 SDK 灰产化与跨平台扩散**：Popa 关联域名 `ninjatech[.]io` 早期即以面向 Android 应用的商业变现 SDK 形态出现，体现出“商业带宽变现 SDK—盗版流媒体应用—非认证白牌硬件—住宅代理转售池”的灰产闭环；防御侧需在家庭与企业网关层对非认证 AOSP 设备实施访客网/VLAN 隔离，阻断异常住宅代理域名解析，并严控针对内网 `RFC-1918` 地址段的异常横向探测与暴露 ADB 端口。

![归因溯源实景（报告原图）：F6S 平台记录的 `ninjatech.io` 移动变现 SDK 档案页面，揭示商业带宽变现组件与住宅代理生态的历史渊源](../../../../assets/report_screenshots/p1_perm/krebsonsecurity-com-ff72ef348f_7be51d4b.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Popa Botnet on Millions of Android TV Boxes Linked to Commercial Residential Proxy Infrastructure - Krebs on Security](https://krebsonsecurity.com/2026/06/popa-botnet-linked-to-publicly-traded-israeli-firm)
  * [Kimwolf Exposed: Massive Android Botnet with 1.8 Million Infected Devices & EtherHiding C2 - QiAnXin XLab](https://blog.xlab.qianxin.com/kimwolf-botnet-en)
  * [SANS NewsBites: Kimwolf Residential Proxy Botnet Circumventing RFC-1918 Private Network Restrictions](https://www.sans.org/newsletters/newsbites/xxviii-01)
