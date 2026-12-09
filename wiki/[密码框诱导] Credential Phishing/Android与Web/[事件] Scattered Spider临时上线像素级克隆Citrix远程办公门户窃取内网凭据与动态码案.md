# [事件] Scattered Spider临时上线像素级克隆Citrix远程办公门户窃取内网凭据与动态码案

* **攻击类型**：临时短命仿冒门户（含 Citrix、Okta、Microsoft、Google、OneLogin 等远程办公与身份认证页）配合短信钓鱼（Smishing）与语音社工（Vishing）的双因素凭据劫持及远程控制投毒
* **活跃时间与地区**：2021 年末至 2025 年（Mandiant 于 2023 年 9 月披露早期三代钓鱼套件演进；Group-IB 于 2026 年发布长周期子簇溯源研究） · 主要操母语英语、位于美国与英国（SingleFile 网页归档产物暴露 PST 与 EDT 时区操作痕迹） · 涵盖通信与营销平台（2022 年 8 月致约 125 家 Twilio 客户受波及）、游戏企业（2023 年 1 月 Riot Games）、酒店博彩（2023 年 9 月 Caesars Palace 与 MGM Resorts）、交通枢纽（2024 年 9 月伦敦交通局 Transport for London）及英国零售商（2025 年 Co-op 与 Marks & Spencer）
* **涉事软件与样本**：仿冒单点登录与远程接入模板涵盖 Citrix（如针对 Asurion 的 Citrix 钓鱼页）、Okta（如针对 Verizon、Iterable 的 Okta 钓鱼页）、Microsoft（如针对 Audemars Piguet 的登录页）、Google（如针对 Intercom 的登录页）、OneLogin（如针对 KYC/AML 企业 Trulioo 的登录页），以及针对 Comcast、Fidelity Investments、Coinbase 的定制钓鱼页；钓鱼域名模板为 `{}-sso.[com|net]`、`sso-{}.[com|net]`、`{}sso.com.[com|net]`、`{}-help.com`、`{}-helpdesk.com`、`{}-servicedesk.com`、`{}-servicenow.[com|net]`、`servicenow-{}.com`、`{}-internal.com`、`{}-schedule.[ca|com]`；三代钓鱼套件包括 `EIGHTBAIT`（通过 Telegram 频道回传凭据并可投递 AnyDesk）及抓取目标真实认证页构建的第 2、第 3 代套件；配套工具含 Google Voice、Telnyx、DIGITS、SIP 改号服务、P1（"Press 1"）语音机器人、Snusbase/Apollo/RocketReach 情报库、RECORDSTEALER、ULTRAKNOT（Meduza stealer）、VIDAR、ATOMIC、CitrixReceiver/CitrixWorkspaceApp、AnyDesk（伪装为 `"runtime diagnostics"` 工具）、ScreenConnect、Splashtop、Rustdesk、ALPHV/BlackCat 与 DragonForce 勒索软件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准情报画像与“仅上线数分钟”的临战型钓鱼门户部署

* **行为序列与强迫交互**：
  1. Scattered Spider（UNC3944 / 0ktapus）并非单一集中式层级组织，而是由多个通常不超过 5 人的小型独立子簇组成的去中心化网络犯罪共同体；子簇在发动前通过泄露数据库搜索引擎（Snusbase）、窃密日志（stealer logs）、B2B 销售情报工具（Apollo、RocketReach）以及前期攻陷的内部通讯录/工单系统搜集员工姓名、工号与企业内部系统命名规范。
  2. 攻击者根据目标企业内部门户命名习惯注册高度逼真的仿冒域名（如拼接 `-sso`、`-servicenow`、`-helpdesk`、`-internal` 等后缀），并利用从目标企业真实认证页抓取克隆而来的第 2/第 3 代钓鱼套件，制作像素级仿冒的 Citrix（如针对 Asurion）、Okta、Microsoft、Google 或 OneLogin 登录门户。
  3. 为极力规避安全团队监测与域名封堵，Group-IB 观测到部分攻击子簇采取「临战秒级上下线」策略：仅在向企业员工拨打社工电话的**前一分钟**才将克隆钓鱼站点上线，一旦诱骗受害者成功提交一次登录凭据与动态码，便**立即下线**该钓鱼站点。
* **真实诱骗原话 / 界面文案**：原文未披露后台上线的公开界面文案（Telegram 黑市频道存在招募有经验语音社工呼叫员利用已窃取 Intercom 数据行骗及售卖 Google Voice 账号与 U-Haul POS 权限的广告）。

![阶段 1 实景（报告原图）：Group-IB 整理的 2022—2025 年 Scattered Spider 关键关联事件演进时间线，涵盖 Oktapus、Twilio、Riot Games、MGM/Caesars、TfL 及英国零售商案](../../assets/report_screenshots/p2_cred/www-group-ib-com-144f11e3a7_03d8016d.png)

#### 阶段 2：VoIP 伪装来电与短信轰炸同步施压引导访问克隆域名

* **行为序列与强迫交互**：
  1. 攻击者通过 Telegram 专用频道购入的 Google Voice 账号，或利用具备主叫号码欺骗能力的 SIP 服务、Telnyx、DIGITS 拨打员工电话，同时向员工手机发送配套短信钓鱼（Smishing）链接，实现“电话语音同步引导 + 短信直达链接”的双通道夹击。
  2. 通话中，攻击者以流利的英语（美音/英音）冒充企业 IT 支持、服务台或 HR 人员，巧妙引用通过公开情报或此前侦察电话（small talk）套取的企业真实内部系统故障（internal platform outage）作为背景背书，谎称需立即完成远程办公/系统诊断或账号核验，要求员工在通话期间直接点击短信中的仿冒 Citrix / SSO 链接。
  3. 针对电信运营商营业厅（如 Verizon、AT&T、T-Mobile 及其授权零售商）或内部人员，部分子簇还曾直接向 Comcast 员工开价 3,000 美元招募“内鬼（`"innys"`）”协助未授权访问，甚至线下盗窃门店员工 iPad 后再冒充内部部门致电门店套取锁屏密码。
* **真实诱骗原话 / 界面文案**：

> **【自动化语音过滤机器人（P1 Bot）及内部招募黑话（来自 Group-IB 披露）】**
> * P1 机器人语音指示接听者按键转接人工客服：`"Press 1"`（按 1 键 —— 用于筛选出焦虑且易顺从的潜在受害者后再由真人冒充帮助台或反欺诈部门回拨）
> * 针对电信员工的内部策反暗语：`"insiders"` / `"innys"`（向 Comcast 员工开价 `$3,000 USD` 招募内线协助绕过权限）
>
> **【原文转述话术】**
> * 攻击者在语音来电与同步短信中冒充 IT 或帮助台工作人员，声称需要针对目标员工设备运行诊断程序（`"running some diagnostics on the targeted employee's device"`），或援引企业内部平台真实发生过的服务中断事件博取信任，催促员工在电话指引下打开指定钓鱼域名。

#### 阶段 3：在克隆 Citrix/SSO 页面提交内网凭据、动态码并触发诊断工具伪装下载

* **行为序列与强迫交互**：
  1. 受害员工在手机或桌面浏览器打开临时上线的像素级克隆 Citrix（或 Okta/Microsoft/Google/OneLogin）单点登录门户后，按照页面提示及电话那头“IT 工程师”的实时指导输入企业域账号、密码及双因素认证动态码（OTP）。
  2. 在部分组合攻击流程（如针对 Comcast 员工的钓鱼页及 `EIGHTBAIT` 套件）中，受害者一旦在克隆登录页点击提交凭据，网页随即自动触发下载并诱导运行伪装为“运行时诊断工具（`"runtime diagnostics"`）”的合法远控软件 AnyDesk 可执行文件，使整个“IT 远程诊断”骗局显得无懈可击。
  3. 窃取到的凭据与动态码由套件实时发送至攻击者控制的 Telegram 频道或后端面板；一旦登录劫持成功，攻击者立即关闭克隆站点销毁痕迹。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼页伪装下载载荷名称（来自 Group-IB 实证分析）】**
> * `"runtime diagnostics"`（伪装的“运行时诊断”工具 —— 实际为提交凭据后自动触发下载的 AnyDesk 可执行程序）

#### 阶段 4：实时劫持内网会话、伪造身份联邦与云端数据窃取勒索

* **行为序列与强迫交互**：
  1. 获取凭据、MFA 会话或经 AnyDesk 控制终端后，攻击者结合目标所在地区的商业住宅代理（commercial residential proxy services）发起接入，使登录地点与受害员工日常所在城市一致以规避安全告警；随后迅速下载并安装 CitrixReceiver、CitrixWorkspaceApp、ScreenConnect、Rustdesk 等合法远程办公与运维客户端横向渗入内网。
  2. 攻击者使用官方客户端导出 HashiCorp Vault 凭据库、安装 CyberArk API PowerShell 模块转储特权密码库，并运行 Trufflehog、GitGuardian、MicroBurst 扫描内部 GitHub 仓库与 Azure 租户密钥，同时拉取 ULTRAKNOT（Meduza stealer）、VIDAR、ATOMIC 等窃密程序。
  3. 在云端持久化阶段，攻击者向 Microsoft Entra ID（原 Azure AD）添加恶意联邦身份提供商实施 Golden SAML 攻击，从而无需密码与 MFA 即可冒充组织内任何用户登录；此外还创建带公网 IP 且无安全监控代理的 Azure 虚拟机、滥用 Azure 串行控制台（Special Administration Console）横向移动，并篡改 Azure Data Factory 流水线将数仓与 SQL 数据库海量资料高速导出至攻击者 SFTP 服务器。
  4. 针对高价值企业目标，攻击者还利用受害企业自有的 AWS S3 存储桶托管恶意脚本，通过 Intune PowerShell 编排批量关闭防火墙与 Windows Defender ATP 后投递 ALPHV/BlackCat 或 DragonForce 勒索软件，并主动通过短信/邮件联系高管、潜入应急响应频道及留下勒索文本施压。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体威胁短信与勒索信逐字内容。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Connecting Scattered Spider: Defining A Cybercrime Collective Through Shared TTPs - Group-IB](https://www.group-ib.com/blog/connecting-scattered-spider)
  * [UNC3944 Leverages SMS Phishing Campaigns for SIM Swapping and Ransomware - Google Cloud](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware)
