# [事件] 仿冒 GitHub 与 Atlassian 安全警报高仿 SSO 登录页窃取研发代码库凭据

* **攻击类型**：面向研发团队的高仿邮件与开发者平台登录页凭据钓鱼（包含冒充 CircleCI 会话过期实施 GitHub 实时中间人 AiTM 凭据与 TOTP 双因素认证中继窃取，以及伪造发件头冒充 Atlassian 官方通知引导至高仿域名登录页）
* **活跃时间与地区**：2022 年 9 月（GitHub Security 于 2022-09-16 获知针对 GitHub 用户的 CircleCI 钓鱼活动，截至 2022-09-27 公布已知钓鱼域名清单；GitHub 自身系统未受入侵但已波及多家受害组织）及 2023 年 6 月（Atlassian 披露针对 2023-06-19 前收到仿冒邮件的客户钓鱼活动） · 全球（Global，针对使用 GitHub、CircleCI 与 Atlassian 的研发人员及企业组织）
* **涉事软件与样本**：
  * **被仿冒平台与真身地址**：CircleCI、GitHub（官方登录入口 `https://github.com/login`）、Atlassian
  * **伪造发件人与已知钓鱼域名**：
    * CircleCI / GitHub 钓鱼活动（截至 2022-09-27 披露）：`circle-ci[.]com`、`emails-circleci[.]com`、`circle-cl[.]com`、`email-circleci[.]com`、`links-circleci[.]com`
    * Atlassian 钓鱼活动（2023-06 披露）：伪造邮件头显示发件人为 `noreply@am.atlassian[.]com`；已知钓鱼域名包括 `app-atlassian[.]com`、`verify-atlassian[.]com`、`cableos-atlassian[.]com`、`apac-atlassian[.]com`、`confirm-atlassian[.]com`、`support-atlassian[.]com`（论坛讨论帖中另有用户反馈收到伪造发票邮件如 `no_reply@am.atlassian.com` 所发附带 PDF 发票、主题含 `"Your payment has been processed for the invoice IN-000-587-620"` 的可疑邮件）
  * **辅助基础设施**：VPN 或代理服务（用于隐匿下载私有代码仓库流量）；未披露本地恶意安装包或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **案例 A（2022-09 冒充 CircleCI / 针对 GitHub 用户）**：攻击者向使用 GitHub 生态的研发人员发送钓鱼邮件，邮件内容冒充 CircleCI 官方通知，暗示用户的 CircleCI 会话已过期，诱导其点击邮件中的链接重新登录授权。
  2. **案例 B（2023-06 冒充 Atlassian 官方邮件）**：攻击者构造带有伪造邮件头（forged email headers）的钓鱼邮件，使其看似来自合法地址 `noreply@am.atlassian[.]com`（主要在 2023-06-19 前投递给 Atlassian 客户），诱导收件人点击邮件内嵌链接处理账号或验证请求。（同讨论串中亦有用户报告收到声称发票付款已处理的诱骗邮件及 PDF 发票附件。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充 CircleCI 邮件与通知：暗示用户的 CircleCI 会话已过期（"session expired"），要求使用 GitHub 凭据重新登录（"log in using GitHub credentials"）。
> * 冒充 Atlassian 邮件：伪造发件人头为 `noreply@am.atlassian[.]com`，在正文中请求用户点击链接或提交账户凭据（另有社区用户报告收到主题为 `"Your payment has been processed for the invoice IN-000-587-620"` 的可疑账单邮件）。

#### 阶段 2：诱导进入高仿平台提示页与克隆登录页

* **行为序列与强迫交互**：
  1. **冒充 CircleCI 跳转链**：受害者点击链接后，浏览器首先打开高仿 CircleCI 域名页面（如实景截图中的 `circle-ci.com/vcs-authorize/`），页面采用深青色背景与 CircleCI 品牌 Logo，展示显著蓝色信息提示框，告知用户当前会话已过期并要求重新登录。
  2. 紧接着，页面引导受害者进入高仿 GitHub 登录页面，请求其通过 GitHub 账号授权登录伪造的 CircleCI 站点。
  3. **冒充 Atlassian 跳转链**：受害者点击邮件链接后，被跳转至与官方域名高度相似的仿冒网站（如 `app-atlassian[.]com`、`verify-atlassian[.]com`、`cableos-atlassian[.]com`、`apac-atlassian[.]com`、`confirm-atlassian[.]com`、`support-atlassian[.]com`）。
* **真实诱骗原话 / 界面文案**：

> **【高仿 CircleCI 会话过期页面原话（源自报告实景截图）】**
> * `"Your session has expired. Please log back in."`（您的会话已过期。请重新登录。）
>
> **【原文转述话术】**
> * 高仿 GitHub 登录页面要求用户登录以继续授权访问冒充的 CircleCI 站点（"asking the user to sign in to an impersonated CircleCI site"）。

![阶段 2 实景（报告原图）：仿冒域名 circle-ci.com/vcs-authorize/ 展示 CircleCI 品牌标识并提示“Your session has expired. Please log back in.”](../../assets/report_screenshots/p2_cred/github-blog-1f340bd442_5f72de97.png)

#### 阶段 3：端内凭据提交与实时 TOTP 双因素验证码中继

* **行为序列与强迫交互**：
  1. 受害者在高仿 GitHub 或 Atlassian 登录界面中输入开发账号用户名与密码，页面直接窃取所提交的明文凭据。
  2. 对于开启了基于时间的一次性密码（TOTP-based 2FA）的 GitHub 账号，钓鱼站点会继续弹出动态验证码输入框；在受害者输入 TOTP 验证码后，钓鱼站点实时将账号凭据与 TOTP 验证码中继转发给攻击者及真实 GitHub 服务，从而在动态口令有效窗口期内实时绕过 TOTP 双因素认证。（注：GitHub 指出启用硬件安全密钥 / WebAuthn 2FA 的账号不受此类实时中继钓鱼攻击影响。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段高仿密码框与 2FA 输入框的具体文案。

#### 阶段 4：权限持久化、私有代码仓库窃取与组织横向扩展

* **行为序列与强迫交互**：
  1. **快速植入持久化后门凭据**：一旦成功窃取 GitHub 用户账号凭据并登入，攻击者会迅速在受害者账号下创建 GitHub 个人访问令牌（Personal Access Tokens, PATs）、授权恶意 OAuth 应用程序，或向账号添加攻击者控制的 SSH 密钥，以确保即便受害者后续修改密码仍能维持持久化访问。
  2. **经由 VPN/代理批量拖取私有代码库**：在许多案例中，攻击者会立即通过 VPN 或代理服务商节点，利用已沦陷账号批量下载其有权限访问的私有仓库（private repository）内容，波及范围包括受害者个人仓库、所属组织（organization）账号仓库及其他协作者的私有代码资产。
  3. **组织管理权限滥用与新建账号驻留**：若被攻破的账号具备组织管理权限，攻击者还可能创建新的 GitHub 用户账号并将其添加至目标组织中，以建立更隐蔽的长期持久化入口。
  4. **平台侧应急处置**：GitHub Security 分析确认后已为受影响用户重置密码并移除攻击者添加的令牌/凭据、封禁已识别的攻击者账号并通知受影响用户与组织；Atlassian 安全团队亦联系相关钓鱼域名注册商请求停用恶意域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security alert: new phishing campaign targets GitHub users - GitHub Blog](https://github.blog/news-insights/company-news/security-alert-new-phishing-campaign-targets-github-users)
  * [SECURITY ALERT: Phishing Emails Targeting Atlassian Customers - Atlassian](https://community.atlassian.com/forums/discussion/2396415/security-alert-phishing-emails-targeting-atlassian-customers)
  * [https://github.com/login](https://github.com/login)
