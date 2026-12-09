# [事件] IIIT Delhi纵向实证安卓恶意软件嵌入WireGuard与V2Ray等本地VpnService构建隐蔽通信隧道案

* **攻击类型**：高危权限诱导（应用隐蔽声明 `BIND_VPN_SERVICE` + 一次性系统 VPN 弹窗诱导授权构建隐蔽 C2 隧道）
* **活跃时间与地区**：2009 年至 2025 年 7 月语料跨度（2026 年 6 月发表 arXiv 纵向实证；叠加 2016 年 ACM IMC 先驱测量） · 全球 85 个国家和地区（实证 C2/隐蔽节点分布于 17 国，其中美国 13 个、德国 7 个、法国 6 个） · 从 **2,451 万**（24.5M）AndroZoo 应用与 **365 万**（3.6M）VT-Score>0 恶意软件中检出 **约 288K** 个隐蔽信道恶意 APK（覆盖 **511 个家族**），其中 VPN 隐蔽信道达 **17K** 个（127 家族）、Proxy **271K** 个（477 家族）；恶意软件隐蔽信道使用率从 2012 年的 **0.30%** 指数增长至 2025 年的 **50%**
* **涉事软件与样本**：
  * **复用隧道服务类**：`com.wireguard.android.backend.GoBackend$VpnService`（WireGuard）、`com.v2ray.ang.service.V2RayVpnService`（V2Ray）、`org.bitvise.SSHTunnelService`（Bitvise SSH）、`com.anchorfree.vpnsdk.vpnservice.AFVpnService` / `unified.vpn.sdk.AFVpnService` / `com.anchorfree.hydrasdk.vpnservice.AFVpnService`（AnchorFree HydraSDK）、`de.blinkt.openvpn.core.OpenVPNService`、`org.strongswan.android.logic.CharonVpnService`、`com.qihoo.appstore.installsecurity.vpn.LocalVPNService`、`com.tencent.pangu.utils.vpn.LocalVPNService`、`eu.faircode.netguard.ServiceSinkhole`
  * **代表性实测样本与基础设施**：清理伪装应用 `com.junkcleanner.cleanmaster.supercleaner`；VPN SDK 实测样本 `208e8183dd41a02c5c0d2cc1b3154fe2dcaca400522ba5a178e2814cc7862124`；代理样本 `com.jovision.kowasmart`（回连 HTTP 代理 `172.233.148.27`）；Tor 样本 `com.uh88ctwr.og2w6oc`（SHA-256 `533ef52c0f797cf7e2933860034cbd8c4c2cab040c11cb3c55a599c96e519e67`）；演化样本 `com.appatomic.vpnhub`、`me.talkyou.app.im`；暗网节点 `b2nkt5doeamvdmjzfz7g42hk5vdtlnktlgzhel2bgjcc4v4jhnx2qrqd.onion`、`killyourtv@mail.i2p`、`HungryHobo@mail.i2p`
  * **高危权限**：`android.permission.BIND_VPN_SERVICE`（常隐蔽声明于 `<service>` 组件内）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者将开源或商业 VPN、代理、Tor、I2P 组件（如 WireGuard、V2Ray、SSH 隧道、HydraSDK 等）直接重打包或以第三方库形式嵌入伪装的实用工具、清理应用或免费加速软件中分发（包括上架 Google Play）。
  2. 由于开发者在 `AndroidManifest.xml` 中可将 `BIND_VPN_SERVICE` 权限限定声明于 `<service>` 标签内部而非全局应用级，商店权限列表页往往不予展示该 VPN 权限，使用户难以在安装前察觉其流量接管能力。
  3. ACM IMC 2016 对 283 款 Google Play 带 VPN 权限应用的核验显示，38% 含 VirusTotal 恶意检出，75% 嵌入第三方追踪库，82% 请求读取账户、短信等敏感权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 涉事 VPN 与工具类应用在商店描述中主要以提供隐私匿名保护、防监控、绕过地理屏蔽及“网络流量加速优化（traffic acceleration）”等说辞诱导用户下载安装。

#### 阶段 2：诱导进入与权限授权

* **行为序列与强迫交互**：
  1. 应用启动后调用 Android 原生 `VpnService` 接口，触发系统级一次性“创建虚拟网络连接”授权弹窗；同时系统在状态栏生成常驻 VPN 运行通知。
  2. 攻击者依托前台宣称的加速、隐私或安全防护功能诱导缺乏技术背景的用户点击确认；一旦授权生效，恶意应用即可建立持久 TUN 虚拟网卡接口。
* **真实诱骗原话 / 界面文案**：原文未披露诱导用户点击系统 VPN 对话框的逐字界面文案。

#### 阶段 3：端内隧道构建与静默隐蔽

* **行为序列与强迫交互**：
  1. 应用内直接拉起嵌入的本地隧道服务（如 `AFVpnService`、`V2RayVpnService`、`GoBackend$VpnService` 或 `tun2socks`），动态配置路由表接管整机或指定应用流量（如 `com.junkcleanner.cleanmaster.supercleaner` 请求全局 VPN 权限并在独立进程建立隧道）。
  2. 实机运行监测显示，80% 的隐蔽信道连接在 20 秒内即可完成首包交互，部分恶意样本在 2019–2025 年间于 VPN、Proxy、Tor 等多达 5 类信道间切换高达 40 次以规避指纹特征。
  3. 仅依赖静态哈希、VirusTotal 关键词或传统流特征的 SOTA 恶意流量检测器在该类流量上失效严重（漏报率或误报率超过 50%）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

![阶段 3 实景（报告原图）：IIIT Delhi 在真机动态运行中捕获的 Tor、VpnService 与 tun2socks、I2P 等隐蔽隧道日志特征](../../../../assets/report_screenshots/p1_perm/arxiv-org-0bc7fe40fa_253f7f35.png)

#### 阶段 4：窃密、篡改与持续外传

* **行为序列与强迫交互**：
  1. 恶意程序通过加密 TUN 虚拟通道持续外传端侧窃取数据或接收 C2 指令，例如实测清理样本每秒扫描并外传周边 Wi-Fi 网络信息至远端节点，另有商业 VPN 样本在路径中主动篡改 HTTP 报文、注入广告/追踪 JS 或劫持电商流量，甚至安装根证书对金融、社交与网银流量实施 TLS 中间人拦截。
  2. 在状态栏常规 VPN 钥匙图标掩护下，外传流量对外表现为正常商业 VPN 或代理通信，从而规避企业防火墙与运营商 DPI 阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 组件级权限隐藏与代码高度复用**：恶意开发者将 `BIND_VPN_SERVICE` 绑定至 `<service>` 节点以隐藏商店外显权限标签，并通过重打包高版本高频主包名（如 `com.qihoo.appstore` 等变体达 2,306 例）复用同一隧道代码库；静态签名检查亦发现 94K 个隐蔽信道恶意 APK 伪造包含 `"Google Inc., Mountain View, California"` 的开发者证书组织信息。
* **代码混淆与动态反制**：IIIT Delhi 对 288K 样本的静态规则（SVR）结合 `LibScan`/`MatchScope` 匹配发现，大量样本使用标识符重命名、控制流随机化与字符串加密隐藏内嵌库，甚至单包集成了多类隐蔽信道代码片段（如样本 `o6_7b50b0fa883e72c339796973e2a3140a761fbae61d7036d96fab4bad35d6e50f`）；13,697 个真机运行样本中仅 6,495 个产生实际网络流量，其余样本在 5 分钟窗口内通过延迟触发或环境检测规避动态捕获。
* **本地库与配置静态指纹**：嵌入组件主要体现为直接引用特定服务类（`V2RayVpnService`、`GoBackend$VpnService`、`SSHTunnelService`、`AFVpnService`）、携带 `res/raw/tor` 或 `libTor.so` / `libi2pd.so` 等原生二进制，以及运行期生成 `app_torfiles`（含 `geoip`、`torrc` 等 7 文件）与随机命名 JSON 配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Invisible Ink of the Android Malware World: Longitudinal Study on VpnService & Covert Channels - IIIT Delhi (arXiv)](https://arxiv.org/html/2606.13107v1)
  * [Android BIND_VPN_SERVICE One-Time Approval Dialog and Virtual Tunnel Architecture Reference - ResearchGate](https://www.researchgate.net/publication/310822052_An_Analysis_of_the_Privacy_and_Security_Risks_of_Android_VPN_Permission-enabled_Apps)
