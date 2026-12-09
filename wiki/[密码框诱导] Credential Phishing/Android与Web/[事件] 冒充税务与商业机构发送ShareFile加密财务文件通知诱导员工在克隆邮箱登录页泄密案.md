# [事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案

* **攻击类型**：企业凭据钓鱼（Credential Phishing）· 冒充税务机构（IRS）与云协作文档共享平台（Citrix ShareFile / Smartsheet）诱导在仿冒邮箱登录页或脱机 HTML 表单提交办公账密
* **活跃时间与地区**：2021 年 12 月（Smartsheet 商业授信签名变体，邮件时间戳 `2021-12-13 09:20 AM`，链接有效期标注至 `2022-01-11`）、2023 年 1 月（IRS 税季 ShareFile 加密消息变体，邮件时间戳 `2023-01-30 11:43 AM`） · 面向美国、澳大利亚及全球使用 Microsoft Office 365 与云协作服务的企业员工与财务办公人员 · 原文未披露具体发案数与涉案金额，但指出全球数百万 Smartsheet 与 Microsoft 用户均处于潜在受众范围
* **涉事软件与样本**：
  * **被冒用品牌与机构**：Citrix ShareFile（`Powered By Citrix ShareFile 2022`）、美国国税局（Internal Revenue Service, IRS）、Smartsheet、Microsoft Office 365 / Microsoft Word、Outlook、Gmail、AOL、Yahoo!、Xfinity
  * **发件账号与载体特征**：IRS 变体使用免费注册 Gmail 账号 `exp.robbyrobby@gmail.com`（显示名称伪装为 `IRS Notification`，通过 SPF/DKIM/DMARC 认证，收件人全部置于密送 `BCC` 字段，且 `To` 字段填入发件人自身 `Recipients <exp.robbyrobby@gmail.com>`）；Smartsheet 变体利用被盗邮箱账号发送并由 Smartsheet 托管自包含 HTML 钓鱼文件 `Commercial Credit (CC) (1) (1).html`（24 KB）
  * **哈希与本地实样**：原文未披露 SHA-256/MD5 哈希，无本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造税务与商业授信共享通知并投递加密邮件（接触与引流）

* **行为序列与强迫交互**：
  1. **案例一（IRS / Citrix ShareFile 加密税务文档变体，2023 年 1 月）**：攻击者利用免费注册的 Gmail 邮箱 `exp.robbyrobby@gmail.com` 将发件人显示名设为 `IRS Notification`，由于源自合法 Gmail 服务且无不良域名信誉记录，邮件顺利通过 SPF、DKIM 与 DMARC 邮件认证检查。攻击者在报税季初期向大量企业员工群发主题为 `IRS Secure Document` 的邮件，并将所有目标收件人隐藏在密送（`BCC`）列表中，而 `To` 字段仅填写 `Recipients <exp.robbyrobby@gmail.com>`。邮件正文套用 `ShareFile` 图标及 `Powered By Citrix ShareFile 2022` 页脚模板，声称收件人收到来自 IRS 的加密安全消息，必须点击蓝色 `View Your Message` 按钮（按钮背后隐藏尚未被安全厂商标记的未知钓鱼 URL）并按指引使用个人电子邮箱地址登录查看。
  2. **案例二（Smartsheet 商业授信待签文档变体，2021 年 12 月）**：攻击者利用被盗取的合法邮箱账号群发仿冒 `smartsheet` 文件共享通知邮件，直接复制 Smartsheet 官方品牌标识、企业标语以及底部版权与隐私协议链接（`© 2021 Smartsheet Inc. | Contact | Privacy Policy | User Agreement`）以降低时间紧迫的办公人员警惕。邮件宣称有重要文件 `Commercial Credit (CC) Confidential Letter.pdf` 正等待收件人签署，并在正文中嵌入名为 `Commercial Credit (CC) (1) (1).html (24k)` 的文件链接，同时标注链接有效期至 `January 11, 2022` 以制造时间紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【IRS / ShareFile 伪造邮件头部与正文】**
> * From: `"IRS Notification <exp.robbyrobby@gmail.com>"`（发件人：IRS 通知）
> * Subject: `"IRS Secure Document"`（主题：IRS 安全文档）
> * `"This is a secure, encrypted message"`（这是一条安全的加密消息）
> * `"You've received an encrypted message from IRS"`（您收到了一条来自 IRS 的加密消息）
> * `"To view the secure message, click view your message. and follow the instructions Sign in using your email address"`（要查看此安全消息，请点击“查看您的消息”，并按指示使用您的电子邮箱地址登录）
> * 按钮文案：`"View Your Message"`（查看您的消息）
> * 保密声明：`"CONFIDENTIALITY NOTICE: This e-mail, including any attachments, may contain confidential, privileged and/or proprietary information which is solely for the use of the intended recipient(s). Any review, use, disclosure, or retention by others is strictly prohibited. If you are not an intended recipient, please contact the sender and delete this e-mail, any attachments, and all copies"`（保密声明：本电子邮件及任何附件可能包含仅限预期收件人使用的机密、特权及/或专有信息……）
> * 页脚署名：`"Powered By Citrix ShareFile 2022"`

> **【Smartsheet 商业授信伪造邮件文案】**
> * 标题与提示：`"Shared File"`（共享文件）
> * 正文文案：`"[发件人已脱敏] sent you an Important doc Pending your Signature Commercial Credit (CC) Confidential Letter.pdf."`（……向您发送了一份待您签署的重要文件《商业授信（CC）机密函件.pdf》。）
> * 文件链接名称：`"Commercial Credit (CC) (1) (1).html (24k)"`
> * 有效期提示：`"File links in this email will be active until January 11, 2022"`（本邮件中的文件链接有效期至 2022 年 1 月 11 日）
> * 仿冒官方页脚：`"Sent using Smartsheet - the leading work execution platform that empowers teams and organizations to move their ideas to impact – fast."`（通过 Smartsheet 发送——助力团队与组织快速将创意转化为影响力的领先工作执行平台。）

![阶段 1 实景（报告原图）：伪装为 IRS 与 Citrix ShareFile 加密安全文档通知的钓鱼邮件原文，使用 exp.robbyrobby@gmail.com 发送并嵌入 View Your Message 诱导按钮](../../assets/report_screenshots/p2_cred/abnormal-ai-cb058455c3_93183204.png)

![阶段 1 实景（报告原图）：冒充 Smartsheet 发送商业授信机密待签文件通知的钓鱼邮件，附件链接指向脱机 HTML 载荷 Commercial Credit (CC) (1) (1).html](../../assets/report_screenshots/p2_cred/www-mailguard-com-au-3a4f354ce3_fce487eb.png)

#### 阶段 2：点击按钮或下载自包含 HTML 打开仿冒门户（诱导进入与载荷加载）

* **行为序列与强迫交互**：
  1. **IRS / ShareFile 变体**：受害员工点击邮件中的 `View Your Message` 按钮后，浏览器跳转至攻击者搭建的伪装 ShareFile 登录门户页面（该 URL 在投递时为此前未被情报库收录的新域名/链接）。
  2. **Smartsheet 变体**：受害者点击邮件中的 `Commercial Credit (CC) (1) (1).html` 链接后，浏览器直接从 Smartsheet 托管空间下载一个自包含（self-contained）HTML 文件；受害者在本地或浏览器中打开该 HTML 文件后，页面在视觉上渲染出一份看似 Microsoft Word 文档的模糊背景，并在前景居中弹出仿冒 Microsoft Office 365 登录对话框。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段除界面跳转与文件下载之外的额外中间过渡提示语。

#### 阶段 3：在仿冒登录门户要求选择邮箱服务商并输入办公凭据（凭据输入）

* **行为序列与强迫交互**：
  1. **IRS / ShareFile 门户**：伪装 `ShareFile` 登录页面在圆形浅灰纹理面板中央展示 Outlook、Gmail、AOL、Office 365、Yahoo!、通用邮箱及 Xfinity 等多家邮箱服务商图标，要求访问者使用自身邮箱域服务商账号登录以解锁文档，并在下方提供 `Email` 与 `Email Password` 输入框及蓝色 `Continue` 提交按钮（附带 `Remember Me` 勾选框及 `Forgot Password?`、`Privacy Policy` 假链接）。
  2. **Smartsheet / Office 365 门户**：自包含 HTML 页面将背景伪装成待审阅的商业授信 Word 文档，在前景表单要求受害者输入 Microsoft Office 邮箱地址与密码以完成身份校验并查看/签署文件；当受害者填写凭据并点击提交后，页面刻意弹出虚假报错提示密码错误（诱导部分用户反复核对或误以为系统故障）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 ShareFile 邮箱域登录页界面文案】**
> * 品牌标题：`"ShareFile"`
> * 登录提示：`"Login in with your domain provider"`（使用您的域服务提供商登录）
> * 表单字段与按钮：`"Email"`（电子邮箱）、`"Email Password"`（邮箱密码）、`"Continue"`（继续）、`"Remember Me"`（记住我）、`"Forgot Password?"`（忘记密码？）、`"Privacy Policy"`（隐私政策）

> **【仿冒 Office 365 脱机 HTML 登录页提交后提示】**
> * 提交后错误反馈：`"Your account or password is incorrect"`（您的账号或密码不正确）

![阶段 3 实景（报告原图）：仿冒 ShareFile 登录门户界面，罗列 Outlook/Gmail/AOL/Office 365/Yahoo/Xfinity 图标并要求输入 Email 与 Email Password](../../assets/report_screenshots/p2_cred/abnormal-ai-cb058455c3_413e473b.png)

#### 阶段 4：窃取企业邮箱凭据用于商业邮件诈骗与后续渗透（窃密与收割）

* **行为序列与强迫交互**：
  1. 受害员工在仿冒页面输入企业邮箱及 Microsoft Office 365 密码并点击提交后，凭据被攻击者后台实时捕获。
  2. 攻击者凭借窃取的邮箱凭据获得受害者邮件、日历、联系人及企业敏感商业文档的完整访问权限，随后将其用于检索内部敏感信息、设计商业邮件诈骗（BEC）、实施身份盗窃或在暗网出售；同时以失陷员工邮箱为跳板，向同一组织同事、客户或外部供应商发起新一轮钓鱼与恶意软件/勒索软件投递攻击。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Abnormal AI - Credential Phishing Attack Poses as a Secure Message Shared by the IRS](https://abnormal.ai/threat-intelligence/digest/credential-phishing-attack-poses-as-a-secure-message-shared-by-the-irs)
  * [MailGuard - Phishing Attempt Masquerades as Smartsheet File-Share Email](https://www.mailguard.com.au/blog/phishing-attempt-masquerades-as-smartsheet-commercial-credit-file-share-email)
