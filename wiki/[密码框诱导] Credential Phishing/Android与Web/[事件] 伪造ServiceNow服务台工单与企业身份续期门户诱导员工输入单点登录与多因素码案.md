# [事件] 伪造ServiceNow服务台工单与企业身份续期门户诱导员工输入单点登录与多因素码案

* **攻击类型**：密码框诱导（IT 服务台语音/短信 Vishing 社交工程 + 伪造品牌子域 Passkey/SSO 续期门户 + AiTM/设备码劫持 + 伪造 ServiceNow 订阅发票 BEC 欺诈）
* **活跃时间与地区**：2026 年 5 月 – 2026 年 9 月（Passkey/SSO 续期主题云端入侵自 2026 年 5 月起被持续监测；伴随的伪造 ServiceNow 年度订阅发票集群行动集中发生于 2026 年 8 月 3 日至 5 日）· 欧美地区（主要针对美国企业，覆盖 IT 服务、消费品、房地产与离散制造业等行业；8 月发票欺诈行动三天内滥用第三方邮件投递基础设施群发超 100 万封欺诈邮件）
* **涉事软件与样本**：
  * **威胁集群与关联敲诈品牌**：`Storm-3121`（关联 `ShinyHunters` 及 `Falcon` / `CL-CRI-1182` 勒索行动）、`Storm-3032`（即 Mandiant 追踪的 `UNC6671`，源自 `BlackFile` / `CL-CRI-1116` 分支并关联 `Helix` 勒索品牌），手法与松散网络犯罪联盟 `Cordial Spider` / `O-UNC-045` / `PREY-0058` / `Scattered Spider` 关联
  * **仿冒身份与服务主题**：组织内部 IT Help Desk、公司 CEO/CFO/总裁、Microsoft 登录门户、Microsoft Teams、Okta SSO、ServiceNow 年度订阅发票
  * **恶意域名（`<company name>.<malicious domain>[.]com` 子域模板与发票域名）**：`passkeyhelpdesk[.]com`、`secure-passkey[.]com`、`setupmypasskey[.]com`、`add-passkey[.]com`、`integratedsso[.]com`、`oktasession[.]com`、`syncmykey[.]com`、`portalsetuphub[.]com`；发票欺诈域名 `service-nowinc[.]com`、`domainlify[.]net`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：战前情报搜集与私人手机/高管伪造触达

* **行为序列与强迫交互**：
  1. **OSINT 侦察与横向内部消息（Storm-3032 / Storm-3121）**：攻击者在发起交互前从社交网络与职业档案平台大量收集目标企业员工名单与组织架构；在少数案例中，攻击者还利用已攻陷的企业账号通过 **Microsoft Teams** 向内部同事发送相同的 Passkey 更新诱饵。
  2. **私人手机语音/短信触达（Vishing + Smishing）**：攻击者绕过企业邮箱监控，直接向目标员工的**个人手机号码**拨打电话或发送短信，冒充所属企业的 IT 服务台（IT help desk），制造权限即将中断的紧迫感，要求立即更新通行密钥（Passkey）、MFA 或单点登录（SSO）配置。
  3. **关联集群：AI 定制百万封 ServiceNow 假发票（2026 年 8 月 3–5 日）**：同一时期另一关联行动利用生成式 AI 定制模板并冒用受害企业真实 CEO、CFO 与总裁姓名及邮箱签名，伪造“批准”意见与配套往来邮件对话串，冒充 ServiceNow 年度订阅账单向企业应付账款（AP）部门群发超 100 万封邮件诱导发起 ACH 银行转账。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（冒充 IT 服务台电话/短信催办）】**
> * 攻击者致电或向员工个人手机发送短信，自称为所属组织的 IT 服务台人员，催促员工立即更新其 Passkey、多因素认证（MFA）或单点登录（SSO）配置，声称否则将导致工作访问中断（avoid access disruptions）。
>
> **【伪造 ServiceNow 发票邮件声称要点】**
> * 邮件内附带有 `"approval"`（批准）字样与伪造邮件对话链的假发票，以目标公司高管名义要求财务人员支付 ServiceNow 年度订阅费的 ACH 转账。

#### 阶段 2：诱导跳转定制品牌子域的身份续期门户

* **行为序列与强迫交互**：
  1. 员工在私人手机上收到攻击者发来的短信链接后，点击进入专门注册的 Passkey/SSO/账号激活主题根域（如 `passkeyhelpdesk[.]com`、`oktasession[.]com`、`portalsetuphub[.]com`），其子域名动态拼接受害公司真实名称（`<company name>.<malicious domain>[.]com`），大幅提高针对性语音钓鱼的可信度。
  2. 落地页高度仿冒企业真实使用的 Microsoft 云端登录体验或身份配置门户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗文案。

#### 阶段 3：端内强迫交互（AiTM 窃密、设备码免密授权与自有 MFA 绑定）

* **行为序列与强迫交互**：
  1. **AiTM 凭据与会话窃取**：受害员工在仿冒微软登录页提交账号、密码及 MFA 验证码，由钓鱼面板实时中继截获。
  2. **Passkey 诱饵结合设备码钓鱼（无凭据绕过 MFA）**：在微软披露的另一起事件中，攻击者以更新 Passkey 为借口引导受害者完成 OAuth 设备码授权流程（device code authentication），全程无需窃取密码或 Cookie 即可使攻击者会话直接获得账号授权，绕过 MFA 防护。
  3. **自有 MFA 设备持久化**：利用窃取或既往泄露的凭据，攻击者第一时间向受害账号注册受其控制的新手机号、Authenticator 应用或基于软件的 OTP 令牌，将临时会话转化为无需受害人参与即可随时登录的长期通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体输入框或报错提示文案。

#### 阶段 4：云端侦察、Graph API 枚举与长时数据渗出

* **行为序列与强迫交互**：
  1. **非托管设备登录与 IP 轮换**：攻击者从非托管设备异常登录 `Microsoft Office Home`，并在整个攻击周期中刻意轮换基础设施，分别使用不同 IP 地址执行认证、侦察与数据渗出以规避单一网络特征告警。
  2. **Graph API 与邮箱元数据自动化测绘**：利用已建立的 MFA 持久化身份，通过 Microsoft Graph API 大规模清点租户内用户、组、权限、内部服务与高价值特权/服务身份，并利用 Exchange REST API 枚举邮箱消息、文件夹与附件元数据。
  3. **持续数小时至数日的数据窃取与勒索变现**：对 SharePoint Online、OneDrive for Business 及 Exchange Online 发起高容量文件与邮件下载，持续数小时乃至多日，最终服务于 `ShinyHunters`、`Falcon`、`Helix` 等敲诈品牌的数据勒索行动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From a Fake IT Ticket to Scattered Spider: Inside a Com-Affiliated Vishing Campaign - Bridewell](https://www.bridewell.com/insights/blogs/detail/from-a-fake-it-ticket-to-scattered-spider-inside-a-com-affiliated-vishing-campaign)
  * [Attackers Use Passkey Phishing to Hijack Microsoft Cloud Accounts - The Hacker News](https://thehackernews.com/2026/09/attackers-use-passkey-phishing-to.html)
