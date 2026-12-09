# [事件] 假冒Stripe与PayPal商户账户异常及受限通知诱导全站克隆后台交出凭据与银行资料案

* **攻击类型**：金融凭据钓鱼与中间人代理劫持（MitM Brand Impersonation / Credential Phishing & Smishing）
* **活跃时间与地区**：2021 年 1 月起（PayPal 短信钓鱼持续活跃）至 2022 年及后续（Stripe 全站 MitM 钓鱼） · 全球范围（主要针对 Microsoft 365 平台企业商户与 PayPal 个人/商户用户；原文未披露具体感染总量与涉案金额，Abnormal AI 指出 Stripe 全球拥有超过 300 万用户，BleepingComputer 作者提及仅其个人熟人中前一日即有 2 人收到同类钓鱼短信）
* **涉事软件与样本**：
  * **假冒品牌与平台**：Stripe（针对 Microsoft 365 企业邮箱用户）、PayPal
  * **钓鱼域名与发信源**：`stripe.com.s-xq[.]com`、`dashboard.stripe.com.s-xq[.]com/admin`、`dashboard.stripe.com.s-xq[.]com/login`；钓鱼发件域名 `pwokepssks[.]com`（与正文链接域名不匹配，且 `Reply-To` 回复地址与发件人地址不一致）
  * **伪装落地页与攻击框架**：基于中间人（MitM）代理框架实时拉取并复刻 Stripe 全站内容（含登录页、主页动态背景、定价页与注册页）的高仿钓鱼站点，具备绕过多因素认证（MFA）能力；PayPal 仿冒登录与个人信息收集表单页
  * **受窃敏感数据**：Stripe 账户登录凭据、MFA 会话凭据；PayPal 登录凭据及姓名、出生日期、住址、银行账户详情等个人身份与财务信息

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（异地登录告警邮件 / 永久受限短信轰炸）

* **行为序列与强迫交互**：
  1. **案例一（Stripe 品牌仿冒邮件钓鱼，Abnormal AI 披露）**：攻击者使用外部域名 `pwokepssks[.]com` 向 Microsoft 365 邮箱中的 Stripe 用户投递高仿安全告警邮件（邮件中存在未替换完全的模板占位符 `Note: ##Email##`，且设置了与发件人不同的 `Reply-To` 地址）。邮件谎称系统检测到来自俄罗斯（Russia）未知 IP 及旧系统设备（Windows 8.1 上的 Opera 2021 浏览器）的新登录，以“若非本人操作请立即点击核查”制造账号被盗紧迫感，并展示看似官方的 `https://stripe.com/id/UserLocation=...` 文本链接（实际跳转目标指向 `dashboard.stripe.com.s-xq[.]com/admin`）及 `Check activity` 按钮。
  2. **案例二（PayPal 短信钓鱼 Smishing，BleepingComputer 披露）**：攻击者向目标手机号批量发送仿冒 PayPal 官方的欺诈短信，借用 PayPal 真实的账户“受限（limited）”风控机制（真实状态下会临时限制提现、转账与收款），谎称受害者账户已被“永久受限（permanently limited）”，强迫点击短信内附带的短链进行“账户验证”。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Stripe 异地登录告警邮件正文】**
> * `"Note: ##Email##"`（备注：##Email##）
> * `"It looks like you signed into your account from a new device or location."`（看起来您从新设备或新地点登录了您的账户。）
> * `"IP address: [已打码] / Location: Russia / Device: Opera 2021 on Windows 8.1"`（IP 地址：[已打码] / 地点：俄罗斯 / 设备：Windows 8.1 上的 Opera 2021）
> * `"If you don't recognise this above device or session please click: https://stripe.com/id/UserLocation=..."`（如果您不认识上述设备或会话，请点击：https://stripe.com/id/UserLocation=...）
> * `"Check activity"`（检查活动）
> * `"Stripe, 510 Townsend Street, San Francisco CA 94103"`（页脚伪造真实办公地址）

> **【假冒 PayPal 账户永久受限欺诈短信】**
> * `"PayPal: We've permanently limited your account, please click link below to verify"`（PayPal：我们已永久限制您的账户，请点击下方链接进行验证）

![阶段 1 实景（报告原图）：假冒 Stripe 异地登录告警钓鱼邮件，包含俄罗斯登录告警与伪装跳转链接](../../../assets/report_screenshots/p3_ff/abnormal-ai-9b69756e43_5a8244bc.png)

#### 阶段 2：诱导进入全站克隆 MitM 门户与仿冒登录页

* **行为序列与强迫交互**：
  1. **Stripe 全站克隆诱导**：受害者点击邮件中的 `Check activity` 或伪装链接后，被重定向至 `dashboard.stripe.com.s-xq[.]com/login`（URL 中嵌入了 `stripe.com` 字符串以混淆视听）。攻击者部署的中间人代理框架不仅复刻了登录页，还将整个 Stripe 官网（包括首页动态背景、定价页等全部子页面）实时镜像克隆，使心存疑虑而点击其他页面核验的用户也难以察觉异常。
  2. **PayPal 钓鱼落地页跳转**：点击 PayPal 欺诈短信链接后，手机浏览器直接跳转至仿冒的 PayPal 账户登录落地页。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Stripe 登录门户界面文案】**
> * `"Sign in to your account"`（登录您的账户）
> * `"Email"` / `"Password"` / `"Forgot your password?"`（电子邮箱 / 密码 / 忘记密码？）
> * `"Stay signed in for a week"`（一周内保持登录状态）
> * `"Continue"`（继续）
> * `"Use single sign-on (SSO) instead"`（改用单点登录 SSO）
> * `"Don't have an account? Sign up"`（还没有账户？注册）

![阶段 2 实景（报告原图）：部署于 dashboard.stripe.com.s-xq.com/login 的全站克隆 Stripe 登录钓鱼页](../../../assets/report_screenshots/p3_ff/abnormal-ai-9b69756e43_ccbbbd48.png)

![阶段 2 实景（报告原图）：Genuine Stripe 官方登录页（dashboard.stripe.com/login），与钓鱼页在视觉与动态背景上完全一致](../../../assets/report_screenshots/p3_ff/abnormal-ai-9b69756e43_dbd8a7ad.png)

#### 阶段 3：端内凭据提交、MFA 中间人绕过与多级隐私表单收割

* **行为序列与强迫交互**：
  1. **Stripe 凭据与 MFA 会话实时中继**：受害者在 `dashboard.stripe.com.s-xq[.]com/login` 输入邮箱与密码后，MitM 框架将请求实时透传至真实 Stripe 服务端并向受害者呈现实时的多因素认证（MFA）交互，从而同步截获账号密码与登录态会话令牌（绕过 MFA 防护）。报告指出，整套伪站极少暴露破绽，仅当访问克隆注册页（Sign up）时，Google reCAPTCHA 组件因站点密钥绑定域名（`dashboard.stripe[.]com`）与当前域名（`dashboard.stripe.com.s-xq[.]com`）不匹配而触发报错提示。
  2. **PayPal 分步式全套身份与银行信息收割**：受害者在 PayPal 仿冒页面提交账号密码后，页面并未结束流程，而是进一步弹出多步验证表单，以“解除永久限制”为名要求用户逐项补填个人身份信息与银行账户详情。
* **真实诱骗原话 / 界面文案**：

> **【克隆注册页暴露的 Google reCAPTCHA 域名失配错误提示】**
> * `"ERROR for site owner: Invalid domain for site key"`（站点所有者错误：站点密钥的域名无效）

> **【原文转述话术（PayPal 钓鱼页二次收集信息）】**
> * 受害者在假冒 PayPal 页面完成登录后，钓鱼页面以解限验证为由进一步要求提供全名（name）、出生日期（date of birth）、居住地址（address）以及银行账户详细信息（bank details）。

#### 阶段 4：账户接管、收款篡改与衍生身份盗窃收割

* **行为序列与强迫交互**：
  1. **Stripe 商户资金劫持与业务连带瘫痪**：攻击者接管 Stripe 账户后，立即篡改绑定的收款银行账户信息以截留并重定向商户入账资金（redirect deposits/incoming payments），向客户发送虚假付款请求（fake payment requests），并批量窃取企业自身及下游客户的敏感财务数据用于后续攻击。受害企业不仅面临银行拒付（chargebacks）与额外手续费损失，还可能因账户被永久封停而导致关联的计费软件及电商平台业务全面中断。
  2. **PayPal 身份盗窃与跨平台撞库欺诈**：攻击者将截获的 PayPal 凭据及姓名、生日、住址、银行详情回传后台，用于实施身份盗窃、撞库接管受害者在其他网站的关联账户、冒名向银行或机构申请信贷，或针对受害者开展高精准度的鱼叉式钓鱼。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stripe Website Impersonated in Credential Phishing Attack - Abnormal AI](https://abnormal.ai/blog/stripe-website-impersonated-credential-phishing-attack)
  * [Beware: PayPal phishing texts state your account is limited - BleepingComputer](https://www.bleepingcomputer.com/news/security/beware-paypal-phishing-texts-state-your-account-is-limited)
