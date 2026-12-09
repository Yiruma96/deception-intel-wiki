# [事件] 攻击者武器化Atlassian Jira与Confluence协作通知管道诱导研发人员登录反向代理SSO窃密案

* **攻击类型**：密码框诱导（Credential Phishing） · SaaS 协作通知管道滥用（Platform-as-a-Proxy, PaaP）与托管页面重定向凭据窃取（针对企业邮箱/Office 365 与协作平台账号）
* **活跃时间与地区**：2026 年 2 月—4 月（Cisco Talos 披露 GitHub 与 Jira 管道滥用，2026 年 2 月 17 日单日峰值观测；Abnormal AI 披露 Confluence 托管钓鱼邮件攻击） · 全球企业与医疗机构 · Talos 连续 5 天遥测显示来自 `noreply@github.com` 的邮件中 **1.20%** 主题含 `"invoice"` 诱饵，2026 年 2 月 17 日峰值期约 **2.89%** 的 GitHub 外发邮件涉此滥用活动
* **涉事软件与样本**：合法 SaaS 基础设施与邮件管道 `GitHub`（发信源 `out-28.smtp.github.com` / `192.30.252.211`、`noreply@github.com`，DKIM `d=github.com`，示例恶意仓库 `https://github.com/noreply09786/ilop`、提交哈希 `f69db7a9cddc9c95d36f7e7004cf7cb7b1f606ef`、路径 `.github/workflows/INV56t4`）、`Atlassian Jira Service Management`（示例恶意项目名 `Argenta`）、`Atlassian Confluence`；仿冒目标登录页为 `Microsoft Office 365` 与 `Confluence`；示例欺诈账单客服电话 `+1(808) 277-7310`；已失陷律所律师邮箱（用于向医疗系统管理员定向投递）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用合法 SaaS 通知管道或失陷律师账号穿透邮件网关

* **行为序列与强迫交互**：
  1. **变体 A（GitHub 提交提交通知管道滥用，Cisco Talos）**：
     * 攻击者注册 GitHub 账号并创建仓库（如 `https://github.com/noreply09786/ilop`），向 `.github/workflows/INV56t4` 等路径推送 Commit（如 2026 年 3 月 10 日提交 `f69db7a9cddc9c95d36f7e7004cf7cb7b1f606ef`）。
     * 利用 GitHub 提交界面的两个文本字段：在强制单行摘要（mandatory summary）中填入精简诱饵钩子（如 `INV56t4` 或 `"invoice"` 关键词），在可选多行扩展描述（extended description）中嵌入伪造的账单扣费详情与欺诈客服电话。
     * GitHub 后端通过其合法认证的 SMTP 服务器（`out-28.smtp.github.com`，IP `192.30.252.211`，带有经 `esa1.hc6633-79.iphmx.com` 验证通过的 `d=github.com` DKIM 签名）自动发出系统通知邮件，完全满足 SPF/DKIM/DMARC 校验。
  2. **变体 B（Atlassian Jira Service Management 客户邀请滥用，Cisco Talos）**：
     * 攻击者创建免费 Jira Service Management 项目，在无法修改底层 HTML/CSS 模板的情况下，恶意篡改注入模板的数据字段。
     * 攻击者将「项目名称（Project Name）」设为 `"Argenta"`，并将欺诈诱饵主题填入「欢迎消息（Welcome Message）」或「项目描述（Project Description）」字段，再调用「邀请客户（Invite Customers）」功能输入受害者邮箱。Atlassian 后端自动将恶意内容封装进附带 Jira 品牌页脚的加密签名官方邮件模板中投递。
  3. **变体 C（失陷律师账号投递 Confluence 鱼叉邮件，Abnormal AI）**：
     * 攻击者控制知名律所一名律师的合法邮箱账户，向某大型医疗系统的医院管理员发起鱼叉式网络钓鱼，将所有收件人置于密送（BCC）栏，以看似正常的招标/采购征询文件（RFP / RFQ）为由发出含「安全链接」的邮件。
* **真实诱骗原话 / 界面文案**：

> **【GitHub 提交通知邮件伪造账单正文原话（Cisco Talos 实景）】**
> * `"Payment Confirmation – Transaction Completed"`（付款确认——交易已完成）
> * `"Hello, Your recent payment has been successfully processed through our payment system."`（您好，您近期的一笔付款已通过我们的支付系统成功处理。）
> * `"Transaction Details / Payment Method: Digital Wallet / Amount Charged: $758.99 USD / Transaction ID: TRX-84521973 / Status: Completed"`（交易详情 / 支付方式：数字钱包 / 扣款金额：758.99 美元 / 交易单号：TRX-84521973 / 状态：已完成）
> * `"If you do not recognize this transaction or require assistance, please contact our billing support. Support: +1(808) 277-7310"`（若您未认出此交易或需要协助，请联系我们的账单支持。支持电话：+1(808) 277-7310）
>
> **【律所鱼叉邮件诱导原话（Abnormal AI）】**
> * `"secure link"`（安全链接）
> * `"please do not share this email"`（请勿转发此邮件）

![阶段 1 实景（报告原图）：Cisco Talos 披露的滥用 GitHub 提交通知管道自动发送的伪造付款确认邮件正文，内含 $758.99 USD 虚假扣款与欺诈客服电话 +1(808) 277-7310](../../assets/report_screenshots/p2_cred/blog-talosintelligence-c-fd7c817101_8919635a.png)

#### 阶段 2：诱导打开托管在 Atlassian Confluence 的机密文档过渡页

* **行为序列与强迫交互**：
  1. 在 Abnormal AI 披露的医疗系统攻击案例中，由于初始邮件内的链接指向合法的 **Atlassian Confluence** 托管页面，仅检查第一跳链接的传统邮件安全网关未能拦截该邮件。
  2. 受害者点击邮件中的「安全链接」后，进入攻击者在 Confluence 上搭建的文档过渡页面。
  3. 过渡页利用视觉强调与排他性授权话术营造机密安全假象，诱导医院管理员点击页面中的恶意按钮 `"OPEN HERE"` 以查看所谓的采购征询文件（RFQ/PDF）。
* **真实诱骗原话 / 界面文案**：

> **【Confluence 托管过渡页原话（Abnormal AI）】**
> * `"SECURE FILE"`（安全文件）
> * `"This document is protected for your view only"`（此文档受保护，仅限您本人查看）
> * `"OPEN HERE"`（点击此处打开）

#### 阶段 3：跳转仿冒 Office 365 或 Confluence 登录页窃取企业凭据

* **行为序列与强迫交互**：
  1. 受害者点击 Confluence 过渡页内的 `"OPEN HERE"` 按钮后，页面通过重定向跳转至攻击者控制的钓鱼站点。
  2. 钓鱼站点呈现高仿的 **Microsoft Office 365** 登录框或仿冒的 **Confluence** 登录界面，要求受害者输入企业邮箱或协作平台账号密码，以解锁并查阅 RFQ 招标文件或 PDF 文档。
  3. 在 Cisco Talos 披露的 GitHub / Jira 管道滥用场景中，受害者则被引流至钓鱼落地页提交凭据或拨打虚假账单支持热线（如 `+1(808) 277-7310`）配合后续社工操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段最终钓鱼登录页的具体提示原话。

#### 阶段 4：劫持企业邮箱会话、窃取内部文档与横向鱼叉扩散

* **行为序列与强迫交互**：
  1. 攻击者获取目标管理员的 Office 365 凭据后，可接管其企业邮箱会话并劫持既有业务往来邮件线程，继续以受信任身份向更多上下游目标发送鱼叉钓鱼邮件。
  2. 若受害者交出的是 Confluence 工作区凭据，攻击者可直接访问医疗机构内部全量 Confluence 文档，进而寻找通往存储患者个人敏感信息的私有系统的入口，作为后续深入入侵与数据窃取的跳板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Trojan horse of cybercrime: Weaponizing SaaS notification pipelines - Cisco Talos](https://blog.talosintelligence.com/weaponizing-saas-notification-pipelines)
  * [Credential Phishing Attack Hosted on Atlassian Confluence - Abnormal AI](https://abnormal.ai/blog/attack-phishing-atlassian-confluence)
