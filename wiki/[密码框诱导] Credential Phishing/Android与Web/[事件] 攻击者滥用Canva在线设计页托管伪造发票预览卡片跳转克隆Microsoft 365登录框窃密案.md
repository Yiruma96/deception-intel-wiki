# [事件] 攻击者滥用Canva在线设计页托管伪造发票预览卡片跳转克隆Microsoft 365登录框窃密案

* **攻击类型**：密码框诱导（Credential Phishing） · 云端在线设计平台（Canva）托管过渡页与多层自动重定向仿冒 Microsoft 365 登录框窃密
* **活跃时间与地区**：2024 年前后（Abnormal AI Threat Intelligence Digest 披露，示例发票日期标注为 9 月 30 日） · 全球企业邮箱用户 · 具体涉案发案数与损失金额原文未披露
* **涉事软件与样本**：已失陷合法发件人电子邮箱账号；高信誉云端设计托管平台 `Canva`；高仿目标登录界面 `Microsoft`（Microsoft 365 登录框）；伪造发票编号 `Invoice INV-0026`（假称格式为多页 PDF）；原文未披露钓鱼中转域名与样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：失陷邮箱投递「未读共享发票」紧急提醒邮件

* **行为序列与强迫交互**：
  1. 攻击者首先攻陷一个合法的企业电子邮箱账户，并利用该受信任账号向目标发送关于「共享文件」的通知邮件（邮件的收件人 `"To"` 字段为空，体现出大规模群发钓鱼特征）。
  2. 邮件正文不含任何恶意附件，而是伪称系统自动检测到收件人尚未查看某份供应商发票，因此系统正在重新发送该文件，并在邮件中放置一个醒目的 `"VIEW SHARED FILES"` 按钮。
  3. 由于邮件无恶意附件且按钮链接指向高信誉的合法设计服务域名 **Canva**，传统基于附件扫描与域名黑名单的邮件安全网关难以拦截。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件按钮原话】**
> * `"VIEW SHARED FILES"`（查看共享文件）
>
> **【原文转述话术】**
> * 邮件声称被仿冒的供应商收到其自动化系统通知，称收件人尚未查阅一份发票，因此现重新发送该文件并敦促立即点击查看。

#### 阶段 2：跳转 Canva 托管的伪造发票预览卡片引导二次点击

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的 `"VIEW SHARED FILES"` 按钮后，浏览器打开攻击者在 **Canva** 上设计并托管的页面。
  2. 该 Canva 页面被伪装成一份在线发票通知卡片，标题醒目提示已收到在线新发票文档，列明发票编号 `Invoice INV-0026`、假称的附件格式 `PDF Multi-pages`、日期 `Friday, September 30.` 以及经过脱敏处理的发件人简短附言，并在底部放置第二层下载/预览跳转链接。
* **真实诱骗原话 / 界面文案**：

> **【Canva 伪造发票预览卡片页面原话（报告实景截图）】**
> * `"YOU HAVE RECEIVED NEW INVOICE DOCUMENTS ONLINE"`（您已在线收到新的发票文档）
> * `"Message ID \"Invoice INV-0026"` / `"Attachment File Type: PDF Multi-pages"` / `"Date: Friday, September 30."`（消息编号 "Invoice INV-0026" / 附件文件类型：多页 PDF / 日期：9 月 30 日周五）
> * `"Message from Sender: \"Please review and advise, thanks [...].\""`（发件人留言："请审阅并告知意见，谢谢 [已脱敏]。"）
> * `"CLICK HERE TO DOWNLOAD/ PREVIEW SHARED DOCUMENTS"`（点击此处下载/预览共享文档）

![阶段 2 实景（报告原图）：托管于 Canva 的伪造发票通知预览卡片（Invoice INV-0026），底部嵌入二次下载与预览外跳链接](../../assets/report_screenshots/p2_cred/abnormal-ai-a0fdaab0d4_a7bd0347.png)

#### 阶段 3：触发两次自动重定向后呈现克隆 Microsoft 登录框

* **行为序列与强迫交互**：
  1. 当受害者点击 Canva 页面底部的 `"CLICK HERE TO DOWNLOAD/ PREVIEW SHARED DOCUMENTS"` 链接后，浏览器被连续**自动重定向两次（automatically redirected twice）**以规避静态 URL 分析。
  2. 重定向终点向受害者弹出一个高度仿冒的 **Microsoft** 登录页，页面完整复刻微软四色徽标、`"Sign in"` 标题、`"Email, phone, or Skype"` 输入框以及 `"No account? Create one!"`、`"Can't access your account?"`、`"Back"` 与 `"Next"` 按钮，诱骗受害者输入企业账户凭据以解锁发票文件。
* **真实诱骗原话 / 界面文案**：

> **【克隆 Microsoft 登录页界面原话（报告实景截图）】**
> * `"Microsoft"` / `"Sign in"`（登录）
> * `"Email, phone, or Skype"`（电子邮件、电话或 Skype）
> * `"No account? Create one!"`（没有账户？创建一个！）
> * `"Can't access your account?"`（无法访问你的账户？）
> * `"Back"` / `"Next"`（上一步 / 下一步）

![阶段 3 实景（报告原图）：两次自动重定向后弹出的高仿 Microsoft 登录页，诱导输入电子邮件、电话或 Skype 凭据](../../assets/report_screenshots/p2_cred/abnormal-ai-a0fdaab0d4_ed2d83ff.png)

#### 阶段 4：窃取企业凭据并渗透目标办公环境

* **行为序列与强迫交互**：
  1. 受害者在克隆的 Microsoft 登录框中输入并提交的所有账号与密码信息均被攻击者后台实时截获。
  2. 攻击者利用窃取的 Microsoft 企业登录凭据侵入受害者所在组织环境，进一步窃取业务数据或依托该受信任账户发起下一轮横向钓鱼攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Multi-Step Credential Phishing and Malware Attack Utilizes Canva and Fake Microsoft Login Page - Abnormal AI](https://abnormal.ai/threat-intelligence/digest/multi-step-credential-phishing-malware-attack-utilizes-canva-fake-microsoft-login-page)
