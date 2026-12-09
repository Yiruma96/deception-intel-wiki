# [事件] Scattered Lapsus$ Hunters针对企业客服台架设克隆Zendesk单点登录门户窃取后台会话案

* **攻击类型**：面向企业客服支持团队的仿冒单点登录（SSO）凭据钓鱼与合法工单系统投毒投递 RAT 复合攻击
* **活跃时间与地区**：2025 年 5 月—2025 年 11 月（ReliaQuest 与 Infosecurity Magazine 于 2025 年 11 月披露，域名创建于此前 6 个月内，团伙在 Telegram 宣称行动将持续至 2026 年 1 月） · 美国与英国注册人信息，波及全球企业 SaaS 客户支持环境 · 已识别 40 余个仿冒及拼写抢注域名，前置关联受害方 Discord（2025 年 9 月 Zendesk 客服系统失陷，泄露姓名、邮箱、账单信息、IP 地址与政府签发证件信息）、Salesforce 与 Salesloft Drift（2025 年 8 月）及 Gainsight（2025 年 11 月）
* **涉事软件与样本**：伪装目标为客服平台 Zendesk 及目标企业品牌环境；披露仿冒域名特征包括 `znedesk[.]com`、`vpn-zendesk[.]com` 及嵌入多家企业品牌名的 `organization-zendesk.com` 形态（合计 40 余个）；域名注册基础设施一致采用 NiceNic 注册商、美英注册人联系信息及 Cloudflare 隐藏真实解析的域名服务器（Cloudflare-masked nameservers）；工单投递载荷包含远程访问木马（RATs）及其他恶意软件；攻击团伙以 `#ShinyHuntazz` 及 `Scattered Lapsus$ Hunters` 名义在 Telegram 宣示行动

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：批量抢注企业专属仿冒 Zendesk 域名并搭建虚假 SSO 门户

* **行为序列与强迫交互**：
  1. 攻击者（Scattered Lapsus$ Hunters 或效仿该战术的关联团伙）在约 6 个月内批量注册超过 40 个围绕 Zendesk 的拼写抢注与品牌仿冒域名，包括 `znedesk[.]com`、`vpn-zendesk[.]com`，以及将多个目标机构名称或品牌名与 Zendesk 拼接的 `organization-zendesk.com` 类域名，以大幅提升企业员工对链接的信任度。
  2. 所有被监测到的域名均呈现统一注册特征：通过注册商 NiceNic 注册、填写美国和英国注册人联系信息，并接入 Cloudflare 隐藏真实名称服务器及后端主机，且倾向于短周期启用后迅速停用或轮换新域名。
  3. 攻击者在部分仿冒域名上部署伪装的单点登录（SSO）门户页面（位于 Zendesk 认证流程之前），同时在 Telegram 频道公开预告正同步推进 3 至 4 条攻击线，声称将在 2025 年底假日季至 2026 年 1 月期间集中收割企业客户数据库。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 频道行动宣告原话（攻击者公开吹嘘与威慑言论）】**
> * `"Wait for 2026, we are running 3-4 campaigns atm"`（等着瞧 2026 年吧，我们目前同时在推进 3 到 4 场攻击行动。）
> * `"all the IR [incident response] people should be at work watching their logs during the upcoming holidays till January 2026 bcuz #ShinyHuntazz is coming to collect your customer databases."`（所有事件响应人员在接下来的假期直到 2026 年 1 月都得盯着日志上班了，因为 `#ShinyHuntazz` 要来收割你们的客户数据库了。）

#### 阶段 2：向目标企业合法 Zendesk 客服台直接提交恶意工单诱导

* **行为序列与强迫交互**：
  1. 与传统经由外部邮件网关投递钓鱼邮件不同，攻击者直接向目标企业运营的合法 Zendesk 客户支持门户提交虚假服务工单（fraudulent tickets），利用客服工单通道缺乏严格邮件安全过滤的盲区直接触达内部支持与帮助台（help-desk）工程师。
  2. 虚假工单采用针对客服团队工作场景高度定制的借口（pretexts），例如伪造「紧急系统管理请求」或「虚假密码重置查询」，并夹带指向仿冒 SSO 门户的钓鱼链接或诱使下载恶意附件的载荷，利用工单响应时效压力迫使客服人员点击核查或执行操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假工单通常伪装成紧急系统管理请求（urgent system administration requests）或虚假密码重置询问（fake password reset inquiries），以此诱导客服支持与帮助台人员交出登录凭据或点击/运行载荷使终端沦陷。

#### 阶段 3：进入克隆 Zendesk 单点登录门户输入高权限 SSO 凭据或触发 RAT 感染

* **行为序列与强迫交互**：
  1. 客服人员在合法 Zendesk 后台审阅工单时点击工单内链接，被引导至嵌有本企业品牌名称的仿冒 `organization-zendesk.com` 或 `vpn-zendesk[.]com` 页面；页面在进入 Zendesk 认证前弹出高仿企业单点登录（SSO）框，诱导客服代表输入企业 SSO 账号凭据，进而被后台截取认证信息。
  2. 在另一路工单诱骗分支中，伪造请求直接诱骗支持与帮助台工作人员在工作终端上运行载荷，使其终端感染远程访问木马（RATs）及其他恶意软件。
* **真实诱骗原话 / 界面文案**：原文未披露仿冒 SSO 登录界面的逐字 UI 文案。

#### 阶段 4：接管客服支持后台并大规模窃取下游客户敏感数据库

* **行为序列与强迫交互**：
  1. 一旦客服或帮助台高权限账号凭据被盗或终端被 RAT 控制，攻击者随即在企业网络及 SaaS 客户支持后台建立立足点，并进一步展开内网侦察（reconnaissance）、横向移动（lateral movement）与更广泛系统渗透。
  2. 参照该团伙此前于 2025 年 9 月攻陷 Discord 基于 Zendesk 的客服支持系统之先例，攻击者可借助已沦陷的客服平台直接导出海量下游客户敏感资料，包括用户姓名、电子邮箱地址、账单信息、IP 地址以及政府签发的身份证件信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Is Zendesk Scattered Lapsus$ Hunters' Latest Campaign Target? - ReliaQuest](https://reliaquest.com/blog/zendesk-scattered-lapsus-hunters-latest-target)
  * [Scattered Lapsus$ Hunters Take Aim At Zendesk Users - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/scattered-lapsus-hunters-zendesk)
