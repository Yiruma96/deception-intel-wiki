# [事件] macOS安全代理双.mobileconfig描述文件治理范式：分离预授完全磁盘访问、系统扩展、DNS Proxy与浏览器扩展策略边界剖析案

* **攻击类型**：高危系统配置描述文件（`.mobileconfig`）权限边界与浏览器强制扩展策略机制（防御治理基线与滥用风险对照）
* **活跃时间与地区**：2026 年（涵盖 macOS Big Sur 11、Monterey 12、Ventura 13、Sonoma 14、Sequoia 15、Tahoe 26、Golden Gate 27） · 全球企业受管及个人 macOS 终端 · ThreatDown（Malwarebytes 企业版）OneView 与 Nebula 官方 MDM 部署规范
* **涉事软件与样本**：ThreatDown OneView / Nebula Endpoint Agent、Apple Business Manager（Automated Device Enrollment）；官方配置描述文件 `Malwarebytes_Protection_profile_general.mobileconfig`（10 KB）、`Threatdown Protection - Malicious Web Access Control.mobileconfig`（4 KB）、`ThreatDown Browser Phishing Protection - Browser Extensions.mobileconfig`（5 KB）；受管浏览器偏好域 `org.mozilla.firefox`（`bpp@threatdown.com`、`https://cloud.threatdown.com/firefox/latest.xpi`）、`com.google.Chrome` 与 `com.brave.Browser`（扩展 ID `ajbghephkehcmphjmenfpkmjiolhjalk`）、`com.microsoft.Edge`（扩展 ID `jmnhicbkdlfeaimeidnpbbmgbgfobpel`）；配套 Cloudflare 证书

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受管 MDM 预置前提与双描述文件拆分架构

* **行为序列与强迫交互**：
  1. 在合规企业场景下，管理员先通过 Apple Business Manager 自动设备注册（ADE）将 Mac 纳入 MDM（如 Jamf Pro、Microsoft Intune、Addigy、Kandji 等）受管体系，并在安装 Endpoint Agent 之前预先推送配置描述文件，以避免逐台向终端用户弹出高危授权提示。
  2. 由于部分 MDM 平台限制单份描述文件仅能包含一个 Web Content Filter 载荷，官方将完整系统授权拆分为 `Malwarebytes_Protection_profile_general.mobileconfig` 与 `Threatdown Protection - Malicious Web Access Control (MWAC).mobileconfig` 两份文件协同下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：聚合预授系统级核心特权载荷

* **行为序列与强迫交互**：
  1. 通用描述文件（`Malwarebytes_Protection_profile_general.mobileconfig`）一次性聚合五类高危系统载荷：面向 Endpoint Agent Daemon 与 Real-Time Protection Daemon 的 4 项 TCC 完全磁盘访问（FDA）审批；EDR 与 DNS Proxy 系统扩展的安装审批及 macOS 12+ 静默卸载授权；EDR 所需的 Web 内容过滤审批；DNS Proxy 配置审批；以及 DNS Proxy 系统扩展所需的 Cloudflare 证书。
  2. MWAC 描述文件额外授予 Web Protection 系统扩展安装审批与 Web 内容过滤权限，用于拦截出入站已知恶意 IP 与域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨浏览器扩展强制安装策略下发

* **行为序列与强迫交互**：
  1. 浏览器防钓鱼保护（BPP）独立于上述双描述文件；若企业改由 MDM 统一托管，需先在 Nebula 策略配置中启用阻止端点代理自行安装扩展的选项，避免本地代理与 MDM 策略冲突。
  2. 管理员将面向 Firefox、Chrome、Brave 与 Edge 的属性列表（plist）合并至既有浏览器扩展管理配置或下发独立 `.mobileconfig`，浏览器重启后即完成强制安装，并自动禁用终端原有 Malwarebytes Browser Guard。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：策略边界与非受管终端滥用风险对照

* **行为序列与强迫交互**：
  1. 即便在合规托管场景下，若未限制 Chrome 与 Edge 的无痕模式，用户仍可在无痕窗口内停用受管扩展，需同步配置无痕模式策略以闭环防护。
  2. 从权限边界与端侧反诱骗视角审视，上述官方规范印证了 `.mobileconfig` 原生具备一次性打通完全磁盘访问、网络内容过滤、DNS 代理、根证书信任与四大浏览器强制扩展的高权聚合能力；任何脱离企业 MDM 托管、在网页端诱导个人 Mac 用户手动下载并输入管理员密码安装同类配置描述文件的行为，均等同于将终端全局网络与浏览器控制权移交外部实体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高敏描述文件载荷映射**：两份核心 `.mobileconfig` 分别承载 TCC/FDA、Allowed System Extensions（含静默卸载权限）、Web Content Filtering、DNS Proxy Configuration 与受信任证书载荷，集中体现 macOS 配置描述文件可静默代批底层安全边界的架构特性。
* **浏览器托管 plist 策略键结构**：浏览器扩展描述文件以独立偏好域下发强制安装策略——Firefox 域（`org.mozilla.firefox`）通过 `EnterprisePoliciesEnabled` 与 `ExtensionSettings` 指定 `installation_mode` 为 `force_installed` 及 `.xpi` 源地址；Chromium 系浏览器（`com.google.Chrome`、`com.brave.Browser`、`com.microsoft.Edge`）则通过 `ExtensionInstallForcelist` 绑定扩展 ID 与商店更新端点。端侧安全检测应将非企业 MDM 渠道落地且包含证书信任、网络过滤或浏览器强制扩展键的 `.mobileconfig` 视为高风险配置项予以拦截核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MDM Configuration Files (.mobileconfig) for macOS 11–27: Full Disk Access, System Extensions, DNS Proxy & Web Content Filtering - ThreatDown](https://support.threatdown.com/hc/en-us/articles/27686567899795-MDM-configuration-files-for-macOS-in-OneView)
  * [Deploying macOS Browser Extension Property Lists via MDM .mobileconfig Profiles across Chrome, Brave, Edge & Firefox - ThreatDown](https://support.threatdown.com/hc/en-us/articles/54278125108371-Browser-Phishing-Protection-MDM-deployment-on-macOS-Nebula)
