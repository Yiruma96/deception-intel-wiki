# [事件] 滥用Google日历自动入程与Teams外部聊天冒充IT凭证钓鱼

* **攻击类型**：跨平台协作与日程通道凭证钓鱼（Microsoft Teams 外部租户聊天冒充 IT 服务台 + Google Calendar 自动入程通知与 Google Forms / Google Drawings 跳转诱导）
* **活跃时间与地区**：2024 年底至 2026 年 6 月持续活跃 · 欧美及全球企业与个人用户 · 定量指标：Check Point 观测到 4 周内超过 4,000 封滥用 Google Calendar 通知的钓鱼邮件，波及约 300 个品牌（Google Calendar 全球用户超 5 亿、支持 41 种语言）；Palo Alto Networks Unit 42 披露 Cortex 遥测中 2026 年前 4 个月来自协作工具的钓鱼告警占全部钓鱼告警的 42%（此前 4 个月为 30%）
* **涉事软件与样本**：Microsoft Teams（外部租户联合 `*.onmicrosoft.com` 与非托管/个人账号外部聊天功能）、Google Calendar（`.ics` 日程文件与共享通知邮件）、Google Forms、Google Drawings；仿冒显示名 `IT Service Provider`、仿冒 Microsoft 登录门户（Cloaked Ursa 案例）、虚假 reCAPTCHA / 支持按钮、仿冒加密货币挖矿着陆页与比特币支持页面；关联威胁组织：Cloaked Ursa（又名 APT29、Cozy Bear、Midnight Blizzard）、UNC6692（Mandiant 追踪）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借道协作聊天与日历通知绕过邮件网关

* **行为序列与强迫交互**：
  1. **Microsoft Teams 外部租户直连触达**：攻击者利用企业默认开启的 Teams 外部联合（Federation）或非托管账号通信策略，注册与目标无业务关联的 Microsoft 365 租户（故意以 IT 支持团队、安全团队或托管服务提供商命名，如 `IT Service Provider` 对应的 `*.onmicrosoft.com` 租户）、使用与可信供应商或内部命名高度相似的仿冒域名（typosquatted domains），或在更高级场景中直接入侵合法服务商与合作伙伴账号以利用既有信任关系。
  2. 在周五下午等临近周末的工作收尾时段，攻击者直接向目标员工发起 Teams 外部聊天请求，消息绕过传统邮件网关直接出现在员工消息流（Feed）中。尽管 Teams 界面会标注 `External` 标签及外部人员提示，但员工习惯性信任内部协作工具而容易忽视告警。
  3. **Google Calendar 通知绕过**：在并行观测到的另一条协作通道钓鱼中，攻击者篡改邮件“sender”标头，使钓鱼邮件看似直接由 Google Calendar 代表已知合法联系人发出，并在邮件正文中附带链接或 `.ics` 日程邀请文件，借助平台通知机制穿透传统邮件安全策略。
* **真实诱骗原话 / 界面文案**：

> **【Teams 外部聊天请求界面与消息预览（Unit 42 模拟还原）】**
> * `"IT Service Provider (External) wants to chat with you!"`（IT 服务提供商（外部）想要与您聊天！）
> * `"Hi, this is the IT Department. We see an issue with your account."`（您好，这里是 IT 部门。我们发现您的账号存在问题。）
>
> **【原文转述话术】**
> * 2025 年 12 月，Mandiant 追踪的 UNC6692 团伙使用 Microsoft Teams 冒充 IT 服务台（IT helpdesk）人员，说服目标员工接受来自组织外部账号的 Teams 聊天邀请。

![阶段 1 实景（报告原图）：Microsoft Teams 外部账号冒充 IT Service Provider 发起聊天请求界面](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--7cf6172a1e_fd97cef3.png)

#### 阶段 2：诱导接受外部会话或经合法云文档中转跳转

* **行为序列与强迫交互**：
  1. **Teams 会话建立**：在 Teams 场景中，目标员工看到看似常规的 IT 通知且位于协作软件而非邮件中，遂点击 `Accept` 接受该外部聊天请求；“IT 技术人员”随后与员工保持数分钟对话以维持专业可信度。
  2. **Cloaked Ursa 链路发送恶意链接**：在 Unit 42 于 2024 年底披露的 Cloaked Ursa（APT29）行动中，攻击者利用受陷账号直接通过 Teams 聊天消息向目标发送恶意链接。
  3. **Google Calendar 链路中转演化**：在 Google Calendar 攻击链中，邮件或 `.ics` 文件最初直接链接至 Google Forms；当安全产品开始标记恶意日历邀请后，攻击者将中转载体演进为 Google Drawings，利用合法 Google 托管页面承接第一跳点击。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 对话建立后，冒充的“IT 技术人员”向员工解释系统检测到其账号存在登录异常（login anomaly），借此建立进一步交互理由。

#### 阶段 3：端内诱导批准 MFA 或跳转高仿登录与验证页

* **行为序列与强迫交互**：
  1. **MFA 推送诱导（UNC6692 / 典型 IT 冒充场景）**：在建立信任的数分钟对话过程中，“IT 技术人员”要求员工批准一条多因素认证（MFA）推送请求以“确认本人身份”，诱导受害者在无真实登录行为的情况下主动放行身份验证。
  2. **高仿 Microsoft 登录页重定向（Cloaked Ursa 场景）**：受害者点击 Teams 消息中的恶意链接后，被重定向至高仿微软合法登录门户（legitimate Microsoft login portals）的凭据窃取页面，被要求输入账号密码。
  3. **假 reCAPTCHA 与加密货币支持验证页（Google Calendar 场景）**：在 Google Forms 或 Google Drawings 中转页上，受害者被引导点击另一个伪装成虚假 reCAPTCHA 或支持按钮的链接，随后被转发至看似加密货币挖矿着陆页或比特币支持页面的页面，并被要求在页面上完成虚假的身份验证流程（fake authentication process）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * “IT 技术人员”要求员工批准多因素认证（MFA）推送提示以确认身份。
> * 在 Google Calendar 诱导的跳转链路中，页面引导用户点击伪装成虚假 reCAPTCHA 或支持按钮的链接，进入仿冒页面后要求其完成虚假认证流程、填写个人信息并最终提交支付详情。

#### 阶段 4：凭据窃取、后台接管与欺诈变现

* **行为序列与强迫交互**：
  1. **后台实时接管**：在 Teams 假冒 IT 人员仍继续与受害者寒暄周旋的几分钟内，攻击者已在后台利用获批的 MFA 认证或窃取的微软登录凭据完成企业身份接管（在 UNC6692 行动中进一步配合社会工程部署定制恶意软件套件）。
  2. **敏感数据与金融收割**：在 Google Calendar 衍生链路中，受害者无意间泄露的企业或个人敏感信息及支付细节被直接用于信用卡欺诈、未授权金融交易及其他违法变现活动；被盗信息亦被用于绕过受害者其他账号的安全验证机制，引发连锁账户沦陷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 1 实景（报告原图）：仿冒 Google Calendar 共享通知邮件示例，日历名称内嵌 -BTC- 金额诱饵与 Google Drawings 跳转链接](../../assets/report_screenshots/p2_cred/blog-checkpoint-com-157668c50d_f2d9c11d.png)

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: Microsoft Teams IT Impersonation Phishing (UNC6692)](https://unit42.paloaltonetworks.com/microsoft-teams-phishing)
  * [Check Point Blog: Google Calendar Notifications Bypassing Email Security](https://blog.checkpoint.com/securing-user-and-access/google-calendar-notifications-bypassing-email-security-policies)
