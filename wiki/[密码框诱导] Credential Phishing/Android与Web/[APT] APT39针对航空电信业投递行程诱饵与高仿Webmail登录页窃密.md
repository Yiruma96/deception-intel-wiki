# [APT] APT39针对航空电信业投递行程诱饵与高仿Webmail登录页窃密

* **攻击类型**：国家背景网络间谍与凭据窃取（鱼叉式网络钓鱼、仿冒机构与合法网络服务域名登录诱导、Outlook Web Access 凭据滥用及定制后门植入）
* **活跃时间与地区**：2014 年 11 月起持续活跃（2018 年 12 月被 FireEye/Mandiant 命名归因，2019 年 1 月公开披露，2020 年 9 月 17 日美国 FBI 与财政部 OFAC 联合发布安全通告及制裁） · 核心集中于中东及周边国家，波及亚洲、非洲、欧洲及北美超 30 个国家 · 至少 15 家美国企业（含存储数百万旅客记录的大型旅游服务公司）及全球数百名个人与机构遭入侵，造成数百万美元经济损失；OFAC 对伊朗掩护公司 Rana 及 45 名关联人员实施制裁
* **涉事软件与样本**：伊朗情报与安全部（MOIS）下属掩护实体 Rana Intelligence Computing Company（Rana）；组织别名 APT39、Chafer、Remexi、Cadelspy、ITG07；恶意软件与后门包括 `POWBAT`（特有变种）、`SEAWEED`、`CACHEMONEY`、`CLEARPIPE`、`QANAT`；WebShell 包括 `ANTAK`、`ASPXSPY`；内网探测与代理工具包括 `BLUETORCH`（端口扫描）、`REDTRIP`、`PINKTRIP`、`BLUETRIP`（SOCKS5 代理）、`nbtscan`；借用或重打包的合法/开源工具包括 `Mimikatz`（含修改重打包版本）、`Ncrack`、`Windows Credential Editor`、`ProcDump`、`PsExec`、`RemCom`、`xCmdSvc`、`WinRAR`、`7-Zip`；仿冒目标涵盖与受害者业务相关的合法网络服务、外部 Outlook Web Access（OWA）门户以及航空旅游、电信与高科技企业域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标侦察、伪装域注册与鱼叉投递

* **行为序列与强迫交互**：
  1. 伊朗情报与安全部（MOIS）通过掩护公司 Rana 长期锁定伊朗公民、异见人士、记者、邻国政府网络，以及中东与全球范围内的电信运营商、航空旅游企业、支撑旅游业的 IT 服务商与高科技机构。
  2. 攻击者预先注册与目标业务高度相关、外观仿冒合法网络服务及真实机构的钓鱼域名，用于承载后续诱导流量与 Web 登录界面。
  3. 向目标员工或特定个人发送携带恶意附件或超链接的鱼叉式钓鱼邮件，利用航空行程、差旅业务或机构相关服务主题诱导收件人点击交互。
  4. 除钓鱼外，攻击者亦同步扫描并利用目标对外暴露的脆弱 Web 服务器植入 `ANTAK`、`ASPXSPY` WebShell，或直接利用既有失陷凭据访问外部 Outlook Web Access（OWA）资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意链接跳转与诱导打开载荷 / 仿冒 Web 登录页

* **行为序列与强迫交互**：
  1. 受害者在终端点击鱼叉邮件中的仿冒域名超链接或打开恶意附件后，触发向攻击者控制基础设施的跳转或脚本执行。
  2. 在凭据窃取路径中，伪装站点向受害者展示高仿企业 Webmail（如 OWA）或目标相关合法网络服务登录框；在部分案例中，APT39 在获取初始访问后刻意在受害机构内网环境之外执行凭据收割（credential harvesting outside of a compromised entity's environment），以规避内网安全监控。
  3. 在载荷投递路径中，打开恶意附件或点击特定链接通常直接触发 `POWBAT` 后门变种感染落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿认证提交、后门立足与权限提升

* **行为序列与强迫交互**：
  1. 受害者在仿冒登录界面输入邮箱账号密码或 VPN 凭据后，凭据即被攻击者捕获并用于直接登录外部 OWA 或 VPN 接入点。
  2. 在成功植入载荷的终端上，APT39 部署定制后门 `SEAWEED`、`CACHEMONEY`、`CLEARPIPE` 及 `POWBAT` 变种建立稳定立足点，并通过 LNK 快捷方式、`QANAT`、计划任务（Scheduled Tasks）、启动文件夹（Startup Folder）及被盗 VPN 凭据维持持久化驻留。
  3. 攻击者使用重打包免杀版 `Mimikatz`、`Ncrack`、`Windows Credential Editor` 与 `ProcDump` 提取主机及域内凭据完成提权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内网探测、横向移动与客户/出行数据归档窃密

* **行为序列与强迫交互**：
  1. 攻击者运行 `BLUETORCH`、自定义脚本与 `nbtscan` 实施内网侦察，并借助 `RDP`、`SSH`、`SMB`、`PsExec`、`RemCom`、`xCmdSvc` 以及自研 SOCKS5 代理工具 `REDTRIP`、`PINKTRIP`、`BLUETRIP` 在内网主机间建立隧道与横向移动。
  2. 进入核心业务系统后，APT39 重点搜集电信企业的客户记录与通信数据，以及大型旅游服务机构掌握的个人身份信息与旅客行程（travel itineraries），以此实现对特定个人的持续追踪与监控。
  3. 窃取数据使用 `WinRAR` 或 `7-Zip` 压缩打包并在受害者 Web 服务器上暂存（Webserver Staging）后外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Mandiant 披露的 APT39 全生命周期攻击流程图（初始入侵、建立立足、提权、内网侦察、横向移动与持久化及数据归档回传）](../../assets/report_screenshots/p2_cred/cloud-google-com-d665eeee85_3a829574.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mandiant / Google Cloud Blog: APT39: An Iranian Cyber Espionage Group Focused on Personal Information](https://cloud.google.com/blog/topics/threat-intelligence/apt39-iranian-cyber-espionage-group-focused-on-personal-information)
  * [FBI Cybersecurity Advisory Press Release: Iranian Malware APT39 / Chafer](https://www.fbi.gov/contact-us/field-offices/boston/news/press-releases/fbi-releases-cybersecurity-advisory-on-previously-undisclosed-iranian-malware-used-to-monitor-dissidents-and-travel-and-telecommunications-companies)
