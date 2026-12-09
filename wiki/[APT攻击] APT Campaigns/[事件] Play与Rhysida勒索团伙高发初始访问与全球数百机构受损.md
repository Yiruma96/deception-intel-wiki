# [事件] Play与Rhysida勒索团伙高发初始访问与全球数百机构受损

* **攻击类型**：初始访问劫持与双重勒索（合法凭据滥用 / 远程服务与 RMM 工具入侵 / 合法远控驻留与数据加密勒索；核心战术涵盖初始访问、横向移动与影响）
* **活跃时间与地区**：Play（又名 Playcrypt）自 2022 年 6 月活跃，2024 年为全球最活跃勒索团伙之一，截至 2025 年 5 月 FBI 已掌握约 900 家受害机构，波及北美、南美、欧洲及澳大利亚（澳境首案见于 2023 年 4 月）；Rhysida 自 2023 年 5 月活跃，CISA 联合通报持续更新至 2025 年 4 月 30 日（涵盖至 2024 年 12 月调查）及 2025 年 6 月 4 日 · 覆盖教育、医疗、制造、IT、政府及关键基础设施等行业。
* **涉事软件与样本**：
  * **Play**：封闭式勒索团伙（每起攻击单独重编译载荷以生成唯一哈希）；利用 FortiOS、Microsoft Exchange 及 SimpleHelp 远程管理工具（RMM）漏洞（CVE-2018-13379、CVE-2020-12812、CVE-2022-41040、CVE-2022-41082、CVE-2024-57727）；复用合法工具与定制载荷（AdFind、BloodHound、PsExec、Cobalt Strike、SystemBC、Mimikatz、WinRAR、WinSCP、定制信息窃取器 GRIXBA/`Gt_net.exe`、`HRsword.exe` 等）；Windows 与 ESXi 变体分别添加 `.PLAY` 扩展名并投递 `ReadMe[.]txt` / `PLAY_Readme.txt`；联系邮箱为 `@gmx[.]de` / `@web[.]de`，配合 Tor `.onion` 泄露站；代表性样本 SHA-256 含 `47B7B2DD88959CD7224A5542AE8D5BCE928BFC986BF0D0321532A7515C244A1E`（`SVCHost.dll` 后门）、`75B525B220169F07AECFB3B1991702FBD9A1E170CAF0040D1FCB07C3E819F54A`（GRIXBA）。
  * **Rhysida**：勒索即服务（RaaS）分成模式（与 Vice Society / DEV-0832 存在活动相似性）；借助无默认 MFA 的外部 VPN 与 Gootloader 恶意软件切入；滥用合法远控与云工具（AnyDesk、PsExec、PuTTY、PowerShell、AZCopy、`StorageExplorer-windows-x64.exe`）及定制工具（程序名 `Rhysida-0.1`、Go 后门 PortStarter）；加密后追加 `.rhysida` 扩展名并投递 PDF 勒索信 `CriticalBreachDetected`；运营邮箱包括 `rhysidaeverywhere@onionmail[.]org`、`rhysidaofficial@onionmail[.]org`；代表性样本 SHA-256 含 `6633fa85bb234a75927b23417313e51a4c155e12f71da3959e168851a600b010`（伪装 `conhost.exe` 加密器）、`c4d5a0c3ea69b2f3af0784df143d2b6d38e7b833def9e84ae9a54b2d25a91f5a`（Gootloader）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部入口渗透与初始访问获取

* **行为序列与强迫交互**：
  1. **Play 团伙**：从暗网采购有效账户凭据，直接登录暴露在公网的 RDP 或 VPN 服务；同时利用未修补的 FortiOS、Microsoft Exchange 漏洞，并于 2025 年 1 月起联合初始访问代理利用 SimpleHelp 远程运维工具漏洞入侵多家美国机构。
  2. **Rhysida 团伙**：采取机会主义目标筛选策略，利用遭泄露的有效凭据认证未默认启用多因素认证（MFA）的企业内部 VPN 入口，或借助 Gootloader 恶意载体获取初始立足点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：内网探测、权限提升与合法远控驻留

* **行为序列与强迫交互**：
  1. **Play 团伙**：使用 AdFind、BloodHound 与自研 GRIXBA 测绘 Active Directory 与安全防护软件，调用安全/清理类工具禁用防病毒软件并抹除日志；结合 Cobalt Strike、SystemBC、PsExec 与凭证提取工具获取域管权限，借助组策略对象（GPO）批量分发载荷。
  2. **Rhysida 团伙**：大量采用“离地攻击（Living off the Land）”策略，依托系统原生管理命令、RDP 与 SSH（PuTTY）完成域信任与管理员枚举，提取域控凭据数据库（NTDS.dit），并部署合法远程桌面软件 AnyDesk 与后门工具维持持久化远控，同时清空系统与安全日志以隐藏踪迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：敏感数据外传与跨平台文件加密

* **行为序列与强迫交互**：
  1. **Play 团伙**：将窃取的业务与客户数据分卷压缩后通过 WinSCP 外传至攻击者账户；随后在 Windows 端采用间歇式 AES-RSA 混合加密（跳过系统文件）追加 `.PLAY` 后缀，在 ESXi 端则关闭全部运行中虚拟机并以 AES-256 加密虚拟磁盘与配置文件，同时篡改 ESXi 登录欢迎页展示勒索通告。
  2. **Rhysida 团伙**：利用 AZCopy 与云存储管理器等工具对接外部存储外传资料，在本地临时目录编排部署伪装为 `conhost.exe` 的加密器；通过 4096 位 RSA 结合 ChaCha20 算法对目标文件加密并追加 `.rhysida` 后缀，完成后触发隐藏窗口自删加密二进制文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：双重胁迫、定向致电施压与赎金收割

* **行为序列与强迫交互**：
  1. **Play 团伙**：勒索信（`ReadMe[.]txt` / `PLAY_Readme.txt`）不直接标明赎金数额与支付指引，而是要求每家受害机构联系专属的 `@gmx[.]de` 或 `@web[.]de` 邮箱谈判加密货币支付；此外，攻击者还会通过公开渠道搜集受害机构客服或技术支持电话，直接致电威胁公开失窃数据以施压付款，拒付则将资料发布至 Tor 泄露站。
  2. **Rhysida 团伙**：在受感染终端释放名为 `CriticalBreachDetected` 的 PDF 勒索信，内含每家受害机构专属识别码及访问 Tor 谈判门户的指引，要求支付比特币赎金以换取解密并阻止敏感数据公开。
* **真实诱骗原话 / 界面文案**：

> **【Play 团伙数据泄露站声明原话】**
> * "guarantee the secrecy of deals"（保证交易的保密性）
>
> **【原文转述话术】**
> * Play 团伙勒索信不写明初始赎金报价，要求受害机构通过专属 `@gmx[.]de` 或 `@web[.]de` 邮箱联络；并向机构内部电话（含帮助台与客服热线）致电，威胁公开被窃企业资料并催促支付加密货币赎金。
> * Rhysida 团伙通过 `CriticalBreachDetected` PDF 勒索信提供唯一机构识别码与 Tor 门户联系步骤，要求向指定钱包支付比特币赎金，否则公开外泄的敏感数据。

---

### 真实样本静态逆向与代码对抗特征

* **Play 单次重编译与跨平台加密设计**：Windows 与 ESXi 变体均在每次攻击前单独重编译以规避基于哈希的检测；Windows 端采用跳过系统文件的间歇加密提升破坏效率，ESXi 端支持通过参数控制排除特定虚拟机或跳过后缀检查，并通过修改宿主机欢迎界面强化勒索提示。
* **Rhysida 进程注入、明文勒索信与自毁对抗**：加密器为 MinGW/GCC 编译的 64 位 PE 文件，运行初期将载荷注入正在运行的系统进程以混淆执行上下文；加密完成后通过隐藏控制台自删载荷文件。其勒索信内容以明文硬编码于加密二进制中，且以 PDF 格式投递，为端侧基于静态特征的检测提供了明确锚点。
* **合法运维工具武器化共性**：两类团伙均高度依赖合法远程管理、云同步与域运维软件（如 SimpleHelp、AnyDesk、PsExec、WinSCP、AZCopy），防御侧需重点通过多因素认证（抗钓鱼 MFA）、远程工具白名单、网络分段、命令与脚本审计及不可变离线备份截断入侵链条。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Advisory AA23-352A: #StopRansomware Play Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-352a)
  * [CISA Advisory AA23-319A: #StopRansomware Rhysida Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-319a)
