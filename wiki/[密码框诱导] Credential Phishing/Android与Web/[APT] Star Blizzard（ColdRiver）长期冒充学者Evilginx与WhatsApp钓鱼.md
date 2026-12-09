# [APT] Star Blizzard（ColdRiver）长期冒充学者Evilginx与WhatsApp钓鱼

* **攻击类型**：国家级长线鱼叉式社工钓鱼 / Evilginx 中间人（AiTM）实时凭据与会话 Cookie 窃取（绕过 MFA）+ WhatsApp「已关联设备（Linked Devices）」二维码劫持
* **活跃时间与地区**：2019 年起持续活跃至 2025 年 1 月披露（2022–2023 年 Evilginx 行动由微软与 CISA AA23-341A 联合预警；2024 年 10 月微软 DCU 与美国司法部查封基础设施；2024 年 11 月转向 WhatsApp 钓鱼并于 2025 年 1 月披露） · 重点袭击英国、美国及其他北约成员国、俄罗斯周边国家 · 主要目标为政府与外交部门（现任及前任官员）、涉俄防务政策与国际关系学者、对乌援助机构、国防工业、美国能源部（DOE）设施、智库、NGO、记者及信息安全企业 · 定量指标：2023 年 1 月至 2024 年 8 月袭击数十家民间社会组织；2024 年 10 月 3 日以来微软与美国司法部累计查封或关停超 180 个涉案钓鱼网站
* **涉事软件与样本**：
  * **关联威胁组织**：Star Blizzard（曾用名 SEABORGIUM，亦称 Callisto Group / TA446 / COLDRIVER / TAG-53 / BlueCharlie，英美澳加新多国网安机构联合归因隶属俄罗斯联邦安全局 FSB 第 18 中心）
  * **涉事平台与仿冒载体**：云邮箱服务（Microsoft 365 / Office 365、Google Workspace、Exchange 及个人 Webmail）、云文件共享平台（Microsoft OneDrive、Google Drive、Proton Drive）、邮件营销平台（HubSpot、MailerLite）、短链与安全跳转服务（Bitly、Cuttly、`t[.]ly`、Microsoft 365 Safe Links）、WhatsApp（WhatsApp Web / Linked Devices）；攻击者常用高仿发件邮箱包括 `@proton[.]me`、`@protonmail[.]com`、Outlook、Gmail 与 Yahoo
  * **攻击框架与抗分析组件**：开源 AiTM 反向代理框架 **Evilginx**（配置针对目标邮箱的 `phishlet`）、成对专用 VPS 架构（前端重定向服务器 + 后端 Evilginx 服务器）、浏览器指纹与反自动化扫描 JS 脚本（早期标题 `"Collect and Send User Data"`，2023 年 5 月升级版标题 `"Docs"`，内含 `pluginsEmpty()`、`isAutomationTool()`、`sendToBackend(data)`）、hCaptcha 人机验证前置拦截、WhatsApp Web 消息导出浏览器插件
  * **代表性域名、注册商与证书特征**：早期主用 NameCheap，2024 年分散至 Hostinger UAB、Realtime Register、GMO Internet、PublicDomainRegistry、Eranet International、Tucows；TLS 证书统一由 Let's Encrypt 签发（`C=US, O=Let’s Encrypt, CN=R3`）。典型域名与基础设施包括：
    * 2024 年多跳链与新注册域名：`mechengsys[.]net`（Hostinger 共享主机重定向站）、`vidmemax[.]com`（Evilginx VPS）、`confsendlist[.]org`、`asyncmainfunc[.]net`、`postpackfull[.]com`、`bootsgatein[.]net`、`getshowprofile[.]com`、`authadm[.]tools`、`directic[.]net`、`sgmods[.]net`、`calmlion[.]org`
    * 2024 年 10 月末观测域名（WhatsApp 转向期）：`civilstructgeo[.]org`、`aerofluidthermo[.]org`
    * 2023 年 DGA 域名与营销平台子域：`centralitdef[.]com`、`docsinfohub[.]com`、`dbasechecker[.]com` 等批量域名；HubSpot 子域（如 `djs53104[.]eu1[.]hubspotlinksfree[.]com`）与 MailerLite 子域（`ydjjja[.]clicks[.]mlsend[.]com`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源情报摸底与「无附件 / 破损二维码」破冰建信

* **行为序列与强迫交互**：
  1. **人脉与话题侦察**：Star Blizzard 通过社交媒体与职业网络平台搜集目标履历、涉俄/涉乌研究议题及真实社交与学术人脉，确定具有信任背书的冒充对象。
  2. **双轨账号伪装与个人邮箱投递**：注册与目标领域知名专家、熟人或美方政府/外交官员姓名高度一致的免费邮箱（尤其高频使用 `@proton[.]me`、`@protonmail[.]com` 或 Outlook 账号），并建立虚假职业社交档案；投递时刻意优先发送至目标的**个人邮箱**，以避开企业邮件网关的安全检查。
  3. **多轮破冰降防**：
     * **常规文档诱饵路径**：首封邮件刻意**不附带任何附件或链接**，仅以讨论研究议题或请求审阅一份文稿为由礼貌寒暄，甚至与目标持续开展数周的多轮正常通信以建立稳固信任。
     * **2024 年 11 月 WhatsApp 变体路径**：冒充美国政府官员向传统情报目标（政界、外交界、对乌援助 NGO 与学者）发送首封邮件，邀请加入关于支持乌克兰非政府组织最新倡议的 WhatsApp 群组，但邮件内嵌入的二维码被**故意设计为损坏状态**（无法解析至任何有效域名），借此诱导受害者主动回信询问“二维码打不开”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（常规破冰邮件）】**
> * 冒充目标认识的同行或知名专家发送首封无附件、无外链邮件，围绕对方专长的防务政策或俄乌局势话题寒暄，并礼貌询问对方是否方便审阅一份相关研究文件（`"asking them to review a document"`）。
>
> **【WhatsApp 变体首封邮件主题描述】**
> * `"the latest non-governmental initiatives aimed at supporting Ukraine NGOs."`（旨在支持乌克兰非政府组织的最新非政府倡议）

#### 阶段 2：多跳隐蔽外链投递（PDF 诱饵 / 篡改 OneDrive 模板 / 短链嵌套）

* **行为序列与强迫交互**：
  1. **待目标回复后投递真载荷**：一旦受害者回信表达意愿或反馈首封二维码失效，Star Blizzard 随即发送第二封邮件交付恶意跳转链路。为绕过安全邮件网关对恶意域名的拦截，2022 至 2024 年间连续演化出四种投递载体：
     * **定制 PDF + 嵌套 Safe Links 多跳链（2024-08）**：在邮件中附带如 `Ru-Ua-Ceasefire.pdf` 的文档诱饵，内含伪造的报错提示与 `"View online"` 按钮。该按钮隐藏了一个由攻击者控制的两个 Outlook 账号互发邮件生成的真实 Microsoft 365 Safe Links URL（`na01.safelinks.protection.outlook[.]com`），点击后先跳向 Bitly 短链 → 再跳转 Cuttly 短链 → 再跳至被用作开放重定向器（Open Redirector）的合法或共享主机站点（如 `mechengsys[.]net`）→ 最终落至搭载 Evilginx 的 VPS（`vidmemax[.]com`）。
     * **篡改合法 OneDrive 共享通知 HTML（2024-07 至 2024-08）**：先用伪装的 Proton 账号在 OneDrive 上传一份无害 PDF 或 Word 文档并执行共享，获取官方通知邮件的完整 HTML 模板后，手动篡改发件人显示名称并将 `"Open"` 按钮背后链接替换为重定向域名，直接发送“无 PDF 附件”的纯网页钓鱼信。
     * **加密 PDF / Proton Drive 密码投递（2023）**：直接发送加密 PDF 附件，或将 PDF 托管在 Proton Drive / OneDrive 生成受密码保护的分享链接，并在同一封或紧随其后的邮件中提供打开密码以规避邮件沙箱扫描。
     * **邮件营销平台掩护（2023-08 至 2023-10）**：利用 HubSpot 与 MailerLite 生成的合法营销活动子域 URL 作为重定向起点，借以追踪大量目标的点击状态（需填真实可控的 Reply-to 邮箱）并消除邮件正文中的恶意自有域名。
     * **WhatsApp 备用短链投递（2024-11）**：在第二封跟进邮件中附带经 Microsoft Safe Links 包装的 `t[.]ly` 短链，作为加入前述 WhatsApp 群组的备用链接。
* **真实诱骗原话 / 界面文案**：

> **【PDF 诱饵文档内嵌报错与按钮文案（`Ru-Ua-Ceasefire.pdf`）】**
> * 文档标题：`"Assessing Russia-Ukraine Ceasefire/Negotiations Proposition: Preconditions, Substance, Guarantees/Dilemmas?"`（评估俄乌停火/谈判提议：先决条件、实质内容、保障与困境？）
> * 遮罩报错提示：`"Something went wrong. Please try to view it online."`（出现错误，请尝试在线查看。）
> * 交互按钮：`"View online"`（在线查看）
>
> **【篡改 OneDrive 邮件按钮文案】**
> * `"Open"`（打开）

![阶段 2 实景（报告原图）：Star Blizzard 构造的 Ru-Ua-Ceasefire.pdf 诱饵，叠加 Adobe 图标与「Something went wrong. Please try to view it online.」报错提示，按钮内嵌经 Outlook Safe Links 包装的 Bitly 多跳链接](../../assets/report_screenshots/p2_cred/www-microsoft-com-3d3266e723_c1485ce6.png)

#### 阶段 3：反自动化指纹校验、高仿认证页 AiTM 截获与 WhatsApp 扫码绑定

* **行为序列与强迫交互**：
  1. **重定向节点指纹过滤（`"Docs"`）**：点击外链进入攻击者控制的前端重定向 VPS 后，浏览器页面标签常显示为 `"Docs"`，首先静默运行客户端探测脚本采集浏览器插件状态及自动化框架特征（检测是否为 Selenium、PhantomJS、Nightmare 等扫描器）并 POST 至后端评估。若被判定为安全扫描器，服务器返回 HTTP 错误直接终止链条；若判定为真实受害者，则先弹出 hCaptcha 验证码要求手动勾选，或直接放行至下一跳。
  2. **路径 A：Evilginx AiTM 实时截获凭据、MFA 与会话 Cookie**：
     * 浏览器最终打开由 Evilginx 反向代理的高仿邮箱登录界面，域名为攻击者注册的混淆域名，但**账号输入框已预先填好受害者的目标邮箱地址**；
     * 受害者输入账号密码后，Evilginx 实时将请求转发给真实云邮箱服务商；若目标开启了 MFA 或无密码登录，受害者手机随即收到真实的一次性验证码或认证审批弹窗，在诱导页面完成输入或审批后，攻击者端实时拿到用户名、密码、MFA 令牌及认证完成后的完整会话 Cookie。
  3. **路径 B：WhatsApp 关联设备二维码诱导绑定（2024-11 变体）**：
     * 点击 `t[.]ly` 备用短链后，受害者被跳转至伪装成加入“美乌 NGO 群组”指引的网页，页面核心位置展示一枚二维码，诱导用户使用手机 WhatsApp 扫描以“加入群组”；
     * 该二维码实为 WhatsApp 合法的**关联新设备（Linked Device）**或 WhatsApp Web 配对码，受害者一旦扫码确认，即在不知情的情况下将自己的 WhatsApp 账号与攻击者端浏览器会话完成绑定。
* **真实诱骗原话 / 界面文案**：

> **【重定向中间页标题】**
> * `"Docs"`
>
> **【WhatsApp 钓鱼页诱导加群文案（Figure 3 标注）】**
> * `"To join the US-Ukraine NGOs Group..."`（要加入美乌 NGO 群组……——实际展示 WhatsApp 设备关联二维码）

#### 阶段 4：会话接管、转发规则持久化、WhatsApp 消息导出与通讯录扩散

* **行为序列与强迫交互**：
  1. **云邮箱全量窃密与规则留后门**：Star Blizzard 利用 Evilginx 捕获的会话 Cookie 直接绕过 MFA 登入目标 Microsoft 365、Google Workspace、Exchange 或个人邮箱，大批量读取并导出收件箱邮件与敏感附件；随后在邮箱设置中创建**自动转发规则（Mail-Forwarding Rules）**，确保即便受害者事后修改密码，攻击者仍可持续监控所有新收发邮件。
  2. **通讯录窃取与二次鱼叉扩散**：采集目标邮箱内的邮件列表与联系人簿，既用于扩展下一批侦察目标，也直接利用已被盗用的真实受害者邮箱向其原有联系人发起更具欺骗性的二次鱼叉钓鱼。
  3. **WhatsApp 聊天数据批量导出**：在 WhatsApp 关联设备劫持成功后，攻击者通过已配对的 WhatsApp Web 端访问目标聊天记录，并利用现成的第三方 WhatsApp Web 消息导出浏览器插件直接批量外传对话数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **客户端反自动化扫描 JavaScript 结构（`"Collect and Send User Data"` / `"Docs"`）**
   * 自 2023 年 4–5 月起，Star Blizzard 在前端重定向服务器部署自研 JS 探针替代单一的 hCaptcha 过滤，由以下三个核心函数构成（微软报告披露其代码逻辑）：
     * `pluginsEmpty()`：检查当前访问浏览器是否安装了插件（`navigator.plugins` 特征），用于识别无头浏览器或沙箱爬测环境。
     * `isAutomationTool()`：遍历检测页面是否由自动化测试/爬虫框架驱动（重点探测 `Selenium`、`PhantomJS`、`Nightmare` 等特征标志），返回包含检测结果的对象。
     * `sendToBackend(data)`：将 `isAutomationTool()` 采集到的环境指纹通过 HTTP `POST` 请求发往重定向服务器；若后端判定为真实人类访问（Good Verdict），响应体返回动态载荷并通过 `eval()` 在客户端执行，完成向 hCaptcha 或 Evilginx 节点的跳转；判定异常则直接返回 HTTP 错误响应阻断分析。

2. **Evilginx 双服务器 AiTM 架构与多跳规避链条**
   * **成对 VPS 分离部署**：每次行动固定配置两台独立 VPS 与不同注册域名——前置「重定向服务器」负责指纹校验、反爬与状态过滤；后端「Evilginx 服务器」加载对应邮箱服务商的 `phishlet` 执行实时 HTTPS 反向代理，规避安全网关直接扫描 Evilginx 特征。早期前端域名曾借助带反向代理功能的 DNS 服务商隐藏真实 VPS IP（Evilginx 域名本身未使用该代理）。
   * **多跳白名单封装与开放重定向滥用**：2024 年 8 月起在邮件/PDF 中嵌入由攻击者账号在 Outlook 内部流转产生的真实 `na01.safelinks.protection.outlook[.]com` 链接，依次串联 Bitly → Cuttly → 合法网站开放重定向漏洞或共享主机过滤节点（`mechengsys[.]net`）→ 最终落至 Evilginx 服务器（`vidmemax[.]com`）。
   * **DGA 域名随机化与注册特征**：在 2023 年 8 月公开报告曝光其固定词表 DGA 后，Star Blizzard 迅速升级词库实现更高随机化（如 `firewitches[.]com`、`solartemplar[.]com`、`barbarictruths[.]com` 等），并在 2024 年由单一依赖 NameCheap 转向 Hostinger UAB、Realtime Register、GMO Internet 等多注册商分散注册，但域名仍普遍呈同时间批组注册且同步申请 Let's Encrypt R3 X.509 证书。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Star Blizzard increases sophistication and evasion in ongoing attacks - Microsoft](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks)
  * [New Star Blizzard spear-phishing campaign targets WhatsApp accounts - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/01/16/new-star-blizzard-spear-phishing-campaign-targets-whatsapp-accounts)
  * [Russian FSB Cyber Actor Star Blizzard Continues Worldwide Spearphishing Campaigns - CISA AA23-341A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-341a)
