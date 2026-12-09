# [事件] 滥用Salesforce Sites托管停用核验页诱骗提交后台凭据

* **攻击类型**：纯合法第三方基础设施寄生型品牌仿冒与凭据收割（合法订阅计费平台生产邮件流投递 + 真实 Salesforce Sites 子域托管登录页 + 无链接回信套取组织 ID，MITRE ATT&CK T1566.002）
* **活跃时间与地区**：2026 年 2 月 26 日（2026 年 10 月 3 日披露） · 英国（针对一家英国消费金融科技公司 `UK consumer fintech` 的数字营销经理）
* **涉事软件与样本**：发信基础设施：某订阅计费平台（subscription billing vendor）生产环境 Postfix 与自有邮件服务商（发信 IP `159[.]183[.]203[.]6`，含平台自有 1×1 打开追踪像素及匹配信封发件人的子用户标识符）；发件人模式：`Salesforce@<订阅计费供应商域名>`（通过 `v=1, a=rsa-sha256, s=s1` DKIM、`SPF` 与 `policy=reject` DMARC 校验，入站边缘 ARC 全 `pass`；受收件方 SEG 改写正文 URL 影响，下游 Microsoft 365 显示 `spf=softfail / dkim=fail / dmarc=fail / compauth=none` 与可信连接器 `SCL:-1`）；着陆页域名：`hxxps://[.]my[.]salesforce-sites[.]com/login`（托管于真实 Salesforce Sites 组织，使用平台自动生成的“形容词-名词-数字”默认组织名称，具备真实 TLS；Adaptive AI 引擎 Themis 判定 `credential harvesting` 置信度 56）；外链图片素材：`hxxps://upload[.]wikimedia[.]org/wikipedia/commons/thumb/f/f9/Salesforce[.]com_logo[.]svg/3840px-Salesforce[.]com_logo[.]svg[.]png`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借道第三方计费平台生产邮件流穿透网关边界

* **行为序列与强迫交互**：
  1. 攻击者通过注册或接管某第三方订阅计费平台的账号，直接调用该平台自身的生产环境事务邮件流（经由其 Postfix 基础设施与邮件服务商，发信 IP 为 `159[.]183[.]203[.]6`）投递钓鱼邮件，甚至触发了该平台自带分析系统的 1×1 打开追踪像素。
  2. 2026 年 2 月 26 日，邮件被精准投递至英国一家消费金融科技公司的一名数字营销经理。攻击者未伪造任何域名，而是将发件人本地部（local part）设为 `Salesforce@`，域名则保留该订阅计费供应商的合法域名（该供应商与 Salesforce 并无业务关联）。
  3. 由于邮件携带该供应商真实有效的内联 DKIM 签名（`v=1, a=rsa-sha256, s=s1`），在收件方入站边缘完美通过 `dkim=pass`、`dmarc=pass`（`policy=reject`）与 `spf=pass`；同时传统安全邮件网关（SEG）的三类仿冒检查策略（相似内部域名、新观测域名、显示名匹配、Reply-To 不匹配、威胁词典）均未检查 From 地址的本地部，全部返回 `false`，仅以传输层批量邮件属性给出 spam 3 分，并经内部可信连接器带 `SCL:-1` 信任标记进入 Microsoft 365（下游 M365 显示的 `spf=softfail / dkim=fail / dmarc=fail` 系收件方 SEG 为实施点击时保护而重写正文 URL 所致，并非攻击者伪造）。整封邮件唯一真实的异常信号仅是“无双向历史往来的首次发件人”。
* **真实诱骗原话 / 界面文案**：

> **【发件身份与停用借口（原文转述）】**
> * 发件人本地部伪装为 `"Salesforce@<订阅计费供应商域名>"`；邮件以平淡常规的业务通知口吻谎称，收件人的 Salesforce 组织已被临时停用（temporarily deactivated），原因归咎于试用或订阅过期（trial or subscription expiry）、长期未活动（prolonged inactivity）或计费冻结（billing hold）。

#### 阶段 2：借 Wikimedia 图片外链与单一重定向页脚掩护引导点击

* **行为序列与强迫交互**：
  1. 邮件正文顶部直接热链引用托管在 Wikimedia Commons 的高分辨率 Salesforce 官方 Logo（`Salesforce.com_logo.svg` PNG 缩略图），使邮件无需依赖任何攻击者自建图床即可呈现逼真品牌视觉，彻底规避图片主机黑名单。
  2. 邮件页脚进一步采用模板化隐蔽结构：所有页脚链接（包括帮助与隐私政策参考链接）均被折叠指向同一个着陆 URL，而退订（`Unsubscribe`）锚点完全没有配置 `href` 属性。
  3. 邮件中央设置行动号召按钮，诱使收件人点击前往“重新激活组织”。
* **真实诱骗原话 / 界面文案**：

> **【邮件按钮与正文诱导原文】**
> * `"Log In to Reactivate Your Org"`（登录以重新激活您的组织）
> * `"Simply sign in with your existing username and password."`（只需使用您现有的用户名和密码登录即可。）

#### 阶段 3：双路径诱导——Sites 托管页提交凭据或直接回信交出组织 ID

* **行为序列与强迫交互**：
  1. **路径 A（真实 Salesforce Sites 凭据收割路径）**：点击 `Log In to Reactivate Your Org` 按钮后，受害者被导向托管在真实 `*.my.salesforce-sites.com/login` 子域上的凭据收集页面（其前导子域名采用 Salesforce 平台默认分配的“形容词-名词-数字”格式自动生成组织名）。由于该页面运行在众多合法企业租户共用的共享平台上，具备真实 TLS 证书且不存在域名注册时间过短或托管异常问题，传统域名信誉与拦截列表无法直接封禁（IRONSCALES 披露分析时未留存该页面截图，故渲染画面未知；URL 分析给出混合判定，Adaptive AI 分析师 Themis 以 56 置信度独立标记为 `credential harvesting`）。
  2. **路径 B（无点击回信套取组织 ID 路径）**：在登录按钮下方，邮件特意提供了一条无需任何点击的旁路指令——要求收件人直接回复这封已通过 SPF、DKIM 与 DMARC 验证的邮件，并在回复中提供自己的 **Organization ID（组织 ID）**，同时明确指引受害者可在登录 URL 或“公司信息（Company Information）”页面中找到该编号。该路径完全绕过 URL 重写、沙箱分析与点击监控链路。
* **真实诱骗原话 / 界面文案**：

> **【无点击旁路诱导话术（原文转述）】**
> * 登录按钮下方附带第二条指令：要求收件人直接回复此邮件并提供其 Organization ID（并说明该 ID 可在登录 URL 或 Company Information 页面中找到）。

#### 阶段 4：凭据外泄风险与精准社工延伸（实际被人工拦截隔离）

* **行为序列与强迫交互**：
  1. 若受害者在 `*.my.salesforce-sites.com/login` 页面输入原有 Salesforce 用户名与密码，攻击者即可直接窃取 CRM 后台凭据。
  2. 若受害者选择路径 B 回信交出 Organization ID，尽管该 ID 本身并非登录凭据，但作为企业组织的唯一账户标识符，能够大幅提升攻击者后续发起精准假借身份来电（Pretexting）或构建高度定制化专属登录页面的可信度。
  3. **实际拦截结果**：本案邮件于 2026 年 2 月 26 日经人工安全分析师确认恶意（标记为 `Approved Manually`）并执行隔离，未造成实际凭据失窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Salesforce Sites Phishing: The Attacker Owned Nothing - Ironscales](https://ironscales.com/threat-intelligence/salesforce-sites-phishing-attacker-owned-nothing)
