# [事件] 攻击者滥用Microsoft Sway云端简报内嵌发票二维码诱导手机扫码登录高仿企业SSO窃密案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 二维码钓鱼（Quishing）与中间人透明代理窃密（Transparent Phishing / Attacker-in-the-Middle, AiTM）
* **活跃时间与地区**：2024年7月流量激增 2,000 倍（此前 6 个月几乎无恶意流量，报告披露于 2024 年 8 月） · 主要针对北美与亚洲地区 · 覆盖科技（Technology）、制造业（Manufacturing）及金融（Finance）等行业，定向瞄准 Microsoft 365（MS Office）企业账户
* **涉事软件与样本**：合法云简报载体 Microsoft Sway（统一域名模式 `https://sway.cloud.microsoft/{16_alphanumeric_string}?ref={sharing_option}`，实样地址 `sway.cloud.microsoft/DmxuQNgtqLKxUmHE?ref=Link`，此前曾用域名 `sway.microsoft.com`）；二维码生成工具 Google Chrome、QR Code Generator PRO；反静态扫描屏障 Cloudflare Turnstile；高仿 Microsoft 365 登录页面（替换全部微软登录 URL 为钓鱼域名；部分传统钓鱼变体将凭据回传至被攻陷第三方网站或同域钓鱼服务器；部分 AiTM 变体实时中继登录请求并窃取 MFA 令牌与 Cookie）。原文注 IOC 列表另托管于 Netskope GitHub 仓库，未在正文披露独立哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借壳 Microsoft Sway 官方云服务并投递文档共享诱饵

* **行为序列与强迫交互**：
  1. 攻击者利用 Microsoft 365 内置免费云端简报应用 Microsoft Sway（任何微软账号均可免费创建和发布网页画布），制作托管钓鱼诱饵的 Sway 页面，并借助微软官方域名（2023 年起微软将面向用户的 Microsoft 365 应用统一迁移至 `*.cloud.microsoft`，Sway 对应 `sway.cloud.microsoft`）建立初始信任并绕过仍仅拦截旧域名 `sway.microsoft.com` 的安全规则。
  2. 攻击者通过 URL 链接、视觉链接、邮件共享（`?ref=link` / `email` / `Twitter` 等分享参数）或借助 `iframe` 嵌入网页的方式向科技、制造业及金融业目标发送商业单据或文档审阅通知。
  3. 受害者在点击打开 Sway 页面时，由于浏览器中往往已登录其自身的 Microsoft 365 企业账户，进一步强化了该页面系正规内部/商业共享内容的错觉。
* **真实诱骗原话 / 界面文案**：原文未披露前置投递邮件的正文逐字内容，仅指出攻击者以共享商业文档为诱饵引导用户访问 Sway 页面；画布内呈现的具体文案见阶段 2。

#### 阶段 2：Sway 画布展示受保护文档提示并诱导手机扫码（Quishing）

* **行为序列与强迫交互**：
  1. 受害者在电脑端打开 `https://sway.cloud.microsoft/DmxuQNgtqLKxUmHE?ref=Link` 等 Sway 页面后，页面呈现以蓝色矩形卡片为主体的内容区，顶部配有“保护敏感信息、请扫描下方二维码审阅共享文档”的英文提示语，卡片中央醒目印有“收到新文档”字样与一枚由 Google Chrome 或 QR Code Generator PRO 等工具生成的二维码。
  2. 攻击者通过将真实钓鱼 URL 编码进二维码图像，成功绕过仅能扫描邮件或网页文本内容的传统文本安全检测引擎。
  3. 攻击者明确引导受害者掏出移动设备（个人手机）扫描屏幕上的二维码，借此将后续访问链路转移至缺乏企业严格终端管控与 URL 过滤的个人手机网络环境中，确保恶意站点可被无阻访问。
* **真实诱骗原话 / 界面文案**：

> **【Microsoft Sway 钓鱼画布实景文案（取自报告实景截图）】**
> * `"This message was sent to you to protect sensitive information. To review the shared document, please scan the QR code below."`（此消息发送给您以保护敏感信息。要审阅共享文档，请扫描下方二维码。）
> * `"NEW DOCUMENT RECEIVED"`（收到新文档）
>
> **【原文转述话术】**
> * 攻击者要求受害者使用自己的移动设备扫描二维码，并以查看受保护商业文档为名诱骗其进入后续登录流程（原文叙述：`"Attackers instruct their victims to use their mobile devices to scan the QR code"` / `"using documents to bait users into logging in"`）。

![阶段 2 实景（报告原图）：Microsoft Sway 页面展示“保护敏感信息与收到新文档”提示及钓鱼二维码](../../assets/report_screenshots/p2_cred/threatlabs-netskope-com-eb8af65693_7c79aa83.png)

#### 阶段 3：Cloudflare Turnstile 人机验证阻断静态 URL 扫描器

* **行为序列与强迫交互**：
  1. 受害者使用手机扫描 Sway 页面上的二维码后，跳转至外链站点；部分 Quishing 活动在该落地点首先部署了 Cloudflare Turnstile 验证页。
  2. 攻击者利用 Cloudflare Turnstile 隐藏真实钓鱼载荷，使在线静态 URL 扫描器、爬虫与安全沙箱无法抓取出后续登录界面，从而避免钓鱼域名及 URL 被打上恶意信誉标签并逃避 Web 安全网关拦截。
  3. 只有当真实用户（受害者）在手机端完成 Turnstile 人机验证后，页面才会放行并加载最终的 Microsoft 365 钓鱼登录界面。
* **真实诱骗原话 / 界面文案**：原文未披露该阶段除 Cloudflare Turnstile 标准人机挑战外的额外诱骗文字。

#### 阶段 4：高仿 Microsoft 365 登录框与透明代理（AiTM）实时窃取凭据及 MFA 令牌

* **行为序列与强迫交互**：
  1. 通过 Cloudflare Turnstile 后，受害者手机浏览器加载高仿 Microsoft 365 登录页面。在透明钓鱼（Transparent Phishing / AiTM）变体中，钓鱼页的 HTML 代码几乎与合法 Microsoft 365 登录页完全一致，仅将页面内所有微软登录相关 URL 替换为钓鱼域名。
  2. 受害者在登录框中输入企业邮箱账号与密码；在透明代理架构下，钓鱼服务端将凭据实时转发至微软官方认证服务并代为尝试登录，同时拉取多因素认证（MFA）挑战画面展示给受害者。
  3. 受害者继续输入 MFA 验证码或完成二次验证后，钓鱼服务端实时截获并应用该 MFA 验证码，最终获取并保存微软返回的认证令牌（Tokens）或会话 Cookie，供攻击者后续直接接管受害者 Microsoft 365 账户。
  4. 在同系列发现的传统钓鱼（Traditional Phishing）变体中，页面直接收集受害者输入的账号密码并回传至另一已被攻陷的网站或同域钓鱼服务器，随后将受害者重定向至合法网站以消除疑心。
* **真实诱骗原话 / 界面文案**：原文未逐字摘录高仿登录框内的文本，明确指出其 HTML 结构与视觉呈现几乎完全复刻合法 Microsoft 365 登录页面。

---

### 真实样本静态逆向与代码对抗特征
* **云端载体 URL 模式与域名迁移盲区**：微软于 2023 年将 Microsoft 365 用户端服务域名统一迁移至 `*.cloud.microsoft`，恶意 Sway 页面采用如下格式生成并传播：`https://sway.cloud.microsoft/{16_alphanumeric_string}?ref={sharing_option}`（`sharing_option` 可为 `link`、`email`、`Twitter` 等），使仍以旧域名 `sway.microsoft.com` 配置拦截策略的防护规则失效。
* **静态扫描对抗（Turnstile 门控）与 HTML URL 替换特征**：通过前置 Cloudflare Turnstile 隔离静态爬虫；通过比对页面源码及 BurpSuite 抓包流量确认，高仿登录页几乎原样复用合法 Microsoft 365 登录页面的 HTML 代码，核心篡改点在于将全部指向微软官方登录接口的 URL 替换为攻击者控制的钓鱼域名，以实现凭据捕获与 AiTM 实时会话代理（并在传统钓鱼分支中回传后跳转至合法域名）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing in Style: Microsoft Sway Abused to Deliver Quishing Attacks - Netskope Threat Labs](https://threatlabs.netskope.com/blog/2024/08/phishing-in-style-microsoft-sway-abused-to-deliver-quishing-attacks)
  * [Quishing Campaign Abuses Microsoft Sway to Host Phishing Pages - SecurityWeek](https://www.securityweek.com/quishing-campaign-abuses-microsoft-sway-to-host-phishing-pages)
