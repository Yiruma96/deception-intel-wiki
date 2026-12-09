# [事件] MVPNalyzer（NDSS 2026）移动VPN安全与隐私审计框架剖析Android VpnService按App ID精细路由分流隐匿劫持机制

* **攻击类型**：特权网络接口滥用与隐匿流量劫持（移动 VPN 应用诱导获取 `BIND_VPN_SERVICE` 权限后，利用按目标 IP、`fwmark` 与 App ID 精细路由机制及未加密配置通道实施流量泄漏、追踪窃密与隧道劫持）
* **活跃时间与地区**：2024 年 11 月采集自 Google Play Store 全球多国搜索结果及美国区下载，2026 年 2 月 23–27 日发表于 NDSS Symposium 2026 · 全球 · 实测 281 款活跃免费 Android VPN 应用（涉缺陷应用累计安装量超 22 亿次：61 款传出 10,552 条明文流且平均安装 1,116 万次，含 5 款明文传输配置文件；29 款存在流量泄漏，含 24 款 DNS 泄漏累计 3.6 亿安装、6 款用户流量泄漏累计 5,400 万安装、4 款使用未加密隧道；143 款未作有效混淆，其中 38 款显式宣称、58 款隐式宣称抗封锁；246 款即超 80% 连接 3,714 个追踪/广告 URL，76 款外传 Advertising ID，210 款外传设备型号；108 款含 OpenVPN 配置的应用中 107 款存在配置缺陷，累计安装超 7.28 亿次）
* **涉事软件与样本**：
  * **代表性泄漏与未加密隧道应用（29 款）**：`Java VPN`、`Noon VPN`、`AM TUNNEL LITE VPN`、`AM TUNNEL PRO`、`MahsaNG`、`GoFly VPN`、`Ostrich VPN`、`NewNode VPN`、`Cookie`、`Delight VPN`、`Phone Guardian`（`com.distimo.phoneguardian`）、`RoboProxy`、`Kylo Vpn`（`com.kylovpn`，明文流高达 2,075 条）、`LVCHA VPN`、`XY VPN`、`Take Off`、`Tesla Proxy Pro`、`Global VPN`、`Air Net VPN`、`FoxoVPN`（`com.v2cross.foxo`）、`Bolt VPN`、`Free VPN`（`org.sanctuary.freeconnect`）、`Siam VPN`、`Nine Tail VPN`、`Unicorn HTTPS`、`Geo Tunnel`、`Raytunnel`、`Rosa VPN`、`V2net`；
  * **其他高下载量缺陷应用包名示例**：`com.express.vpn.master.save.browser.fast.proxy`、`com.free.vpn.unlimited.hotpotshield.vpnmaster`、`com.supervpn.vpn.free.proxy`、`com.techsphere.securevpn.ui`、`com.vpn.unlimited.free.private.access.fast.proxy.secure`、`free.vpn.filter.unblock.proxy.hotspot.fastvpn`、`free.vpn.proxy.unblock.svd`、`kiwivpn.connectip.ipchanger.unblocksites`、`org.sanctuary.quickconnect` 等；
  * **明文交互与追踪外联域名示例**：`ip-api.com`（18 款应用以 HTTP 明文查询 IP 定位）、`api.dundundun.online`、`ip3.6016725.xyz`、`txcdn-res.lifegram.cc`、`download.tikvpn.in` 等；
  * **核心权限与接口**：`BIND_VPN_SERVICE` 权限、`android.net.VpnService`（`addDnsServer()`、`addRoute()`、`addAllowedApplication()`、`addDisallowedApplication()`、`protect()`）；
  * **样本哈希**：原文为学术审计论文，未提供 APK SHA-256/MD5 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店检索排名与功能夸大引流

* **行为序列与强迫交互**：
  1. 开发者以「免费」「高速」「无日志」「隐私保护」「突破封锁」等高频检索词优化 Google Play Store 榜单排名，并借助「Contains ads」、Data Safety 自声明及「Verified」标签塑造可信安全形象（143 款缺乏基础混淆的 VPN 中约三分之二在商店详情页宣称抗封锁）。
  2. 用户出于隐私或绕过网络限制需求下载安装声明 `BIND_VPN_SERVICE` 权限的免费 VPN 应用，向其让渡全局网络流量观察与拦截特权。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店简介显式抗封锁话术（原文节选）】**
> * `"Bypass [...] internet filters and censorship"`（绕过互联网过滤与审查）
>
> **【Google Play 商店简介隐式抗封锁话术（原文节选）】**
> * `"Unblock websites and restricted web content"`（解锁网站及受限网络内容）

#### 阶段 2：端内启动引导与系统 VPN 授权诱导

* **行为序列与强迫交互**：
  1. 应用启动后在建立隧道前先向后端控制面及第三方广告/追踪平台发起引导通信，并常通过弹窗、强制观看广告或复杂交互门控（如 `Phone Guardian VPN` 要求用户先安抚虚拟哈士奇宠物）拖延或引导用户点击连接。
  2. 应用随即调用 `VpnService` API 触发 Android 系统一次性授权确认弹窗，诱导用户授予创建虚拟隧道接口并接管设备流量的特权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 涉事应用在隧道建立前通过广告弹窗或交互引导（如 `Phone Guardian VPN` 要求用户与虚拟哈士奇互动）促使操作继续，并借助「保护隐私/安全连接」名义诱导用户批准 Android 一次性 VPN 授权弹窗。

#### 阶段 3：特权分流路由与不安全配置下发

* **行为序列与强迫交互**：
  1. 获得 `BIND_VPN_SERVICE` 权限后，部分应用并非配置全量默认路由，而是混合利用 `addRoute()`、`addAllowedApplication()` / `addDisallowedApplication()` 及防火墙标记（`fwmark`）按目标 IP 或单个 App ID 划分隧道路由规则（例如 `com.v2cross.foxo` 仅路由大型子网段而遗留缺口）。
  2. 多款应用在引导阶段或配置更新时以 HTTP 明文传输配置文件与控制数据（其中 8 款在 Manifest 或网络配置中声明禁用明文流量却仍通过底层 Socket API 绕过系统拦截），或下发禁用加密、含弱密码学算法及缺失服务端身份校验的 OpenVPN 配置（108 款含 OpenVPN 配置的应用中仅 1 款完全合规）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：流量泄漏、隧道劫持与指纹外传

* **行为序列与强迫交互**：
  1. **隧道劫持与中间人注入**：5 款明文接收 VPN 配置文件的应用可被路径上的攻击者篡改配置并重定向连接至恶意 VPN 服务器，另有 61 款应用的明文 HTML/JS/JSON 响应面临代码注入与行为篡改风险。
  2. **用户流量与 DNS 泄漏**：24 款应用将用户域名查询直接发往本地或公共 DNS 解析器（绕出隧道），6 款未声明分流功能却直接将浏览器 HTTPS SNI 流量漏出隧道，另有 4 款（`Geo Tunnel`、`Raytunnel`、`Rosa VPN`、`V2net`）仅以未加密传输层协议封装隧道流量。
  3. **设备指纹与追踪数据收割**：246 款应用向第三方广告/追踪域外联，76 款泄露持久性 `Advertising ID`，210 款外传设备型号、38 款外传 IP、1 款外传精确地理坐标，结合系统版本、API 级别、屏幕尺寸等属性实现跨应用持续追踪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **Android 权限与复杂路由规避机制**：应用声明 `BIND_VPN_SERVICE` 并通过 `VpnService.Builder` 协同配置 `addDnsServer()`、`addRoute()`、`addAllowedApplication()`、`addDisallowedApplication()` 与 `protect()`；由于 Android 支持基于 App UID 与 `fwmark` 的细粒度分流且允许底层 Socket 绕过 `usesCleartextTraffic` / `cleartextTrafficPermitted` 限制（实测 8 款绕过），异常路由缺口与暗中放行极难被常规表层测试察觉。
* **OpenVPN 配置缺陷与加密退化特征**：针对 108 款应用本地存储（94% 位于缓存目录、仅 8 款使用 `.ovpn` 后缀）的配置分析显示，部分客户端配置显式禁用加密或使用弱密码（3 款 `data-ciphers none`、8 款 `cipher none`、8 款省略 `cipher` 回退至 Blowfish、1 款使用 `DES-EDE3-CBC`、9 款禁用 HMAC），96 款（88.8%）仅采用单一认证机制（74 款仅客户端证书、22 款仅口令），12 款保留已废弃指令（`comp-lzo`/`compress` 等），61 款（56.4%）未启用控制通道 HMAC 保护或服务端证书/名称校验（`tls-auth`/`tls-crypt`/`remote-cert-tls`/`verify-x509-name`）。
* **自动化审计与归因架构（MVPNalyzer）**：框架由数据采集、数据处理与数据分析三大模块构成，采用 `LD_PRELOAD` 注入自定义共享库拦截 `SSL_new` 导出 TLS 会话密钥（规避 Android 7.0+ 用户证书限制与 Frida `ptrace` 检测崩溃），配合周期性 `ss` 轮询获取五元组与 UID 完成跨并发进程流量归因，并通过 Zeek/Spicy、nDPI 与构造包名哈希非存在域名实现明文解析、DNS/SNI 泄漏及混淆缺失判定。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MVPNalyzer: An Investigative Framework for Auditing the Security & Privacy of Mobile VPNs - NDSS 2026](https://www.ndss-symposium.org/wp-content/uploads/2026-s1573-paper.pdf)
