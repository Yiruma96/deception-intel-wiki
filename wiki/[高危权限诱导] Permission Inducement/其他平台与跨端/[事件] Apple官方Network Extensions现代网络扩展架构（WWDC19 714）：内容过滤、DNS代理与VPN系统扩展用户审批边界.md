# [事件] Apple官方Network Extensions现代网络扩展架构（WWDC19 714）：内容过滤、DNS代理与VPN系统扩展用户审批边界

* **攻击类型**：高危权限诱导 / macOS 网络系统扩展（Content Filter / DNS Proxy / VPN）审批弹窗误导与全机流量劫持
* **活跃时间与地区**：2019-06（WWDC19 发布 macOS Catalina 现代网络扩展规范）至 2026-12（档案梳理） · 全球（macOS 10.15 Catalina 及后续版本） · 官方技术演讲未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **涉及系统框架与核心接口**：Apple `NetworkExtension` 框架、`SystemExtensions` 框架、`OSSystemExtensionManager`、`Network` 框架、`vmnet.framework`；内容过滤类 `NEFilterManager`、`NEFilterDataProvider`、`NEFilterPacketProvider`、`NEFilterSettings`、`NEFilterRule`、`NENetworkRule`、`NEFilterFlow`、`NWHostEndpoint`；透明代理类 `NETransparentProxyManager`、`NEAppProxyProvider`；DNS 代理类 `NEDNSProxyManager`、`NEDNSProxyProvider`；VPN 隧道类 `NETunnelProviderManager`、`NEPacketTunnelProvider`（支持 `IncludeAllNetworks`、`ExcludeLocalNetworks` 与 Per-App VPN `MailDomains` / `CalendarDomains` / `ContactsDomains`）；底层协议类 `NWParameters`、`NWConnection`、`NWEthernetChannel`
  * **WWDC19 官方演示样本**：`SimpleFirewall`（主 UI 应用 Target）与 `SimpleFirewallExtension`（System Extension Target），演示拦截本地 TCP 8888 端口入站连接
  * **常见滥用伪装载体（原有档案归档）**：在野 macOS 灰产软件、假“广告屏蔽防火墙”、假“免费高速加速器”、假“广告净化防火墙”及恶意免费 VPN 客户端（官方演讲未披露具体在野包名、TeamID、域名或文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装分发与随附系统扩展部署

* **行为序列与强迫交互**：
  1. 自 macOS Catalina 起，Apple 正式弃用网络内核扩展（Network Kernel Extensions, NKE），改由打包在主应用内部、由操作系统统一托管生命周期的用户态 `System Extension` 承担内容过滤（个人防火墙、家长控制、网络活动日志留存）、透明代理、DNS 代理与 VPN 功能。由于 System Extension 具备持续常驻且在无用户登录时依然运行（`"running all the time, even when there's no user logged into the system"`）的高权特性，成为灰产与恶意软件重点盯防的驻留载体。
  2. 攻击者将 `NEFilterDataProvider`、`NEFilterPacketProvider`、`NEDNSProxyProvider` 或 `NEPacketTunnelProvider` 打包为应用内置的 System Extension Target，并将整个宿主应用伪装为“免费高速加速器”“广告净化防火墙”或恶意免费 VPN 分发给 macOS 用户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段在野样本的具体逐字话术（参考原有档案归档，常见诱饵名义包括“免费高速加速器”“广告净化防火墙”及免费 VPN 工具）。

#### 阶段 2：触发系统扩展阻塞拦截与管理员解锁授权

* **行为序列与强迫交互**：
  1. 伪装应用启动并触发网络扩展初始化（对应 WWDC19 官方演示 `SimpleFirewall` 中的 `startFilter` 方法）后，应用通过扩展的 Bundle Identifier 构造激活请求并提交给 `OSSystemExtensionManager`。
  2. 依据 WWDC19 Session 714 实机演示，由于系统扩展具备审查全机网络流量的高危能力，macOS 会默认拦截其首次启动并弹出系统警示框，告知用户系统扩展已被阻止运行，引导其前往“安全性与隐私”（`Security and Privacy Preferences`）偏好设置面板提供管理员凭据并点击允许（`Allow`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（WWDC19 实机演示记录显示系统弹出扩展被阻止运行提示，并引导前往「安全性与隐私」面板输入管理员凭据后点击 Allow）。

#### 阶段 3：触发网络流量过滤审批与前景话术淡化误导

* **行为序列与强迫交互**：
  1. 当系统扩展获准运行并回调 `request did finish with result` 后，恶意应用通过 `NEFilterManager`（启用 `filterSockets` 或 `filterPackets` 并调用 `saveToPreferences`）、`NEDNSProxyManager` 或 `NETunnelProviderManager` 向系统注册网络扩展配置。
  2. `NetworkExtension` 框架随即再次弹出系统级确认框，要求用户确认是否允许该系统扩展过滤 Mac 上的全部网络流量（若申请 VPN 或内容过滤权限，对应提示明确涉及全机网络活动被过滤或监控）。
  3. 恶意应用同步在前景界面或引导浮窗中叠加误导说明，将系统的全机流量监控警示淡化为“常规统一提示”，催促受害者点击允许并输入密码完成配置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用在旁侧界面叠加误导说明，宣称系统弹窗（确认是否允许该系统扩展过滤 Mac 上的网络流量）属于统一提示不必担心、程序仅用于优化连接速度，催促用户点击允许并输入系统密码完成配置（依据原有档案归档转述；WWDC19 官方演讲原文未涉及恶意软件实景文案）。

![阶段 3 实景（报告原图）：WWDC19 Session 714 官方架构幻灯片展示 Content Filter 通过 NEFilterManager、NEFilterDataProvider 与 NEFilterPacketProvider 介入 Flow/DNS/TCP/UDP/IP 各层网络流](../../assets/report_screenshots/p1_perm/developer-apple-com-3872df2c00_876c2bb5.png)

#### 阶段 4：全机流量窥探、DNS 解析劫持与强制隧道兜底

* **行为序列与强迫交互**：
  1. 用户点击允许后，macOS 在后台持久拉起恶意网络系统扩展，即便无用户登录桌面仍持续运行。
  2. **Content Filter 滥用面**：若启用流层 `NEFilterDataProvider`（或包层 `NEFilterPacketProvider`），虽 `NEFilterDataProvider` 对流数据仅具只读访问权（`"gives you read-only access to flows. You can't modify any aspect of a flow, including any of the flow's data."`），但可通过默认接收全机 TCP/UDP 流（或配合 `NEFilterSettings` + 宽泛 `NENetworkRule`）持续审计网络访问记录、定位敏感数据外传时机，或利用 `Allow` / `Drop` / `Pause` 裁决阻断特定安全工具连接。
  3. **DNS Proxy 滥用面**：若激活 `NEDNSProxyProvider`，系统会将所有 DNS 查询（`all DNS queries`）悉数转发给恶意扩展处理，攻击者借此全量窥探用户浏览行为或实施 DNS 响应欺骗，将企业内网域名、金融站点或安全更新请求重定向至恶意地址。
  4. **VPN 隧道兜底面**：若激活 `NEPacketTunnelProvider` 并开启 macOS Catalina 新增的 `IncludeAllNetworks` 标志，系统会经由 `utun` 虚拟网卡强制全部网络流量走恶意隧道，且在切换 Wi-Fi 或隧道短暂中断时直接丢弃未入隧道的数据包，防止任何流量逃逸。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Network Extensions for the Modern Mac - WWDC19 - Videos - Apple Developer](https://developer.apple.com/videos/play/wwdc2019/714)
