# [事件] 企业薪酬门户搜索广告钓鱼与33秒机器速度静默改绑工资卡（Payroll_Pirates）

* **攻击类型**：密码框诱导（搜索引擎恶意广告与 SEO 投毒 + 克隆薪酬/HR 门户与 AiTM 实时会话劫持 + 快捷登录禁用与 MFA 降级诱导 + 自动化银行账户改绑）
* **活跃时间与地区**：2024 年 7 月 – 2026 年 11 月（2024 年 8 月观测到域名批量注册与 Mobirise 模板切换；2025 年 3 月起 Storm-2657 攻击美国高校；2025 年 4 月 FBI IC3 发布 PSA250424 与 Malwarebytes 披露 Deel 钓鱼套件；2026 年 4 月微软 DART 披露 Storm-2755 攻击加拿大员工；2026 年 10 月–11 月 Reco 观测到 33 秒机器速度 Workday 薪酬劫持）· 北美（美国、加拿大）及跨国企业、美国高校；Silent Push 追踪到数百个钓鱼域名并在监测数小时内新增发现 100+ 关联域名；Storm-2657 利用 3 所高校 11 个被攻陷账号向 25 所高校近 6,000 个邮箱发送钓鱼邮件（单次 500 人群发中约 10% 举报）；Reco 在 11 次确认改绑会话中测得登录后首次写入中位数约 33 秒（最快约 10 秒，范围 10–103 秒）、两次表单写入间隔中位数 2.0 秒（范围 1.8–4 秒），且 Fluency 关联案例中 Workday 会话在密码重置与 Entra ID 会话吊销后仍存活 83 分钟
* **涉事软件与样本**：
  * **仿冒目标平台与机构**：`Workday`、`Deel`、`Justworks`、`Marqeta`、`Shopify`、`OmniFlex (Worldpay)`、`BambooHR`、`Lowe's`、`Roche`、`Kaiser Permanente`、`Macy's`、`New York Life`、加州就业发展部（`California EDD`）、`Kroger`、`Microsoft 365` / `Office 365`
  * **威胁追踪代号与基础设施**：`Payroll Pirates`、`Storm-2657`、`Storm-2755`；建站与托管包括 `Mobirise`、`Leadpages`、`Wix`、Cloudflare、注册商 `Dynadot` / `Porkbun` / `Namecheap`；主机与代理网络包括 `193.3.19[.]112`（AS50340 SELECTEL-MSK, RU）及 `AS64245`（DigitalFyre Internet Solutions，至少 13 个 IP 分布在三个 `/24` 网段，公开指标 `104.145.228.8`、`104.145.236.30`）；重放客户端与伪造 UA 包括 `axios/1.7.9`（关联 `CVE-2025-27152`）、`Chrome/93.0.4577.63`（Linux）及 `Chrome/154`/`155`（Windows/macOS）
  * **代表性钓鱼与跳转域名**：`deel[.]za[.]com`（重定向）、`login-deel[.]app`、`accuont-app-deel[.]cc`、`justvvokrs-login[.]cc`、`maqreta[.]com`、`admin-shopffy[.]cc`、`admin-shoopiffy[.]com`、`access-shupfify[.]com`、`virluaterminal[.]net`、`mentalroccehget[.]com`、`andandorconnect[.]com`、`guideulca[.]com`、`myinstitehr[.]com`、`macyinsidehr[.]com`、`myhrkp[.]website`、`hraccesskalser[.]com`、`myrocshe[.]com`、`bluegraintours[.]com`（Storm-2755）
  * **涉案钓鱼套件脚本与 SHA-256**：`pusher.min.js`（滥用合法 Pusher WebSocket 服务）；`Worker.js`（`56755aaba6da17a9f398c3659237d365c52d7d8f0af9ea9ccde82c11d5cf063f`）；`kel.js` / `otp.js` / `auth.js` / `jquery.js`（`72864bd09c09fe95360eda8951c5ea190fbb3d3ff4424837edf55452db9b36fb`、`6fb006ecc8b74e9e90d954fa139606b44098fc3305b68dcdf18c5b71a7b5e80f`、`908a128f47b7f34417053952020d8bbdacf3aed1a1fcf4981359e6217b7317c9`、`5dadc559f2fb3cff1588b262deb551f96ff4f4fc05cd3b32f065f535570629c3`、`0ef66087d8f23caf2c32cc43db010ffe66a1cd5977000077eda3a3ffce5fa65f`、`95d008f7f6f6f5e3a8e0961480f0f7a213fa7884b824950fe9fb9e40d918a164`、`3e4e78a3e1c6a336b17d8aed01489ab09425b60a761ff86f46ab08bfcf421eac`、`a37463862628876cecfc4f55c712f79a150cdc6ae3cf2491a39cc66dadcf81eb`、`15606c5cd0e536512a574c508bd8a4707aace9e980ab4016ce84acabed0ad3be`、`81bcf866bd94d723e30ce791cea61b291e1f120f3fc084dc28cbe087b6602573`、`1665387c632391e26e1606269fb3c4ddbdf30300fa3e84977b5974597c116871`、`c56e277fd98fc2c28f85566d658e28a19759963c72a0f94f82630d6365e62c4f`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（搜索恶意广告、SEO 投毒与高校/企业鱼叉邮件）

* **行为序列与强迫交互**：
  1. **搜索引擎恶意广告与 SEO 投毒（Payroll Pirates / Malwarebytes / Storm-2755）**：攻击者购买 Google 等搜索引擎竞价广告（如搜索 `deel login`）或实施 SEO 投毒（Storm-2755 针对加拿大用户搜索 `"Office 365"` 及拼写错误 `"Office 265"`），将形近拼写域名（如 `deel[.]za[.]com`、`bluegraintours[.]com`）置于自然搜索结果上方；FBI IC3 PSA250424 同时指出攻击者以此劫持企业员工自助门户、失业救济与健康储蓄账户流量。
  2. **白页伪装与路径隔离（Silent Push / Malwarebytes）**：`deel[.]za[.]com` 仅作跳转与斗篷（cloaking）分流，将审核/非目标流量引至无害白页，将目标访客轮换跳转至 `login-deel[.]app`、`accuont-app-deel[.]cc` 等；Silent Push 观测到大量站点的根路径仅放置员工心理健康与财务咨询类无害介绍文本，真实钓鱼页藏于 `/online` 路径下或仿照 Lowe's 官方 HR 目录结构定制路径。
  3. **高校与企业定向钓鱼邮件（Storm-2657）**：自 2025 年 3 月起，Storm-2657 利用已攻陷的高校邮箱向 25 所美国高校近 6,000 个邮箱发送高度定制邮件，内嵌 Google Docs 链接跳转至 AiTM 钓鱼域（在一次 500 人校内群发中约 10% 收件人举报），主题涵盖校内传染病密接核查、教师不当行为通报、校长/HR 薪酬福利更新等紧迫议题。
* **真实诱骗原话 / 界面文案**：

> **【薪酬福利调整与 HR 审核邮件主题（Storm-2657）】**
> * `"[UNIVERSITY NAME] 2025 Compensation and Benefits Update"`（[大学名称] 2025 年薪酬与福利更新）
> * `"Please find the document forwarded by the HR Department for your review"`（请查收人力资源部转发给您审阅的文件）
> * `"A document authored by [UNIVERSITY PRESIDENT NAME] has been shared for your examination."`（由[大学校长姓名]撰写的一份文件已分享供您查验。）
>
> **【传染病密接与教师合规通知邮件主题（Storm-2657）】**
> * `"COVID-Like Case Reported — Check Your Contact Status"`（疑似新冠病例报告——请核查您的接触状态）
> * `"Confirmed Case of Communicable Illness"` / `"Confirmed Illness"`（传染病确诊病例 / 确诊病例）
> * `"Faculty Compliance Notice – Classroom Misconduct Report"`（教职员工合规通知——课堂不当行为报告）
> * `"Review Acknowledgment Requested – Faculty Misconduct Mention"`（请求审阅确认——教职员工不当行为提及）
>
> **【钓鱼站点根路径伪装白页文案与标题（Silent Push）】**
> * `"Welcome to Roche Login"`（欢迎访问罗氏登录页）
> * `"These programs offer support for personal and professional challenges, providing resources for mental health, financial advice, and other forms of assistance."`（这些项目为个人和职业挑战提供支持，提供心理健康、财务建议及其他形式的援助资源。）

#### 阶段 2：诱导进入与门户克隆呈现

* **行为序列与强迫交互**：
  1. 受害员工点击赞助广告或邮件内嵌 Google Docs 跳转链接后，经斗篷与重定向链路进入高仿目标企业/平台登录门户（如 Deel、Workday、Microsoft 365、California EDD、Roche、Kaiser Permanente、Macy's、New York Life 等）。
  2. 为降低人工排查敏感度，部分页面加载使用合法网站构建器（`Mobirise`、`Leadpages`、`Wix`）托管模板，并将真实钓鱼表单隐藏在特定子路径下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除登录框外额外弹窗话术。

#### 阶段 3：端内强迫交互（禁用快捷登录、Passkey 降级诱导与实时中继窃密）

* **行为序列与强迫交互**：
  1. **屏蔽安全单点通道（Deel 仿冒站）**：`accuont-app-deel[.]cc` 完整复刻 Deel 登录界面，但故意禁用 `Log in using Google` 与 `Continue with QR code` 按钮，仅保留用户名与密码输入框，迫使员工输入明文账号密码；提交后弹出邮箱验证码输入页面诱导交出 2FA 一次性口令。
  2. **Passkey 降级与 AiTM 实时中继（Fluency / Reco / Storm-2657 / Storm-2755）**：针对已配置 Passkey 的组织，Fluency 与 Proofpoint 披露的同类套件通过伪装浏览器特征将用户从 Passkey 引导降级至密码与 OTP 验证（Reco 提示重点排查 Passkey 用户突然改用一次性口令完成 MFA）；在 Storm-2755 案件中，受害者在 `bluegraintours[.]com` 仿冒 M365 页输入凭据与 MFA 后，Entra ID 日志先出现错误码 `50199`，随即同一会话 ID 的 User-Agent 切换为 `axios/1.7.9` 完成接管。
  3. **社交工程语音索码（FBI IC3 PSA250424）**：若目标账户启用多因素认证且钓鱼页未直接捕获，部分团伙还会冒充银行客服或技术支持致电受害人，直接索取一次性动态口令（OTP）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Deel 登录页强制保留/禁用的交互控件文案】**
> * 禁用 `"Log in using Google"`（使用 Google 登录）与 `"Continue with QR code"`（使用二维码继续），仅留用户名/密码框与后续邮箱安全码输入界面。
>
> **【原文转述话术（FBI IC3 PSA250424 语音索码）】**
> * 攻击者冒充银行代表或技术支持人员致电受害人，要求其口头提供一次性动态口令（One-Time Passcode）以配合验证。

#### 阶段 4：邮箱规则隐匿、33 秒机器速度改绑工资卡与持久窃密

* **行为序列与强迫交互**：
  1. **邮箱告警静音与垃圾邮件淹没（Storm-2657 / Storm-2755 / FBI IC3）**：
     * **Storm-2657**：接管 Exchange Online 后创建以纯标点符号（`"…."` 或 `"''''"`）命名的隐藏收件箱规则，拦截发自 `@myworkday.com` 或主题含 `"Payment Elections"` / `"Payment Election"` / `"Direct Deposit"` 的变更告警邮件并执行 `DeleteMessage` 或 `MoveToFolder`；同时通过 Workday（`Add iOS Device` / `Add Android Device`）或 Duo 注册攻击者自己的手机号作为 MFA 持久化设备。
     * **Storm-2755**：将含 `"direct deposit"` 或 `"bank"` 关键词的邮件自动移入会话历史（Conversation History）并停止后续规则处理；每隔约 30 分钟用 `axios/1.7.9` 发起非交互式登录，且故意在受害者当地时间凌晨 5:00 左右续期会话以避开用户在线察觉。部分团伙还会向受害邮箱短时灌入数千封垃圾邮件掩盖异动通知。
  2. **HR 社工试探与直接接管 Workday（Storm-2755）**：先在内部检索 `"payroll"`、`"HR"`、`"finance"` 等关键词，并以 `"Question about direct deposit"` 为题发信诱骗 HR 员工直接代改发薪账户；若遭拒或需自助操作，则直接登录 Workday 篡改银行卡信息。
  3. **33 秒机器速度自动化改绑与发薪截留（Reco 2026-11 遥测）**：
     * **快速设备信任（T+0 至 <1–10 秒）**：在非 SSO 的直接登录租户中，登录后 1 秒内即触发 OTP 更新并注册新的 Workday 受信任设备。
     * **固定序列侦察与改绑（中位数 T+33 秒）**：浏览器自动化脚本（`Chrome 93.0.4577.63` Linux 或 `Chrome 154`/`155`）连续打开 `Payment Elections` 恰好 4 次，随后触发 `Change My Account`，在登录后最快 ~10 秒、中位数 ~33 秒（范围 10–103 秒）提交 `Add My Account`（WRITE）绑定控制账户，并在中位数 **2.0 秒**后（范围 1.8–4 秒）提交 `Change My Election`（WRITE）完成发薪分配改绑。
     * **工资单批量采集与 24 小时会话保活**：改绑后数秒内以每份 1.5–3 秒速度批量浏览数十份工资单（Payslips），随后每隔约 **181 秒**（约 3 分钟）重复触发 `Search` 与 `Change My Personal Information`（WRITE）保活近 24 小时（部分账号多达 2–3 个并发流）。Fluency 案例证实，即便企业重置员工密码并吊销 Entra ID 会话，Workday 独立应用层会话仍继续存活 **83 分钟**。
* **真实诱骗原话 / 界面文案**：

> **【冒充员工诱骗 HR 代改工资卡的邮件主题与正文要点（Storm-2755）】**
> * 主题：`"Question about direct deposit"`（关于直接存款发薪的问题）
> * 正文询问将作废支票（void cheque）寄往何处、薪资能否转入新银行账户，并请求确认下一发薪日（next payment date）。

![阶段 4 实景（报告原图）：Silent Push 披露的 Payroll Pirates 七步攻击全链路示意图（从恶意搜索广告投放、HR 门户钓鱼、凭据接管、自动化改绑银行卡到发薪日截留资金）](../../../assets/report_screenshots/p2_cred/www-silentpush-com-2d06d14a60_ffb83f6f.png)

---


![阶段 4 实景（报告原图）：Microsoft Security Blog 披露的 Storm-2657“薪酬海盗”真实事件完整攻击链示意图（Entra 账号与 Duo MFA AiTM 钓鱼→访问 100 封邮件并创建删信规则屏蔽 Workday 告警→通过 SSO 登录 Workday 绑定 MFA 新设备并篡改工资直存配置→发薪日资金劫持至攻击者账户）](../../../assets/report_screenshots/p2_cred/www-microsoft-com-eb7b45145c_c0237f4e.png)

### 真实样本静态逆向与代码对抗特征

* **Deel 钓鱼套件 WebSocket 实时中继架构（Malwarebytes 分析）**：
  * **反调试与混淆**：加载合法 `pusher.min.js` 库与经 `obfuscator.io` 重度混淆的 `Worker.js`、`kel.js`（或变体 `otp.js` / `auth.js` / `jquery.js`），内置反调试逻辑阻止分析人员单步跟踪。
  * **会话状态机与字段**：包含 `createBankSession` 与 `createCardSession` 两类会话分支（触发银行卡路径时携带参数 `session_type: "bank"`）。Web Worker 通过 Pusher 全双工 WebSocket 与后端通信：建立连接（`pusher:connection_established`，含 `socket_id` 与 `activity_timeout: 120`）→ 订阅会话频道（`pusher:subscribe`）→ 确认订阅（`pusher_internal:subscription_succeeded`）→ 实时下发 `events` 指令（如校验失败时推送 `"wrongLogin"` 事件指示前端 `"Show"` 错误提示），从而与真实 Deel 站点同步完成认证并截获 OTP。
* **自动化脚本指纹与日志判别特征（Reco / Microsoft 遥测）**：
  * **Workday 活动日志原子操作序列**：连续 4 次 `Payment Elections` 读取后，紧跟 `activityAction = WRITE` 的 `Add My Account` 与 `Change My Election`（固定 ~2.0 秒间隔，呈现 `sleep(2)` 确定性脚本特征），以及长周期 `Change My Personal Information`（WRITE，间隔 ~181 秒，标准差显著低于均值的 25%）。
  * **Entra ID 与 HTTP 客户端指纹**：Storm-2755 会话切换前出现 Entra 错误码 `50199` 并转为 `axios/1.7.9` 重放；Reco 观测到单一出口 IP（如 `AS64245`）在不同目标租户间按需切换旧版 `Chrome/93.0.4577.63`（Linux）或 `Chrome/154`/`155`（Windows/macOS）UA 字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silent Push: Payroll Pirates — Industrial-Scale HR & Workday Phishing Network (2024-12)](https://www.silentpush.com/blog/payroll-pirates)
  * [FBI IC3 PSA250424: Cyber Criminals Target Payroll Accounts via Search Engine Ads (2025-04)](https://www.ic3.gov/PSA/2025/PSA250424)
  * [Malwarebytes: Cyber criminals impersonate Deel & HR payroll platforms via Google Ads (2025-05)](https://www.malwarebytes.com/blog/threat-intel/2025/05/cyber-criminals-impersonate-payroll-hr-and-benefits-platforms-to-steal-information-and-funds)
  * [Microsoft Security Blog: Investigating Storm-2657 Targeted Payroll Pirate Attacks on US Universities (2025-10-09)](https://www.microsoft.com/en-us/security/blog/2025/10/09/investigating-targeted-payroll-pirate-attacks-affecting-us-universities)
  * [Microsoft Security Blog: Investigating Storm-2755 Payroll Pirate Attacks (2026-04-09)](https://www.microsoft.com/en-us/security/blog/2026/04/09/investigating-storm-2755-payroll-pirate-attacks-targeting-canadian-employees)
  * [Reco Security Research: Inside a Machine-Speed 33-Second Workday Payroll Diversion Campaign (2026-11)](https://www.reco.ai/blog/inside-a-machine-speed-workday-payroll-diversion-campaign)
