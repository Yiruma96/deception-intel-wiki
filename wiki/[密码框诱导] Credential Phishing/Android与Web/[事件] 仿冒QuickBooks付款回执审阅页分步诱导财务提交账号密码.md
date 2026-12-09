# [事件] 仿冒QuickBooks付款回执审阅页分步诱导财务提交账号密码

* **攻击类型**：企业财务系统凭据钓鱼（仿冒 QuickBooks 付款回执/发票通知邮件 + 滥用合法平台 `@intuit.com` 发信域名绕过邮件网关 + 分步高仿登录密码框窃密 + 跨渠道语音客服钓鱼 Vishing）
* **活跃时间与地区**：2025 年 1 月—2026 年 7 月（KnowBe4 统计 2025 年 1 月 1 日起利用 QuickBooks 域名的钓鱼攻击激增 36.5%；2022 年 1 月 1 日至 2025 年 2 月 28 日间滥用合法平台发信的钓鱼整体增长 376.6%，2025 年初较 2024 年同期增长 43.6%；MailGuard 截获变体含落款 `July 27, 2026` 样本） · 全球企业与财务人员（主要面向 Microsoft 365 企业邮箱环境）
* **涉事软件与样本**：
  * **被仿冒/滥用平台与品牌**：Intuit QuickBooks（云端会计与财务软件），部分多品牌混合钓鱼样本同时冒用 `Coinbase` 与 `PayPal` 标识
  * **涉案发信身份与域名**：
    * 伪造发件人变体（MailGuard 截获）：显示名称 `Qbo Payments`，显示邮箱 `info@hiperofficesalamanca.com`，实际发信地址采用每封邮件轮换的 UUID 模式 `info+<UUID>_vt1@bounce-zem.hiperofficesalamanca.com`
    * 合法平台注册账号滥用（KnowBe4 监测）：攻击者在 QuickBooks 注册免费授权账号，直接借用注册历史近 31 年（截至 2025 年 2 月 28 日已注册 `11,333` 天）的官方域名 `@intuit.com` 发出钓鱼邮件，成功通过域名身份认证并绕过 Microsoft 原生安全及安全邮件网关（SEG）检测
  * **辅助社会工程载体**：包含国际“免费”客服电话号码（供转入语音钓鱼 Vishing），以及将 PayPal 付款请求制作为单张超链接图片以规避文本/NLP/NLU 扫描的邮件正文

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒付款回执与滥用合法平台域名的邮件触达

* **行为序列与强迫交互**：
  1. **路径 A（高仿 HTML 付款确认邮件，MailGuard 截获）**：攻击者以 `Qbo Payments` 为显示名称，利用 `info+<UUID>_vt1@bounce-zem.hiperofficesalamanca.com` 轮换发信地址以规避简单黑名单，向企业员工及财务人员发送带有 QuickBooks 绿色品牌横幅的 HTML 邮件。邮件伪造了具体收款金额（如 `$5,463.78`）、交易状态（`Completed`）、交易编号、付款日期（`July 27, 2026`）与付款方式（`Business Checking`），并设置醒目的绿色 `View Receipt` 按钮催促点击核对。
  2. **路径 B（滥用 `@intuit.com` 合法发信域与纯图超链接绕过检测，KnowBe4 监测）**：攻击者在 QuickBooks 注册免费账号并直接通过官方平台向目标发送发票催款、付款审批或账户异常主题邮件，借 `@intuit.com` 高信誉与完整 SPF/DKIM/DMARC 认证穿透 Microsoft 365 防护与 SEG 网关。例如在 `2025 年 2 月 12 日` 截获的样本中，攻击者借 QuickBooks 域名同时冒充 `Coinbase` 与 `PayPal`，将整段 PayPal 付款请求嵌入为单张超链接图片而非纯文本，使传统特征扫描及 NLP/NLU 语义检测均无法识别恶意链接或紧迫话术。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 QuickBooks 付款确认邮件原文（MailGuard 截获样本）】**
> * 邮件主题：`"Payment Received — Invoice #INV-xxxx Has Been Paid"`（已收到付款 — 发票 #INV-xxxx 已支付）
> * 正文文案：`"QuickBooks / Payment Confirmation / ✓ Payment Received / Your payment has been successfully received. Thank you for your payment. We've successfully processed your transaction and updated your account. A receipt has been generated for your records. / Amount Received $5,463.78 / Payment Status: Completed / Payment Date: July 27, 2026 / Payment Method: Business Checking / View Receipt"`（QuickBooks / 付款确认 / ✓ 已收到付款 / 您的付款已成功收到。感谢您的付款。我们已成功处理您的交易并更新了您的账户。已为您生成收据以供存档。/ 实收金额 $5,463.78 / 付款状态：已完成 / 付款日期：2026 年 7 月 27 日 / 付款方式：企业支票账户 / 查看收据）
>
> **【滥用 QuickBooks 域名钓鱼高频邮件主题（KnowBe4 监测）】**
> * `"Review document: filename PaymentInstruction – 28/1/2025"`（审阅文档：文件名 PaymentInstruction – 28/1/2025）
> * `"Approved payment instruction – 2/10/2025 10:17 pm"`（已批准的付款指令 – 2/10/2025 10:17 pm）
> * `"Invoice 1005 from Coinbase"`（来自 Coinbase 的发票 1005）
> * `"Reminder: invoice 2264"`（提醒：发票 2264）
> * `"Direct Deposit- remittance advice"`（直接存款 - 汇款通知）
> * `"Account error"` / `"Voicemail message received"`（账户错误 / 收到语音留言）

![阶段 1 实景（报告原图）：仿冒 QuickBooks 付款确认 HTML 邮件，展示虚假 $5,463.78 金额、交易状态及绿色 View Receipt 按钮](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-9204e5f34e_e4089ade.png)

#### 阶段 2：点击“View Receipt”进入高仿 Intuit 登录入口

* **行为序列与强迫交互**：
  1. 受害者因对异常大额收款或发票产生核对需求，点击邮件内的 `View Receipt` 按钮（或恶意超链接图片），浏览器随即将页面跳转至攻击者搭建的钓鱼登录站点（标签页标题显示为 `Login` 并带有 QuickBooks 图标）。
  2. 首屏页面 1:1 复刻 Intuit 官方统一登录界面布局，提供 `Email or user ID` 与 `Phone` 切换标签，并默认勾选 `Remember me` 复选框，诱导财务人员输入企业邮箱或 Intuit 用户 ID 后点击绿色 `Sign in` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Intuit 第一步登录页界面文案】**
> * `"INTUIT / Let's get you in to QuickBooks"`（INTUIT / 让我们协助您登录 QuickBooks）
> * `"Email or user ID"` / `"Remember me"` / `"Sign in"`（电子邮箱或用户 ID / 记住我 / 登录）
> * `"By selecting Sign in, you'll sign in to an Intuit Account, agree to our Terms and acknowledge our Privacy Statement."`（选择登录即表示您将登录 Intuit 账户，同意我们的条款并认可我们的隐私声明。）

![阶段 2 实景（报告原图）：高仿 Intuit 分步登录首屏页面，索要 Email or user ID 并默认勾选 Remember me](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-9204e5f34e_aafd624f.png)

#### 阶段 3：分步回显诱导输入密码与转入语音钓鱼（Vishing）

* **行为序列与强迫交互**：
  1. **分步密码框凭据收割（MailGuard 截获）**：受害者在首屏提交邮箱或用户 ID 后，钓鱼页面不直接报错，而是顺滑切换至第二步密码输入页面，在页面中央回显刚才填写的邮箱账号（如 `example@mailguard.com.au`），以此增强“正在登录真实账户”的逼真感，诱导受害者输入 Intuit 密码并再次点击 `Sign in`。
  2. **诱导回拨“客服电话”实施 Vishing（KnowBe4 监测变体）**：在另一类多步骤攻击变体中，钓鱼邮件内预留所谓“Customer Support”国际免费电话号码；受害者致电后，攻击者冒充 QuickBooks 官方客服代表进行实时话术施压，绕过邮件安全过滤并诱骗受害者安装远程控制软件、口头提供登录凭据或直接发起欺诈性转账付款。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Intuit 第二步密码页界面文案】**
> * `"INTUIT / Enter your Intuit password"`（INTUIT / 请输入您的 Intuit 密码）
> * `"Choose how to sign in to example@mailguard.com.au"` / `"Use a different account"`（选择登录 example@mailguard.com.au 的方式 / 使用其他账户）
> * `"Password"` / `"Sign in"` / `"Forgot Password?"`（密码 / 登录 / 忘记密码？）

![阶段 3 实景（报告原图）：高仿 Intuit 分步登录第二屏页面，回显目标邮箱并诱导输入 Intuit 密码](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-9204e5f34e_3165ecb2.png)

#### 阶段 4：假加载界面掩护与企业财务凭据/资金收割

* **行为序列与强迫交互**：
  1. 受害者在第二步提交密码后，钓鱼网页立即将账号与密码回传至攻击者后端服务器完成窃密。
  2. 为拖延受害者察觉异常并避免其立即修改密码，前端界面随即切入一个永远不会跳转结束的 `"Please wait..."`（请稍候……）加载等待画面，使受害者误以为网络卡顿或正在验证，实际上攻击者已获取完整 QuickBooks 登录凭据。
  3. 在 Vishing 变体中，攻击者则直接通过远程控制软件接管受害者终端或诱导财务人员完成非法资金划转，最终导致企业财务系统失陷、身份盗窃、数据泄露或直接经济损失。
* **真实诱骗原话 / 界面文案**：

> **【提交凭据后的加载等待界面文案】**
> * `"Please wait..."`（请稍候……）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [QuickBooks Payment Confirmation Phishing Campaign Targets Business Users - MailGuard](https://www.mailguard.com.au/blog/quickbooks-payment-confirmation-phishing-campaign-targets-business-users)
  * [36.5% Spike in Phishing Attacks Leveraging QuickBooks' Domain - KnowBe4 Blog](https://blog.knowbe4.com/invoice-or-impersonation-36.5-spike-in-phishing-attacks-leveraging-quickbooks-legitimate-domain-in-2025)
