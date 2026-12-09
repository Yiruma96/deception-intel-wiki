# [事件] Apple Platform Security《Virtual private network (VPN) security》（2026-01更新）：IKEv2与IPsec原生协议与恶意VPN描述文件流量劫持诱导

* **攻击类型**：网络配置描述文件与流量权限诱导（依托 Apple 原生低门槛 VPN 协议栈及 `.mobileconfig` 配置描述文件/代理 App 诱导建立全流量或按需劫持隧道）
* **活跃时间与地区**：Apple 官方文档更新于 2026 年 1 月 28 日，覆盖全球 `iPad`、`iPhone`、`Mac`、`Apple Vision Pro` 及 `Apple Watch` 设备（含 `iOS 26`、`iPadOS 26`、`macOS 26`、`tvOS 26`、`visionOS 26`、`watchOS 26` 量子安全增强特性）；原文为平台安全规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及原生支持协议与认证方式包括 `IKEv2/IPsec`（共享密钥、RSA 证书、`ECDSA` 证书、`EAP-MSCHAPv2`、`EAP-TLS`，26 系列系统起支持 `ML-KEM` 量子安全密钥交换）、App Store 第三方 `SSL-VPN` 客户端、`L2TP/IPsec`（`MS-CHAPv2` 口令 + 共享密钥，macOS 额外支持 `RSA SecurID` 与 `CRYPTOCard`）、`Cisco IPsec`（macOS 支持口令/`RSA SecurID`/`CRYPTOCard` + 共享密钥与证书）；部署模式涵盖 `VPN On Demand`、`Per-app VPN` 及受监管设备的 `Always On VPN`（配合 `Apple Configurator`、`Apple School Manager` 或 `Apple Business`）；诱骗载体形式为恶意 `.mobileconfig` VPN 配置描述文件及山寨 VPN 代理 App；无特定公开样本哈希或域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低门槛原生 VPN 架构与高诱饵分发生态

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方《Virtual private network (VPN) security》（2026 年 1 月 28 日更新）并结合恶意描述文件诱导风险模型整理，原文未披露具体在野受害者案件或特定欺诈话术。
  2. Apple 官方文档指出，安全网络服务（VPN）在 `iPad`、`iPhone`、`Mac`、`Apple Vision Pro` 与 `Apple Watch` 上通常仅需极少配置即可启用，系统原生支持 `IKEv2/IPsec`、`L2TP/IPsec`、`Cisco IPsec` 及来自 App Store 的 `SSL-VPN` 客户端，且 `iOS 26` / `macOS 26` 等新一代系统还支持为 `IKEv2/IPsec` 配置 `ML-KEM` 附加密钥交换以提供量子安全保护。
  3. 正因为系统原生提供了高度自动化、低操作门槛的配置下发能力，既有安全归档指出，灰黑产与网络攻击团伙常借助外部网页或社交群组，以“免费高速加速”“游戏专线”“跨境办公/企业远程一键接入”等为诱饵，向用户分发恶意 `.mobileconfig` VPN 配置描述文件或仿冒代理应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导双击安装 `.mobileconfig` 或批准 VPN 配置授权弹窗

* **行为序列与强迫交互**：
  1. 受害者下载并双击恶意 `.mobileconfig` 描述文件，或运行第三方代理应用触发系统的“添加 VPN 配置”授权请求。
  2. 在系统设置或弹窗提示下，受害者输入设备登录密码或点击允许安装 VPN 配置，完成从端外引导到系统级网络配置落地的权限授信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用 `VPN On Demand` 与托管级流量接管机制

* **行为序列与强迫交互**：
  1. 根据 Apple 官方规范，Apple 平台支持三种核心 VPN 部署形态：
     - **`VPN On Demand`**：面向基于证书认证的网络，支持通过 VPN 配置描述文件指定特定域名在访问时自动按需触发 VPN 连接（支持 `iOS`、`iPadOS`、`macOS`、`tvOS`、`visionOS`）；
     - **`Per-app VPN`**：由设备管理服务（MDM）为指定托管应用及 `Safari` 中的特定域名精细化绑定独立 VPN 隧道（支持 `iOS`、`iPadOS`、`macOS`、`visionOS` 及受监管 `watchOS`）；
     - **`Always On VPN`**：面向经 `Apple Configurator`、`Apple School Manager` 或 `Apple Business` 监管的 `iOS`、`iPadOS`、`visionOS` 设备，无需用户手动开启即可在接入蜂窝网络或 Wi-Fi 时自动将全部 IP 流量经默认 `IKEv2` 加密隧道回传至控制端服务器，并赋予控制端对进出流量的全面监控、过滤与互联网访问限制权限。
  2. 在恶意诱导场景中，攻击者正是利用 `.mobileconfig` 中的 `VPN On Demand` 域触发规则（或配合恶意 MDM 监管下的 `Always On VPN` 机制），在用户毫无感知的情况下持久化拉起恶意 `IKEv2/IPsec` 或代理隧道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全机/特定域名流量引流、DNS 劫持与中间人窃密

* **行为序列与强迫交互**：
  1. 恶意隧道建立后，受害者设备的 DNS 解析与目标域名或全机网络流量被静默重定向至攻击者控制的恶意网关。
  2. 攻击者借此对明文通信、应用元数据与访问轨迹实施流量嗅探与 DNS 投毒钓鱼；若在描述文件安装阶段同步诱骗用户信任了伪造根 CA 证书，还可进一步针对加密连接实施 HTTPS 中间人解密与凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Virtual private network (VPN) security - Apple Support](https://support.apple.com/guide/security/vpn-security-sec802e8ab55/web)
