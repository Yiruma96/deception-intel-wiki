# [事件] Scattered Spider UNC3944语音社工企业IT帮助台重置MFA接管零售与航空巨头

* **攻击类型**：语音社工（Vishing）冒充企业员工欺骗 IT 帮助台重置密码与 MFA 令牌，叠加 MFA 疲劳推送轰炸、SIM 卡劫持及勒索软件勒索
* **活跃时间与地区**：2022 年至今（CISA 联合公告 AA23-320A 于 2023 年 11 月 16 日首发、2025 年 7 月 29 日结合截至 2025 年 6 月的 FBI 调查更新；Google GTIG 于 2025 年 5 月发布专项加固指南） · 主要针对美国、加拿大、英国、澳大利亚等英语国家（近年亦波及新加坡与印度）大型企业及其外包 IT 帮助台 · 覆盖电信、BPO、科技、金融服务（2023 年末集中袭击）、餐饮服务（2024 年 5 月）、游戏、酒店与媒体娱乐等行业；GTIG 统计 2025 年截至 5 月数据泄露站（DLS）受害机构中零售业占比升至 11%（2024 年约 8.5%、2022—2023 年为 6%），2025 年初英国多家零售企业遭遇 DragonForce 勒索未遂/入侵事件
* **涉事软件与样本**：伪装及仿冒域名模式包括 `targetsname-sso[.]com`、`targetsname-servicedesk[.]com`、`targetsname-okta[.]com`、`targetsname-cms[.]com`、`targetsname-helpdesk[.]com`、`oktalogin-targetcompany[.]com`；攻击者复用的合法远程运维与隧道工具包括 Fleetdeck.io、Level.io、Mimikatz、Ngrok、Pulseway、Screenconnect、Splashtop、Tactical.RMM、Tailscale、TeamViewer、Teleport.sh、AnyDesk；恶意软件家族包括 AveMaria（又称 WarZone）、Raccoon Stealer、VIDAR Stealer、Java 远控木马 RattyRAT、ALPHV（BlackCat）、RansomHub（UNC3944 曾于 2024 年担任其关联方）及 DragonForce 勒索软件；数据外传站点涉及 MEGA[.]NZ、Amazon S3 与 Snowflake 数据云

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源与黑市情报画像及多轮试探性摸底核验流程

* **行为序列与强迫交互**：
  1. 攻击者（Scattered Spider / UNC3944 / Scatter Swine / Oktapus / Octo Tempest / Storm-0875 / Muddled Libra）选定具备大型内部或外包 IT 帮助台（help desk）的大型企业为目标，先通过企业面向 B2B 的公开网站、社交媒体、公开个人身份信息（PII）、商业情报工具以及泄露数据库搜集目标员工姓名、工号、岗位角色、出生日期、社会安全号末四位等身份校验要素。
  2. 攻击者亦会在地下黑市（如 Russia Market）直接采购员工或外包承包商账号凭据，或先攻陷与多家下游企业连通的第三方外包服务商。
  3. 在正式接管账号前，攻击者通常分多通电话实施递进式社工试探（layered social engineering over several calls）：先致电帮助台摸清密码重置所需核验的流程与字段，再继续致电普通员工或帮助台套取目标高权限员工对应的专项校验答案；同时对目标手机号实施 SIM 卡劫持（SIM swap），诱骗电信运营商将受害者号码转移至攻击者控制的 SIM 卡，以拦截后续短信验证码与语音回呼。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在初期试探通话及并发短信钓鱼中，常假冒公司 IT 或帮助台人员联系员工以套取账号凭据、核验问题答案或一次性口令（OTP），或谎称员工机器未合规、未向内部管理系统正常上报状态，要求其下载安装远程管理软件。

![阶段 1 实景（报告原图）：Google GTIG 披露的 UNC3944 全球目标地域分布热力图，聚焦美、加、英、澳及印度、新加坡等地区](../../assets/report_screenshots/p2_cred/cloud-google-com-2c770aad3f_b5bd03f8.png)

#### 阶段 2：冒充员工致电 IT 帮助台或经 Teams 渗透突破口令重置审核

* **行为序列与强迫交互**：
  1. 掌握目标员工 PII、用户名及帮助台验证话术后，攻击者使用语音通信（Vishing）直接致电目标企业内部或外包 IT 帮助台，冒充该名高权限员工（或 IT 人员），利用帮助台依赖出生日期、SSN 末四位等公开/泄露 PII 即可放行的核验漏洞，说服客服代表为其重置账户密码，并将原绑定的多因素认证（MFA）令牌转移或重新注册至攻击者控制的独立设备上。
  2. 除语音来电外，攻击者亦利用 Microsoft Teams 等企业协同工具从外部租户发起聊天，将外部账号显示名伪装为包含 `"help"`、`"helpdesk"`、`"support"`、`IT Support` 或 `ServiceDesk` 的内部支持人员身份，直接联系企业员工索要凭据、OTP 验证码或引导访问仿冒 `*-helpdesk.com` / `*-sso.com` 页面。
  3. 面对部分启用推送式 MFA 的企业，攻击者持续高频发送 MFA 推送通知（MFA fatigue / push bombing），迫使员工因疲惫或误操作点击 `"Accept"` 确认放行；在极少数场景下，攻击者甚至以人肉搜索（doxxing）或极具攻击性的威胁语言恐吓员工配合操作。
* **真实诱骗原话 / 界面文案**：

> **【协作平台伪装身份标识与推送诱骗关键词（来自 GTIG 与 CISA 原文披露）】**
> * Microsoft Teams 外部伪装账号显示名包含关键词：`"help"` / `"IT Support"` / `"ServiceDesk"` / `"helpdesk"` / `"support"`（伪装内部帮助台支持人员）
> * MFA 疲劳轰炸诱导用户点击的认证提示按钮：`"Accept"`（接受）
>
> **【原文转述话术】**
> * CISA 指出攻击者通过语音通话冒充员工，说服 IT 或帮助台人员提供敏感信息、重置员工密码，并将员工的 MFA 迁移至攻击者掌控的另一台设备（`"Posed as employees to convince IT and/or helpdesk staff to provide sensitive information, reset the employee's password, and transfer the employee's MFA to a device they control on separate devices."`）。
> * GTIG 披露攻击者在协同工具、短信与电话中还会假冒 IT 通知员工其密码和/或 MFA 需要重置、索取设备上的有效 OTP、诱导审批访问特定系统的权限请求，或在罕见情况下以公开个人隐私（doxxing）与激烈恐吓言辞胁迫受害者顺从。

#### 阶段 3：绑定攻击者 MFA 设备并接管企业 SSO 租户与高权持久化

* **行为序列与强迫交互**：
  1. 帮助台完成密码重置与 MFA 改绑后，攻击者立即在受害企业的单点登录（SSO）环境（如 Microsoft Entra ID、Okta）中注册由其完全掌控的新 MFA 令牌，并修改条件访问策略（如将恶意账户/设备加入豁免列表或篡改可信命名位置）以绕过后续二次校验。
  2. 攻击者使用本地代理网络与住宅/商业代理隐藏登录来源 IP，并轮换主机名规避异常登录检测；同时在受害企业终端上部署 AnyDesk、ScreenConnect、TeamViewer、Splashtop、Pulseway、Fleetdeck.io、Level.io、Tactical.RMM、Tailscale、Ngrok、Teleport.sh 等合法远程监控与管理（RMM）工具及 RattyRAT 等远控木马以巩固持久化。
  3. 历史行动中，攻击者还曾向受害企业 SSO 租户添加恶意联邦身份提供商（federated identity provider）并启用自动账号关联（automatic account linking），从而可任意伪造身份属性免密登录租户内任意账号，即使员工修改密码仍无法将其逐出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内网侦察、潜伏监听应急响应并大批量拖库或部署勒索软件

* **行为序列与强迫交互**：
  1. 站稳脚跟后，攻击者重点检索 SharePoint 站点、凭据存储文档与表格、用户配置与 MFA 注册手册、网络拓扑图、VMware vCenter 基础设施、备份系统及 VPN 配置指南，并运行 ADRecon、ADExplorer、SharpHound、Mimikatz、Raccoon Stealer、VIDAR Stealer 等工具枚举 Active Directory 并窃取代码仓库、代码签名证书与源代码。
  2. 在云与虚拟化横向渗透阶段，攻击者启用 AWS Systems Manager Inventory 发现目标并迁移至既有或自建的 EC2/云虚拟机（未安装企业安全与日志代理的影子主机），借 ETL 工具集中归集多源数据；在多起案件中，攻击者直奔受害企业的 Snowflake 账户，在短时间内并发执行数千条查询批量导出海量数据，并外传至 MEGA[.]NZ 或美国数据中心（如 Amazon S3）。
  3. 为反制安全团队调查，攻击者长期检索目标企业的 Slack、Microsoft Teams 与 Microsoft Exchange Online 邮件及聊天记录，甚至直接混入安全团队的应急响应与处置电话会议（incident remediation and response calls），实时掌握猎杀进度并在环境中新建后门账号（配合虚假社交媒体主页背书）开辟新入口。
  4. 完成数据窃取后，攻击者近期常部署 DragonForce 勒索软件加密企业 VMware ESXi 虚拟化服务器，随后通过 TOR、Tox、电子邮件或加密通信工具向受害企业索要双重要挟赎金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段勒索信具体逐字内容。

![阶段 4 实景（报告原图）：Google GTIG 绘制的 UNC3944 完整攻击生命周期图，涵盖初始突破、立足点建立、持久化/提权/横向移动/内网侦察循环及数据窃取与勒索收尾](../../assets/report_screenshots/p2_cred/cloud-google-com-2c770aad3f_48d13109.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Advisory AA23-320A: Scattered Spider (Updated Jul 2025)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
  * [Google GTIG: Defending Against UNC3944](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-proactive-hardening-recommendations)
