# [事件] 企业 M365 与 Google Workspace 恶意 OAuth 授权钓鱼、ConsentFix 与 BluePhishing 代理蓝图劫持

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球 Microsoft 365（Entra ID）与 Google Workspace 企业租户
* **涉事软件与样本**：伪装 OAuth 应用（`PDF` `a69a0f78-...`、`Adobe Drive` `14b2864e-...`、`Teams Task Planner` `a8ca8dad-...`、`DocuSign-2025` `f99a0806-...`、失陷 AI 应用 `Context.ai`）、设备码套件 `EvilTokens`（`Storm-2992` / `Storm-2372`）、第一方授权码劫持工具包 `ConsentFix v3` 及多租户 AI 代理蓝图 `BluePhishing`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 投递伪装电子签章、调薪通知、密码过期告警或 `.ics` 日历邀请邮件，引导员工点击包裹在真实 `login.microsoftonline.com` 或 `accounts.google.com` 域名下的 OAuth 授权链接以绕过邮件网关。 | **【伪装共享签章与密码过期邮件诱饵】**<br>「OneDrive: You have received a new document today.」<br>「Salary Adjustment Document — 2026」<br>「Action Required: Password Expiration」 |
| **2. 诱导进入/下载** | **路径 A（高危权限直接同意）**：弹出真实系统授权框请求 `Mail.ReadWrite`、`Files.ReadWrite.All`、`offline_access` 或 Google Drive 全盘读写。<br>**路径 B（低权限/错误码强制重定向）**：无论受害者点击 `Accept` 还是 `Cancel`（或故意构造 `prompt=none` 触发 `65001` 错误），均被 `redirect_uri` 强行跳转至 `Tycoon` 钓鱼页或自动下发含白加黑 `crashhandler.dll` 的恶意压缩包。 | **【系统原生授权弹窗文本与诱导按钮】**<br>弹窗标题：「Permissions requested」<br>权限说明：「Maintain access to data you have given it access to」<br>操作按钮：「Complete su firma」 / 「Accept」 / 「Cancel」 |
| **3. 端内强迫交互** | 为绕过租户拦截第三方应用的策略，**`EvilTokens` 设备码套件**每 3 秒轮询刷新设备码自动写入剪贴板，诱导访问 `microsoft.com/devicelogin` 粘贴；**`ConsentFix`** 则滥用微软预信任第一方应用 `Microsoft Azure CLI`，诱导用户登录真实微软页后将重定向至 `localhost` 地址栏中含 `code=` 的完整链接复制或拖拽回钓鱼页。 | **【设备码复制与第一方回环地址粘贴诱导】**<br>着陆页按钮：「Copy Code」→「Continue with Microsoft」 |
| **4. 盗刷/收割** | 换取免 MFA 的持久刷新令牌或主刷新令牌（PRT）长期静默读写企业邮箱与网盘；失陷后更在租户内自建 2 年密钥二方应用（回调 `127.0.0.1:7823`），或通过 `BluePhishing` 同意链接注入 AI Agent 蓝图批量衍生多达 **250 个**隐藏代理身份驻留。 | — |

### 汇聚信源与样本
* [Microsoft Security Blog: Storm-2372 Conducts Device Code Phishing Campaign (2025-02-13)](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/)
* [Proofpoint: Microsoft OAuth App Impersonation Campaign Leads to MFA Phishing (2025-07)](https://www.proofpoint.com/us/blog/threat-insight/microsoft-oauth-app-impersonation-campaign-leads-mfa-phishing)
* [Microsoft Security Blog: OAuth Redirection Abuse Enables Phishing & Malware Delivery (2026-03-02)](https://www.microsoft.com/en-us/security/blog/2026/03/02/oauth-redirection-abuse-enables-phishing-malware-delivery/)
* [Push Security: Unpacking the Vercel Breach via Compromised Google Workspace OAuth App Context.ai (2026-04)](https://pushsecurity.com/blog/unpacking-the-vercel-breach)
* [Push Security: ConsentFix & ConsentFix v3 — Abusing First-Party Azure CLI OAuth Codes (2026)](https://pushsecurity.com/blog/consentfix-v3-analyzing-a-new-toolkit)
* [Microsoft Security Blog: Unmasking EvilTokens — Getting to the Root of Device Code Phishing (2026-09-22)](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing/)
* [Proofpoint: BluePhishing — Initial Access via Third-Party Agent Blueprint Consent (2026-11)](https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent)
