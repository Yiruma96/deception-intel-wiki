# [事件] Apple官方NETransparentProxyProvider与App Proxy Provider规范：透明网络代理规则对macOS本地流量劫持的授权约束

- **追踪批次**：`Hop-158B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档NETransparentProxyProvider与App proxy provider详述了通过NENetworkRule与NEAppRule透明接管特定应用或全机TCP/UDP网络流的代理架构，揭示恶意软件借透明代理配置与假代理审批弹窗实施无感流量劫持的底层接口特征。

## 1. 机制与诱骗面综述

综合Apple Developer官方《NETransparentProxyProvider》与《App proxy provider》规范：macOS的`NetworkExtension`框架提供`NETransparentProxyProvider`、`NETransparentProxyNetworkSettings`与`NENetworkRule`/`NEAppRule`，允许系统扩展以完全透明的方式拦截匹配规则的TCP/UDP网络流（包括HTTP/HTTPS连接）并经由自定义隧道转发，且支持与`NEVPNManager`及`NETunnelProviderProtocol`协同治理。相比传统需要修改系统代理设置且易被用户察觉的HTTP代理，透明代理在获批后对上层浏览器与业务应用几乎无感。若攻击者通过仿冒企业安全客户端或假代理工具诱骗用户批准包含`NETransparentProxyProvider`的系统扩展，即可在不改动浏览器显式代理栏的情况下暗中将指定金融、交易所或开发者终端流量全量导向攻击者中转节点。

## 2. 端侧四阶段交互链

1. 攻击者分发伪装为“开发加速代理”或“企业远程接入安全客户端”的macOS应用，内部封装`NETransparentProxyProvider`扩展 → 2. 应用以“一键配置透明加速通道，无需手动改浏览器设置”为由，引导用户在系统设置中批准扩展并同意添加透明代理配置 → 3. 授权通过后，扩展通过`NENetworkRule`与`NEAppRule`精准锁定浏览器、命令行或钱包客户端的外连TCP流 → 4. 敏感会话流量被无感牵引至攻击者代理网关，配合根证书或钓鱼替换实施凭证与API令牌窃取

## 3. 核心要点提炼

> `NETransparentProxyProvider`一旦获批即可对指定App实施浏览器无感的透明流量接管，是非白名单macOS应用最隐蔽的本地网络劫持面之一。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在Mach-O与Entitlement静态审计中重点标记包含`NETransparentProxyProvider`与宽泛`NENetworkRule`的第三方应用；HSDR需对新启用透明代理扩展后将核心银行、云控制台与代码仓库流量导向非常规ASN/自建中转IP的行为实施实时阻断；3B Agent需核查请求透明代理的开发者主体真实性。

## 5. 一手验证来源

- [NETransparentProxyProvider | Apple Developer Documentation](https://developer.apple.com/documentation/networkextension/netransparentproxyprovider)
- [App proxy provider | Apple Developer Documentation](https://developer.apple.com/documentation/networkextension/app-proxy-provider)
