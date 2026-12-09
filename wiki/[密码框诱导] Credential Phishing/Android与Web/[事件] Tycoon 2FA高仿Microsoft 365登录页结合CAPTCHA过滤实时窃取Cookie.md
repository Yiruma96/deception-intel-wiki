# [事件] Tycoon 2FA高仿Microsoft 365登录页结合CAPTCHA过滤实时窃取Cookie

* **攻击类型**：密码框诱导 · 基于反向代理型中间人（AiTM）架构的钓鱼即服务（PhaaS）结合前置 CAPTCHA 过滤与「账号接管跳板（ATO Jumping）」窃取会话 Cookie
* **活跃时间与地区**：2023 年起在 Telegram 销售，Proofpoint 自 2024 年持续追踪；2026 年 2 月单月 Proofpoint 观测拦截超 3,000,000 封关联邮件；2026 年 3 月 4 日遭微软、Health-ISAC（于美国纽约南区法院提起民事诉讼）联合欧洲刑警组织（Europol）、Proofpoint、Cloudflare、Coinbase、Crowell、eSentire、Intel 471、Resecurity、The Shadowserver Foundation、SpyCloud、TrendAI 及拉脱维亚、立陶宛、葡萄牙、波兰、西班牙、英国执法机构查封 330 个控制面板域名 · 北美（主要为美国、加拿大）受影响最重，同时波及德国、西班牙、法国、英国等欧洲多国 · 微软统计该套件累计使攻击者攻陷近 100,000 家机构（含学校、医院、非营利组织及公共机构）；Proofpoint 数据显示其所观测活动中各行业出现占比分别为：科技（85%）、金融服务（84%）、医疗（83%）、制造（83%）、商业服务（82%）、政府（79%）、能源（78%）、房地产（77%）、酒店旅游（76%）、公用事业（76%）、教育（75%）、航空航天（73%）、国防（64%）；此外 Proofpoint 2025 年全网数据显示 99% 的机构遭遇过账号接管尝试、67% 曾发生成功接管（其中 59% 的沦陷账号已启用 MFA）
* **涉事软件与样本**：
  * 钓鱼套件：`Tycoon 2FA`（PhaaS，同步代理架构）
  * 疑似开发者与分销渠道：`Saad Fridi` 及其未具名同伙；自 2023 年起经 Telegram `"Saad Tycoon Group"` 频道按订阅制对外出售，并提供独立 Web 管理面板（截至 2026 年 2 月控制面板登录入口亦增设 CAPTCHA 验证）
  * 仿冒平台与服务：`Microsoft 365`（动态加载目标机构 Azure Active Directory 品牌徽标）、`Google` / `Gmail`
  * 诱饵载体与传播渠道：恶意链接、二维码（QR code）、SVG 文件、PDF 附件（如 2026 年 1 月末观测到的 `[Organizationname] corporation-HR-package.pdf`，大小 58.3 KB）；常通过已被攻陷的合法企业邮箱（法律、房地产、医疗、政府、教育、建筑、科技等行业）及个人 Gmail 账号进行投递

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（批量钓鱼邮件与「ATO Jumping」受信任账号二次投递）

* **行为序列与强迫交互**：
  1. 租用 `Tycoon 2FA` 的不同威胁行为体各自发起时长为 1 天至 1 周不等的邮件钓鱼活动，单次发送规模从数封精准投递至数百万封大规模群发不等；由于套件采用机会主义广撒网策略，单场活动常同时波及多个行业目标。
  2. 除常规垃圾邮件投递外，部分攻击者采用「ATO Jumping（账号接管跳板）」战术：先攻陷某个初始合法邮箱（涵盖法律、房地产、医疗、政府、教育、建筑、科技等企业账号以及 Gmail 个人账号），再直接利用该已沦陷的受信任发件人向其通讯录或外部联系人广泛发送 `Tycoon 2FA` 链接，使钓鱼邮件表面上完全来自受害者信赖的熟人或合作伙伴。
  3. 邮件内嵌载体依攻击者偏好分为恶意跳转链接、SVG 附件、带 URL 附件或内嵌二维码的 PDF 文件。在 Proofpoint 于 2026 年 1 月末捕获的典型案例中，攻击者伪造内部日历会议邀请与薪酬调整紧急通知，诱导收件人打开附带的 58.3 KB PDF 文档并扫描其中的二维码。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与日历邀请诱骗文案（2026 年 1 月样本实录）】**
> * 邮件主题：`"[Organizationname] corporation Employee pay raise and Long-Term Strategy Shift"`（[Organizationname] 公司员工加薪与长期战略调整）
> * 日历提示条：`"This message contains event information. Enable a calendar to handle it."`（此消息包含日程信息。启用日历以处理。）
> * 日程邀请导语：`"username@organizationname.tld has invited you to Final Notice: Payroll Acknowledgment Required"`（username@organizationname.tld 邀请您参加「最终通知：需确认薪资单」）
> * 日程标题（Title）：`"Final Notice: Payroll Acknowledgment Required"`（最终通知：需确认薪资单）
> * 日程地点（Location）：`"Action Required: Meeting with [Organizationname] corporation Employees"`（需要操作：与 [Organizationname] 公司员工会议）
> * 附件文件名：`"[Organizationname] corporation-HR-package.pdf"`（58.3 KB，内含跳转至 Tycoon 2FA 的二维码）

![阶段 1 实景（报告原图）：2026 年 1 月末观测到的 Tycoon 2FA 钓鱼邮件诱饵，伪造薪酬确认会议通知并附带含二维码的 PDF 附件](../../assets/report_screenshots/p2_cred/www-proofpoint-com-1dad79241c_e308e1e1.png)

#### 阶段 2：前置定制 CAPTCHA 过滤安全分析与爬虫

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的恶意 URL、打开 SVG/附件链接或用手机扫描 PDF 文档中的二维码后，浏览器或移动端网页被重定向至攻击者控制的中间域名。
  2. 该着陆 URL 并不直接暴露登录框，而是先弹出一个定制的 CAPTCHA 人机验证界面，用于阻挡安全厂商爬虫、沙箱和自动化检测引擎；只有当人类受害者手动完成 CAPTCHA 校验后，页面才会放行并进入下一跳。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿 Azure AD / Google 登录框实时同步中继凭据与 MFA

* **行为序列与强迫交互**：
  1. 通过 CAPTCHA 校验后，页面跳转到攻击者控制基础设施托管的同步代理（synchronous proxy）站点，渲染出与真实 Microsoft 365 或 Google 登录门户高度一致的伪造认证界面。
  2. 为增强社会工程欺骗性，许多攻击活动会根据目标机构自动拉取或配置该公司的 Azure Active Directory 专属品牌标识与企业 Logo，使受害者确信自己正在登录单位官方云门户。
  3. 当受害者在该高仿页面输入用户名与密码时，反向代理实时将凭据转发至微软或 Google 真实认证服务端，从而触发一次真实且透明的登录会话并向受害者手机或验证器下发真实 MFA 质询；代理页面紧接着向受害者展示匹配的 MFA 验证提示，诱导其继续输入一次性口令或完成确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：会话 Cookie 实时回传、账号完全接管与二次扩散

* **行为序列与强迫交互**：
  1. 受害者完成 MFA 校验后，真实身份服务签发的有效会话 Cookie 通过同步代理回传至攻击者控制端。借助这些已认证 Cookie，攻击者得以直接绕过 MFA 控制完成完全账号接管（ATO），获取受害者邮箱、系统及云服务的完整控制权。
  2. 账号沦陷后，攻击者可立即窃取企业内部财务信息、个人身份信息（PII）及商业专有数据，或在地下渠道将已入侵的 Microsoft 365 主机权限转售给其他威胁行为体，部分案件进一步演化为勒索软件等破坏性后续攻击。
  3. 同时，攻击者可将刚接管的合法企业邮箱直接投入下一轮「ATO Jumping」传播，以可信联系人身份继续对外发送 `Tycoon 2FA` 钓鱼邮件，形成链式扩张。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Disruption Targets Tycoon 2FA AiTM PhaaS](https://www.proofpoint.com/us/blog/threat-insight/disruption-targets-tycoon-2fa-popular-aitm-phaas)
