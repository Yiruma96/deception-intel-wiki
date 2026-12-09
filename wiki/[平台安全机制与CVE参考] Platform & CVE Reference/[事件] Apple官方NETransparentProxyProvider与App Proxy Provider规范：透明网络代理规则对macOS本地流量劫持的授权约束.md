# [事件] Apple官方NETransparentProxyProvider与App Proxy Provider规范：透明网络代理规则对macOS本地流量劫持的授权约束

* **攻击类型**：高危权限诱导 / macOS 网络扩展透明代理劫持（基于 `NetworkExtension` 框架 `NETransparentProxyProvider` 与 `App Proxy Provider` 架构）
* **活跃时间与地区**：2026-12（档案收录与规范梳理时间） · 全球（macOS 平台通用架构规范） · 原始技术文档未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **涉及系统框架与核心接口**：Apple `NetworkExtension` 框架；`NETransparentProxyProvider`、`NETransparentProxyManager`、`NETransparentProxyNetworkSettings`、`NENetworkRule`、`NEAppProxyProvider`、`NEAppProxyProviderManager`、`NEAppProxyFlow`、`NEAppProxyTCPFlow`、`NEAppProxyUDPFlow`、`NEFlowMetaData`、`NETunnelProvider`、`NETunnelProviderManager`、`NETunnelProviderProtocol`、`NETunnelProviderSession`、`NETunnelNetworkSettings`、`NEProvider`、`NEVPNManager`、`NEVPNConnection`、`NEAppRule`
  * **高危权限（Entitlement）**：`com.apple.developer.networking.networkextension`（Network Extensions Entitlement）
  * **常见伪装载体（原有档案归档）**：伪装为“开发加速代理”或“企业远程接入安全客户端”的第三方 macOS 应用（内嵌系统扩展 / App Extension）；官方规范未披露具体包名、签名证书/TeamID、C2 域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装分发与网络扩展打包

* **行为序列与强迫交互**：
  1. 攻击者构建包含 `NETransparentProxyProvider`（或面向流的 `NEAppProxyProvider`）扩展的 macOS 应用程序，并在工程权限配置中声明 `com.apple.developer.networking.networkextension`。
  2. 在分发与接触阶段，攻击者将恶意应用伪装为“开发加速代理”或“企业远程接入安全客户端”，诱导目标开发者或企业终端用户下载并运行主应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段在野样本的具体逐字话术（参考原有档案归档，常以“开发加速代理”“企业远程接入安全客户端”名义包装载体）。

#### 阶段 2：诱导批准系统扩展与透明代理配置

* **行为序列与强迫交互**：
  1. 宿主应用通过 `NETransparentProxyManager`（或 `NEAppProxyProviderManager`、`NETunnelProviderManager`）创建透明代理配置并向操作系统注册，触发 macOS 系统扩展审批与网络代理配置添加提示。
  2. 攻击者在应用内以“一键配置透明加速通道，无需手动修改浏览器设置”为由降低用户戒心，引导用户在系统设置中批准扩展运行并同意添加透明代理配置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以一键配置透明加速通道、无需手动更改浏览器代理设置为由，诱导用户在系统设置中批准系统扩展并同意添加透明代理配置（依据原有档案归档转述；Apple 官方文档未披露具体恶意界面逐字文案）。

#### 阶段 3：系统拉起代理扩展与规则匹配分流

* **行为序列与强迫交互**：
  1. 当使用 App Proxy / Transparent Proxy 的配置在系统中获批并启动时，依据 Apple 官方《App proxy provider》规范，系统依次执行三步加载流程：拉起对应的应用扩展（`"Launches your app extension"`）、在扩展进程内实例化代理提供者子类（`"Instantiates your proxy provider subclass within that app extension"`），并开始将匹配的网络流转发给该提供者（`"Starts forwarding flows to your provider"`）。
  2. 扩展通过 `NETransparentProxyNetworkSettings` 中的 `NENetworkRule` 与 `NEAppRule` 指定网络流匹配条件，精准锁定浏览器、命令行工具或钱包客户端等特定应用的外连 TCP 流（`NEAppProxyTCPFlow`）与 UDP 会话（`NEAppProxyUDPFlow`），并可通过 `NEFlowMetaData` 读取每条流对应的源应用元数据。
  3. 相比需要修改系统显式代理栏且容易被察觉的传统 HTTP 代理，透明代理获批后对上层浏览器与业务应用几乎无感；此外，Apple 官方文档特别注明，当此类 VPN/代理配置处于激活状态时，系统连接将改走代理通道而非 iCloud Private Relay，且 Network Extension 提供者自身亦不使用 iCloud Private Relay。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：无感流量劫持与会话凭据窃取

* **行为序列与强迫交互**：
  1. 匹配 `NENetworkRule` 与 `NEAppRule` 的敏感 TCP/UDP 会话流量被无缝牵引至 `NETransparentProxyProvider` 子类，通过自定义隧道协议（协同 `NETunnelProviderProtocol` 与 `NETunnelProviderSession`）全量转发至攻击者控制的代理网关或中转节点，并由提供者将回传数据通过对应流对象交还系统。
  2. 攻击者由此在不改动浏览器显式代理栏的情况下暗中将指定金融、交易所或开发者终端流量导向中转节点；若进一步配合恶意根证书安装或钓鱼响应替换，即可实施登录凭证与 API 令牌窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NETransparentProxyProvider | Apple Developer Documentation](https://developer.apple.com/documentation/networkextension/netransparentproxyprovider)
  * [App proxy provider | Apple Developer Documentation](https://developer.apple.com/documentation/networkextension/app-proxy-provider)
