# [事件] Apple官方MDM VPN.Proxies与OnDemandRulesElement规范：EvaluateConnection与DNSDomainMatch通配域名条件触发隐蔽流量劫持

* **攻击类型**：高危权限诱导 / 恶意配置描述文件（`.mobileconfig`）条件触发式 VPN 与代理流量劫持（利用 `EvaluateConnection` 与 `DNSDomainMatch` 通配域名按需自动拉起 VPN 并叠加 `VPN.Proxies` HTTP/HTTPS/PAC 代理）
* **活跃时间与地区**：2026-12（档案更新；规范适用于 iOS 4.0+、iPadOS 4.0+、Mac Catalyst 4.0+、macOS 10.7+、tvOS 17.0+、visionOS 1.0+、watchOS 10.0+）· 全球 · 原文未披露具体在野发案数或涉案金额
* **涉事软件与样本**：
  * 官方配置字典规范：`VPN.Proxies` 与 `VPN.VPN.OnDemandRulesElement`（及子对象 `VPN.VPN.OnDemandRulesElement.ActionParameter`）
  * 按需触发核心字段：`Action`（`Allow`、`Connect`、`Disconnect`、`EvaluateConnection`、`Ignore`）、`ActionParameters`、`DNSDomainMatch`（支持 `*` 前缀通配符如 `*.example.com`）、`DNSServerAddressMatch`（支持单通配符如 `17.*`）、`InterfaceTypeMatch`（`Ethernet`、`WiFi`、`Cellular`）、`SSIDMatch`、`URLStringProbe`
  * 代理劫持核心字段：`HTTPEnable`、`HTTPProxy`、`HTTPPort`、`HTTPProxyUsername`、`HTTPProxyPassword`、`HTTPSEnable`、`HTTPSProxy`、`HTTPSPort`、`ProxyAutoConfigEnable`、`ProxyAutoConfigURLString`、`ProxyAutoDiscoveryEnable`、`SupplementalMatchDomains`
  * 样本哈希与涉诈域名：原文未披露具体在野样本 SHA-256 哈希或恶意代理服务器地址

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“免切换加速/学术直连”为名诱导安装恶意描述文件

* **行为序列与强迫交互**：
  1. 攻击者以“跨境办公免切换加速”或“学术文献直连描述文件”为名，向 macOS 用户分发包含条件触发 VPN 与代理配置的恶意 `.mobileconfig` 描述文件。
  2. 受害者按照引导打开「系统设置 > 描述文件」并完成该 `.mobileconfig` 文件的安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意描述文件诱饵名称：「跨境办公免切换加速/学术文献直连描述文件」

#### 阶段 2：埋设 `EvaluateConnection` 通配域名触发条件与恶意代理配置

* **行为序列与强迫交互**：
  1. 该 `.mobileconfig` 在 `OnDemandRules` 数组中嵌入 `Action` 值为 `EvaluateConnection` 的规则字典（针对每次连接尝试按顺序评估 `ActionParameters` 数组，而不仅是网络切换时评估），并利用支持通配符（`*`）前缀的 `DNSDomainMatch`（如 `*.example.com` 格式）将高价值银行、云服务控制台、企业内网与加密货币钱包/交易所域名写入匹配列表，同时可配合 `DNSServerAddressMatch`、`InterfaceTypeMatch` 与 `SSIDMatch` 约束触发网络条件。
  2. 与此同时，描述文件在 `VPN.Proxies` 字典中设置 `HTTPEnable`/`HTTPSEnable` 指向恶意 `HTTPProxy`/`HTTPSProxy` 服务器与端口，或开启 `ProxyAutoConfigEnable` 绑定恶意 `ProxyAutoConfigURLString`（PAC 脚本 URL）及 `SupplementalMatchDomains`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：日常上网保持 VPN 断开以实现零感知潜伏

* **行为序列与强迫交互**：
  1. 受害者在日常普通浏览与非目标域名访问期间，由于连接请求未命中 `EvaluateConnection` 设定的目标域名条件，VPN 隧道始终保持断开状态。
  2. 系统状态栏 VPN 图标无异常波动，且不会因全天候挂载 VPN 导致日常网速变慢，受害者完全察觉不到流量配置已遭埋点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：访问高价值目标域名瞬间自动拉起 VPN 与代理实施中间人窃密

* **行为序列与强迫交互**：
  1. 一旦受害者在浏览器中输入或跳转至匹配 `DNSDomainMatch`（或 `SupplementalMatchDomains`）的高价值银行、云控制台、企业内网或交易所域名，系统在连接评估瞬间自动命中 `EvaluateConnection` 规则。
  2. 设备在后台瞬间无感拉起恶意 VPN 隧道并叠加 `VPN.Proxies` 代理转发当前会话流量，使攻击者仅在最关键的登录与交易窗口对特定目标实施精准中间人窃密与凭证截获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`VPN.VPN.OnDemandRulesElement` 条件触发字段规范**：
  * `Action`（`string`，必填）：网络匹配时采取的动作，包括 `Allow`（已弃用）、`Connect`（下次网络尝试时无条件发起 VPN 连接）、`Disconnect`（断开并禁止按需重连）、`EvaluateConnection`（对每次连接尝试评估 `ActionParameters` 数组）、`Ignore`（保持现有状态但禁止按需重连）。
  * `ActionParameters`（`[VPN.VPN.OnDemandRulesElement.ActionParameter]`）：仅与 `Action = EvaluateConnection` 配合使用，按数组顺序对每次网络连接逐一匹配，首个命中项决定是否建连（watchOS 不可用）。
  * `DNSDomainMatch`（`[string]`）：匹配设备搜索域列表中的域名，支持前缀通配符 `*`（例如 `*.example.com` 可同时匹配 `mydomain.example.com` 与 `yourdomain.example.com`）。
  * `DNSServerAddressMatch`（`[string]`）：匹配网络指定的 DNS 服务器 IP 地址，支持单个通配符（例如 `17.*` 匹配 `17.0.0.0/8` 网段内任意 DNS 服务器）。
  * `InterfaceTypeMatch`（`string`）：限定主网络接口硬件类型（`Ethernet`、`WiFi`、`Cellular`）。
  * `SSIDMatch`（`[string]`）：限定仅在指定 Wi-Fi SSID 下命中。
  * `URLStringProbe`（`string`）：指定探测 URL，仅当无重定向成功返回 HTTP `200` 状态码时匹配。
* **`VPN.Proxies` 代理劫持字段规范**：
  * HTTP/HTTPS 代理开关与地址：`HTTPEnable`（`0`/`1`，默认 `0`）、`HTTPProxy`（`string`）、`HTTPPort`（`0`–`65535`，指定 `HTTPProxy` 时必填）、`HTTPProxyUsername` / `HTTPProxyPassword`、`HTTPSEnable`（`0`/`1`，默认 `0`）、`HTTPSProxy`（`string`）、`HTTPSPort`（`0`–`65535`，指定 `HTTPSProxy` 时必填）。
  * 自动代理配置：`ProxyAutoConfigEnable`（`0`/`1`）、`ProxyAutoConfigURLString`（PAC 文件 URL，仅在启用自动配置时生效）、`ProxyAutoDiscoveryEnable`（`0`/`1`，默认 `1`）。
  * 代理定向域名列表：`SupplementalMatchDomains`（`[string]`），定义哪些目标主机域名强制应用该代理设置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VPN.Proxies | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/vpn/proxies-data.dictionary)
  * [VPN.VPN.OnDemandRulesElement | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/vpn/vpn-data.dictionary/ondemandruleselement)
