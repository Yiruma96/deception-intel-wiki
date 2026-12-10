# [事件] 恶意macOS配置描述文件设置PayloadRemovalDisallowed制造管理员卸载壁垒并篡改系统快速安全更新与网络策略案

* **攻击类型**：配置描述文件滥用与防卸载持久化（macOS 系统级 `.mobileconfig` 锁权 × 安全更新削弱 × 网络/代理策略接管）
* **活跃时间与地区**：macOS 10.15 至 macOS 14+ 持续适用（Microsoft Defender for Endpoint macOS 文档更新至 2026 年 9 月 19 日；Omnissa macOS 设备管理文档持续维护） · 全球个人与企业 macOS 终端 · 技术机理与策略滥用分析档案（信源为企业设备管理与端点安全官方规范，未披露单一在野战役的受害统计）
* **涉事软件与样本**：
  * **核心载体与作用域**：macOS 配置描述文件（`.mobileconfig` / XML Property List），作用域支持用户级（User Profile）与设备系统级（`PayloadScope = System`）
  * **关键滥用策略键与载荷**：卸载锁定字段 `PayloadRemovalDisallowed = true`；设备限制载荷 `Restrictions`（`com.apple.applicationaccess`）中的 `Allow Rapid Response Security Updates`、`Allow Removal of Rapid Response Security Updates`、`Allow Configuration Profiles and Certificate Installation` 及 `Restrict System panes`（可隐藏/禁用 `Profiles`、`Security & Privacy`、`Software Update`、`Network` 面板）；更新控制载荷 `Software Update`（`Don't Automatically Check for Updates` 与更新延迟项）与安全策略载荷 `Security & Privacy`（Gatekeeper 级别与 OS 更新延迟）
  * **网络接管相关载荷**：`Content Filter`（第三方 Web 内容过滤与 Socket Filter 系统扩展）、`VPN`（App Proxy / Packet Tunnel 及手工/自动代理 `Proxy Server Auto Config URL`）、`System Extensions`（网络扩展、DNS 代理与 VPN 客户端），以及参考部署范式 `com.microsoft.wdav.mobileconfig`（`networkProtection.enforcementLevel`：`disabled | audit | block`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导获取并手动批准安装系统级 `.mobileconfig` 描述文件

* **行为序列与强迫交互**：
  1. 在未通过企业合规策略限制手动导入的场景下，macOS 允许用户直接下载并在「系统设置 → 隐私与安全性 → 描述文件（Profiles）」中手动批准安装第三方 `.mobileconfig` 文件。
  2. 攻击者通过伪装成网络优化、安全合规或系统服务配置的诱导页面分发构造好的系统级（`PayloadScope = System`）描述文件，引导用户在系统设置界面完成人工确认与部署。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启用 `PayloadRemovalDisallowed` 构筑管理员级卸载壁垒

* **行为序列与强迫交互**：
  1. 恶意描述文件在根配置字典中将 `PayloadRemovalDisallowed` 置为 `true` 并声明设备级系统作用域（`System`）。
  2. 描述文件生效后，系统在移除该配置时强制要求具备管理员权限或对应监管控制权；若受害者日常使用非管理员标准账户，将在图形界面中丧失自主卸载该描述文件的操作能力，形成持久驻留。
  3. 若同时叠加 `Restrictions` 载荷限制访问 `Profiles`、`Security & Privacy` 与 `Software Update` 系统偏好面板，将进一步阻碍受害者排查与自救。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：篡改安全更新与系统防护策略（削弱快速安全响应）

* **行为序列与强迫交互**：
  1. 攻击者在描述文件的 `Restrictions` 载荷中将 `Allow Rapid Response Security Updates` 设为禁用状态，直接阻断苹果紧急发布的快速安全响应补丁安装；亦可配合调整更新延迟天数（Major/Minor/Non-OS 更新延迟）或在 `Software Update` 载荷中关闭自动检查更新（`Don't Automatically Check for Updates`）。
  2. 结合 `Security & Privacy` 载荷与系统偏好设置限制，攻击者还可干预 Gatekeeper 来源策略或限制终端用户修改安全设置，延长终端暴露在已知漏洞与恶意载荷下的窗口期。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：植入系统级网络过滤、代理或 VPN 策略接管流量

* **行为序列与强迫交互**：
  1. 描述文件同步下发 `Content Filter`、`VPN`（应用层代理或 IP 隧道，附自定义代理服务器或 PAC 自动配置地址）或网络类 `System Extensions`（含内容过滤与 DNS 代理扩展），从操作系统底层接管浏览器与非浏览器进程的出站流量路由。
  2. 结合企业网络防护机制原理可知，若同时引导或配置浏览器禁用 QUIC 与 Encrypted Client Hello（ECH），第三方中间层即可借助明文 TLS `ClientHello` 识别完整访问域名并对全机网络通信实施持续审查或劫持；若配置为降级安全软件策略（如将安全防护 `enforcementLevel` 置为 `disabled`），则会进一步削弱端侧网络威胁拦截能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危 XML 配置结构特征**：macOS `.mobileconfig` 本质为可包含多组 `PayloadContent` 字典的 XML Property List。安全分析应重点审视以下高风险组合：根字典同时出现 `PayloadScope = System` 与 `PayloadRemovalDisallowed = true`；子载荷包含 `com.apple.applicationaccess` 等限制策略并禁用 `Allow Rapid Response Security Updates` 或锁定系统设置面板；以及非预期注入代理服务器、PAC URL、DNS 代理、VPN 隧道或内容过滤系统扩展。
* **合规参照与防御加固要点**：
  * **事前阻断手动导入**：在受管终端通过限制策略关闭 `Allow Configuration Profiles and Certificate Installation`，从源头禁止用户手工安装来源不明的描述文件与根证书。
  * **描述文件预审与完整性校验**：在安装前对外部 `.mobileconfig` 执行结构解析与格式核验（如使用 `plutil -lint` 检查合法性并审计全部 `PayloadType` 与 `PayloadRemovalDisallowed` 布尔值），对任何企图关闭快速安全响应更新、禁用系统防护或篡改全局网络代理的配置实施红牌告警。
  * **开启端点网络保护与防篡改**：通过受控 MDM 通道（如 Intune / Jamf Pro）部署端点网络保护强制阻断策略并开启防篡改保护，避免本地未授权配置覆盖企业安全基线。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Device Profiles: PayloadRemovalDisallowed & Rapid Response Security Updates Policy Controls - Omnissa Docs](https://docs.omnissa.com/macOS-Device-Management-VSaaS/ProfilesOverview)
  * [Microsoft Defender for Endpoint Network Protection & PayloadRemovalDisallowed System Profile Mechanics on macOS](https://learn.microsoft.com/en-us/defender-endpoint/network-protection-macos)
