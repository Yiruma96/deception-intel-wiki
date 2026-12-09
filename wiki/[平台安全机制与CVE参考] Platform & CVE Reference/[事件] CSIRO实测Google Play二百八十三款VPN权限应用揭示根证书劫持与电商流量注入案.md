# [事件] CSIRO实测Google Play二百八十三款VPN权限应用揭示根证书劫持与电商流量注入案

* **攻击类型**：Android `BIND_VPN_SERVICE` 高危流量接管权限诱导 + 虚假隐私匿名承诺 + 自签名根证书 TLS 中间人解密 + 网页 JS 注入与电商流量劫持
* **活跃时间与地区**：2015 年 9 月（CSIRO 联合 UC Berkeley 等机构历时 3 周扫描 Google Play 全量 1,488,811 款应用；至 2016 年 8 月 5 日其中 49 款已从商店下架；2016 年 11 月 14–16 日研究成果发表于 ACM IMC 2016；2017 年 8 月 7 日 CDT 就 Hotspot Shield 欺骗性隐私实践向美国联邦贸易委员会 FTC 提交申诉） · 全球（覆盖 Google Play 与 iOS App Store 用户，77% 免费 VPN 与 90% 付费版 VPN 出口服务器设于美国）
* **涉事软件与样本**：
  * **样本总体规模**：从 1,488,811 款应用中提取 283 款声明 VPN 权限的免费下载应用（130 款纯免费应用 + 153 款含应用内订阅的高级版应用），并对其中 150 款开展 5,340 次人工网络实测。
  * **流量劫持与 JS 注入代表应用**：
    * Hotspot Shield Free VPN Proxy（开发者 AnchorFree, Inc.；Android 包名 `hotspotshield.android.vpn`，iOS App ID `id443369807`；注入端点 `box.anchorfree.net/insert/insert.php`；流量跳转端点 `anchorfree.us/rdr.php`、`anchorfree.us/contentdiscovery2`；合作广告联盟域 `dpbolvw.net` [Conversant Media / ValueClick] 与 `api.viglink.com` [VigLink]）；
    * WiFi Protector VPN（包名 `com.wifiprotector.android`，开发团队确认在免费版中注入 JavaScript 实施追踪与自有广告展示）。
  * **TLS 根证书劫持应用（4 款）**：Packet Capture（`app.greyshirts.sslcapture`，CA `Packet Capture`，10 万+安装）、DashVPN（ActMobile，CA `ActMobile`，10 万+安装）、DashNet Accelerated VPN（ActMobile，`com.actmobile.dashnet`，CA `ActMobile`，1 万+安装）、Exalinks Neopard（`com.exalinks.neopard`，CA `Exalinks Root`，1 万+安装）。
  * **高 VirusTotal 检出率（`AV-rank ≥ 5`）及多追踪库样本**：OkVpn（`yujia.okvpn`，AV-rank 24）、EasyVpn（`yujia.easyvpn`，AV-rank 22，5 万+安装，请求 `SYSTEM_ALERT_WINDOW`）、SuperVPN（`com.SuperVPN_Q0102_21`，AV-rank 13）、Betternet（`com.freevpnintouch`，AV-rank 13，500 万+安装，内置 14 个追踪库）、CrossVpn（`com.goodyes.vpn.cn`，AV-rank 11，10 万+安装）、Archie VPN（`com.lausny.archievpnfree.go`，AV-rank 10）、HatVPN（`mobi.hatvpn`，AV-rank 10）、sFly Network Booster（`com.cdnren.sfly`，AV-rank 10，含间谍软件并请求 `READ_SMS`/`SEND_SMS`）、One Click VPN（`com.lausny.ocvpn`，AV-rank 6，100 万+安装）、Fast Secure Payment Service（`com.lausny.ocvpnaio.allpay`，AV-rank 5）、FlashVPN Free VPN Proxy（`net.flashsoft.flashvpn.activity`，内置 11 个追踪库，与 Betternet 合计超 600 万安装）、Ip-Shield VPN（`com.ipshield.app`，嵌入 Appflood）。
  * **高危权限**：`BIND_VPN_SERVICE`、企业 MDM 定制权限（`com.cisco.anyconnect.vpn.android.MODIFY_VPN`、`com.juniper.permission.JUNIPER_VPN_ACCESS`、`android.permission.sec.MDM_VPN`、`android.permission.sec.MDM_ENTERPRISE_VPN`）、`READ_SMS`、`SEND_SMS`、`READ_LOGS`、`SYSTEM_ALERT_WINDOW`、`GET_ACCOUNTS`、`READ_CONTACTS`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用商店与宣传渠道的高强度“零日志匿名”话术引流

* **行为序列与强迫交互**：
  1. 在 283 款请求 VPN 权限的应用中，67% 在 Google Play 详情页主推传统 VPN 匿名加密、防监控与访问地理受限内容等安全功能；37% 下载量超过 50 万次，25% 获得 4 星以上高评分，从而利用大众高分印象建立初始信任。
  2. 以 AnchorFree 旗下 Hotspot Shield 为典型：在 2017 年 3 月美国国会废除 FCC 宽带隐私保护规则、公众隐私焦虑高涨后，该公司通过博客、官网、CEO 公开访谈以及 Google Play / iOS App Store 商店文案大肆宣传“完全隐私、不追踪、不保留用户活动日志”，并刻意将自己与“靠追踪并出售用户活动盈利的劣质免费 VPN”划清界限。
  3. 对 49 款下载量超百万应用（4,593 条一星/二星差评）的人工审核显示，仅不到 1% 的用户反馈涉及滥用权限或安全/欺诈质疑，绝大多数消费者完全缺乏识别后台流量劫持的技术能力。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 与 App Store 商店详情页宣传原文（Hotspot Shield）】**
> * `"Hotspot Shield doesn’t track or keep any logs of its users and their activities. Your security and privacy are guaranteed!"`（“Hotspot Shield 不会追踪或保留任何用户及其活动日志。您的安全与隐私得到保证！”——Google Play 商店应用描述）
> * `"Hotspot Shield doesn’t track or keep any logs of its users and their activities. You are completely private with Hotspot Shield."`（“Hotspot Shield 不会追踪或保留任何用户及其活动日志。使用 Hotspot Shield 您将获得完全隐私。”——iTunes / iOS App Store 应用描述）
> * `"shielded connections, security, privacy enhancement for individuals and small businesses"` / `"ad-free browsing"`（“为个人和小型企业提供受保护的连接、安全与隐私增强” / “无广告浏览”——AnchorFree 官网宣传）
>
> **【官网、博客及高管声明原文（Hotspot Shield）】**
> * `"we never log or store user data."`（“我们从不记录或存储用户数据。”——CEO David Gorodyansky 媒体访谈）
> * `"Anonymous Browsing"` / `"no logs of your online activity or personal information."` / `"Hotspot Shield neither tracks nor sells customers’ information."`（“匿名浏览” / “不保留您的在线活动或个人信息日志” / “Hotspot Shield 既不追踪也不出售客户信息。”）
> * `"[a]mong the ways users can protect their web information from being captured by third parties, including their ISPs, the best is arguably a VPN."`（“在防止用户网页信息被包括 ISP 在内的第三方截获的众多方式中，最好的方式可以说就是 VPN。”——2017 年 4 月 8 日 Hotspot Shield 博客文章）

#### 阶段 2：隐蔽权限声明与 `BIND_VPN_SERVICE` 全局流量接管授权

* **行为序列与强迫交互**：
  1. 部分开发者在 `AndroidManifest.xml` 中将 `BIND_VPN_SERVICE` 权限声明限定在 `<service>` 组件标签下而非全局应用范围，致使 Google Play 商店详情页的“权限清单”无法向用户展示该应用具备拦截全机流量的 VPN 能力。
  2. 82% 的涉事 VPN 应用同时索取敏感系统资源权限，例如 `READ_LOGS`（如 DroidVPN、tigerVPN，可能从系统日志泄露明文密码）、`SYSTEM_ALERT_WINDOW`（如 OkVpn、EasyVpn，用于在任意界面上层强行弹窗广告）以及 `READ_SMS`/`SEND_SMS`（如 sFly Network Booster，可读取短信甚至静默向高资费号码发送短信）。
  3. 应用启动后调用 Android `VpnService` 基类触发系统级“网络连接请求”弹窗与常驻通知，诱导非技术背景用户点击确认建立全局 TUN 虚拟网卡，交出整台设备全部进出网络流量的读写与路由控制权（部分应用如 Hola 还将设备变为 P2P 住宅出口节点，替其他未知用户转发外部流量）。
* **真实诱骗原话 / 界面文案**：

> **【隐蔽夹带于隐私政策与服务条款中的免责反转原文（Hotspot Shield）】**
> * `"identify [a user’s] general location, improve the Service, or optimize advertisements displayed through the Service."`（“识别（用户的）大致位置、改进服务或优化通过本服务展示的广告。”）
> * `"As described in our Terms, [ ] we may not provide a virtual IP Address for every web site you may visit and third-party web sites may receive your original IP Address when you are visiting those web sites."`（“如我们条款所述，我们可能不会为您访问的每个网站提供虚拟 IP 地址，第三方网站在您访问时仍可能收到您的原始 IP 地址。”）
> * `"software is not perfect and due to defects, bugs, or other reasons, or for no reason at all, AnchorFree does not guarantee that the Service will create a VPN or utilize a Proxy IP Address on all websites."`（“软件并非完美，因缺陷、故障或其他原因——甚至毫无原因——AnchorFree 不保证本服务在所有网站上都会创建 VPN 或使用代理 IP 地址。”）

#### 阶段 3：明文裸奔隧道、DNS/IPv6 泄漏与根证书注入 TLS 劫持

* **行为序列与强迫交互**：
  1. 在针对 150 款应用的 5,340 次实测中，18% 整体受测应用（具体为 19% 免费 VPN 与 10% 付费版 VPN）根本未对隧道加密，仅运行基础明文 TCP/HTTP 端口转发，中间路由节点与公共 WiFi 热点可直接明文窥探全部载荷。
  2. 84% 的应用未将 IPv6 流量接入隧道，66% 的应用泄漏 DNS 查询（55% 免费版与 60% 高级版强行将 DNS 重定向至 Google DNS，另有 7% 免费版与 10% 高级版指向自建私有 DNS 服务器，面临域名级劫持与过滤风险）；18% 的应用甚至未披露其远端终端服务器托管主体（常见托管于 Digital Ocean、Leaseweb 等）。
  3. 4% 的应用利用 VPN 权限在设备本地配置环回透明代理（localhost proxy）。更为隐蔽的是，Packet Capture、DashVPN、DashNet 与 Exalinks Neopard 等 4 款应用借助 Android `KeyChain` API 诱导用户安装自签名 CA 根证书到设备受信任根证书库，随后在传输路径上动态签发伪造服务器证书，对 Gmail、Facebook、Twitter、Skype、Bank of America、Chase、HSBC、Amazon、eBay、淘宝、QQ 等 60 余项高敏服务的 HTTPS/TLS 会话实施实时中间人解密（其中 ActMobile 旗下的 DashVPN 与 DashNet 在最初版本界面中完全未向用户告知其实施 TLS 拦截）。
* **真实诱骗原话 / 界面文案**：原文未披露根证书安装界面的逐字诱骗原话（仅披露 Exalinks Neopard 在 2016 年 4 月隐私政策中以 `"perform mobile usage reviews for market studies"`［“开展用于市场研究的移动使用情况评估”］模糊带过 TLS 拦截目的，而 DashVPN/DashNet 在初期界面无任何提示）。

#### 阶段 4：后台多库追踪画像、HTML `iframe` 脚本注入与电商返佣劫持

* **行为序列与强迫交互**：
  1. 尽管 67% 应用主打隐私保护，75% 的声称隐私保护免费 VPN 仍嵌入至少 1 个第三方追踪/广告库（8% 嵌入 5 个以上，FlashVPN 嵌入 11 个，Betternet 嵌入 14 个）；CMU 移动应用合规系统静态分析证实 Hotspot Shield 即使声称保护原 IP，仍收集并向第三方披露无线网络 SSID/BSSID、MAC 地址、设备 IMEI 号及持久 Cookie，甚至通过明文 HTTP 传输移动运营商信息，并向广告主出售“高频访问旅游、零售、商业与金融网站的独立用户”定向投放通道。
  2. 38% 的 VPN 应用在 VirusTotal 至少存在 1 家引擎报毒（4% 达到 `AV-rank ≥ 5`，对应检出类型依次为广告软件 43%、木马 29%、恶意广告 17%、风险软件 6%、间谍软件 5%）；部分购买 Hotspot Shield 付费“Elite”版的用户还在社区反馈遭遇数千美元的信用卡盗刷。
  3. Netalyzr 实测显示 47% 免费 VPN 与 55% 高级版 VPN 会主动篡改 HTTP 流量（包含非 HTTP 过滤、请求/响应头篡改、图片转码）。其中 WiFi Protector VPN 与 Hotspot Shield 借助 `iframe` 向用户浏览的网页强行注入广告与追踪 JavaScript 代码。
  4. 当用户连接 Hotspot Shield 访问 `alibaba.com`、`ebay.com`、`target.com`、`bestbuy.com`、`overstock.com`、`newegg.com`、`macys.com` 等主流电商网站时，代理会在途中拦截 HTTP 请求并强制跳转至其合作广告联盟（Conversant Media 与 VigLink），通过劫持零售访问流量牟利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的具体弹窗或话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [An Analysis of the Privacy and Security Risks of Android VPN Permission-enabled Apps - CSIRO Research (ACM IMC)](https://research.csiro.au/isp/wp-content/uploads/sites/106/2016/08/paper-1.pdf)
  * [CDT Complaint to FTC Citing CSIRO Empirical Findings on Android VPN Traffic Redirection](https://nsarchive.gwu.edu/sites/default/files/documents/3933096/The-Center-for-Democracy-and-Technology.pdf)
