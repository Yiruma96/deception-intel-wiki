# [事件] Storm-2372滥用微软365设备代码流Device Code Phishing定向接管政企账号

* **攻击类型**：凭据与令牌钓鱼（Credential Phishing / OAuth 2.0 Device Code Phishing，滥用 Microsoft Entra ID 设备代码授权流与 AI 驱动自动化基础设施 EvilTokens PhaaS 劫持会话令牌并绕过 MFA）
* **活跃时间与地区**：2024 年 8 月起持续活跃至 2026 年 4 月（微软 2025 年 2 月 13 日首次披露，2025 年 2 月 14 日更新客户端 ID 演进，2026 年 7 月 31 日补充归因评估 Storm-2372 为 Midnight Blizzard 初始访问子集群；2026 年 4 月 6 日微软进一步披露结合 AI 诱饵与 EvilTokens PhaaS 的规模化升级活动） · 波及欧洲、北美、非洲及中东多国 · 攻击目标覆盖政府机构、非政府组织（NGO）、IT 服务与科技、国防、电信、医疗、高等教育及能源/油气行业；2026 年升级活动借助 Railway.com 弹性启动数千个短生命周期轮询节点实现端到端自动化大规模投毒与动态发码（原文未披露具体受损机构数量或经济损失金额）
* **涉事软件与样本**：伪装载体包括 WhatsApp、Signal、Microsoft Teams（虚假会议邀请）、DocuSign / Google / Microsoft 文档预览与电子签名页、语音邮件通知及 IT 密码过期提醒；涉案工具与归因包括 Storm-2372（评估属 Midnight Blizzard 初始访问子集群）、EvilTokens（PhaaS 工具包）；滥用合法端点与服务包括 `microsoft.com/devicelogin`、`login.microsoftonline.com/common/oauth2/deviceauth`、`GetCredentialType` 接口、Microsoft Authentication Broker 客户端 ID、Device Registration Service、Microsoft Graph API、Microsoft Exchange Online（ApplicationId `20893`）；滥用云基础设施与钓鱼域名包括 Railway.com（Node.js 轮询节点）、Vercel（`*.vercel.app`）、Cloudflare Workers（`*.workers.dev`）、AWS Lambda、Cloudflare、DigitalOcean、被入侵合法站点及品牌仿冒/随机子域名（`graph-microsoft[.]com`、`portal-azure[.]com`、`office365-login[.]com`、`a7b2-c9d4.office-verify[.]net`）；关联恶意 IP 段包括 `162.220.232.0`（Railway.com）、`162.220.234.0`（Railway.com）、`89.150.45.0`（HZ Hosting）、`185.81.113.0`（HZ Hosting）、`8.228.105.*`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标账号侦察与社交破冰 / AI 定向邮件投递

* **行为序列与强迫交互**：
  1. **租户账号前置核验（2026 年升级链路）**：攻击者在发起钓鱼前 10 至 15 天，批量查询微软 `GetCredentialType` 接口，预先确认目标电子邮箱地址在对应租户（Tenant）中真实存在且处于活跃状态。
  2. **第三方即时通讯社交破冰（2024 年 8 月起 Storm-2372 早期手法）**：攻击者通过 WhatsApp、Signal 或 Microsoft Teams 主动接触政企与 NGO 目标，冒充与目标工作相关的知名人士寒暄建立信任（develop rapport），为后续投递线上会议或活动邀请铺垫。
  3. **多主题高压或岗位定制邮件投递**：在 2025 年早期活动中，攻击者通过邮件发送伪装为 Microsoft Teams 在线会议或线上活动的邀请，并将攻击者生成的设备代码伪装为会议邀请 ID；在 2026 年 4 月披露的升级活动中，攻击者利用生成式 AI 贴合受害者职位角色（如财务、高管、行政或制造业流程）批量生成超个性化钓鱼邮件，主题涵盖 RFP 招标书、发票、共享文档、电子签名、语音邮件通知及账户异常提醒，并在邮件中嵌入直连 URL、PDF 附件或 HTML 附件。
* **真实诱骗原话 / 界面文案**：

> **【邮件诱饵主题与紧迫提示文案】**
> * `"Action Required: Password Expiration"`（中文直译：“需要操作：密码过期”）
>
> **【原文转述话术】**
> * 攻击者在 WhatsApp、Signal 与 Microsoft Teams 上冒充与目标工作相关的知名人士建立联系与信任，随后通过电子邮件发送虚假的线上活动或 Microsoft Teams 会议邀请，诱使目标使用其伪装成“会议邀请 ID”的设备代码完成身份验证。

#### 阶段 2：无服务器多跳重定向与“交接”式高仿着陆页诱导

* **行为序列与强迫交互**：
  1. **高信誉 Serverless 与被入侵站点多跳绕过**：受害者点击邮件中的链接或附件后，为规避安全邮件网关、自动化 URL 扫描器及沙箱检测，跳转链路不直连最终钓鱼站，而是经过被入侵的合法网站，以及 Vercel（`*.vercel.app`）、Cloudflare Workers（`*.workers.dev`）和 AWS Lambda 等无服务器平台托管的重定向节点，混入正常企业云流量中。
  2. **品牌仿冒域名与随机子域名兜底**：跳转后命中模仿技术或管理服务的域名（如 `graph-microsoft[.]com`、`portal-azure[.]com`、`office365-login[.]com`）或随机生成的多级子域名（如 `a7b2-c9d4.office-verify[.]net`），防止单个 URL 被标记后整域失效。
  3. **Browser-in-the-Browser 与交接前端渲染**：着陆页不索要传统密码，而是刻意设计为引导至微软官方页面的“交接（handoff）”前端。页面或通过 Browser-in-the-Browser（在当前网页内渲染模拟浏览器弹窗）加载伪造的设备登录界面，或展示模糊化的文档“预览”界面，涵盖文档访问、电子签名、语音邮件通知等主题；部分场景会先提示受害者输入电子邮箱地址以便后台带入参数。页面预先加载了隐藏的自动化脚本，只待受害者点击身份验证或跳转按钮。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼着陆页诱导按钮文案】**
> * `"Verify identity"`（中文直译：“验证身份”）
> * `"Continue to Microsoft"`（中文直译：“继续前往 Microsoft”）

#### 阶段 3：按需动态生成设备代码、剪贴板劫持与官方页 MFA 授权

* **行为序列与强迫交互**：
  1. **实时动态申请 15 分钟有效设备代码（突破静态超时瓶颈）**：传统静态设备代码钓鱼将预先申请的代码直接写入邮件，一旦目标超过 15 分钟才查收邮件便会失效。在 2026 年 4 月披露的升级架构中，着陆页在受害者点击跳转至最终页面时，由前端脚本立即向攻击者后台（如部署于 Railway.com 的数千个短生命周期 Node.js 轮询节点）的 `/api/device/start/` 或 `/start/` 接口发起 `POST` 请求（携带 64 位十六进制自定义请求头 `X-Antibot-Token` 且请求体 `content-length: 0`）。
  2. **代理请求微软官方端点与展示代码**：攻击者后台作为代理，将受害者邮箱作为提示参数（hint）按需向微软官方设备授权端点发起请求，实时获取一个拥有完整 15 分钟有效期的新鲜设备代码（Device Code）及隐藏的会话标识码（Session Identifier Code），并将该设备代码展示在着陆页上。
  3. **剪贴板自动劫持与官方门户跳转**：为压缩受害者在 15 分钟窗口内的输入耗时，页面脚本立即调用 `navigator.clipboard.writeText` API 将新生成的设备代码静默写入受害者 Windows 剪贴板，同时通过按钮引导或直接打开微软真实官方设备登录页 `microsoft.com/devicelogin`（即 `login.microsoftonline.com/common/oauth2/deviceauth`）。
  4. **受害者在真实官方页完成输入与 MFA 认证**：受害者在真实的微软官网界面粘贴剪贴板中的设备代码（或手动输入被伪装成 Teams 会议 ID 的代码）。若当前浏览器无有效会话，受害者按正常流程输入微软账号密码并完成 MFA 验证；若已登录，则直接确认授权提示，从而将攻击者后台发起的 OAuth 会话绑定至受害者身份。授权完成后，着陆页还会把受害者跳转至 DocuSign、Google 或 Microsoft 等正常占位站点以掩盖异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除微软官方标准确认提示（`"Cancel"` / `"Continue"`）及早期伪装 Teams 会议邀请 ID 外的施害方额外弹窗话术。

![阶段 3 实景（报告原图）：Microsoft Security Blog 披露的 Device Code Phishing 六步攻击循环示意图（攻击者申请设备代码→投递给受害者→受害者在真实官方页输入代码、账密与 MFA→服务端签发并由攻击者回收访问令牌）](../../assets/report_screenshots/p2_cred/www-microsoft-com-69f951f20f_f41b492d.png)

#### 阶段 4：后台异步轮询窃取令牌与注册受控设备（PRT 持久化）

* **行为序列与强迫交互**：
  1. **前端高频轮询捕获令牌**：在向受害者展示设备代码并打开 `microsoft.com/devicelogin` 后，恶意着陆页脚本调用 `checkStatus()` 函数，利用 `setInterval` 每 3 至 5 秒向攻击者后端 `/state` 端点发送隐藏会话标识码。在受害者操作期间该接口返回 `"pending"`，一旦受害者在官网完成 MFA 登录，下一次轮询即返回成功状态，攻击者后台正式获取受害者账号的合法访问令牌（Access Token）与刷新令牌（Refresh Token），无需窃取密码即可在令牌有效期内持续访问账号资源。
  2. **区域匹配代理伪装登录**：Storm-2372 在使用窃取的令牌登录时，刻意使用与目标地理区域一致的代理 IP，以隐匿异常登录活动。
  3. **滥用 Authentication Broker 注册受控设备获取 PRT**：2025 年 2 月 14 日微软观测到 Storm-2372 迅速切换为在设备代码流中使用 **Microsoft Authentication Broker** 的特定客户端 ID；在 2026 年 4 月活动中，攻击者亦在攻陷后最快 10 分钟内利用获得的刷新令牌请求 **Device Registration Service** 令牌，将攻击者控制的设备注册进受害者组织的 Microsoft Entra ID，并凭借同一刷新令牌与新注册设备身份进一步换取主刷新令牌（Primary Refresh Token, PRT），实现脱离原会话的长期持久化访问。
* **真实诱骗原话 / 界面文案**：本阶段为攻击者前端脚本静默轮询与云端身份接口持久化操作，原文未披露面向受害者的诱骗话术。

#### 阶段 5：Graph 侦察、高价值画像筛选、恶意收件箱规则与横向钓鱼

* **行为序列与强迫交互**：
  1. **高价值人员筛选与自动化目录测绘**：取得有效令牌后，攻击者借助公开资料与企业通讯录自动化筛选出财务、高管或管理员等高权限目标，并调用 Microsoft Graph API 快速测绘组织内部架构与权限分布。
  2. **关键词检索与高敏邮件窃密**：在 2025 年 2 月报告中，Storm-2372 通过 Microsoft Graph 搜索包含 `username`、`password`、`admin`、`teamviewer`、`anydesk`、`credentials`、`secret`、`ministry` 和 `gov` 等关键词的邮件并批量外泄；在 2026 年 4 月报告中，针对具备财务权限的账户，攻击者重点检索并窃取电汇转账详情、待付发票及高管往来信函。
  3. **创建特殊字符收件箱规则与内部横向钓鱼**：部分攻击者在等待数小时以规避即时告警后，利用 Microsoft Office Application（对应 Exchange Online ApplicationId `20893`）创建仅由特殊标点符号命名的恶意收件箱规则（如匹配正则 `^[!@#$%^&*()_+={[}\]|\\:;""'<,>.?/~` -]+$`），用于隐藏或自动转移外泄邮件痕迹；同时利用已被攻陷的受害者邮箱向同一企业内部其他用户发送附带设备代码钓鱼链接的内部邮件，完成横向扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段内部二次横向钓鱼邮件的具体正文文案。

---

### 真实样本静态逆向与代码对抗特征

* **动态发码与前端反扫描请求机制**：
  * 着陆页加载后向攻击者代理后端 `/api/device/start/` 或 `/start/` 发起 `POST` 请求，请求体为空（`content-length: 0`），且携带名为 `X-Antibot-Token` 的自定义 HTTP 请求头（值为 64 位十六进制字符串），以此过滤自动化爬虫并在用户交互瞬间才触发向微软设备授权端点的实时请求，绕过 OAuth 2.0 设备代码 15 分钟固定过期窗口。
* **剪贴板自动写入与实时状态轮询**：
  * 前端脚本通过 Web API `navigator.clipboard.writeText(...)` 将生成的 8 位以上设备代码强制写入受害者系统剪贴板，随后借助 `checkStatus()` 与 `setInterval`（每 3–5 秒一次）向后端 `/state` 提交隐藏会话标识码，实时监控受害者在 `microsoft.com/devicelogin` 上的 MFA 完成状态。
* **OAuth 客户端 ID 劫持与 PRT 持久化路径**：
  * 2025 年 2 月 14 日起，攻击者指定 Microsoft Authentication Broker 客户端 ID 发起设备代码授权流，利用返回的 Refresh Token 向 Entra ID Device Registration Service 申请注册攻击者控制的恶意设备，进而签发主刷新令牌（PRT）以维持跨会话访问。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Storm-2372 Device Code Phishing](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign)
  * [Microsoft Security Blog: AI-Enabled Device Code Phishing (Apr 2026)](https://www.microsoft.com/en-us/security/blog/2026/04/06/ai-enabled-device-code-phishing-campaign-april-2026)
