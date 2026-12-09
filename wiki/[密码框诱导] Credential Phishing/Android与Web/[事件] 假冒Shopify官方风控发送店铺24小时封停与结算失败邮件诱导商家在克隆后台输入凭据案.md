# [事件] 假冒Shopify官方风控发送店铺24小时封停与结算失败邮件诱导商家在克隆后台输入凭据案

* **攻击类型**：凭证钓鱼（Credential Phishing） · 假冒电商平台财务结算失败 / 店铺冻结紧急邮件诱骗商家在克隆后台依次提交账号凭据与银行账户信息（辅以平台通告所述的 Vishing / Smishing 及同形链接钓鱼手法）
* **活跃时间与地区**：MailGuard 于 COVID-19 疫情期间拦截面向澳大利亚企业（Australian businesses）的该波次“结算失败”钓鱼邮件（同时披露当年早些时候曾拦截另一波次声称店铺已被“冻结（frozen）”的假冒 Shopify 邮件）；Shopify 官方安全指南亦持续记录面向全球商家的仿冒风控钓鱼、语音钓鱼（Vishing）与短信钓鱼（Smishing）活动。原文未披露具体受害商家数量或涉案金额。
* **涉事软件与样本**：
  * **被仿冒平台**：Shopify 商户后台与财务结算系统（合法发件域为 `@shopify.com`、`@email.shopify.com`、`@em.shopify.com`、`@shopify-billpay.melio.com`，合法安全上传域为 `app.shopify.com` 或 `*.shopify.com`）。
  * **邮件投递与托管载体**：MailGuard 拦截的钓鱼邮件显示名称伪造为 `"Shopify"`，实际发件人地址不使用 Shopify 域名，而是经由群发邮件平台（mass mailing platform）发出；钓鱼落地页托管于一台**被攻陷的第三方网站（compromised website）**，URL 域名不属于 Shopify（具体域名原文未公开）。
  * **同类型诱饵与相似域名手法（Shopify 官方安全文档列举）**：利用拼接仿冒域名（如将 `example-apparel.com` 仿冒为 `example-apparel.com-aquatic.net/swimmies`）、伪造相近个人/商务邮箱（如将 `juliachan3857` 仿冒为 `juliachan9665`）及公共 Wi-Fi 同名恶意热点诱导。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **“结算失败（Your Failed Payout）”实测邮件波次（MailGuard 拦截）**：攻击者借助群发邮件平台发送标题为 `"Your Failed Payout"` 的 HTML 钓鱼邮件，将显示发件人名称设为 `"Shopify"`，并在邮件正文中嵌入 Shopify 官方绿色购物袋 Logo 及真实总部版权页脚（`© Shopify | 150 Elgin Street, Ottawa ON, K2P 1L4`）及客服帮助链接，甚至未直呼收件人姓名。
  2. 邮件声称因商家填报的银行账户信息错误或账户已关闭，导致货款结算无法入账，所有结算款项已被暂扣（on hold），且邮件中提供的处理按钮链接将在 **24 小时后过期（expire in 24 hours）**，以此制造经营资金中断的紧迫感。
  3. **“店铺冻结”及紧急服务故障变体**：MailGuard 同时指出，此前曾拦截另一波次冒充 Shopify 的钓鱼邮件，直接通知收件人其店铺已被“冻结（frozen）”；Shopify 官方安全指南亦记录攻击者常以“服务器灾难性故障，需在 24 小时内回复账号密码否则永久丧失店铺访问权”等极端紧急话术向商家施压，或通过语音电话（Vishing）、短信（Smishing）索要登录凭据、两步验证代码及银行/税务敏感证件（如 SIN/SSN）。
* **真实诱骗原话 / 界面文案**：

> **【MailGuard 实测拦截“结算失败”钓鱼邮件逐字原话（含截图可见文案）】**
> * 发件人显示名：`Shopify`
> * 邮件主题：`"Your Failed Payout"`（“您的结算失败”）
> * 正文原话：`"Your payout couldn't be deposited because the bank account details you entered were incorrect or closed. You need to enter bank account details for a valid checking account."`（“由于您输入的银行账户详细信息有误或账户已关闭，您的结算款项无法存入。您需要输入一个有效支票账户的银行账户信息。”）
> * 资金暂扣警告：`"Your payouts will be on hold until you resolve this issue."`（“在您解决此问题之前，您的结算款项将被暂扣。”）
> * 按钮文案：`"View failed payout"`（“查看失败的结算”）
> * 限时施压提示：`"This link will expire in 24 hours."`（“此链接将在 24 小时内过期。”）
> * 伪造页脚文案：`"Find out about chargebacks at the Shopify Help Center."` / `"© Shopify | 150 Elgin Street, Ottawa ON, K2P 1L4"`
>
> **【MailGuard 提及的早期同类邮件关键措辞】**
> * 声称收件人的店铺已被 `"frozen"`（“冻结”）。
>
> **【Shopify 官方安全文档披露的紧迫感钓鱼话术典型示例】**
> * `"We've had a catastrophic server failure. Respond with your username and password in the next 24 hours or you'll lose access to your store permanently."`（“我们遇到了灾难性服务器故障。请在未来 24 小时内回复您的用户名和密码，否则您将永久失去店铺访问权限。”）

![阶段 1 实景（报告原图）：MailGuard 拦截的假冒 Shopify“Your Failed Payout”钓鱼邮件截图](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-285c39072b_3749bb12.png)

#### 阶段 2：诱导进入克隆登录页

* **行为序列与强迫交互**：
  1. 商家因担忧货款被长期挂起或店铺被冻结，未核实真实发件域及超链接目标，直接点击邮件中的 `"View failed payout"` 按钮。
  2. 浏览器随后跳转至托管在**被攻陷第三方网站**上的高仿 Shopify 品牌登录页面，该页面视觉风格与官方登录入口高度一致，但地址栏域名并不属于 Shopify 官方域名体系。
* **真实诱骗原话 / 界面文案**：原文未披露跳转过程中的额外弹窗或过渡提示语。

#### 阶段 3：端内强迫交互与凭据及银行信息分段窃取

* **行为序列与强迫交互**：
  1. **第一步（窃取商户后台登录凭据）**：高仿 Shopify 品牌登录页首先要求商家输入其 **Shopify 店铺地址（Shopify store address）**，以及 Shopify 账号登录凭据（**电子邮箱地址与密码**）。
  2. **第二步（诱导填写银行结算信息）**：当受害商家在该页面完成“登录”操作后，系统随即弹出风格一致的后续核验页面，进一步要求商家填报并提交其**银行账户详细信息（banking details）**以所谓解除结算挂起状态。
* **真实诱骗原话 / 界面文案**：原文未披露克隆登录页及银行信息表单的逐字按钮与标签原文（仅附两页表单界面描述，本地未挂载该两页截图）。

#### 阶段 4：窃密、收割与跳转真官网掩护

* **行为序列与强迫交互**：
  1. 商家点击提交后，攻击者后台立即收割并存储完整的店铺地址、商户后台邮箱与密码以及银行结算账户信息，供后续接管店铺或篡改资金流向使用。
  2. 为防止受害商家在提交后察觉异常，钓鱼页面在收割完毕后会自动将浏览器**重定向至真实的 Shopify 官方登录页面**，使商家误以为仅是会话超时或需要重新确认登录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Shopify Help Center - Protecting against phishing vishing and smishing](https://help.shopify.com/en/manual/privacy-and-security/account-security/phishing)
  * [MailGuard - Phishing email purporting to be from Shopify](https://www.mailguard.com.au/blog/scam-alert-phishing-email-purporting-to-be-from-shopify-claims-your-payout-couldnt-be-deposited)
