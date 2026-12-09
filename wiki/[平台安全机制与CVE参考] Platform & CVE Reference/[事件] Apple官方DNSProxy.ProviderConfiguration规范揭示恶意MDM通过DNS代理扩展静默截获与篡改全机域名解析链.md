# [事件] Apple官方DNSProxy.ProviderConfiguration规范揭示恶意MDM通过DNS代理扩展静默截获与篡改全机域名解析链

* **攻击类型**：高危设备管理配置与全机域名解析劫持（恶意 MDM 下发 `DNSProxy` 描述文件载荷及自定义 `DNSProxy.ProviderConfiguration` 参数字典，利用系统级 DNS 代理网络扩展静默接管并篡改全机应用 DNS 解析）
* **活跃时间与地区**：2026 年 12 月 7 日（当前 Apple Developer 官方文档发布/页面时间戳；规范覆盖 `iOS 11.0–27.0`、`iPadOS 11.0–27.0`、`Mac Catalyst 11.0–27.0`、`macOS 10.15–27.0`、`visionOS 1.1–27.0`，自 OS 27 起标记为 Deprecated 并由 DDM `com.apple.configuration.network.dns-proxy` 替代） · 全球 Apple 终端 · 官方接口文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及平台为 iOS（`11.0–27.0`）、iPadOS（`11.0–27.0`）、Mac Catalyst（`11.0–27.0`）、macOS（`10.15–27.0`）与 visionOS（`1.1–27.0`）；核心协议对象与配置键包括 `DNSProxy` 描述文件载荷、`DNSProxy.ProviderConfiguration`（属性 `ANY` / `any`，即任意厂商自定义键值对字典 `Key/value pairs`），以及 OS 27+ 声明式管理替代配置标识 `com.apple.configuration.network.dns-proxy`；官方文档未披露具体在野恶意应用包名、TeamID、钓鱼域名、C2 地址或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装企业/网络加速描述文件引流

* **行为序列与强迫交互**：
  1. 本条目依据 Apple Developer 官方设备管理文档 *DNSProxy.ProviderConfiguration* 分析系统级 DNS 代理扩展配置字典在流氓 MDM 或受控管理链路被滥用时的静默域名劫持风险；官方文档为接口定义页，未收录在野具体钓鱼话术或分发站点原文。
  2. 攻击前置条件为攻击者通过社工诱导受害者安装恶意 MDM 描述文件（常伪装为应用内测解锁、企业办公接入、网络加速或安全认证配置文件），或者攻陷已有企业 MDM 管理通道，进而获取向目标 macOS/iOS 设备下发策略描述文件的控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：下发含自定义 ProviderConfiguration 的 DNSProxy 描述文件

* **行为序列与强迫交互**：
  1. 攻击者通过 MDM 向受管设备下发包含 `DNSProxy` 载荷的描述文件，并利用其中的 `DNSProxy.ProviderConfiguration` 字典注入自定义解析策略与远端节点参数。
  2. 根据 Apple 官方规范，在传统描述文件体系中（`iOS 11.0–27.0`、`macOS 10.15–27.0` 等），`DNSProxy.ProviderConfiguration` 仅定义了开放式的 `ANY`（`any`）属性，用于承载任意厂商自定义键值对（`Key/value pairs`），供关联的 DNS Proxy Provider 系统网络扩展读取与执行。
  3. 随着平台演进，Apple 已将该旧版描述文件字典在 `iOS 27+`、`iPadOS 27+`、`macOS 27+` 与 `visionOS 27+` 中标记为 `Deprecated`，并要求统一迁移至声明式设备管理（DDM）的 `com.apple.configuration.network.dns-proxy` 配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统底层静默激活 DNS 代理并绕开常规代理感知

* **行为序列与强迫交互**：
  1. `DNSProxy` 配置激活后，作为系统级网络扩展在底层透明运行；与传统 HTTP/HTTPS 代理不同，其不会以常规浏览器或 Wi-Fi HTTP 代理条目的形式暴露给普通用户。
  2. 设备上所有应用发出的域名解析请求均在系统网络栈底层被透明路由至 `ProviderConfiguration` 所指定的恶意 DNS 代理扩展与上游解析端，整个接管过程无需在每次域名请求时向用户弹窗确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全机解析轨迹窃听、隐蔽隧道与精准钓鱼重定向

* **行为序列与强迫交互**：
  1. 借助对全机 DNS 解析链路的透明截获，恶意 DNS 代理端可完整记录受害者设备的全量域名访问轨迹，并可利用 DNS 查询/响应承载隐蔽的 C2 通信隧道。
  2. 在收割阶段，攻击者可通过篡改特定网银、支付、交易所或企业登录域名的解析结果，将受害者访问合法域名的流量精准重定向至高仿钓鱼服务器，实施凭据窃取与中间人欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DNSProxy.ProviderConfiguration | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/dnsproxy/providerconfiguration-data.dictionary)
