# [事件] Apple官方MDM VPN.Proxies与OnDemandRulesElement规范：EvaluateConnection与DNSDomainMatch通配域名条件触发隐蔽流量劫持

- **追踪批次**：`Hop-160B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档VPN.Proxies与VPN.VPN.OnDemandRulesElement详述了配置描述文件通过EvaluateConnection、DNSDomainMatch通配符（如*.example.com）与DNSServerAddressMatch按需自动拉起VPN并叠加HTTP代理的机制，揭示M5恶意.mobileconfig精准定向劫持高价值金融/云服务域名流量的隐蔽配置面。

## 1. 机制与诱骗面综述

综合Apple Developer官方《VPN.Proxies》与《VPN.VPN.OnDemandRulesElement》规范：macOS/iOS的VPN配置描述文件允许在`OnDemandRules`中配置`EvaluateConnection`规则组，利用支持通配符的`DNSDomainMatch`（如`*.example.com`）、`DNSServerAddressMatch`与`InterfaceTypeMatch`（Wi-Fi/Ethernet）实现精细化条件触发——平时VPN保持断开状态不引人注目，唯独当受害者访问匹配的高价值银行、交易所或企业内网域名时才瞬间无感自动拉起VPN隧道并叠加`VPN.Proxies`代理配置。在野M5恶意描述文件诱骗中，攻击者借此规避全天候挂VPN导致的网速变慢与用户怀疑，仅在最关键的登录与交易窗口静默接管通信。

## 2. 端侧四阶段交互链

1. 攻击者以“跨境办公免切换加速/学术文献直连描述文件”为名，诱导macOS用户在“系统设置 > 描述文件”中安装恶意`.mobileconfig` → 2. 该描述文件在`OnDemandRules`中隐蔽埋设`EvaluateConnection`规则，将目标银行、云控制台与钱包域名写入`DNSDomainMatch`列表并绑定恶意代理 → 3. 日常上网期间VPN图标无异常波动，受害者完全察觉不到流量异常 → 4. 一旦受害者在浏览器输入匹配的高价值目标域名，系统瞬间自动拉起恶意VPN与代理转发流量，实施精准中间人窃密

## 3. 核心要点提炼

> 基于`EvaluateConnection`与`DNSDomainMatch`的按需条件触发VPN描述文件可在日常零感知前提下对特定高价值域名实施“外科手术式”M5流量劫持。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在用户安装`.mobileconfig`描述文件前静态解析其中的`OnDemandRules`、`DNSDomainMatch`与`VPN.Proxies`字段，发现非企业合法描述文件却定向匹配主流银行、云服务或交易所域名时直接红色阻断；HSDR需监控VPN随特定金融域名访问瞬间自动建连指向未知网关的异常行为。

## 5. 一手验证来源

- [VPN.Proxies | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/vpn/proxies-data.dictionary)
- [VPN.VPN.OnDemandRulesElement | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/vpn/vpn-data.dictionary/ondemandruleselement)
