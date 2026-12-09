# [事件] 假冒Cloudflare账户异常与安全设置核验通知诱导运维管理员在克隆控制台输入凭据案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 云平台与身份认证系统（Cloudflare / Okta）冒充 / 实时凭据与 TOTP 中继及远控软件投递
* **活跃时间与地区**：涵盖两个关联波次——（1）2022 年 7 月 20 日 22:49 UTC 起针对 Cloudflare 员工及同期 Twilio 等多家企业的高阶定向短信钓鱼攻击（不到 1 分钟内向至少 76 名 Cloudflare 员工及其家属发送 100 余条短信，致 3 名员工输入账密但被硬件安全密钥拦截；钓鱼站于当日 23:26 UTC 被关停）；（2）2025 年 10 月面向全球 Cloudflare 企业客户与运维管理员的假冒安全通知邮件钓鱼活动（由 MailGuard AI 过滤网络拦截披露）
* **涉事软件与样本**：冒充品牌与控制台为 Cloudflare（Help Center / Cloudflare Security Team）、Cloudflare Dashboard 及 Okta 登录页；2025 年 10 月邮件钓鱼变体使用随机轮换发件地址的 `berniestreet.com` 域（包括 `adamparkc@berniestreet.com`、`paulinecioccolinic@berniestreet.com`、`abirrec@berniestreet.com` 及实景截图中的 `raynaldschildec@berniestreet.com`）；2022 年 7 月短信钓鱼变体使用通过 Porkbun 于 2022-07-20 22:13:04 UTC 抢注的域名 `cloudflare-okta.com`（托管于 DigitalOcean IP `147.182.132.52`），短信发自 4 个 T-Mobile SIM 卡号 `(754) 268-9387`、`(205) 946-7573`、`(754) 364-6683`、`(561) 524-5989`，钓鱼站采用 Nuxt.js 前端与 Django 后端并通过 Telegram 实时回传凭据与 TOTP，后续下发 AnyDesk 远程访问载荷（SHA-256：`64547b7a4a9de8af79ff0eefadde2aed10c17f9d8f9a2465c0110c848d85317a`，MITRE ATT&CK `T1566.002`、`T1219`）；攻击者端使用 Windows 10 Chrome 及 Mullvad VPN（出口 IP `198.54.132.88`、`198.54.135.222`，归属 Tzulo）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造紧急安全通知邮件 / 短时抢注域名定向短信群发）

* **行为序列与强迫交互**：
  1. **案例 A（2025 年 10 月邮件钓鱼变体 — MailGuard 披露）**：攻击者将发件人显示名设为 `Help Center`，利用 `berniestreet.com` 域下每次投递随机变换的邮箱地址（如 `adamparkc@berniestreet.com`、`paulinecioccolinic@berniestreet.com`、`abirrec@berniestreet.com`、`raynaldschildec@berniestreet.com`）发送 HTML 钓鱼邮件，以逃避简单发件人黑名单拦截。邮件主题加上 `"Fwd:"` 前缀伪造内部转发关联性与紧迫感，正文套用 Cloudflare 徽标与旧金山总部地址落款，以 `"Important Security Notice from Cloudflare"` 为题要求客户审查近期账户活动并更新安全设置。
  2. **案例 B（2022 年 7 月 20 日短信钓鱼变体 — Cloudflare 官方披露）**：攻击者于 22:13:04 UTC 在 Porkbun 抢注高仿域名 `cloudflare-okta.com` 并托管至 DigitalOcean（`147.182.132.52`），由于注册时间极短尚未进入常规新注册 `.com` 域名公开情报流而躲过初期静态监测；不到 40 分钟后（22:49 UTC），攻击者通过 4 个 T-Mobile SIM 卡关联号码向至少 76 名 Cloudflare 员工的个人与工作手机（及部分员工家属）在 1 分钟内集中发送逾 100 条高仿短信，附带指向 `cloudflare-okta.com` 的钓鱼链接。
* **真实诱骗原话 / 界面文案**：

> **【案例 A 钓鱼邮件主题与正文原话（MailGuard 报告及实景截图提取）】**
> * `"Fwd:Important Security Notice from Cloudflare"`（“转发：来自 Cloudflare 的重要安全通知”）
> * `"Important Security Notice from Cloudflare"`（“来自 Cloudflare 的重要安全通知”）
> * `"Dear customer,"`（“尊敬的客户：”）
> * `"To ensure the continued security of your Cloudflare account and services, we recommend reviewing your recent activity and updating your security settings."`（“为确保持续保护您的 Cloudflare 账户及服务安全，我们建议您审查近期活动并更新安全设置。”）
> * `"Action Required: Please log in to your Cloudflare Dashboard to verify recent security measures and ensure your account protection is up to date."`（“需要操作：请登录您的 Cloudflare 控制台，核验近期安全措施并确保您的账户防护处于最新状态。”）
> * `"Review Security Settings"`（“审查安全设置”）
> * `"If you have any questions or need assistance, our Support Center is available 24/7 to help you."`（“如果您有任何疑问或需要协助，我们的支持中心提供 7×24 小时全天候服务。”）
> * `"Thank you for trusting Cloudflare with your security needs."`（“感谢您信任 Cloudflare 来保障您的安全需求。”）
> * `"Best regards, The Cloudflare Security Team"`（“谨致问候，Cloudflare 安全团队”）
> * `"© 2025 Cloudflare, Inc. All rights reserved. Cloudflare, Inc. | 101 Townsend St, San Francisco, CA 94107, USA"`（“© 2025 Cloudflare, Inc. 保留所有权利。Cloudflare, Inc. | 美国加利福尼亚州旧金山汤森街 101 号，邮编 94107”）

![阶段 1 实景（报告原图）：假冒 Cloudflare 官方安全通知钓鱼邮件截图](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-4c644d3142_a47c788f.png)

#### 阶段 2：诱导进入与克隆控制台渲染

* **行为序列与强迫交互**：
  1. **案例 A（MailGuard）**：受害运维管理员点击邮件中单个醒目的橙色 `"Review Security Settings"` 按钮后，页面在非 Cloudflare 官方域名下打开高仿 Cloudflare 控制台登录页。
  2. **案例 B（Cloudflare）**：点击短信中的 `cloudflare-okta.com` 链接后，受害者进入部署在 DigitalOcean 服务器上的钓鱼站点（采用 Nuxt.js 前端与 Django 后端），该页面在视觉外观上被精准设计为与 Cloudflare 内部使用的真实 Okta 单点登录页面完全一致。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外文字话术，页面主要通过高仿 Cloudflare / Okta 登录界面的视觉要素维持可信度。

#### 阶段 3：克隆登录框凭据窃取、TOTP 实时中继与远控载荷投递

* **行为序列与强迫交互**：
  1. **案例 A 凭据窃取与真门户静默重定向（MailGuard）**：仿冒 Cloudflare 登录页要求输入账户邮箱（email）与密码（password）；受害者提交后，钓鱼页面立即将其转发至真实的 Cloudflare 官方登录门户，营造出“正常登录过程”的假象，甚至诱使管理员误以为自己输错了密码而再次尝试，从而掩盖凭据已被窃取的异常。
  2. **案例 B 实时 Telegram 中继、TOTP 绕过与 AnyDesk 载荷投递（Cloudflare）**：克隆 Okta 页面首先提示受害者输入用户名与密码；提交瞬间，Django 后端通过 Telegram 即时通讯服务将明文账密实时转发给攻击者。攻击者在后台立刻使用该账密向目标企业真实登录页发起认证，触发企业向员工发送短信或动态口令生成器显示基于时间的一次性密码（TOTP）；紧接着钓鱼页面弹出 TOTP 输入框，将员工输入的验证码同样实时经 Telegram 回传给攻击者，以期在 TOTP 过期前抢先完成登录。
  3. **案例 B 后续远控载荷诱导**：当受害者完成账密与 TOTP 步骤后，钓鱼页面还会继续触发下载恶意载荷，其中包含 AnyDesk 远程访问软件（SHA-256：`64547b7a4a9de8af79ff0eefadde2aed10c17f9d8f9a2465c0110c848d85317a`），一旦安装即可让攻击者远程控制受害终端。（在该次事件中，共有 3 名 Cloudflare 员工落入圈套提交了账密，但无人推进至 AnyDesk 下载环节。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（MailGuard / Cloudflare 披露）】**
> * 案例 A 仿冒 Cloudflare 登录页提示输入邮箱与密码，并在提交后将用户转发至真正的 Cloudflare 门户，从而制造出“正常登录（creating the false impression of a normal sign-in）”的错觉。
> * 案例 B 仿冒 Okta 登录页依次提示受害者输入用户名、密码以及 TOTP 动态一次性验证码，并在后续环节触发伪装为正常流程的 AnyDesk 远程访问载荷下载。

#### 阶段 4：账户接管企图、基础设施危害与安全密钥阻断实证

* **行为序列与强迫交互**：
  1. 在云控制台钓鱼场景（MailGuard）中，攻击者获取管理员凭据后可用于后续账户接管、发起 MFA 疲劳轰炸攻击（MFA fatigue attacks）或向企业内网横向移动；由于云平台账号控制域名解析与网络边界，失陷后可被用于恶意篡改 DNS 记录、篡改网站内容、劫持通信流量及访问更广泛基础设施。
  2. 在 Cloudflare 2022 年 7 月实战防御过程中，攻击者通过 Mullvad VPN（IP `198.54.132.88`、`198.54.135.222`）及 Windows 10 Chrome 浏览器，利用窃取到的 3 名员工正确用户名与密码尝试登录 Cloudflare 账户，但由于公司全员强制使用基于源站绑定（origin binding）的 FIDO2/U2F 硬件安全密钥（如 YubiKey），攻击者因无法通过硬密钥校验而未能突破任何系统。
  3. Cloudflare 安全团队于 22:50 UTC 接获员工上报，22:52 UTC 确认通过 Cloudflare Gateway 阻断钓鱼域名，23:26 UTC 协同托管商 DigitalOcean 关停攻击服务器并与注册商 Porkbun 接管 `cloudflare-okta.com`，23:37 UTC 完成全部泄露员工凭据与活跃会话的重置清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cloudflare customers targeted with fake security notice - MailGuard](https://www.mailguard.com.au/blog/cloudflare-customers-targeted-with-fake-security-notice)
  * [The mechanics of a sophisticated phishing scam and how we stopped it - Cloudflare Blog](https://blog.cloudflare.com/2022-07-sms-phishing-attacks)
