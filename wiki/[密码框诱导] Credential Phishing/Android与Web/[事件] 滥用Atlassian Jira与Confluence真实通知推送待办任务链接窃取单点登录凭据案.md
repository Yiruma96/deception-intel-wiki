# [事件] 滥用Atlassian Jira与Confluence真实通知推送待办任务链接窃取单点登录凭据案

* **攻击类型**：密码框诱导（Credential Phishing）——滥用合法 Atlassian（Jira / Confluence）实例内置通知与页面跳转机制绕过安全邮件网关（SEG），经模糊文档预览页或项目邀请链接导向高仿 Microsoft / OneDrive / 企业单点登录页窃取凭据（部分活动亦投递恶意软件）
* **活跃时间与地区**：已观测至 2026 年 2 月（Gurucul 扫描记录日期为 2026 年 2 月 18 日；Cofense 披露样本含 2023 年版权页脚的变体）；全球多组织波及，重点针对政府机构与企业实体；在受 Microsoft、Cisco IronPort、Proofpoint、Trend Micro 等多层安全邮件网关防护的环境中均检出绕过案例（原始报告未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **被滥用合法服务**：Atlassian Jira（内置 `invite` 邀请与 `comment` 评论自动通知功能）、Atlassian Confluence（自定义页面跳转 `atlassian.net/l/cp/...`）、Google Translate 代理域名（`translate.goog`，后端托管于 Glitch / Netlify）
  * **仿冒目标品牌**：SharePoint（邮件伪装标题）、Microsoft / Microsoft 365、OneDrive、企业单点登录（Corporate Login）门户
  * **恶意 URL 与关联 IP（IOC）**：
    * `hxxps://remittancepaymentnotification[.]atlassian[.]net/l/cp/mTeibV2o`（IP：`104.192.142.18`）
    * `hxxps://csb--p44y4q-netlify-app[.]translate[.]goog/?_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=wapp`（IP：`142.251.163.132`）
    * `hxxps://prism--thin--fear-glitch-me[.]translate[.]goog/remittanceex[.]html`（IP：`172.253.122.132`）
    * 报告实景图地址栏可见：`marshy--humble--polish-glitch-me.translate.goog/creditalertex.html?_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en-US&_x_tr_pto=wapp`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用合法 Atlassian 通知与汇款/项目伪装绕过邮件网关

* **行为序列与强迫交互**：
  1. **变体一（汇款通知诱导，Cofense 披露）**：攻击者在邮件正文中借用 `SharePoint` 标题增强可信度，并暗示一笔款项（`"Payment"`）正在处理中，诱导收件人点击邮件中的 `"Review Document"` 按钮核查详情，借此将流量引向托管在 Atlassian 域下的中转页面。
  2. **变体二（Jira 原生通知诱导，Gurucul 披露）**：攻击者自建或控制合法的 Atlassian Jira 实例，采取“低频慢速（low and slow）”策略，滥用 Jira 内置的 `"invite"`（邀请）与 `"comment"`（评论）自动通知功能向全球政府与企业目标发送看似常规的项目更新通知，邀请员工查阅文档或加入新任务。由于邮件直接由真实 Jira 服务器发出并携带有效数字签名，得以直接穿透 Microsoft、Cisco IronPort、Proofpoint、Trend Micro 等多家安全邮件网关（SEG）及垃圾邮件过滤器。
* **真实诱骗原话 / 界面文案**：

> **【邮件伪装标题与引导按钮（Cofense 披露）】**
> * `"SharePoint"`（用于邮件正文增强可信度的标题）
> * `"Payment"`（用于暗示款项正在处理中的诱饵关键词）
> * `"Review Document"`（查看文档——邮件正文诱导点击按钮）
>
> **【原文转述话术（Gurucul 披露 Jira 通知变体）】**
> * 邮件伪装为常规项目动态通知，要求收件人查看文档或加入新任务（`"ask the user to view a document or join a new task"`）。

#### 阶段 2：在真实 Atlassian 托管页面展示模糊文档与预览按钮

* **行为序列与强迫交互**：
  1. 在 Cofense 披露的攻击链中，受害者点击邮件内的 `"Review Document"` 按钮后，首先被导向托管于真实 Atlassian 域名（如 `remittancepaymentnotification[.]atlassian[.]net/l/cp/mTeibV2o`）的着陆页。
  2. 该页面背景呈现模糊处理的文档缩略图，并在页面上设置 `"Preview Document Here"` 按钮；当用户将鼠标悬停或点击该按钮时，页面将其重定向至最终的凭据窃取落地页。
* **真实诱骗原话 / 界面文案**：

> **【Atlassian 托管中转页按钮文案（Cofense 披露）】**
> * `"Preview Document Here"`（在此预览文档）

#### 阶段 3：跳转 Google Translate 代理托管的高仿微软/企业登录框窃密

* **行为序列与强迫交互**：
  1. 点击 `"Preview Document Here"`（或 Jira 通知邮件中的链接）后，受害者离开 Atlassian 域名，被导向最终钓鱼页面。在 Cofense 捕获的案例中，该页面混杂了 SharePoint、Confluence、Microsoft/OneDrive 与 Google 等多品牌元素，并通过 Google Translate 在线翻译代理域名（`*.translate.goog`）加载来自 Glitch 或 Netlify 的钓鱼前端。
  2. 实景页面标题为 `Sharing Link Validation`，顶部保留 Google Translate 栏与蓝色 `OneDrive` 导航栏，中央展示微软四色徽标与 `"Verify Your Identity"` 卡片，宣称用户收到一份 `412.2KB` 的安全文件并要求输入接收该文件对应的专业邮箱凭据以解锁下载；Gurucul 披露的 Jira 变体同样将用户导向与 Microsoft 或企业官方登录页高度一致的仿冒站点。
  3. 受害者在表单中输入企业邮箱与密码后，凭据即被攻击者窃取，后续可被用于入侵企业内网、窃取政府公民敏感数据或企业知识产权，甚至在部分投递载荷的分支中进一步引发勒索软件或数据擦除（Wiper）破坏。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Microsoft / OneDrive 身份核验页界面文案（Cofense 实景截图）】**
> * `"Sharing Link Validation"`（浏览器标签页标题：共享链接验证）
> * `"Verify Your Identity"`（验证您的身份）
> * `"You've received a secure file"`（您收到了一份安全文件）
> * `"412.2KB"`（附带 PDF 图标的伪造文件大小提示）
> * `"To receive and download this Docx file, please enter specific professional email credentials that this document was sent to."`（要接收并下载此 Docx 文件，请输入发送该文档所对应的专业邮箱凭据。）
> * `"Enter email"`（输入框占位符：输入电子邮件）
> * `"Next"`（下一步按钮）
> * `"© 2023 Microsoft Privacy & Cookies"`（底部版权伪装）

![阶段 3 实景（报告原图）：通过 translate.goog 代理加载的高仿 Microsoft / OneDrive 身份核验钓鱼页，以接收 412.2KB 安全 Docx 文件为由诱导输入企业邮箱凭据](../../assets/report_screenshots/p2_cred/cofense-com-fdae75c95b_974364b2.png)

*(注：Cofense 原始网页配图中另有两张插图实际内容分别为 `Secureproofpoint.html` 邮件与 `USPS_invoice_EA19788988US.xls` 宏文档诱饵，经人工核图确认与本案正文所述的 SharePoint 汇款邮件及 Atlassian 模糊文档页不符，故不予嵌入。)*

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Threat Actors Abuse Atlassian, Bypass Multiple Secure Email Gateways - Cofense](https://cofense.com/blog/threat-actors-abuse-atlassian-bypass-multiple-secure-email-gateways-segs)
  * [Spam campaign abuses Atlassian Jira, targets government and corporate entities - Gurucul](https://gurucul.com/latest-threats/spam-campaign-abuses-atlassian-jira-targets-government-and-corporate-entities)
