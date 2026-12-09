# [事件] 南非仿冒SARS税务局退税通知钓鱼页窃取eFiling与网银凭据

* **攻击类型**：密码框诱导（Credential Phishing）—— 利用 AI 生成高仿真税务通知邮件及短信，诱导跳转仿冒 SARS eFiling 门户并窃取税务登录凭据、个人身份证件、银行卡信息与 OTP 验证码
* **活跃时间与地区**：2026 年 7 月（及 2024 年 11 月至 2026 年 11 月持续活跃的同类 SARS 仿冒诈骗浪潮，其中 `SARS-SCAM-397` 警报发布于 2026 年 7 月 28 日） · 南非 · SARS 披露单起案例中钓鱼通知谎称退税金额达 **R48,900**（另在 2026 年 7 月 22 日 `SARS-SCAM-396` 同类骗局中虚构退税额为 **R68,652.86**）；原文未披露具体受害人数及累计失窃总金额
* **涉事软件与样本**：仿冒机构为南非税务局（South African Revenue Service, SARS）及旗下「Tax Return Processing Department」「SARS eFiling」在线报税门户；投递载体包含伪造发件人邮件（含 `*.htm` / `*.html` 附件或超链接）及 SMS 短信；原文未披露具体钓鱼域名、样本哈希或 C2 服务器地址

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（AI 生成高仿真退税通知邮件与短信群发）

* **行为序列与强迫交互**：
  1. 2026 年 7 月起，攻击者通过 SMS 短信和电子邮件随机向南非纳税人批量发送伪造（spoofed）通知，利用 AI 生成排版专业、仿真度极高、难以一眼辨识的邮件模板（SARS 警报编号 `SARS-SCAM-397`）。
  2. 邮件顶部仿冒「SOUTH AFRICAN REVENUE SERVICE」蓝底抬头及「ACTION REQUIRED」警示徽章，落款使用「Tax Return Processing Department」与真实 SARS 总部地址（Lehae La SARS, 299 Bronkhorst Street, New Muckleneuk, Pretoria, 0181）增强可信度。
  3. 邮件正文中谎称已完成 2025/2026 评估年度的年度税务核算、纳税人符合退税资格（部分短信/邮件案例直接给出具体大额退税数字如 R48,900），并设置「14 个工作日内填写否则可能没收退税款」的紧迫倒计时，同时将「Tax Reference Number（税务参考号）」和具体退税金额刻意隐去，提示需登录门户后方能查看，以此强迫用户点击蓝底按钮「Access eFiling Portal」。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件标题与抬头文案（源自 SARS 公开通报与官方留存截图）】**
> * `"Tax Return Notification – Action Required"`（退税通知——需要操作）
> * `"SUBJECT: TAX RETURN NOTIFICATION - ASSESSMENT COMPLETE"`（主题：退税通知——评估已完成）
> * `"SOUTH AFRICAN REVENUE SERVICE — Tax Return Processing Department"`（南非税务局——退税处理部门）
>
> **【钓鱼邮件正文与紧迫施压话术】**
> * `"Dear Taxpayer, After the last annual calculations of your fiscal activity, we have determined that you are eligible to receive a tax return. In order for us to process the excess payment, please complete the Tax Return Form."`（尊敬的纳税人：经过对您上一年度财务活动的核算，我们已确定您有资格获得退税。为了让我们处理多缴款项，请填写退税表格。）
> * `"If you do not complete the Tax Return Form, we will not be able to process your refund."`（如果您未填写退税表格，我们将无法处理您的退款。）
> * `"Tax Reference Number: To be verified on portal / Assessment Year: 2025/2026 / Assessment Status: Completed - Refund Due / Refund Status: Awaiting Form Completion"`（税务参考号：需在门户网站核验 / 评估年度：2025/2026 / 评估状态：已完成-应退税款 / 退款状态：等待填写表格）
> * `"To claim your tax return, please complete the online form within 14 working days from the date of this notification. Failure to do so may result in the forfeiture of your refund."`（如需申领退税，请在本通知发出之日起 14 个工作日内完成在线表格填写。逾期未操作可能导致您的退税款项被没收。）
>
> **【钓鱼邮件字段清单与 CTA 按钮文案】**
> * `"Required Information: Valid South African ID number or passport / Banking details for electronic payment / Tax reference number (available on portal) / Your refund amount will be displayed after login"`（所需信息：有效南非身份证号或护照号 / 用于电子付款的银行账户详情 / 税务参考号（可在门户查看） / 登录后将显示您的退税金额）
> * `"To access your personalized Tax Return Form and view your exact refund amount, please click on the button below. You will be redirected to our secure eFiling portal."`（要访问您的专属退税表格并查看准确退税金额，请点击下方按钮。您将被重定向至我们的安全 eFiling 门户。）
> * `"Access eFiling Portal"`（访问 eFiling 门户）
>
> **【原文转述话术】**
> * 短信和邮件通知收件人有一笔应退税款（其中一起案例宣称退税 **R48,900**），并引导其点击链接前往虚假网站申领。

![阶段 1 实景（报告原图）：仿冒 SARS 税务局发送的 AI 生成“Tax Return Notification – Action Required”钓鱼邮件双栏截图，含 14 个工作日倒计时威胁与“Access eFiling Portal”诱导按钮](../../assets/report_screenshots/p2_cred/www-sars-gov-za-04f040a86a_eaa6c8ef.png)

#### 阶段 2：诱导点击超链接跳转仿冒 eFiling 钓鱼站点或打开本地附件

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件中的「Access eFiling Portal」按钮、SMS 短信中的超链接，或打开随邮件附带的 `*.htm` / `*.html` 附件。
  2. 页面跳转至外观高度仿冒南非税务局官方门户的虚假表单与钓鱼登录页面（fake forms and fake websites made to look like the "real thing"）。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼网页跳转落地页的具体界面文字。

#### 阶段 3：端内强迫交互与税务及网银凭据全量采集

* **行为序列与强迫交互**：
  1. 仿冒网页以「验证税务参考号」「查看精确退税金额」及「电子入账收款」为借口，诱导受害者在表单与登录框中依次输入个人身份信息（有效南非身份证号或护照号）、SARS eFiling 登录账号与密码、银行卡/账户详情（含银行 PIN 码、借记卡/信用卡信息）以及一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假网页与表单引导纳税人填写个人身份资料、eFiling 登录凭据、密码、一次性 PIN 码（OTP）、银行 PIN 码及信用卡/借记卡等银行账户信息，以完成所谓退税表格提交与收款验证。

#### 阶段 4：窃取凭据、接管账户与欺诈盗刷

* **行为序列与强迫交互**：
  1. 攻击者实时提取受害者在仿冒页面提交的 eFiling 登录凭据、身份信息、银行账户详情及 PIN/OTP 数据。
  2. 犯罪分子随即利用所窃取的个人信息与银行凭据实施金融欺诈或账户盗用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam alert - 'Tax Return Notification' (SARS)](https://www.sars.gov.za/latest-news/scam-alert-tax-return-notification)
  * [Scams and Phishing (SARS)](https://www.sars.gov.za/targeting-tax-crime/scams-and-phishing)
