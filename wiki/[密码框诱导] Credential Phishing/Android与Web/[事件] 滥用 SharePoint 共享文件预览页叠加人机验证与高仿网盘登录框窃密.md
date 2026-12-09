# [事件] 滥用 SharePoint 共享文件预览页叠加人机验证与高仿网盘登录框窃密

* **攻击类型**：密码框诱导（Credential Phishing）——滥用合法 SharePoint 共享通知与文档预览页、结合 `Ctrl+Click` 交互门控与虚假 Cloudflare 人机验证（Fake CAPTCHA），最终跳转高仿 Microsoft 365 / OneDrive 登录页窃取企业及邮箱凭据
* **活跃时间与地区**：2023 年 3 月（Kaspersky 披露的 SharePoint 原生通知叠加超大 PDF 图标变体）至 2025 年 10 月（Mimecast 披露的 SharePoint + `Ctrl+Click` + 假 CAPTCHA 变体）；主要波及英国（UK）、澳大利亚（AU）及全球范围，2025 年 10 月波次重点针对法律（Legal）与房地产（Real Estate）行业；两篇原始报告未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **被滥用合法服务**：Microsoft SharePoint（共享通知机制、OneNote / Visio 在线预览页 `Document to Review`）、Cloudflare Workers（`workers.dev`）
  * **仿冒目标界面**：Microsoft / Microsoft 365 登录页、Microsoft OneDrive 登录页（兼窃 Yahoo!、AOL、Outlook、Office 365 等邮箱凭据）、Cloudflare 人机验证页
  * **恶意跳转与托管域名（IOC）**：
    * `Dc30a73e.5f93bf50338cd44ab291cddf[.]workers[.]dev`
    * `Fd8b81ca.a61092f8bcd7e61d9ee47a62[.]workers[.]dev`
    * `608ebb5a.4cef7aca337e6933f8cce00e[.]workers[.]dev/`
    * `4b2acec0.e1043c97f7f849c0610ee661[.]workers[.]dev/`
    * `2a20d8a4.790295142856360d9b270379[.]workers[.]dev/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用被控账号或原生外部共享机制投递合法 SharePoint 通知

* **行为序列与强迫交互**：
  1. **变体一（2025 年 10 月，Mimecast 披露）**：攻击者首先控制受害企业或业务往来方的真实 Microsoft 365 账号，冒充组织内部或业务网络中的已知联系人发送看似正常的 SharePoint 文档共享邀请邮件，以询价单（RFQ）及截止日期制造业务紧迫感，并诱导收件人点击 `VIEW RFQ DOCUMENT.PDF` 链接。
  2. **变体二（2023 年 3 月，Kaspersky 披露）**：攻击者先通过其他钓鱼手段获取某企业 SharePoint 服务器的访问权限，在服务器上上传内含恶意链接的伪装 OneNote 文档，随后利用 SharePoint 面向外部参与者共享文件的功能批量填入目标邮箱列表，由真实 SharePoint 服务器直接向受害者发送原生共享通知邮件，借此绕过邮件网关过滤。
* **真实诱骗原话 / 界面文案**：

> **【邮件通知正文与横幅文案（2025-10 实景邮件截图）】**
> * `"This message is high importance."`（此消息为高重要性。）
> * `"Good morning!"`（早上好！）
> * `"... a RFQ document with you:- kindly provide me your best comprehensive scope on or before 17th October 2025:"`（……与您共享一份 RFQ 询价文档：请于 2025 年 10 月 17 日或之前向我方提供贵司最全面的方案范围：）
> * `"You have received a new document"`（您收到了一份新文档）
> * `"Type: Commercial"`（类型：商务）
> * `"VIEW RFQ DOCUMENT.PDF"`（查看 RFQ DOCUMENT.PDF）
> * `"Thank you, As we look forward to working with you."`（谢谢，期待与您合作。）

![阶段 1 实景（报告原图）：利用被控 Microsoft 365 账号发出的高重要性 SharePoint 文档共享邮件，以 RFQ 询价文件及 2025 年 10 月 17 日截止期诱导点击 VIEW RFQ DOCUMENT.PDF](../../assets/report_screenshots/p2_cred/www-mimecast-com-e06d3d7e02_cdfaa990.png)

#### 阶段 2：在真实 SharePoint 预览页内诱导二次点击与 `Ctrl+Click` 交互绕过

* **行为序列与强迫交互**：
  1. **变体一（2025 年 10 月，Mimecast 披露）**：受害者点击邮件链接后进入真实的 SharePoint 文档预览界面（实景为标题 `Document to Review` 的 Visio 在线图表查看页），页面中央放置蓝色 `VIEW DOCUMENT` 超链接按钮，并在下方以醒目黑体字要求用户**按住键盘 `Ctrl` 键同时点击 `VIEW DOCUMENT`**。该交互要求可阻止自动化安全扫描工具跟踪后续跳转链，而鼠标悬停气泡显示目标指向 `https://dc30a73e.5f93bf50338cd44ab291cddf.worke...` 并将提示与 `Ctrl + Click to follow link.` 浏览器提示自然混同。
  2. **变体二（2023 年 3 月，Kaspersky 披露）**：受害者点击邮件链接进入真实 SharePoint 服务器上的所谓 OneNote 文件预览页，但页面内部被伪造成另一个文件通知界面，并嵌有一个**超大尺寸的 PDF 文件图标**与下载链接；受害者误以为这是常规下载流程的下一步，点击该图标或链接后即被导向外部钓鱼站点。
* **真实诱骗原话 / 界面文案**：

> **【SharePoint 文档预览页诱骗按钮与操作指令（2025-10 实景截图）】**
> * `"VIEW DOCUMENT"`（查看文档）
> * `"PLEASE HOLD CTRL BUTTON ON YOUR KEYBOARD AND CLICK VIEW DOCUMENT TO ACCESS"`（请按住键盘上的 CTRL 键并点击 VIEW DOCUMENT 以访问）

![阶段 2 实景（报告原图）：真实 SharePoint 在线预览页中嵌入 VIEW DOCUMENT 按钮与要求按住 CTRL 键点击的指引文字，悬停提示指向 workers.dev 钓鱼跳转域名](../../assets/report_screenshots/p2_cred/www-mimecast-com-e06d3d7e02_eca45cf3.png)

#### 阶段 3：展示虚假 Cloudflare 人机验证门控页过滤分析与建立可信度

* **行为序列与强迫交互**：
  1. 在 2025 年 10 月波次中，用户按提示完成 `Ctrl+Click` 跳转后，并未直接看到文档内容，而是先进入一个高仿 Cloudflare 的虚假 CAPTCHA 人机验证页面，利用用户对常见浏览器人机核验流程的习惯降低戒心，同时进一步阻拦自动化爬虫或沙箱分析。
  2. 受害者勾选页面中的 `"Verify you are human"` 复选框后，页面将其重定向至下一阶段的托管登录页面。
* **真实诱骗原话 / 界面文案**：

> **【虚假 Cloudflare CAPTCHA 页面文案（2025-10 报告原文披露）】**
> * `"One more step before you proceed..."`（继续之前还有一步……）
> * `"Verify you are human"`（验证您是人类）

#### 阶段 4：跳转高仿 Microsoft 365 / OneDrive 登录框窃取账号凭据

* **行为序列与强迫交互**：
  1. **变体一（2025 年 10 月，Mimecast 披露）**：通过虚假人机验证后，用户被引导至托管在 Cloudflare Workers 基础设施（`workers.dev` 子域）上的高仿 Microsoft 365 登录页，页面完整复刻微软官方品牌标识与登录提示；一旦受害者输入企业账号与密码，凭据即被实时外传至攻击者控制的基础设施。
  2. **变体二（2023 年 3 月，Kaspersky 披露）**：点击 SharePoint 页面中的超大 PDF 图标链接后，浏览器直接打开高仿 Microsoft OneDrive 登录页的钓鱼网站，除窃取 Office 365 / Outlook 凭据外，亦同步收集 Yahoo!、AOL 及其他邮件服务登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段登录页逐字界面文案（页面整体复刻 Microsoft 365 / OneDrive 标准登录提示与品牌样式）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SharePoint CAPTCHA Phishing Campaign: Advanced Credential Theft Tactics Exposed - Mimecast](https://www.mimecast.com/resources/threat-intelligence/sharepoint-captcha-phishing-campaign)
  * [Phishing through SharePoint - Kaspersky](https://www.kaspersky.com/blog/sharepoint-notification-scam/47593)
