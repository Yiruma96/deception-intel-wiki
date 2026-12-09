# [APT] RomCom克隆Advanced IP Scanner与KeePass官网下载页及北约峰会诱饵植马

* **攻击类型**：双线 APT 间谍渗透与机会主义勒索攻击 · 近似域名克隆合法软件官网投递木马化安装器 / 防务外交议题鱼叉钓鱼与 Office 零日漏洞利用（`CVE-2023-36884`）
* **活跃时间与地区**：2022 年 5 月 – 2023 年 8 月（2022 年 5 月起现身 Industrial Spy 勒索软件；2022 年 10 月仿冒软件下载页定向渗透；2022 年 12 月劫持乌克兰国防部邮箱投毒；2023 年 6 月借北约/乌克兰世界大会诱饵利用 `CVE-2023-36884` 零日漏洞；2023 年 7 月切换至 Underground 勒索软件，8 月 8 日微软发布补丁） · 间谍活动主要针对乌克兰政府与军事机构以及涉及乌克兰事务的欧洲、北美防务与政府实体；勒索活动则无差别波及电信、金融等行业 · 涉及俄罗斯背景团伙 **Storm-0978**（又名 `DEV-0978` / **RomCom**）跨乌克兰、欧洲与北美的多波次并发攻势
* **涉事软件与样本**：伪装被木马化的合法软件包括 **Adobe** 产品、**Advanced IP Scanner**、**SolarWinds Network Performance Monitor**、**SolarWinds Orion**、**KeePass** 与 **Signal**；仿冒域名示例 `advanced-ip-scaner[.]com`；鱼叉行动使用**伪造 OneDrive 加载器（fake OneDrive loader）**及乌克兰世界大会/北约主题 Word/PDF 诱饵；利用零日漏洞 `CVE-2023-36884`（缓解注册表项 `FEATURE_BLOCK_CROSS_PROTOCOL_FILE_NAVIGATION`）；恶意家族与检出标识包括 **RomCom** 后门（`Trojan:Win32/RomCom`、`Trojan:Win64/RomCom`）、`Exploit:Script/Teefey`，勒索软件 **Industrial Spy**（`Ransom:Win32/IndustrialSpy`）、**Underground**（`.onion` 暗网勒索站）与 **Trigona**，以及横向移动工具 **Impacket**（`SMBExec` / `WMIExec`，检出 `HackTool:Win32/Impacket`、`HackTool:Python/Impacket`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双线社工引流（近似域名克隆软件官网 × 防务外交主题鱼叉邮件）

* **行为序列与强迫交互**：
  1. **仿冒软件下载站路线（2022 年 10 月起）**：Storm-0978 注册与常见网管、运维及加密通信工具拼写高度近似的恶意域名（典型示例为 `advanced-ip-scaner[.]com`），像素级仿冒 Advanced IP Scanner、KeePass、Adobe 产品、SolarWinds Network Performance Monitor、SolarWinds Orion 与 Signal 等官网下载页面，并通过钓鱼活动将乌克兰政府与军事机构人员引流至伪造站点。
  2. **可信政务邮箱劫持投毒（2022 年 12 月）**：据 CERT-UA 通报，Storm-0978 入侵一个乌克兰国防部电子邮箱账号并向外发送钓鱼邮件，附件中的诱饵 PDF 内嵌指向攻击者控制网站的链接，托管信息窃密恶意软件。
  3. **欧美防务峰会鱼叉钓鱼（2023 年 6 月）**：针对欧洲与北美的防务及政府实体发送鱼叉邮件，邮件及附件融合“乌克兰世界大会（Ukrainian World Congress）”与“北约（NATO）”议题，并嵌套伪造的 OneDrive 加载器（fake OneDrive loader）诱导目标打开文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒软件官网：使用如 `advanced-ip-scaner[.]com` 等近似拼写域名模仿合法软件官网，诱导用户下载安装伪装为正版 Advanced IP Scanner、KeePass、Adobe、SolarWinds 及 Signal 的木马化安装程序。
> * 政军防务鱼叉邮件与诱饵文档：冒用遭入侵的乌克兰国防部邮箱发信，或以“乌克兰世界大会（Ukrainian World Congress）”和“北约（NATO）”为主题构造钓鱼邮件、诱饵 Word/PDF 文档及伪造 OneDrive 加载页面，诱使防务及政府人员点击打开。

#### 阶段 2：下载运行捆绑安装器或触发 Office 零日漏洞（`CVE-2023-36884`）

* **行为序列与强迫交互**：
  1. 在仿冒官网场景下，受害者在假下载页面手动点击下载并运行木马化安装程序；安装器在前台正常完成合法软件安装以掩盖异常，后台则同步释放 RomCom 载荷（原档案记述）。
  2. 在 2023 年 6 月的北约/乌克兰主题鱼叉场景下，目标打开随附的恶意 Microsoft Word 文档或触发伪造 OneDrive 加载器后，无需额外复杂交互即触发尚未公开的远程代码执行零日漏洞 `CVE-2023-36884`（以及相关的安全特性绕过漏洞），直接完成代码执行（微软随后于 2023 年 8 月 8 日发布安全更新修复该漏洞）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗文案。

#### 阶段 3：植入 RomCom 后门、转储 SAM 哈希与横向渗透

* **行为序列与强迫交互**：
  1. 恶意载荷在受害主机落地并运行 `RomCom` 后门（或 2023 年 6 月行动中与 RomCom 高度相似的后门变体）及窃密模块，建立持久化远控能力。
  2. 在勒索入侵链路中，攻击者获取 `SYSTEM` 级系统权限后，利用 Windows 注册表导出安全账号管理器（SAM）配置单元以批量提取本地账户密码哈希（触发 `Export of SAM registry hive` 告警）。
  3. 随后借助 Impacket 框架的 `SMBExec` 与 `WMIExec` 模块在受害组织内网开展横向移动，扩大受控资产范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报凭据回传与双轨勒索收割

* **行为序列与强迫交互**：
  1. **间谍情报收割**：针对乌克兰及欧美政军防务实体，攻击者依托后门窃取高价值目标凭据与敏感信息，支撑后续更深层次的定向情报行动。
  2. **机会主义勒索变现**：针对电信、金融等行业的无关企业目标（微软发现 2023 年 6 月期间 Storm-0978 使用相同的初始载荷同步对非情报目标展开勒索攻击），攻击者在窃取敏感数据后投递 **Industrial Spy**、**Underground**（2023 年 7 月起启用、与 Industrial Spy 存在显著代码重合的更名变体）或 **Trigona** 勒索软件加密主机。
  3. 勒索载荷在主机释放勒索信，落款提及 `"Underground team"`，列出针对该目标的已窃取数据细节并附上 `.onion` 暗网勒索站点地址迫使受害方支付赎金。
* **真实诱骗原话 / 界面文案**：

> **【勒索信界面要素（原文描述）】**
> * 勒索信署名指向 `"Underground team"`，包含从受害组织窃取的具体数据摘要，并引导受害者访问 Underground 勒索软件对应的 `.onion` 暗网站点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Storm-0978 RomCom Espionage & Trojanized Installers](https://www.microsoft.com/en-us/security/blog/2023/07/11/storm-0978-attacks-reveal-financial-and-espionage-motives)
