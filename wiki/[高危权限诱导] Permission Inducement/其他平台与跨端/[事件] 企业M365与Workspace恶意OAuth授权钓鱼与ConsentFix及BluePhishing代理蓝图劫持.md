# [事件] 企业 M365 与 Google Workspace 恶意 OAuth 授权钓鱼、ConsentFix 与 BluePhishing 代理蓝图劫持

* **攻击类型**：高危权限诱导（OAuth 同意与代理蓝图授权滥用） / 设备码与第一方授权码令牌劫持
* **活跃时间与地区**：2024 年 8 月 – 2026 年 11 月 · 全球 Microsoft 365（Entra ID）与 Google Workspace 企业、政府、NGO、金融、医疗与高校组织 · 定量指标：`Storm-2372` 自 2024 年 8 月起覆盖欧/美/非/中东多行业；Proofpoint 2025 年观测逾 50 款仿冒应用及 Tycoon 针对近 3,000 个账号（逾 900 家 M365 环境、成功率超 50%）的入侵尝试；`EvilTokens`（`Storm-2992`，2026 年 2 月出现）波及全球超 10,000 家组织、攻陷逾 12,000 个邮箱（Push Security 统计同期设备码钓鱼激增 37 倍）；2026 年 4 月 Vercel 因失陷 OAuth 应用 `Context.ai` 遭勒索 200 万美元（同类 SaaS OAuth 供应链攻击曾波及超 1,000 家组织、泄露逾 15 亿条记录）；2026 年 11 月 Proofpoint 公布 `BluePhishing` 概念验证，证实单个恶意代理蓝图可衍生多达 250 个代理身份。
* **涉事软件与样本**：受影响生态为 Microsoft Entra ID / M365 与 Google Workspace；涉事伪装与失陷 OAuth 应用涵盖 `iLSMART`、`Adobe`、`DocuSign`、`OneDrive-2025`、`RingCentral`、`SharePoint` 等数十个恶意应用注册，以及被窃密木马牵连的第三方 AI 应用 `Context.ai`（`110671459871-...apps.googleusercontent.com`）；核心团伙与工具套件包括 `Storm-2372`（归属 Midnight Blizzard 初始访问子集群）、`EvilTokens` PhaaS（`Storm-2992`，首购 1,500 美元+月费 500 美元，内置 44 套主题模板）、`Tycoon` / `ODx` / `EvilProxy` AiTM 钓鱼平台、`ConsentFix` 及 `ConsentFix v3`（最初关联 APT29，滥用 `Microsoft Azure CLI` 等第一方应用），以及概念验证攻击范式 `BluePhishing`（针对 Entra Agent ID 蓝图）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高可信诱饵投递与身份提供商域名掩护

* **行为序列与强迫交互**：
  1. **定向社交建联与高频商务邮件**：`Storm-2372` 先在 WhatsApp、Signal、Teams 冒充目标领域知名人士建立信任，随后发送伪造 Teams 会议邀请；`EvilTokens` 与 Proofpoint 追踪战役则借失陷企业邮箱或 SendGrid 大规模投递电子签章、报价单（RFQ，如冒充航空配件平台 ILSMart）、密码过期告警、薪酬福利、社保通知及 `.ics` 日历邀请或 PDF 附件。
  2. **正规认证域名与云托管掩护**：钓鱼入口直接包装为真实 `login.microsoftonline.com` 或 `accounts.google.com` OAuth 授权链接，或经 Cloudflare Workers（`.workers.dev`）、Vercel（`.vercel.app`）、Power Apps Portals 与 AWS Lambda 等高信誉服务多层跳转并设置假验证码，绕过传统邮件网关与 URL 扫描器。
* **真实诱骗原话 / 界面文案**：

> **【EvilTokens 高压钓鱼邮件主题原文】**
> * `"Action Required: Password Expiration"`（需要操作：密码即将过期）
>
> **【原文转述话术（多类社会工程学诱饵）】**
> * 攻击者在 Signal、WhatsApp 等通讯工具中冒充行业知名人士套近乎后发出虚假会议邀请，并将设备码伪装成 Teams 会议 ID；大规模邮件则围绕报价请求（RFQ）、合同签署、文档审阅、员工薪酬福利、社保与密码过期等高频办公主题诱导点击。

#### 阶段 2：OAuth 授权同意诱导与静默错误重定向分流

* **行为序列与强迫交互**：
  1. **低权限伪装同意与双向强跳（Proofpoint 2025）**：恶意 OAuth 应用（如仿冒 `iLSMART` 或 `Adobe`）仅申请基础资料读取等低敏感权限以规避警觉，且无论受害者在微软官方弹窗点击「Accept」还是「Cancel」，均会被 `redirect_uri` 强行跳转至验证码及高仿企业 Entra ID 品牌的 `Tycoon` AiTM 登录页，实时截获密码、MFA 令牌与会话 Cookie。
  2. **静默探针与故意报错重定向（Microsoft 2026-03）**：攻击者利用 `prompt=none` 搭配故意失效的 `scope`（或在无有效静默会话条件下）触发 OAuth 2.0 标准错误重定向（如错误码 `65001`），无需交互界面、不盗取令牌即可借助正规 IdP 域名将受害者无缝导向 `EvilProxy` 钓鱼页或恶意文件下载路径（自动下载含 `.LNK` 快捷方式、HTML 走私加载器及白加黑载荷的 ZIP 包），并通过 `state` 参数编码预填受害者邮箱。
  3. **影子 AI 集成供应链反噬（Vercel / Context.ai 2026-04）**：企业员工自助试用消费级 AI 应用 `Context.ai` 并授予 Google Workspace 宽泛 OAuth 权限（涵盖共享盘、共享日历等协作资源）后长期未撤销；上游厂商疑似因员工设备中窃密木马失陷后，攻击者直接盗取其后端存储的 OAuth 令牌反向接管下游企业高权限账户。
* **真实诱骗原话 / 界面文案**：

> **【微软 OAuth 恶意应用原生授权弹窗原文（iLSMART 案例）】**
> * 权限项 1：`"View your basic profile"`（查看你的基本资料）
> * 权限项 2：`"Maintain access to data you have given it access to"`（保持对你已授权数据的访问权限）
> * 交互按钮：`"Accept"`（接受） / `"Cancel"`（取消）

#### 阶段 3：设备码、回环授权码与 AI 代理蓝图的端内强迫交互

* **行为序列与强迫交互**：
  1. **动态设备码钓鱼（`Storm-2372` / `EvilTokens`）**：受害者访问钓鱼着陆页后，后台脚本实时向微软申请 15 分钟有效期的设备码并常自动写入剪贴板，页面提示点击复制并跳转至正规 `microsoft.com/devicelogin` 门户粘贴确认，同时每 3–5 秒轮询状态。若浏览器已有登录态，受害者仅需点选账号并确认即可免密码、免 MFA 完成对攻击者会话的授权。
  2. **第一方回环授权码劫持（`ConsentFix` / `ConsentFix v3`）**：为规避针对第三方应用与设备码流的封锁，攻击者融合 ClickFix 交互范式滥用预信任第一方应用（如 `Microsoft Azure CLI`），诱导受害者在真实微软登录页点选账户后重定向至无监听的 `localhost` 地址，再引导其将地址栏中含授权码的完整 URL 复制（v1）或拖拽（v2/v3）回钓鱼页面。
  3. **第三方 AI 代理蓝图同意（`BluePhishing`，PoC 2026-11）**：针对 Microsoft Entra Agent ID 治理盲区，攻击者向管理员或普通用户发送配置了多租户属性、预置资源权限（RRA）与权限继承规则的恶意代理蓝图同意链接；弹窗展示发布状态与向代理继承权限的提示，受害者一旦批准即在目标租户生成蓝图主体。
* **真实诱骗原话 / 界面文案**：

> **【EvilTokens 设备码钓鱼着陆页交互按钮原文】**
> * `"Copy Code"`（复制代码） → `"Continue"` / `"Continue with Microsoft"`（继续 / 使用 Microsoft 账号继续）
>
> **【原文转述话术（设备码与 ConsentFix 引导）】**
> * 钓鱼页面将动态生成的设备码包装为身份验证或会议接入码，引导用户在正规微软页面粘贴确认；ConsentFix 页面则指示用户在弹出微软页面选定工作账户后，将跳转后的本地回环链接复制或拖拽回原页面完成验证。

![阶段 3 实景（报告原图）：Microsoft 披露的设备码钓鱼六步攻击循环图，呈现攻击者申请设备码、诱骗受害者在正规认证页完成输入及截获访问令牌的全过程](../../assets/report_screenshots/p1_perm/www-microsoft-com-69f951f20f_f41b492d.png)

#### 阶段 4：免 MFA 持久驻留、令牌提权与大规模收割

* **行为序列与强迫交互**：
  1. **PRT 提权与跨应用横向接管**：`Storm-2372` 与 `EvilTokens` 均滥用 `Microsoft Authentication Broker` 客户端标识，借窃取的刷新令牌在目标租户注册攻击者设备并换取主刷新令牌（PRT），实现全量 Entra ID 资源的持久无感访问；`ConsentFix` 则可借助 FOCI（Family of Client IDs）机制用单一应用刷新令牌静默换取 Outlook、Teams、OneDrive 与 SharePoint API 权限；`Tycoon` 接管账户后还会新增 MFA 安全验证方式固化权限。
  2. **AI 辅助侦察与高价值资产收割**：攻击者经 Microsoft Graph API 检索凭据、远程协助工具、电汇与待付发票等敏感邮件并配置恶意收件箱规则隐匿痕迹；`EvilTokens` 内置 AI 助手自动筛选财务、高管与管理员邮箱并基于上下文生成二次 BEC 诱饵；Vercel 事件中，攻击者通过高权限开发者 Workspace 账户窃取内部仪表盘、员工记录、API 密钥、NPM 及 GitHub 令牌并索要 200 万美元赎金。
  3. **批量派生隐藏 AI 代理身份（`BluePhishing`）**：恶意代理蓝图在受害租户落地后默认获得不可撤销的 `AgentIdentity.CreateAsManager` 权限；结合公开可枚举的租户 ID 与发起人 ID，攻击者可经单个蓝图批量创建多达 **250 个**继承权限的代理身份，且通过用户同意继承的权限在 Entra 门户与 Graph 中不可见，极易隐匿于企业正常 AI 代理活动之中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **协议级规范特性滥用体系**：上述战役普遍不依赖软件漏洞，而是直接利用 OAuth 2.0 与云身份架构的合规行为形成绕过——包括授权服务器错误重定向滥用（RFC 6749 / RFC 9700 Section 4.11.2 提及的 `prompt=none` 与非法 `scope` 机制）、设备码流跨会话解耦（RFC 8628）、桌面应用 `localhost` 授权码回环流（ConsentFix）、同家族第一方客户端令牌互换（FOCI）以及 Entra Agent ID 的多租户蓝图权限继承模型。
* **无服务器编排与端云联动特征**：`EvilTokens` 与 `ConsentFix v3` 依托 Cloudflare Workers、Vercel、AWS Lambda 与 Pipedream 等合法云服务构建短命轮询节点与自动化令牌换取通道，有效混入正常企业云流量；OAuth 错误重定向投毒支线则在重定向落地端通过 ZIP 内嵌 `.LNK` 触发脚本解包，利用正规程序（`steam_monitor.exe`）侧载恶意 `crashhandler.dll` 在内存中解密执行后续载荷，打通身份钓鱼至终端失陷的链路。
* **核心防御与治理要点**：默认实施第三方 OAuth 应用与 AI 代理蓝图同意的「默认拒绝+管理员审批」策略；通过条件访问策略禁用非必需设备码流并收紧 Entra ID 设备注册权限；针对 FOCI 与高危第一方应用配置受限服务主体；在浏览器层部署实时 DOM 级钓鱼与 OAuth 异常流拦截，并推行 FIDO/Passkey 抗钓鱼认证及存量 OAuth 集成定期清理。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Storm-2372 Conducts Device Code Phishing Campaign (2025-02-13)](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign)
  * [Proofpoint: Microsoft OAuth App Impersonation Campaign Leads to MFA Phishing (2025-07)](https://www.proofpoint.com/us/blog/threat-insight/microsoft-oauth-app-impersonation-campaign-leads-mfa-phishing)
  * [Microsoft Security Blog: OAuth Redirection Abuse Enables Phishing & Malware Delivery (2026-03-02)](https://www.microsoft.com/en-us/security/blog/2026/03/02/oauth-redirection-abuse-enables-phishing-malware-delivery)
  * [Push Security: Unpacking the Vercel Breach via Compromised Google Workspace OAuth App Context.ai (2026-04)](https://pushsecurity.com/blog/unpacking-the-vercel-breach)
  * [Push Security: ConsentFix & ConsentFix v3 — Abusing First-Party Azure CLI OAuth Codes (2026)](https://pushsecurity.com/blog/consentfix-v3-analyzing-a-new-toolkit)
  * [Microsoft Security Blog: Unmasking EvilTokens — Getting to the Root of Device Code Phishing (2026-09-22)](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing)
  * [Proofpoint: BluePhishing — Initial Access via Third-Party Agent Blueprint Consent (2026-11)](https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent)
