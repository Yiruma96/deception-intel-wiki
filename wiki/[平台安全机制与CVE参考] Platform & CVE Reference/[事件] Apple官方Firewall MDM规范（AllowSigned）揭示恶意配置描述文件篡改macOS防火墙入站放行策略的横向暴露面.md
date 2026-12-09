# [事件] Apple官方Firewall MDM规范（AllowSigned）揭示恶意配置描述文件篡改macOS防火墙入站放行策略的横向暴露面

* **攻击类型**：高危权限诱导 · macOS 恶意配置描述文件 / MDM 防火墙策略篡改与入站放行
* **活跃时间与地区**：2026-06（规范梳理归档） · 全球（适用于 macOS，其中 `AllowSigned` 与 `AllowSignedApp` 适用于 macOS 12.3+）
* **涉事软件与样本**：Apple Developer 官方设备管理载荷 `Firewall`（`object Firewall` / `object Firewall.ApplicationsItem`）；关键策略属性：`EnableFirewall`、`BlockAllIncoming`、`EnableStealthMode`、`AllowSigned`（允许内置已签名软件接收外部入站连接，macOS 12.3+）、`AllowSignedApp`（允许已下载的签名软件接收外部入站连接，macOS 12.3+）、`Applications`（受防火墙控制的应用连接列表）；支持配置通道：`Device channel (macOS)` 及本地手动安装（`Allow manual install: macOS`，`Requires supervision: N/A`、`Requires user-approved MDM: N/A`、`Allow multiple payloads: macOS`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导注册恶意 MDM 或触发系统级描述文件手动安装

* **行为序列与强迫交互**：
  1. 攻击者通过社会工程学手段（如伪造企业接入描述文件）诱导 macOS 目标用户安装恶意配置描述文件或注册至流氓 MDM 服务端，亦或利用已失陷的合法企业 MDM 管理控制台作为下发通道。
  2. 依据 Apple 官方 `Firewall` 规范，该策略载荷须存在于系统级配置描述文件（system-scoped profile）中，且同时支持通过 MDM 设备通道（`Device channel: macOS`）推送及在 macOS 上本地手动安装（`Allow manual install: macOS`），无需监管权限（`Requires supervision: N/A`）或用户批准的 MDM（`Requires user-approved MDM: N/A`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：静默下发或加载宽松的 Firewall 入站放行策略

* **行为序列与强迫交互**：
  1. 恶意配置描述文件在终端生效后，集中改写 macOS 内置应用层防火墙的策略配置：既可通过设置 `EnableFirewall` 控制防火墙启停，亦可借助 `AllowSigned`（macOS 12.3+ 允许系统内置签名软件接收外部入站连接）、`AllowSignedApp`（macOS 12.3+ 允许已下载的签名软件接收外部入站连接）及 `Applications`（按应用列表放行特定程序）定制宽松的入站连接白名单。
  2. 规范同时注明：若设备存在多个包含 `Firewall` 载荷的配置描述文件，系统会取所有设置中最严格的并集（most restrictive union of settings）；因此攻击者在仅存在自身恶意描述文件或无冲突严格策略的个人终端上，即可直接使宽松放行策略生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：启用远程服务或后门监听端口并建立直连控制

* **行为序列与强迫交互**：
  1. 在防火墙入站放行策略就绪后，攻击者于受控 Mac 本地开启 SSH、屏幕共享等内置系统服务（受 `AllowSigned` 放行规则覆盖），或运行自带有效代码签名的自定义远控后门程序（受 `AllowSignedApp` 或 `Applications` 列表放行）并监听外部端口。
  2. 外部控制端随后可直接向目标设备的监听端口发起入站连接，规避原有应用层防火墙的入站阻断与系统弹窗拦截，实现静默的持久化远程控制与内网横向访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Firewall | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/firewall)
