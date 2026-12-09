# [事件] Apple官方VPN.IKEv2与AppLayerVPN描述文件规范揭示跨macOS与iOS恶意VPN配置诱导接管整机或定向金融App流量风险

* **攻击类型**：高危权限诱导 · 恶意 VPN 配置描述文件（`.mobileconfig`）诱导安装与全机/按应用定向流量劫持
* **活跃时间与地区**：2026-06（档案整理收录时间；`VPN.IKEv2` 核心字段跨 iOS 4.0+、iPadOS 4.0+、macOS 10.7+、tvOS 17+、visionOS 1+、watchOS 10+，其中 `IncludeAllNetworks` 适用 iOS 14+/macOS 10.15+，`EnforceRoutes` 适用 iOS 14.2+/macOS 11+，`EnforceStrictAlgorithmSelection` 适用 iOS 18.5+/macOS 15.5+，官方文档页面发布时间为 2026-12-07） · 全球 · 原始技术规范未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：Apple 配置描述文件 `.mobileconfig` 载荷 `VPN.IKEv2`（`developer.apple.com/documentation/devicemanagement/vpn/ikev2-data.dictionary`）及关联载荷 `AppLayerVPN`；核心控制字段：`RemoteAddress`、`RemoteIdentifier`、`LocalIdentifier`、`AuthenticationMethod`、`ProviderType`（`packet-tunnel` / `app-proxy`）、`IncludeAllNetworks`、`EnforceRoutes`、`ExcludeLocalNetworks`、`ExcludeAPNs`、`ExcludeCellularServices`、`ExcludeDeviceCommunication`、`OnDemandEnabled`、`OnDemandRules`、`OnDemandUserOverrideDisabled`、`DisableRedirect`、`NATKeepAliveOffloadEnable`、`EnableCertificateRevocationCheck`、`EnforceStrictAlgorithmSelection`；未披露具体恶意样本哈希、包名或网关域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“免费 VPN 配置”为饵封装并分发恶意 `.mobileconfig`

* **行为序列与强迫交互**：
  1. 黑产或攻击者在社交媒体、聊天群组或第三方下载站发布包含恶意 `VPN.IKEv2`（或关联 `AppLayerVPN`）Payload 的 `.mobileconfig` 配置描述文件。
  2. 描述文件中预填攻击者控制节点的 `RemoteAddress`（VPN 服务器 IP 或主机名）、`RemoteIdentifier`、`LocalIdentifier` 以及身份凭证参数（`AuthenticationMethod` 可取 `None`、`SharedSecret` 或 `Certificate`，配合 `AuthName`、`AuthPassword`、`SharedSecret` 或 `PayloadCertificateUUID`）。
  3. 攻击者可同时启用 `OnDemandEnabled=1` 与 `OnDemandRules` 配置按需自动连接规则，并在 iOS 14+ / iPadOS 14+ / visionOS 1+ / tvOS 17+ / watchOS 10+ 上将 `OnDemandUserOverrideDisabled` 设为 `1`，在系统“设置”中禁用用户的“按需连接（Connect On Demand）”切换开关以防止用户关闭自动连入。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原旧档案指出黑产常利用用户对配置文件的低防备心理，以「免装 App 一键导入高速免费 VPN」话术或冒充系统服务/网络配置文字诱导下载恶意 `.mobileconfig`（Apple 官方《VPN.IKEv2》技术文档未披露实际在野诱骗原话）。

#### 阶段 2：诱导用户前往系统设置批准安装 VPN 配置

* **行为序列与强迫交互**：
  1. 受害者（macOS 或 iOS/iPadOS 用户）点击下载恶意 `.mobileconfig` 描述文件。
  2. 在指引下前往“系统设置”查看描述文件，输入设备锁屏密码或 macOS 管理员密码完成手动批准安装，绕过安装完整独立 VPN 客户端 App 的应用商店审核流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：建立指向攻击者节点的全机或按应用 VPN 隧道

* **行为序列与强迫交互**：
  1. 安装生效后，终端自动与攻击者控制的 `RemoteAddress` 协商建立 IKEv2 隧道：当 `ProviderType` 为默认值 `packet-tunnel` 时在 IP 层接管流量，当设为 `app-proxy`（或结合 `AppLayerVPN`）时则在应用层定向隧道化指定应用（如银行、交易类 App）流量；若使用系统扩展还需配置 `ProviderBundleIdentifier` 与 `ProviderDesignatedRequirement`（macOS 10.15+）。
  2. 若恶意配置启用 `IncludeAllNetworks=1`（iOS 14+ / macOS 10.15+），除 DHCP、强制门户认证（captive networks）、不经互联网直接路由至运营商的蜂窝服务以及配套设备（如 watchOS）通信外，其余全部网络流量均被强制送入恶意隧道；若将默认值为 `1` 的 `ExcludeAPNs`、`ExcludeCellularServices`、`ExcludeDeviceCommunication` 或 `ExcludeLocalNetworks`（macOS 默认 `0`、iOS 默认 `1`）设为 `0`，还可进一步压缩隧道外放行范围。
  3. 若未开启 `IncludeAllNetworks` 而设置 `EnforceRoutes=1`（iOS 14.2+ / macOS 11+），VPN 下发的非默认路由将覆盖优先于本地路由；若保持 `DisableRedirect` 为默认 `0`，恶意服务端还可在连接建立过程中下发 IKEv2 重定向指令动态切换流量落点。
  4. 此外，若 `EnforceStrictAlgorithmSelection` 保持默认 `0`（不禁止 DES、3DES 及小于 14 的 DH 组）或 `EnableCertificateRevocationCheck` 保持默认 `0`（不校验服务器证书吊销），隧道还存在弱密码套件协商或已吊销证书继续被信任的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：网关侧流量审计、DNS 投毒与凭据窃取

* **行为序列与强迫交互**：
  1. 受害者全机外发流量或经 `AppLayerVPN` 绑定的金融/交易应用流量全部经由攻击者控制的 VPN 网关转发。
  2. 攻击者在网关侧实施隐蔽流量嗅探与审计、DNS 投毒劫持及恶意网页内容注入，窃取敏感会话或登录凭据。
  3. 配合默认的 `NATKeepAliveOffloadEnable=1`（硬件休眠保活，默认间隔 Wi-Fi 20 秒、蜂窝 110 秒）与 `OnDemandEnabled=1`，即便设备休眠或网络切换仍持续维持或自动重建恶意隧道连接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心恶意滥用与安全边界键值（摘自 Apple Developer `VPN.IKEv2` 官方文档）**：
  * **服务端与身份标识（Required）**：`RemoteAddress` (`string`)、`RemoteIdentifier` (`string`)、`LocalIdentifier` (`string`)、`AuthenticationMethod` (`string`, `None | SharedSecret | Certificate`)
  * **认证与密钥参数**：`AuthName` / `AuthPassword` / `SharedSecret` / `PayloadCertificateUUID` / `CertificateType` (`RSA | ECDSA256 | ECDSA384 | ECDSA521 | RSA-PSS`) / `ExtendedAuthEnabled` (`0 | 1`) / `ServerCertificateCommonName` / `ServerCertificateIssuerCommonName`
  * **全机与分应用路由控制**：
    * `ProviderType` (`string`, Default `packet-tunnel`, Values: `packet-tunnel, app-proxy`)
    * `ProviderBundleIdentifier` (`string`) 与 `ProviderDesignatedRequirement` (`string`, macOS 10.15+)
    * `IncludeAllNetworks` (`integer`, Default `0`, iOS 14+ / macOS 10.15+)
    * `EnforceRoutes` (`integer`, Default `0`, iOS 14.2+ / macOS 11+；`IncludeAllNetworks=1` 时忽略此键)
    * `ExcludeLocalNetworks` (`integer`, macOS 默认 `0`、iOS 默认 `1`, iOS 14.2+ / macOS 10.15+)
    * `ExcludeAPNs` / `ExcludeCellularServices` (`integer`, Default `1`, iOS 16.4+ / macOS 13.3+)；`ExcludeDeviceCommunication` (`integer`, Default `1`, iOS 17.4+ / macOS 14.4+)
  * **持久化与抗用户干预控制**：
    * `OnDemandEnabled` (`integer`, Default `0`) 与 `OnDemandRules`
    * `OnDemandUserOverrideDisabled` (`integer`, Default `0`, iOS 14+ / tvOS 17+ / visionOS 1+ / watchOS 10+)：设为 `1` 时禁用系统“设置”中的按需连接开关
    * `NATKeepAliveOffloadEnable` (`integer`, Default `1`) 与 `NATKeepAliveInterval` (`integer`, Default `20`)
    * `DisableRedirect` (`integer`, Default `0`)
  * **密码强度与证书校验字段**：
    * `EnforceStrictAlgorithmSelection` (`integer`, Default `0`, iOS 18.5+ / macOS 15.5+)
    * `EnableCertificateRevocationCheck` (`integer`, Default `0`, iOS 9+ / macOS 10.7+)
    * `EnablePFS` (`integer`, Default `0`)、`TLSMinimumVersion` (Default `1.0`) / `TLSMaximumVersion` (Default `1.2`)
    * `PPK` / `PPKIdentifier` / `PPKMandatory` / `AllowPostQuantumKeyExchangeFallback`（RFC 8784 后量子预共享密钥及 iOS 26+ 后量子密钥交换支持）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VPN.IKEv2 | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/vpn/ikev2-data.dictionary)
