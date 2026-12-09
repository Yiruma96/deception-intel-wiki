# [事件] 伪装AI助手与PDF阅读器的恶意NodeJS应用JustAskJacky内存无文件执行及GraphSpy与EtherRAT新威胁飙升案

* **攻击类型**：伪装应用执行与端侧交互诱骗 · 恶意 Node.js 内存执行（`JustAskJacky`）、设备码令牌钓鱼（`GraphSpy`）、恶意复制粘贴与区块链死信远控（`Phexia`、`EtherRAT`、`CastleRAT`）
* **活跃时间与地区**：2026 年 7 月全网端点观测数据，2026 年 8 月 20 日由 Red Canary（Zscaler 旗下）发布月度十强威胁榜 · 全球企业与个人 Windows / macOS / Linux 终端
  * 榜单定量变动：`ClearFake` 连续第 4 个月居第 1 位；`JustAskJacky` 自 2026 年 3 月以来首次重返前十并列第 4 位；`GraphSpy` 首登即并列第 4 位（系 2026 年继 5 月 `GraphRunner`、6 月 `Kali365` 后第 3 款入榜的设备码钓鱼工具）；`Phexia` 首登并列第 6 位（自 2025 年 11 月起追踪）；`EtherRAT`（最早 2025 年 12 月于 Linux 发现）与 `CastleRAT` 首登并列第 10 位
* **涉事软件与样本**：
  * `JustAskJacky`：基于 Node.js 的恶意桌面应用家族，伪装为 AI 助手、系统效率工具或 PDF 阅读器（2026 年 7 月最常伪装为 PDF 阅读器）
  * `GraphSpy`：开源浏览器界面初始访问与后渗透工具（仓库 `github.com/RedByte1337/GraphSpy`），针对 Entra ID 与 Microsoft 365
  * `Phexia`：macOS 模块化远控与窃密器（窃密部分参考 `MacSync Stealer`）；关联下载域 `gl1nto.spiintforge[.]ru`，Polygon 智能合约地址 `0xA3a603F8a454a9c905b4c579Bb72628F7C15C2A0`，公共 RPC `polygon[.]drpc[.]org`
  * `EtherRAT`：基于 Node.js 的跨平台远控木马；Windows 恶意 MSI 分发域 `reeemso[.]forwardbox[.]co[.]uk`，落地伪装为 `.ini`、`.tmp`、`.dat` 文件，利用公共以太坊 RPC 端点查询智能合约获取 C2
  * 同期关联威胁：`ClearFake`（借被入侵网站与虚假验证码驱动恶意复制粘贴，使用 EtherHiding）、`CastleRAT`（Python/C 双构建，借 `steamcommunity[.]com` 与自携带运行时 BYOR）、`Amber Albatross`（伪装免费软件安装包投放 PyInstaller 窃密器）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装软件引流与交互诱骗投递

* **行为序列与强迫交互**：
  1. **伪装桌面效率工具路径（`JustAskJacky`）**：攻击者将恶意 Node.js 应用伪装为实用 AI 助手、系统效率工具或 PDF 阅读器（2026 年 7 月以 PDF 阅读器伪装最为高频），诱导受害者主动下载并运行。
  2. **恶意复制粘贴诱骗路径（`ClearFake`、`Phexia`、`EtherRAT`）**：攻击者通过被入侵网站注入脚本展示虚假验证码（fake CAPTCHA）等社工诱饵，诱导 macOS 或 Windows 受害者手动复制并执行恶意命令行；`EtherRAT` 亦被观测到借助合法远控管理工具（RMM）或在 Linux 端利用服务端漏洞投递。
  3. **设备码身份钓鱼路径（`GraphSpy`）**：攻击者借助本地 Web 界面编排设备码钓鱼（device code phishing）流程，诱骗 Microsoft 365 / Entra ID 用户完成授权认证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内载荷释放、持久化与伪装驻留

* **行为序列与强迫交互**：
  1. **内存无文件执行（`JustAskJacky`）**：伪装应用在前台维持 PDF 阅读器或工具外观的同时，后台 Node.js 运行时直接在内存中执行任意指令与环境侦察，减少磁盘特征留存。
  2. **macOS 启动项驻留（`Phexia`）**：受害者执行诱骗命令后，脚本拉取远端载荷并通过 macOS LaunchAgent（配置 `KeepAlive` 与 `RunAtLoad`）建立重启持久化，每次登录自动触发编码脚本执行。
  3. **Windows 静默安装与文件伪装（`EtherRAT`）**：恶意复制粘贴链路在后台静默下载并安装恶意 MSI 包，落地后以 `.ini`、`.tmp`、`.dat` 等普通配置或数据扩展名掩盖自身。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：死信解析与区块链 C2 动态寻址（Dead Drop Resolution & EtherHiding）

* **行为序列与强迫交互**：
  1. 2026 年 7 月榜中 `ClearFake`、`Phexia` 与 `EtherRAT` 均采用 `EtherHiding` 技术，在初始执行后向以太坊、Polygon 或 BNB Smart Chain 的公开 RPC 节点查询预设智能合约或链上交易数据，于本地解码后获得下一阶段载荷地址、跳转节点或 C2 端点。
  2. 除区块链外，`Phexia` 同时结合 Telegram 与 Steam、`CastleRAT` 结合 `steamcommunity[.]com` 等受信任网络服务开展死信解析，使攻击者无需重编客户端即可动态轮换基础设施并混入常规 HTTPS 流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：凭据窃取、云身份接管与后续勒索延伸

* **行为序列与强迫交互**：
  1. **云端身份与数据收割（`GraphSpy`）**：窃取并滥用 Entra ID / Microsoft 365 访问令牌与主刷新令牌（PRT），执行 Windows Hello for Business（WHFB）密钥注册、篡改 MFA 方式，并外传 SharePoint、OneDrive、Outlook 与 Teams 数据。
  2. **终端控制与二次拓展（`JustAskJacky`、`Phexia`、`EtherRAT`、`CastleRAT`）**：开展主机侦察、键盘记录、屏幕截取、远程 Shell 控制、凭据窃取、横向移动及 Web 服务器劫持；报告指出 `EtherRAT` 曾作为勒索软件攻击的前置入口使用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **托管运行时与自携带解释器（Node.js / BYOR）**：`JustAskJacky` 与 `EtherRAT` 依托 Node.js 运行时分别实现内存指令执行与跨平台远控；`CastleRAT` 采用自携带运行时（Bring Your Own Runtime, BYOR）封装独立解释器，降低对宿主机预装环境的依赖。
* **模块化按需投递与持久化机制**：`Phexia` 采用模块化架构分批下发远控与窃密组件，并在 macOS 侧结合 `LaunchAgent` 的 `KeepAlive`/`RunAtLoad` 属性维持驻留。
* **去中心化与受信任平台死信寻址**：通过公共区块链智能合约（`EtherHiding`）及 Telegram/Steam 等高信誉服务托管编码后的 C2 地址，规避静态域名封禁并提升基础设施抗摧毁能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Intelligence Insights August 2026: JustAskJacky Malicious NodeJS Apps Masquerading as PDF Readers/AI Tools & Phexia/EtherRAT Debuts - Red Canary](https://redcanary.com/blog/threat-intelligence/intelligence-insights-august-2026)
