# [事件] 滥用Trello真实看板协作邀请挂载伪装财务讨论链接诱导企业员工输入单点登录凭据案

* **攻击类型**：滥用合法 SaaS 协作平台通知基础设施的嵌入式凭据钓鱼（Trello 真实看板协作邀请邮件 + 看板内嵌外链重定向收割企业凭据，采用与 Canva 嵌入式钓鱼一致的手法）
* **活跃时间与地区**：2026 年 3 月（ctrl:cyber 于 2026 年 3 月 27 日发布安全通告）至 2026 年 5 月（eSentry 于 2026 年 5 月 11 日发布预警） · 全球范围 · 定量指标：已在多个组织间大规模观测到该起攻击活动（observed at scale across multiple organisations / on a large scale across multiple organizations）
* **涉事软件与样本**：被滥用合法平台：Trello / Atlassian 基础设施；确认 IOC 模式：发件地址 `invitation-do-not-reply@trello.com`、伴随二次验证邮件发件地址 `noreply+[random_string]@id.atlassian.com`（系攻击者创建看板流程的副产物）、发件显示名 `[internal_user] de [company_name]`、邮件主题 `[internal_user] de [company_name] invited you`、共享看板名称 `Financial & Operational Impact Discussion`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒用内部同事名义创建 Trello 财务看板并发送官方邀请

* **行为序列与强迫交互**：
  1. 攻击者利用合法的 Atlassian 服务创建共享 Trello 看板，将看板命名为高度贴合企业核心业务与敏感财务议题的 `Financial & Operational Impact Discussion`，并将发件显示名构造为目标组织内部人员与公司名称组合 `[internal_user] de [company_name]`。
  2. 随后，攻击者滥用 Trello 正常的看板邀请功能，通过官方发件地址 `invitation-do-not-reply@trello.com` 向多家目标组织的员工批量发送真实有效的看板协作邀请邮件。由于邮件直接源自合法 Trello 基础设施且发信主题符合日常协作格式，极易绕过传统邮件安全控制并让收件人误以为是同事发起的正常业务协作。
  3. **伴随验证邮件副产物**：部分目标用户在收到邀请后，还可能收到一封来自 `noreply+[random_string]@id.atlassian.com` 的后续 Atlassian 验证码邮件。该邮件本身并非恶意载荷，很可能是攻击者在创建看板过程中触发的平台机制副产物。
* **真实诱骗原话 / 界面文案**：

> **【Trello 真实看板邀请邮件伪装字段（ctrl:cyber & eSentry 确认 IOC）】**
> * 邮件主题：`"[internal_user] de [company_name] invited you"`（[内部员工] 来自 [公司名称] 邀请了您）
> * 发件人显示名：`"[internal_user] de [company_name]"`
> * 发件人地址：`"invitation-do-not-reply@trello.com"`
> * 共享看板名称：`"Financial & Operational Impact Discussion"`（财务与运营影响讨论）

#### 阶段 2：诱导打开真实共享看板并接触内嵌恶意链接

* **行为序列与强迫交互**：
  1. 受害员工基于对 `invitation-do-not-reply@trello.com` 官方发件信誉及伪装同事姓名的信任，打开邀请邮件并接受加入名为 `Financial & Operational Impact Discussion` 的 Trello 共享看板。
  2. 在看板内容内部，攻击者已预先嵌入了恶意钓鱼链接，采用与 Canva 风格嵌入式钓鱼（Canva-style embedded phishing）一致的手法，将外部钓鱼入口隐藏在看似正常的 SaaS 协作看板内容中。
* **真实诱骗原话 / 界面文案**：原文未披露看板内部按钮或卡片的具体逐字文案。

#### 阶段 3：点击看板内嵌链接跳转凭据收割页面

* **行为序列与强迫交互**：
  1. 当目标员工在 Trello 看板界面点击内嵌的恶意链接后，浏览器随即被重定向至攻击者部署的外部凭据收割页面（credential-harvesting pages）。
  2. 该着陆页进一步诱导受害者输入其企业账号、企业邮箱及相关复用账号的登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露重定向后凭据收割页面的具体界面文案。

#### 阶段 4：窃取企业凭据并用于账户接管与横向移动

* **行为序列与强迫交互**：
  1. 攻击者捕获受害者提交的企业账号、邮箱密码或跨系统复用凭据后，即可用于实施企业账户接管（account compromise）。
  2. 借助窃取的合法企业凭据，攻击者可进一步在受害组织内部网络与 SaaS 环境中开展横向移动（lateral movement）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ctrl cyber - Trello Phishing Campaign Credential Harvesting via Board Invitation](https://ctrl.co/security-advisory/trello-phishing-campaign)
  * [eSentry - Trello Phishing Campaign Credential Harvesting via Board Invitation Abuse](https://www.esentry.io/articles/critical-trello-phishing-campaign---credential-harvesting-via-board-invitation-abuse)
