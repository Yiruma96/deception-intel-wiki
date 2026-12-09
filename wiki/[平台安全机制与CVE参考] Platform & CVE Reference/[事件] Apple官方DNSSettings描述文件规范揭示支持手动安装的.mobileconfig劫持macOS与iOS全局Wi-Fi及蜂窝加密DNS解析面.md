# [事件] Apple官方DNSSettings描述文件规范揭示支持手动安装的.mobileconfig劫持macOS与iOS全局Wi-Fi及蜂窝加密DNS解析面

* **攻击类型**：配置描述文件诱导与全局加密 DNS 劫持（利用支持手动安装且无需监管的 `com.apple.dnsSettings.managed` 描述文件，借 `DNSSettings` 与 `OnDemandRules` 同时接管设备 Wi-Fi 与蜂窝移动网络加密 DNS 解析）
* **活跃时间与地区**：2026 年 12 月 7 日（当前 Apple Developer 官方文档发布/页面时间戳；规范覆盖 `iOS 14.0–27.0`、`iPadOS 14.0–27.0`、`Mac Catalyst 14.0–27.0`、`macOS 11.0–27.0`、`visionOS 1.0–27.0`，自 OS 27 起标记为 Deprecated 并由 DDM `com.apple.configuration.network.dns-settings` 替代） · 全球 Apple 终端 · 官方接口文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及平台为 iOS（`14.0–27.0`）、iPadOS（`14.0–27.0`）、Mac Catalyst（`14.0–27.0`）、macOS（`11.0–27.0`）与 visionOS（`1.0–27.0`）；核心描述文件载荷类型与字段包括 `com.apple.dnsSettings.managed`、`DNSSettings`（必选属性 `DNSSettings.DNSSettings` 加密 DNS 服务器配置字典）、`OnDemandRules`（`[DNSSettings.OnDemandRulesElement]` 按需匹配域名规则数组，未设置时默认始终全局生效）、`ProhibitDisablement`（布尔值，默认 `false`，仅监管设备可用），以及 OS 27+ 声明式管理替代配置 `com.apple.configuration.network.dns-settings`；官方文档未披露具体在野恶意 `.mobileconfig` 样本文件名、签名证书、钓鱼域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装隐私加密或去广告描述文件引流

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方设备管理文档 *DNSSettings* 揭示加密 DNS 配置描述文件（`com.apple.dnsSettings.managed`）在手动安装模式下的高危网络劫持面；Apple 官方文档为协议与载荷规范说明，未收录在野具体钓鱼网站、伪装话术原文或分发域名。
  2. 在常见社工投递场景中，攻击者将预先构造好的恶意 `.mobileconfig` 配置文件包装为免费隐私保护 DNS、全网去广告配置或网络优化加速配置文件，诱导个人 macOS 或 iOS 用户直接通过浏览器或消息渠道下载到本地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用无需监管的手动安装机制诱导系统设置批准

* **行为序列与强迫交互**：
  1. 根据 Apple 官方 *DNSSettings* 的 `Profile availability` 能力矩阵，该载荷明确标注支持手动安装（`Allow manual install: iOS, macOS, visionOS`）、支持多载荷共存（`Allow multiple payloads: iOS, macOS, Shared iPad, visionOS`），且无需设备监管（`Requires supervision: N/A`）亦无需用户批准的 MDM 注册（`Requires user-approved MDM: N/A`）。
  2. 这意味着攻击者无需先诱导目标注册完整的 MDM 服务器，只需引导受害者下载 `.mobileconfig` 文件并在系统设置中点击手动安装与确认，即可在个人设备上合法落地加密 DNS 劫持策略（唯一受限项 `ProhibitDisablement` 仅在受监管设备上可禁止用户手动关闭）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发手动安装扩大化生效面，同时接管 Wi-Fi 与蜂窝 DNS

* **行为序列与强迫交互**：
  1. Apple 官方文档在 *Discussion* 章节特别披露了不同安装通道的生效边界差异：
     * 通过企业 MDM 下发时，该加密 DNS 设置仅作用于受管 Wi-Fi 网络（*When installed from an MDM, the setting only applies to managed Wi-Fi networks.*）；
     * 而当由用户在设备上手动安装时，该设置将同时接管蜂窝移动网络（*When installed manually, this setting also applies to cellular networks.*），使恶意手动描述文件的实际劫持范围覆盖 Wi-Fi 与蜂窝全网连接。
  2. 此外，配置中若未设置 `OnDemandRules` 数组，系统将始终全局应用该恶意加密 DNS 服务器配置；若攻击者在 `OnDemandRules`（与 VPN 载荷规则格式一致的 `[DNSSettings.OnDemandRulesElement]`）中配置特定域名列表，则可实现按指定目标域名精确触发劫持，降低对日常无关流量的干扰。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密 DNS 投毒与目标金融/更新域名钓鱼重定向

* **行为序列与强迫交互**：
  1. 描述文件生效后，受害者设备在 Wi-Fi 与蜂窝网络下发出的全局或目标域名查询均通过加密通道静默转发至 `DNSSettings.DNSSettings` 指定的攻击者恶意加密 DNS 服务器。
  2. 攻击者可在解析端对网银、加密货币交易所、企业单点登录或软件更新域名实施精准 DNS 投毒，将原本合法的域名解析结果无缝指向高仿钓鱼站点或恶意载荷分发服务器，且因 DNS 查询本身经加密配置路径发出，常规明文网络侧监测也更难察觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DNSSettings | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/dnssettings)
