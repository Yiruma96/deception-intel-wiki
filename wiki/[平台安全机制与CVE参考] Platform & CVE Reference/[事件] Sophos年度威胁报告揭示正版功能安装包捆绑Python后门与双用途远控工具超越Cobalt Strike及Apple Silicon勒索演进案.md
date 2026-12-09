# [事件] Sophos年度威胁报告揭示正版功能安装包捆绑Python后门与双用途远控工具超越Cobalt Strike及Apple Silicon勒索演进案

* **攻击类型**：恶意广告捆绑安装器分发、合法双用途远控持久化及跨平台凭据窃取/勒索演进
* **活跃时间与地区**：汇总 2023 全年全球威胁遥测与应急响应数据，2024 年 3 月 12 日由 Sophos X-Ops 发布 · 重点波及全球中小企业（500 人以下）及跨平台办公终端（Windows、macOS、Linux、移动端） · 2023 年 Sophos IR 案件中 **超 75%** 为中小企业，**超 90%** 客户上报攻击涉及数据或凭据窃取，近半数恶意软件检出聚焦窃密；AgentTesla 占交付框架检出 **51%**；LockBit 在 MDR 勒索尝试中居首（约为次席 Akira 的近 3 倍）；2023 下半年远程勒索占比同比翻倍；macOS 商业窃密木马地下售价高达 **3,000 美元**；约 **15%** 被拦截垃圾邮件滥用 `onmicrosoft.com` 账号；移动端加密杀猪盘致 2023 年美国堪萨斯州一家小型银行因 CEO 挪用超 **1,200 万美元**追损而倒闭
* **涉事软件与样本**：初始访问与交付载体涵盖 Nitrogen（借 Google/Bing 恶意广告仿冒远程桌面与安全文件传输软件，正版安装包内捆绑恶意 Python 载荷并关联 BlackCat 勒索）、Pikabot、DarkGate、IcedID、Gozi、Qakbot（滥用 OneNote `.one` 附件）及 AgentTesla；双用途合法工具以 `AnyDesk`、`ScreenConnect`、`DWAgent`（持久化）及 `PsExec` 为代表（`AnyDesk` 与 `PsExec` 在 MDR 实战频次均超过 Cobalt Strike）；供应链与驱动滥用涉及 `NetSolutions RMM` 代理（5 起入侵，2 起落地 LockBit）、`AuKill`（滥用微软 Process Explorer 脆弱签名驱动）及经 WHCP 欺骗获取签名的恶意内核驱动；跨平台勒索与窃密家族涵盖泄露版 Apple Silicon 原生 LockBit macOS 变种、Cl0p（Linux 变种及 MOVEit/GoAnywhere 漏洞利用）、Raccoon Stealer、RedLine、Strela 及移动端 CryptoRom / 银行木马

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告、SEO 投毒与多轮社工引流

* **行为序列与强迫交互**：
  1. 随着 Microsoft Office 默认禁用互联网下载文档的 VBA 宏，MaaS 运营者全面转向 Web 恶意广告（Google/Bing 广告）、SEO 投毒，以及 PDF（内嵌模糊发票缩略图或跳转钓鱼二维码）、OneNote（`.one` 按钮触发脚本）与 MSIX 等新型投递载体。
  2. 在 Nitrogen 活动中，攻击者针对 IT 运维人员投放关键词广告，冒充正版开发商提供知名远程桌面支持软件及安全文件传输工具的仿冒下载页。
  3. 邮件与移动端社工同步升级：垃圾邮件发送者先伪装客户或快递员发起业务咨询、投诉或致电企业，待目标回复建立信任后再投递加密 Zip 恶意链接；移动端杀猪盘（CryptoRom）则借助交友软件与误发短信引流，将虚假加密应用先伪装为正常软件通过 Google Play / App Store 审核后再远程切换为欺诈交易界面，或直接诱导连接 Web3 钱包实施 DeFi 挖矿收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（交互式邮件与语音社工）】**
> * 攻击者冒充快递服务人员致电企业客户要求打开特定武器化邮件，或冒充业务客户先发送业务询盘与投诉邮件，待收到人工回复后再发送指向加密压缩包恶意文件的下载链接；部分 PDF 附件以模糊不清的账单发票缩略图与二维码诱使受害者点击或致电。

#### 阶段 2：“真假同包”功能安装包落地与隐蔽执行

* **行为序列与强迫交互**：
  1. 受害者从恶意广告导向的仿冒站点下载并运行安装程序后，安装包在前台正常部署并呈现出所宣传的合法可用软件，消除用户对假冒安装包的疑虑。
  2. 在合法安装流程掩护下，安装器于后台静默启动捆绑的恶意 Python 载荷，进而拉取远程控制 Shell（如 Meterpreter）与后续信标载荷。
  3. 针对受托管防护终端，攻击者亦借助托管服务商供应链（如利用 `NetSolutions RMM` 代理创建管理员账户）或滥用带合法数字签名的旧版脆弱内核驱动（如 `AuKill` 滥用 Process Explorer 驱动）与违规签名的 WHCP 驱动，在安全软件之前加载并尝试关闭端侧防护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双用途合法远控工具持久化驻留

* **行为序列与强迫交互**：
  1. 攻击者在获取初始落脚点后，逐步减少对高曝光度渗透框架的依赖，转而在受害主机部署或滥用 `AnyDesk`、`ScreenConnect`、`DWAgent` 等合法双用途远程协助与管理工具以维持长期访问控制。
  2. Sophos MDR 实战数据显示，合法双用途工具 `AnyDesk` 与 `PsExec` 在安全事件中的出现频次均已超过 Cobalt Strike，攻击者借企业常规 IT 运维工具的合法签名与日常流量特征隐匿横向移动与数据打包外传行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：地下访问权变现、凭据窃取与跨平台勒索收割

* **行为序列与强迫交互**：
  1. 窃取的企业凭据、浏览器 Cookie 与远程桌面访问入口被用于商业邮件欺诈（BEC）、云财务系统入侵，或由初始访问代理（Access Brokers）按国家、行业、域控数量与数据体量明码标价在地下犯罪论坛拍卖（例如比利时某律所 RDWeb 访问权以 2,000 美元起拍、3,000 美元一口价出售），同时存在买家长期发帖收购中小企业访问权及移动端恶意控制端。
  2. 面向 macOS 与跨平台终端的窃密木马（地下定价最高达 3,000 美元）大肆搜刮系统数据、浏览器凭据与加密钱包；最终攻击者通过内网未受控设备发动远程勒索，或利用跨平台语言编译的新变种（含原生适配 Apple Silicon 处理器的泄露版 LockBit macOS 变种及 Linux 变种）实施加密勒索。
* **真实诱骗原话 / 界面文案**：

> **【地下犯罪论坛初始访问权拍卖原话（Figure 2：比利时律所访问权）】**
> * `"RDweb = Download ICON , Connect to Remote Desktop / Industry = Law Firm, ADVOCATEN / Country = BE, Belgium / Domain Computers = 36 / Domain Controlers = 2 / Extra Info : 500 GB + On C:/ Driver / 600 GB + Data on Local Share With Important data / Start 2000$ / step 200$ / Blitz 3000$"`（“RDweb = 下载图标，连接远程桌面 / 行业 = 律所，ADVOCATEN / 国家 = 比利时 / 域内主机 = 36 / 域控 = 2 / 附加信息：C 盘 500GB+，本地共享含 600GB+ 重要数据 / 起拍 2000 美元 / 加价 200 美元 / 一口价 3000 美元”）
>
> **【地下犯罪论坛批量收购访问权原话（Figure 3）】**
> * `"I purchase access rights for small companies, various countries, details can be pm, escrow is always allowed"`（“收购各国小型企业访问权限，细节可私信，全程支持担保交易”）
> * `"Interested in company access, bankbot, HVNC, android bot"`（“求购企业访问权、银行木马、隐藏远程桌面 HVNC 及安卓肉鸡”）

![阶段 4 实景（报告原图）：地下犯罪论坛公开拍卖比利时小型律所远程桌面访问权（起拍 2,000 美元、一口价 3,000 美元）](../assets/report_screenshots/p1_perm/www-sophos-com-926b024bc8_8d39ad32.png)

![阶段 4 实景（报告原图）：地下犯罪论坛买家公开发帖求购各国中小企业访问权限及银行木马、HVNC 与安卓 Bot](../assets/report_screenshots/p1_perm/www-sophos-com-926b024bc8_78c2f64e.png)

---

### 真实样本静态逆向与代码对抗特征

* **“合法外壳 + 脚本载荷”双层解耦机制**：以 Nitrogen 为代表的捆绑式安装器不再依赖单一虚假报错，而是完整交付正版软件以规避人工怀疑，同时通过内嵌 Python 载荷动态拉取后续远控组件，弱化安装包的静态异常特征。
* **信任链借力（双用途工具与签名驱动对抗）**：攻击者借助自带有效签名的商业 RMM/远控工具（`AnyDesk`、`ScreenConnect`、`DWAgent`）与合法旧版脆弱内核驱动或违规 WHCP 签名驱动突破操作系统信任校验与端侧防护，使单纯依赖静态签名的查杀机制失效。
* **跨平台编译与防御纵深要点**：勒索与窃密家族正加速转向跨平台构建（覆盖 Apple Silicon 原生 macOS 与多架构 Linux）；端侧防护需重点治理未纳管设备接入、对未报备双用途远控守护进程及安装脚本外连实施行为审计，并强化外部暴露面 MFA 与 24/7 监控响应以缩短处置窗口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Sophos Threat Report: Trojanized Functional Installers Bundling Python Payloads, Dual-Use AnyDesk Persistence & Apple Silicon Threats](https://www.sophos.com/en-us/blog/2024-sophos-threat-report)
