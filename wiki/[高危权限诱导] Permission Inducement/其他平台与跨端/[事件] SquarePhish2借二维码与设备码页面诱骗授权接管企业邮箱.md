# [事件] SquarePhish2借二维码与设备码页面诱骗授权接管企业邮箱

* **攻击类型**：高危权限诱导 · OAuth 2.0 设备授权码钓鱼（Device Code Phishing），结合二维码、伪造安全验证落地页及反向代理中间人（AiTM）实施企业云账号接管
* **活跃时间与地区**：2025 年 1 月起持续监测到国家级团伙滥用；2025 年 9 月起进入大规模多集群爆发期（覆盖 2025 年 9 月 29 日、10 月 6–10 日、10 月 14 日、10 月 20 日、11 月 5 日、12 月 2 日、12 月 8 日等多波活动，2025 年 12 月 18 日由 Proofpoint 披露） · 波及美国、欧洲、乌克兰及全球企业办公环境，目标覆盖政府、军方、智库、高等教育、能源、交通与金融资管等行业（原文未披露具体受害人数及涉案金额）
* **涉事软件与样本**：
  * **攻击工具与套件**：`SquarePhish`（2022 年 Dell SecureWorks 公开的红队工具）、`SquarePhish2`（2024 年由独立研究员发布于 GitHub 的升级版本，支持扫码触发、自动重定向与令牌轮询）、`Graphish`（在受审地下黑客论坛免费分发的微软钓鱼套件，结合 Azure 应用注册与 AiTM 反向代理）。
  * **追踪威胁集群**：经济动机团伙 `TA2723`（惯常仿冒 Microsoft OneDrive、LinkedIn 与 DocuSign）、疑似俄罗斯关联国家级团伙 `UNK_AcademicFlare`，以及其他疑似俄罗斯/中国关联与未归因间谍团伙。
  * **滥用合法入口与云托管**：微软官方设备码授权页 `hxxps://microsoft.com/devicelogin` 与 `hxxps://login.microsoftonline.com/common/oauth2/deviceauth`、Google Share 共享链接、Cloudflare Workers（`hxxps://onedrive[.]gov-zm[.]workers[.]dev`）、Azure 静态网站（`progressiveweba` / `agimplfundmgt` / `blackrockfundmgt` / `sharingfilesystems.z13.web.core.windows.net`）、AWS S3（`myapplicationinterfaces.s3.eu-north-1.amazonaws.com/index.html`、`corphostedfileservices.s3.eu-north-1.amazonaws.com/auth.html`）及 Azure Communication Services 发信端（`97d7e46b-1bff-4f24-b262-8b0b3914d88a.us5.azurecomm.net`）。
  * **核心钓鱼基础设施与发信域**：
    * 落地页与 OTP/设备码生成基础设施：`hxxps://sharefile.progressivesharepoint.top/`、`hxxps://portal.msprogresssharefile.cloud/`、`hxxps://clientlogin.blitzcapital.net/`、`xgjtvyptrjlsosv.live`（IP `196.251.80.184`，路径含 `/application/` 与 `/token/request`）、`vxhwuulcnfzlfmh.live`（子域 `onlinedocuments-[OrganizationName].*`）。
    * 诱饵发信地址与域：`no-reply.doc333@ksmus.virtoshare.com`、`robert.pena@FirstTrustAdvisorsLP.onmicrosoft.com`；外链/发信域 `virtoshare.com`、`vaultally.com` / `vaultaliy.com`、`renewauth.com`、`myfilepass.com`、`docifytoday.com`、`filetix.com`、`nebulafiles.com`、`novodocument.com`、`spacesdocs.com`、`acxioswan.com`、`acxishare.com`、`collabodex.com`、`infoldium.com`、`confidentfiles.com`、`magnavite.com`、`bluecubecapital.com`；仿冒/滥用 M365 租户域 `allspringglobalinvestmentsllc.onmicrosoft.com`、`aresmanagementllc.onmicrosoft.com`、`citadeladvisorsllc.onmicrosoft.com`、`cpuhp.onmicrosoft.com`、`millenniummanagementllc.onmicrosoft.com`。
    * 原文未披露可执行文件或本地二进制哈希样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多主题诱饵投递与前期信任铺垫

* **行为序列与强迫交互**：
  1. **二维码 / MFA 绑定类诱饵（SquarePhish2 典型链路）**：攻击者向企业员工发送内嵌二维码的钓鱼邮件，模仿企业配置 TOTP 多因素认证（MFA）或令牌重新授权的常规通知，诱导受害者使用手机扫码访问攻击者控制的 SquarePhish2 服务器。
  2. **案例一（2025 年 12 月 8 日“薪资奖金与福利报告”活动）**：攻击者使用自控邮箱发送伪造的文档共享提醒邮件，将 Google Share 链接嵌入超链接文本中，诱使受害者点击查看虚构文件。
  3. **案例二（2025 年 10 月 6–10 日 TA2723 双波次活动）**：经济动机团伙 TA2723 在 10 月 6–8 日疑似使用 SquarePhish2、10 月 9–10 日疑似切换至 Graphish 套件发起大规模投递；邮件正文定制显示收件人姓名与共享文件名，伪装为企业薪资修订通知，内嵌指向 `virtoshare.com` 的「Open」按钮。
  4. **案例三（2025 年 9 月起 `UNK_AcademicFlare` 间谍活动）**：该团伙利用已失陷的政府及军方邮箱（例如失陷的赞比亚政府邮箱定向联络美国高校学者），先围绕目标专业领域展开无害邮件寒暄以建立信任并约定一场虚构的会议或访谈，随后在后续邮件中投递仿冒发件机构 OneDrive 的 Cloudflare Worker 链接（`onedrive[.]gov-zm[.]workers[.]dev`），声称共享访谈提纲或待审阅文档。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与按钮文案】**
> * `"Salary Bonus + Employer Benefits Reports 25"`（直译：「25年度薪资奖金与雇主福利报告」）
> * `"[organization name] OCTOBER_SALARY_AMENDED RefID:6962_yslFRVQnQ"`（直译：「[机构名称] 十月薪资修订 参考编号：6962_yslFRVQnQ」）
> * `"Open"`（直译：「打开」）
>
> **【原文转述话术】**
> * 部分邮件直接宣称为「令牌重新授权通知」（token re-authorization notifications），或模仿企业引导用户配置 TOTP 多因素认证的流程。
> * 2025 年 12 月 8 日波次以共享文档提醒警告为由，宣称邮件所附链接指向一份薪资奖金与福利报告文件。
> * `UNK_AcademicFlare` 先就目标专业领域发起友好沟通以安排虚构会议或采访，继而宣称共享了一份包含问题或讨论主题的文档供目标审阅。

#### 阶段 2：品牌化落地页触发实时设备码并伪装为 OTP

* **行为序列与强迫交互**：
  1. 受害者扫码或点击邮件链接后，进入攻击者托管的落地页（或经 Azure 静态网站、AWS S3、Cloudflare Workers 重定向）。在 12 月 8 日活动中，落地页会根据访问者 IP 进行本地化适配，并动态呈现目标企业的品牌标识以降低戒心。
  2. 落地页提示用户输入企业邮箱地址，或点击按钮生成「一次性验证码（OTP）」。受害者提交后，攻击者后台立即使用预配置的客户端 ID（Client ID）向微软发起合法的 OAuth 2.0 设备授权流（Device Authorization Grant），实时为当前受害者生成一个全新的短时效设备码——借此克服以往静态设备码极易过期的问题，使大规模群发成为可能。
  3. 设备码交付采用两种端侧交互模式：
     * **页内弹窗直出模式**：在 12 月 8 日活动、TA2723 活动及 `UNK_AcademicFlare` 落地页中，页面直接弹出窗口或提示框展示该设备码，将其包装为「MFA 令牌安全认证」或文档解锁 OTP，并动态更新页面按钮（如 TA2723 页面按钮变为 `"Access Document"`、`UNK_AcademicFlare` 页面显示 `"Next"`）。
     * **二次邮件补发模式（SquarePhish2）**：攻击者借助微软租户或 Azure Communication Services 向受害者补发第二封包含设备码的邮件，催促其前往完成身份验证（SquarePhish2 亦支持省略二次邮件、直接重定向）。
* **真实诱骗原话 / 界面文案**：

> **【落地页弹窗与按钮文案】**
> * `"complete secure authentication"`（直译：「完成安全认证」）
> * `"Access Document"`（直译：「访问文档」）
> * `"Next"`（直译：「下一步」）
>
> **【原文转述话术】**
> * 落地页将动态生成的微软设备码谎称为用于安全验证或 MFA 令牌认证的一次性验证码（OTP），指引受害者复制页面显示的验证码，点击按钮跳转至微软验证页面并输入该代码，以解锁查看发件人共享的文档。

#### 阶段 3：跳转微软官方授权页诱骗输码与确认授权

* **行为序列与强迫交互**：
  1. 受害者点击落地页按钮或按指引访问链接后，浏览器跳转至**完全真实合法的微软官方域名**：`hxxps://microsoft.com/devicelogin` 或 `hxxps://login.microsoftonline.com/common/oauth2/deviceauth`。
  2. 由于地址栏域名、HTTPS 证书及登录体验均出自微软官方，传统「核验钓鱼域名」的安全意识完全失效。
  3. 受害者在微软官方设备登录页输入攻击者提供的设备码，随后使用自身企业账号（及已有 MFA）完成登录并点击确认，将企业 Microsoft 365 账号的应用程序访问权限授予了攻击者控制的 OAuth 应用。
* **真实诱骗原话 / 界面文案**：原文未披露微软官方设备码授权页上的额外施害方自定义文案，受害者的确认点击直接受阶段 2 伪造 OTP 验证指引驱使。

#### 阶段 4：后台令牌轮询、M365 账号接管与延伸利用

* **行为序列与强迫交互**：
  1. 在受害者于微软官方页完成输码与授权的同时，攻击者的 SquarePhish2 或 Graphish 服务端在后台持续轮询微软令牌端点，立即获取经官方签发的有效 OAuth 访问令牌（无需直接截获明文密码，亦不受传统 FIDO/MFA 拦截）。
  2. 若攻击者启用 `Graphish` 的另一路径，还可通过自注册域名、SSL 证书与反向代理实施 AiTM 攻击，在用户提交凭据与 MFA 验证码时同步劫持完整登录会话，并利用经 Azure 验证的注册应用规避部分企业组织限制。
  3. 令牌落袋后，攻击者正式接管受害者的 Microsoft 365 企业邮箱及关联云资源，继而开展敏感数据窃取、企业内网/租户横向移动及长期持久化控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: Access granted: phishing with device code authorization for account takeover](https://www.proofpoint.com/us/blog/threat-insight/access-granted-phishing-device-code-authorization-account-takeover)
