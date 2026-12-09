# [APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具

* **攻击类型**：国家级 APT 鱼叉邮件与 ClickFix 命令诱导 · 批量滥用合法商业远程监控与管理（RMM）工具及链上寻址脚本远控
* **活跃时间与地区**：2024-11-13 至 2024-11-14（Proofpoint 观测 TA450 ClickFix 行动；2024-11-15 以色列国家网络局 INCD 通报）→ 2025 年持续活跃（CERT-FR / ANSSI 2025 态势报告收录）→ 2026-05-10（MalwareBazaar 捕获 ChainShell / TsundereBot 混淆 JS 载荷） · 波及中东至少 39 家机构（以金融业与政府部门为主）、以色列、欧洲及非洲目标；公开报告未披露具体直接经济损失金额
* **涉事软件与样本**：
  * **仿冒身份与发信基础**：冒充微软安全团队（发件邮箱 `support@microsoftonlines[.]com`，仿冒域名 `microsoftonlines[.]com`）
  * **滥用合法 RMM 工具**：`Level`（2024-11 ClickFix 行动首次观测投放）、`Atera` / `AteraAgent`、`SimpleHelp`、`ScreenConnect`、`PDQ Connect`（均带厂商正规数字签名）
  * **关联恶意载荷与本地实样**：`MuddyWater-ChainShell`（外部情报归属 `MuddyWater / Mango Sandstorm` 与 `ChainShell / TsundereBot`）；本地实样 `sysuu2etiprun.js`（`207,122` 字节 Node.js 脚本，依赖 `ws`、`ethers`、`crypto`、`os`、`child_process`，SHA-256：`bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f`，原始 ZIP 归档 SHA-256：`c2d3b7a0c59457613dc899cf5d44a442e78ba5c8f1fbb14a372f3a31a1bc2b86`）；同日并行变体 `VfZUSQi6oerKau.js`（`901.7 KB`，SHA-256：`c8589ca999526f247db4d3902ade8a85619f8f82338c6230d1b935f413ddcb3d`）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/MuddyWater-ChainShell_bedb882c6e2c_bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/MuddyWater-ChainShell_bedb882c6e2cf896.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充微软安全通告向政企机构投递鱼叉邮件

* **行为序列与强迫交互**：
  1. 2024-11-13 至 2024-11-14，伊朗关联组织 MuddyWater（Mango Sandstorm / TA450）使用自控邮箱 `support@microsoftonlines[.]com` 向中东至少 39 家机构（集中在金融和政府部门）发送英文鱼叉邮件。
  2. 邮件伪装为微软官方紧急安全更新通知，制造安全漏洞修复的紧迫感，取代此前常用的直接附件或外链投递阶段，为后续 ClickFix 手动执行铺路。
* **真实诱骗原话 / 界面文案**：

> **【仿微软安全通告邮件主题】**
> * `"Urgent Security Update Required – Immediate Action Needed"`（英语：“需要紧急安全更新——需立即采取行动”）
>
> **【原文转述话术】**
> * 邮件正文伪装成来自微软的安全更新通知，声称需要按其给出的一系列步骤操作以处置安全漏洞。

#### 阶段 2：ClickFix 引导以管理员权限打开 PowerShell 粘贴运行命令

* **行为序列与强迫交互**：
  1. 攻击者未依赖浏览器漏洞或传统宏文档，而是直接在邮件中采用 ClickFix 交互式社会工程学诱导，说服受害员工先以管理员权限启动本地 Windows PowerShell。
  2. 随后引导受害者从邮件正文中复制预设命令行并粘贴至提权后的 PowerShell 终端回车执行，直接绕过邮件网关附件拦截与常规下载告警。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者诱导目标首先以管理员权限运行 PowerShell，随后复制并执行包含在邮件正文中的命令，以完成所谓“安全更新”部署。

#### 阶段 3：静默安装合法 RMM 远控代理或链上寻址 JS 远控

* **行为序列与强迫交互**：
  1. 2024-11 行动中，受害者粘贴执行命令后，终端静默下载并安装合法商用 RMM 软件 `Level`；而在 2025 年 CERT-FR（ANSSI）观测的持续行动中，该组织同样批量滥用带正规数字签名的 `AteraAgent`、`SimpleHelp`、`ScreenConnect` 与 `PDQ Connect`。
  2. 在 2026-05 捕获的关联混淆 Node.js 变体（`sysuu2etiprun.js`）中，载荷先检测系统区域语言（匹配 `hy`、`az`、`be`、`kk`、`ky`、`ru`、`tg`、`uk`、`uz` 等代码则退出），再采集主机指纹并经 `ethers` 查询链上合约动态投票选定 WebSocket C2 端点建立加密通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（安装与链上通信均在后台静默完成）。

#### 阶段 4：混入正常 IT 运维流量维持持久访问与间谍窃密

* **行为序列与强迫交互**：
  1. 合法 RMM 代理落地后，攻击者无需自建或长期维护专用恶意 C2 基础设施，直接依托正常商业运维通道绕过防火墙规则与常规流量审计，降低暴露风险。
  2. 操作员借助 RMM 远控会话或 `SecureWebSocketClient` 下发交互式指令，持续实施内网横向探测、持久化驻留及政府与金融敏感数据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地实样混淆与自校验架构（`sysuu2etiprun.js`）**：文件带 UTF-8 BOM 头，采用 `obfuscator.io` 典型 IIFE 字符串数组（`e()`）与旋转校验架构，配合偏移包装函数 `f`/`g`、正则自检与 `try/catch` 异常吞没掩盖关键调用与字符串常量。
* **指纹采集与链上弹性寻址机制**：通过内置 `os` 模块与隐藏窗口 `execSync` 采集主机名、用户名、MAC 地址、系统版本、卷序列号（`Volume Serial Number`）、BIOS/UUID 及注册表 `MachineGuid` 并经 `crypto` 派生 `userId`；随后通过 `ethers` 只读合约接口投票解析候选地址，由 `SecureWebSocketClient` 结合 `crypto` 加密通道与 `new Function` 动态上下文完成内存指令执行，静态源码中未明文暴露合约地址、C2 URL 或 RMM 安装逻辑。
* **防御缓解要点**：在组织终端侧实施严格的应用控制策略阻断未经 IT 审批的商用 RMM 代理（`Level`、`AteraAgent`、`SimpleHelp`、`ScreenConnect` 等）静默安装，同时针对“邮件诱导提权运行 PowerShell + 外部脚本执行 `MachineGuid`/卷号采集及链上 RPC/WebSocket 通信”行为进行进程与网络联合拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CERT-FR / ANSSI: Cyber Threat Overview 2025 (PDF)](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-003.pdf)
  * [Proofpoint: State-Sponsored Actors Try ClickFix (TA450)](https://www.proofpoint.com/jp/blog/threat-insight/around-world-90-days-state-sponsored-actors-try-clickfix)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f`）：[bazaar.abuse.ch/sample/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f/](https://bazaar.abuse.ch/sample/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/MuddyWater-ChainShell_bedb882c6e2c_bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/MuddyWater-ChainShell_bedb882c6e2cf896.js`
  * 同目录关联实样解析：`[sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c.md`
