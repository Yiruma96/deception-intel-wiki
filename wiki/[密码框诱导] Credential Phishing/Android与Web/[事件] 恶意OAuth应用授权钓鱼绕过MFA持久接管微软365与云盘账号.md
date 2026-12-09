# [事件] 恶意OAuth应用授权钓鱼绕过MFA持久接管微软365与云盘账号

* **攻击类型**：OAuth 同意钓鱼（OAuth Consent Phishing）与中间人攻击（AiTM）多因素认证绕过（MFA Phishing）
* **活跃时间与地区**：2024 年 12 月—2026 年 9 月（Proofpoint 自 2024 年 12 月起观测 Axios 活动并持续追踪 2025 年 1 月—6 月多轮活动；FBI IC3 披露 2025 年末至 2026 年 9 月持续活跃） · 美国及全球企业、政要与个人用户
* **涉事软件与样本**：
  * **恶意/仿冒 OAuth 应用名**：`iLSMART`、`Redirector App`、`Adobe`、`DocuSign`、`RingCentral`、`SharePoint`、`OneDrive-2025` 等（邮件活动中累计观测逾 50 个仿冒应用；云租户侧早期识别 20 余个特征一致的恶意应用，其中 4 个仿冒 Adobe、5 个仿冒 DocuSign）
  * **波及与定量指标**：
    * Proofpoint 2025 年初云租户数据：20 余个不同租户中超过 24 名用户完成 OAuth 授权，确认 5 起账户接管（ATO：假冒 `Adobe` 致 4 名用户失陷，`OneDrive-2025` 致 1 名用户失陷）；单轮邮件活动通常发送数千封邮件并波及数百家企业客户
    * 关联 Tycoon PhaaS 套件整体规模（2025 年截至 7 月）：已观测到针对超过 900 个 Microsoft 365 环境的近 3,000 个用户账号的入侵企图，确认成功率超过 50%
  * **恶意工具与套件**：Tycoon Phishing-as-a-Service（PhaaS，特征 User-Agent 为 `axios/1.7.9`、`axios/1.8.2`）、ODx Phishing Kit、SendGrid 投递链路
  * **关键 OAuth Client / App ID（16 个）**：`854189f9-4c71-44bb-9880-dd0c2f75922a`（Redirector App）、`14b2864e-3cff-4d33-b5cd-7f14ca272ea4`、`85da47ec-2977-40ab-af03-f3d45aaab169`、`355d1228-1537-4e90-80a6-dae111bb4d70`、`6628b5b8-55af-42b4-9797-5cd5c148313c`、`b0d8ea55-bc29-436c-9f8b-f8829030261d`、`22c606e8-7d68-4a09-89d9-c3c563a453a0`、`31c6b531-dd95-4361-93df-f5a9c906da39`、`055399fa-29b9-46ab-994d-4ae06f40bada`、`6a77659d-dd6f-4c73-a555-aed25926a05f`、`21f81c9e-475d-4c26-9308-1de74a286f73`、`987c259f-da29-4575-8072-96c610204830`、`db2eb385-c02f-44fc-b204-ade7d9f418b1`、`f99a0806-7650-4d78-acef-71e445dfc844`、`fdcf7337-92bf-4c70-9888-ea234b6ffb0d`、`fe0e32ca-d09e-4f80-af3c-5b086d4b8e66`
  * **涉案重定向与 Tycoon 钓鱼基础设施**：`hxxps[:]//azureapplicationregistration[.]pages[.]dev/redirectapp`、`hxxps://9b031a44-7158758d[.]yrqwvevbjcfv[.]es/SZgm3kXA/`、`yrqwvevbjcfv[.]es`、`hxxps://n3xxk[.]gmlygt[.]ru/chai!0jwio`、`gmlygt[.]ru`、`2a00:b703:fff2:35::1`、`hxxps://chikeukohandco[.]com/csi/index.html`、`hxxps://chikeukohandco[.]com/saas/Index.html`、`pw5[.]haykovx[.]es`、`hxxps[:]//workspacesteamworkspace[.]myclickfunnels[.]com/offices--af295`、`hxxps[:]//cleansbeauty[.]com/lost/apc.html`、`chrnobinson[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：注册恶意 OAuth 应用并经私信或失陷企业邮箱投递诱饵

* **行为序列与强迫交互**：
  1. **高权限直取型（FBI IC3 PSA260901 披露，2025 年末—2026 年 9 月）**：攻击者在合法云服务商（Microsoft 或 Google）注册恶意第三方应用，将其命名为看似合法的个人云盘存储或身份核验服务，并预先配置高危 API 权限（包括读取/写入邮件与文件等）。随后在商业即时通讯应用（CMA）或钓鱼邮件中直接私信知名人士、政府官员、媒体人及其家属和熟人，冒充政府官员、记者、学者或活动策划人，以“审阅文章/文档草稿（review a draft article or document）”“文件共享”或“活动邀请需通过第三方应用验证身份”为名发送诱导链接。
  2. **跳板重定向型（Proofpoint 2025 年 3 月 `ILSMart` 航空业案例）**：2025 年 3 月（实样邮件时间为 `20/03/2025, 12:51`），攻击者利用一家美国小型航空公司的已失陷邮箱，以航空国防库存定位服务商 `ILSMart` 的加急询价单（RFQ）为主题群发邮件。邮件中伪造 `ILS Request for Quote` 表单，嵌入 `See Quote List OR Submit No Quote`、`Fast Quote` 与 `Review Quotation OR No Quote` 等链接，指向真实微软登录域名 `https://login.microsoftonline.com/common/reprocess?ctx=...`。
  3. **营销服务中转型（Proofpoint 2025 年 6 月 `Adobe` 案例）**：攻击者通过 `SendGrid` 发送仿冒 `Adobe` 的钓鱼邮件，内含唯一追踪链接 `hxxps://chikeukohandco[.]com/csi/index.html?...`，经中间跳转将受害者送往托管在 Microsoft Azure 上的恶意 OAuth 应用 `"Redirector App"`。
* **真实诱骗原话 / 界面文案**：

> **【ILSMart 仿冒加急询价邮件（2025 年 3 月 20 日实样）】**
> * 邮件主题：`"RFQ No: ILSCQDS250313082228"`
> * 表单正文：`"ILS Request for Quote"` / `"Priority: Expediate"` / `"Quote By: Mar-25-25 08:22AM CDT(UTC-5)"` / `"See Quote List OR Submit No Quote"`
> * 料号明细：`"Item 01 | Part No. Searched: 3520-1179-01 | Description: FROTH MODULE ASSEMBL | Qty: 10"`
> * 降级诱导提示：`"Note: Outlook 2007, Lotus Notes and many webmail applications (such as Hotmail and Yahoo!) do not support the forms used in ILS RFQ emails. We recommend that you submit your quote by clicking the following link: Fast Quote ,"`（“注：Outlook 2007、Lotus Notes 及许多网页邮箱（如 Hotmail 和 Yahoo!）不支持 ILS RFQ 邮件中所用表单。建议您点击以下链接提交报价：Fast Quote ,”）
>
> **【FBI IC3 披露 CMA 社交工程话术（原文转述）】**
> * 攻击者常冒充政府官员、媒体人员、记者、学者或活动策划协调人，以 `"guise of a file sharing service"`（“文件共享服务”）名义请求目标审阅文章或文档草稿，或以 `"guise of an invitation to an event and the need to verify the target's identity"`（“活动邀请及需核验受邀人身份”）为借口诱导点击链接。

![阶段 1 实景（报告原图）：仿冒 ILS 加急询价钓鱼邮件及悬浮指向 login.microsoftonline.com 的恶意链接](../../assets/report_screenshots/p2_cred/www-proofpoint-com-840e95604f_a0a2938a.png)

#### 阶段 2：在微软/谷歌官方授权界面完成身份登录并触发 OAuth 同意弹窗

* **行为序列与强迫交互**：
  1. 由于链接首先指向真实的微软或谷歌 OAuth 授权地址（如 `login.microsoftonline.com/common/reprocess?ctx=...`），受害者在合法域名下正常登录账号，从而放松对域名的警惕。
  2. 登录完成后，浏览器弹出官方的 `"Permissions requested"`（权限请求）授权对话框：
     - **直取权限模式（IC3）**：弹窗要求用户点击 `'Allow'`，一旦批准即向攻击者应用授予读写邮件、访问云盘文件的高危范围权限。
     - **网关跳板模式（Proofpoint `iLSMART` / `Redirector App`）**：应用界面标注 `iLSMART` 且带有 `unverified` 标识及系统提示 `"This application is not published by Microsoft or your organization."`，仅申请看似无害的基础权限（`View your basic profile`、`Maintain access to data you have given it access to` 或 `openid+email+profile`）。但无论是点击 `Accept` 还是点击 `Cancel`，OAuth 协议的 `Redirect_uri` / 取消回调流都会将受害者强制重定向至攻击者控制的下一跳 URL（如 `https[:]//azureapplicationregistration[.]pages[.]dev/redirectapp` 或 `hxxps://chikeukohandco[.]com/saas/Index.html`）。
* **真实诱骗原话 / 界面文案**：

> **【微软官方域名承载的恶意 `iLSMART` 应用 OAuth 同意弹窗原文】**
> * 标题与提示：`"Permissions requested"` / `"iLSMART"` / `"unverified"` / `"This application is not published by Microsoft or your organization."`（“请求权限 / iLSMART / 未经验证 / 此应用并非由 Microsoft 或您的组织发布。”）
> * 权限列表：`"This app would like to:"` → `"View your basic profile"`（“查看您的基本个人资料”）、`"Maintain access to data you have given it access to"`（“保持对您已授权数据的访问权限”）
> * 交互按钮：`"Cancel"`（取消） / `"Accept"`（接受）

![阶段 2 实景（报告原图）：托管于 login.microsoftonline.com 的未验证恶意应用 iLSMART OAuth 权限同意弹窗](../../assets/report_screenshots/p2_cred/www-proofpoint-com-840e95604f_9707c306.png)

#### 阶段 3：过盾跳转 AiTM 假冒组织品牌登录页，实时截获密码、2FA 令牌与会话 Cookie

* **行为序列与强迫交互**：
  1. 在跳板模式下，受害者无论点击 `Accept` 还是 `Cancel`，经 Cloudflare Pages 等中转域重定向后，先进入一道人机验证（CAPTCHA）页面拦截安全扫描器。
  2. 通过验证后，页面跳转至基于 **Tycoon PhaaS** 套件搭建的中间人攻击（AiTM）仿冒微软登录页（如 `hxxps://9b031a44-7158758d[.]yrqwvevbjcfv[.]es/SZgm3kXA/` 或 `pw5[.]haykovx[.]es`）。该页面通过实时反向代理动态渲染目标企业自身的 **Entra ID 品牌 Logo 与背景**。
  3. 受害者在该高仿页输入主密码并完成双因素认证（2FA）审批时，Tycoon 后端通过 `axios/1.7.9` 或 `axios/1.8.2` 客户端同步中继请求，当场截获用户名、密码、2FA 令牌及已认证的会话 Cookie（Session Cookie），实现 MFA 绕过。
* **真实诱骗原话 / 界面文案**：原文未披露该伪造 Entra ID 页面的逐字扩展文案（仅确认呈现目标企业自身的 Entra ID 品牌登录表单以捕获凭据与 MFA 审批）。

#### 阶段 4：令牌持久驻留、篡改 MFA 持久化与横向信息窃密

* **行为序列与强迫交互**：
  1. **OAuth 令牌长期驻留（IC3 模式）**：一旦用户在官方同意弹窗点击允许，攻击者直接持有高权限 OAuth API 访问与刷新令牌，**完全绕过密码与 MFA** 读取/发送邮件并访问云端文件库；即使受害者事后修改账号密码，只要未在应用安全设置中手动吊销该应用授权，令牌依然持续有效。
  2. **增设恶意 MFA 与横向钓鱼（Proofpoint ATO 实证）**：在 `Adobe`（4 名受害者，登录应用标记为 `OfficeHome`）与 `OneDrive-2025`（1 名受害者，涉及 `OfficeHome`、`My Profile`、`Microsoft Account Controls V2`、`My Signins`）账户接管事件中，攻击者在登录后立即执行 **`Security Method Add`** 操作为被盗账号绑定新的 MFA 验证方式以建立持久化控制权，随后用于情报收集、内部横向移动、投放后续恶意软件或借用失陷企业邮箱发起新一轮供应链钓鱼。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`iLSMART` 恶意 OAuth 应用配置片段（Proofpoint 捕获原文）**：

```json
$Config={"sAppName":"iLSMART","sAppWebsite":"chrnobinson[.]com","arrAppReplyUrls":["https[:]//azureapplicationregistration[.]pages[.]dev/redirectapp"],"sAppCreatedDate":"3/17/2025","arrScopes":[{"label":"View your basic profile","description":"Allows the app to see your basic profile (e[.]g., name, picture, user name, email address)","adminLabel":"View users\u0026#39; basic profile","adminDescription":"Allows the app to see your users\u0026#39; basic profile (e[.]g., name, picture, user name, email address)"},{"label":"Maintain access to data you have given it access to","description":"Allows the app to see and update the data you gave it access to, even when you are not currently using the app. This does not give the app any additional permissions.","adminLabel":"Maintain access to data you have given it access to","adminDescription":"Allows the app to see and update the data you gave it access to, even when users are not currently using the app. This does not give the app any additional permissions."}]}
```

* **仿冒 Adobe `"Redirector App"` OAuth 授权请求参数**：

```text
Client_id: 854189f9-4c71-44bb-9880-dd0c2f75922a
Scope: openid+email+profile
Redirect_uri: hxxps://chikeukohandco[.]com/saas/Index.html
Response_type: id_token
State: 01812921
Response_mode: fragment
Nonce: 300430
Uaid: ca41e736dd134b5cada2ad17881ea542
Msproxy: 1
Issuer: mso
Tenant: common
Ui_locales: en-US
Signup: 1
Lw: 1
Fl: easi2
```

* **抗分析与基础设施特征**：
  * **Cancel/Accept 双路径劫持**：故意仅申请极窄的良性 OAuth Scope（`openid+email+profile`）以降低用户与租户风控警觉，同时将官方登录流程的成功回调与取消回调均定向至外部钓鱼中转站，迫使受害者无论是否批准授权都会落入下一阶段 CAPTCHA 与 Tycoon AiTM 登录页。
  * **反扫描与基础设施迁移**：部署专门的反机器人节点（如 `hxxps://n3xxk[.]gmlygt[.]ru/chai!0jwio`）与前置 CAPTCHA；在后端登录代理层使用 `axios/1.7.9` 与 `axios/1.8.2` 作为可观测指纹；2025 年 4 月下旬将代理基础设施由俄罗斯托管服务切换至美国数据中心托管商（DCH）以规避既有情报封禁。（注：Proofpoint 明确勘误，本报告所述 OAuth 应用仿冒活动**未关联**任何 ClickFix 攻击活动。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI IC3 PSA260901: Malicious Cyber Actors Gain Access Through Consent Phishing](https://www.ic3.gov/PSA/2026/PSA260901)
  * [Proofpoint: Microsoft OAuth App Impersonation Campaign](https://www.proofpoint.com/us/blog/threat-insight/microsoft-oauth-app-impersonation-campaign-leads-mfa-phishing)
