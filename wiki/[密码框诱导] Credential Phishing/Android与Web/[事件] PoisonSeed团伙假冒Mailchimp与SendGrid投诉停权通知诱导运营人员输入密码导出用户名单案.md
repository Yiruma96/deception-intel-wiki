# [事件] PoisonSeed团伙假冒Mailchimp与SendGrid投诉停权通知诱导运营人员输入密码导出用户名单案

* **攻击类型**：密码框诱导（AitM 钓鱼 + 假冒 SaaS 平台合规停权邮件诱骗 + 劫持合法企业发信通道群发钱包助记词钓鱼）
* **活跃时间与地区**：2024 年 12 月起现踪（GitHub 关联前期 `ActiveCampaign` 钓鱼记录），2025 年 3 月–4 月集中活跃 · 全球企业营销运营人员、SaaS 邮件服务用户及加密货币持有者 · 已披露典型案例包括 2025 年 3 月中旬 `Akamai` SendGrid 账户失陷案，以及 2025 年 3 月下旬安全研究员 `Troy Hunt` 的 Mailchimp 账户被盗案（约 2 分钟内被导出 16,000 条订阅联系人记录）
* **涉事软件与样本**：攻击活动/团伙 `PoisonSeed`（Silent Push 命名，因代码及特征差异独立于 `CryptoChameleon` 与 `Scattered Spider`）；被针对的批量发信与 CRM 平台：`Mailchimp`、`SendGrid`、`HubSpot`、`Mailgun`、`Zoho`、`ActiveCampaign`；第二阶段假冒加密目标：`Coinbase`、`Ledger`；恶意钓鱼域名与跳转链接：`mail-chimpservices[.]com`、`mailchimp-sso[.]com`（`hxxps://mailchimp-sso.com`）、`mailchimp-ssologin[.]com`、`hxxps://groupf.emlnk9.com/lt.php?x=3DZy~GE6KXOf6a4s-tI6hRVt3H2piwDuwehiY5THVXeZ5sF_y0y.zOlz5X2gk.~wjvYxZHP`；基础设施与反检测对抗：借助 Cloudflare 托管钓鱼域名并启用 Cloudflare Turnstile 反自动化验证组件拦截安全扫描爬虫

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（定位发信运营人员 + 假冒品牌停权投诉邮件）

* **行为序列与强迫交互**：
  1. **目标侦察与邮箱枚举**：`PoisonSeed` 首先核查目标企业公开简报或营销邮件所使用的服务商，锁定具备 CRM 与批量邮件平台管理权限的运营人员。在 `Troy Hunt` 案例中，其用于登录 Mailchimp 的专用邮箱并未在别处公开，攻击者通过猜测/批量枚举专用格式地址（如 `mailchimp@exampledomain.com`）命中目标。
  2. **发送高仿停权投诉邮件**：攻击者使用自定义域名（非 Mailchimp 官方发信域）伪造发件人，发送排版、配色与 Mailchimp 官方高度一致的钓鱼邮件，谎称账户因收到垃圾邮件投诉已被限制使用，要求立即登录核验。`Troy Hunt` 最初在手机端查看邮件时，移动端界面默认隐藏了发件人真实邮箱地址，导致其未察觉异常并在随后切换至桌面端时继续中招。
* **真实诱骗原话 / 界面文案**：
  > **【原文转述话术（仿冒 Mailchimp 投诉停权邮件）】**
  > * 钓鱼邮件以 Mailchimp 官方品牌设计风格发送通知，声称收件人的账户因垃圾邮件投诉已被限制权限（"had been restricted due to a spam complaint"），并提示其点击邮件内按钮或链接登录账户处理。

#### 阶段 2：诱导进入与反检测对抗（Cloudflare Turnstile 拦截 + 高仿域名跳转）

* **行为序列与强迫交互**：
  1. 运营人员点击邮件中的钓鱼链接后，被导向由 Cloudflare 托管的高仿域名站点（如 `hxxps://mailchimp-sso.com`、`mail-chimpservices[.]com`、`mailchimp-ssologin[.]com`；此前针对 `ActiveCampaign` 的恶意重定向链接 `groupf.emlnk9.com/lt.php?...` 亦跳转至同伙 Mailchimp 钓鱼域名）。
  2. 在展示伪造登录页面前，站点先弹出 Cloudflare Turnstile 反自动化验证组件（"Cloudflare anti-automation widget"），借合法基础设施的防爬机制阻止安全厂商扫描机器人抓取和分析钓鱼页面内容。
* **真实诱骗原话 / 界面文案**：原文未披露反自动化验证页与域名的具体自定义诱导文本。

#### 阶段 3：端内强迫交互与凭据窃取（AitM 钓鱼页采集账密与 OTP）

* **行为序列与强迫交互**：
  1. 受害者进入高仿 Mailchimp 登录页面。受限于长尾 SaaS 平台本身的安全机制（Mailchimp 不支持 SAML 单点登录，仅提供密码登录或 `"Continue with Google"`，且对账号密码登录不支持抗钓鱼的 WebAuthn/Passkey，仅支持可被钓鱼的 MFA 方式），运营人员只能输入传统账密与一次性验证码。
  2. 在 `Troy Hunt` 案例中，受害者在 `mailchimp-sso.com` 依次输入账号密码及 MFA 动态口令（OTP）并提交。
  3. 攻击者通过中间人（AitM）钓鱼套件实时捕获账密与 MFA 令牌后，并未像高隐蔽套件那样将其转发回真实 Mailchimp 页面完成正常跳转，而是直接让页面保持挂起状态（连接被终止，page hung），借此拖延短暂窗口以便后台脚本先行自动化收割。
* **真实诱骗原话 / 界面文案**：原文未披露克隆登录页的逐字输入框文案（Push Security 指出第三方登录仅标注 `"Continue with Google"`）。

#### 阶段 4：自动化接管、名单导出与后门持久化（2 分钟内完成收割）

* **行为序列与强迫交互**：
  1. 捕获凭据的瞬间，攻击脚本在后台自动执行接管操作。根据 `Troy Hunt` 收到的平台异常告警邮件时间戳记录，整套导出与留后门操作在 `06:59`、`07:00` 与 `07:01` 短短两分钟内接连完成。
  2. 攻击者一键导出目标账户内的全量邮件订阅名单（在 `Troy Hunt` 案中共窃取 `16,000` 条联系人记录，包含邮箱地址、IP 地址及粗略地理位置信息）。
  3. 攻击者在账户中生成新的 API 密钥（API key，即 SaaS 原生“幽灵登录 / ghost login”持久化后门），确保即便受害者察觉异常并迅速修改登录密码，攻击者仍可通过 API 密钥继续控制该发信账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为攻击者后台自动化 API 与数据导出操作）。

#### 阶段 5：二次投毒收割（劫持企业可信发信通道群发钱包助记词钓鱼）

* **行为序列与强迫交互**：
  1. 攻击者利用已攻陷的企业合法 Mailchimp 或 SendGrid 账户（例如 2025 年 3 月中旬被曝光的 `Akamai` SendGrid 账户被盗事件），直接向导出的订阅用户列表群发加密主题钓鱼邮件。由于邮件源自真实的企业官方发信基础设施与历史可信发件人，极易绕过收件人警惕并提升点击率。
  2. 钓鱼邮件冒充 `Coinbase` 或 `Ledger` 等知名加密平台发出紧急迁移通知，并在正文中**直接附带一组由攻击者事先生成并掌控私钥的钱包助记词（Seed Phrase）**。
  3. 邮件诱导收件人新建加密钱包时导入该“预生成”助记词以完成钱包升级或迁移，并将现有链上资产转入该钱包；一旦受害者照做，即相当于亲手“投毒”自身钱包，攻击者可立即在后台凭已知助记词将转入资产悉数转空。
* **真实诱骗原话 / 界面文案**：
  > **【钓鱼邮件告警原话（假冒 Coinbase 迁移通知）】**
  > * `"Coinbase is transitioning to self-custodial wallets."`（Coinbase 正在向自托管钱包过渡。）
  >
  > **【原文转述话术】**
  > * 邮件附带一组据称由平台提供的 Coinbase 钱包助记词，要求收件人将其输入新的加密钱包以完成账户升级或迁移，并将资产转移至该钱包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PoisonSeed phishing campaign behind emails with wallet seed phrases - BleepingComputer](https://www.bleepingcomputer.com/news/security/poisonseed-phishing-campaign-behind-emails-with-wallet-seed-phrases)
  * [Dissecting a recent MailChimp phishing attack - Push Security](https://pushsecurity.com/blog/dissecting-a-recent-mailchimp-phishing-attack)
