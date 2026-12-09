# [事件] 攻击者滥用PandaDoc与Dropbox电子签章通知投递空白诱饵合同跳转克隆登录窗窃密案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 滥用合法电子签章与云盘服务的诱饵文件多阶段跳转钓鱼
* **活跃时间与地区**：2025年3月披露 · 面向企业办公用户的 Microsoft 凭据窃取活动
* **涉事软件与样本**：合法电子签章载体 PandaDoc（通过 SPF、DKIM、DMARC 全部发信校验）；合法云盘跳转链接 Dropbox（实样 URL 前缀 `https://www.dropbox.com/scl/fi/8wipkhf71801m...rlkey=yfsmd6u10upzogkhal818k4ob&st=yltyks0l&dl=0`）；反自动化分析屏障 Cloudflare Turnstile；高仿微软（Microsoft）品牌钓鱼登录页面。原文未披露独立样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借壳 PandaDoc 真实发信通道投递电子文档通知与备用 Dropbox 链接

* **行为序列与强迫交互**：
  1. 攻击者通过合法电子签章服务 PandaDoc 发送一封看似来自正规发件人的文档共享邮件，发信域名完整通过 SPF、DKIM 与 DMARC 三项发信认证检查，以此绕过基于发信人信誉的传统邮件网关拦截。
  2. 邮件主体包含指向托管于 PandaDoc 的诱饵文档按钮（`OPEN THE DOCUMENT`），同时在邮件正文中预先植入一条替代访问指令：称若无法正常查看文档，请将下方附带的 Dropbox 链接复制并粘贴至浏览器中打开。
* **真实诱骗原话 / 界面文案**：

> **【PandaDoc 钓鱼通知邮件界面文案（取自报告实景截图）】**
> * `"sent you a document via PandaDoc"`（通过 PandaDoc 向您发送了一份文档）
> * `"If you can't see the documents, kindly copy and paste the link below into your browser to access it."`（如果您无法查看这些文档，请将下方链接复制并粘贴到您的浏览器中访问。）
> * `"OPEN THE DOCUMENT"`（打开文档）

![阶段 1 实景（报告原图）：通过 SPF/DKIM/DMARC 校验的 PandaDoc 文档通知邮件，内含备用 Dropbox 链接与复制提示](../../assets/report_screenshots/p2_cred/abnormal-ai-0295311904_b668cc1f.png)

#### 阶段 2：空白/失效诱饵文档配合社工引导手工切换至 Dropbox 链接

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的 `OPEN THE DOCUMENT` 后，进入 PandaDoc 托管页面，但看到的是一份故意设置为空白或无法正常渲染/操作的诱饵文档（`1 of 1 document`）。
  2. 攻击者利用“正当文档加载异常”制造心理铺垫与信任感，顺势引导受害者依照邮件内的备用指引，主动将目光转向并在浏览器中手动打开预先埋设的 Dropbox 链接，从而将攻击链路从受信任的签章平台切换至下一跳。
* **真实诱骗原话 / 界面文案**：

> **【PandaDoc 预览页标识（取自报告实景截图）】**
> * `"1 of 1 document"`（共 1 份文档中的第 1 份，预览区呈空白状态）
>
> **【原文转述话术】**
> * 攻击者向目标提供文档渲染异常时的处理说明，诱导目标手工复制并打开备用 Dropbox 链接以查看文件（原文叙述：`"instructions for what to do if the document doesn’t render properly"` / `"Targets are instructed to copy and paste a secondary Dropbox link."`）。

#### 阶段 3：Dropbox 中转跳转与 Cloudflare Turnstile 人机验证屏障

* **行为序列与强迫交互**：
  1. 受害者访问 Dropbox 链接（`https://www.dropbox.com/scl/fi/...`）后，页面借 Dropbox 合法服务信誉消除疑心，随后通过多级重定向将受害者导向 Cloudflare Turnstile 人机校验界面。
  2. Cloudflare Turnstile 通过要求用户勾选“验证您是真人”拦截自动化安全爬虫与静态 URL 扫描器，限制安全产品对后续落地的真实钓鱼页面进行自动化链路分析。
* **真实诱骗原话 / 界面文案**：

> **【Cloudflare Turnstile 人机验证界面文案（取自报告实景截图）】**
> * `"Verify you are human"`（验证您是真人）
> * `"Ensuring your connection is secure by checking your browser."`（正在检查您的浏览器以确保连接安全。）

#### 阶段 4：重定向至高仿 Microsoft 登录页窃取企业邮箱凭据

* **行为序列与强迫交互**：
  1. 受害者在浏览器完成 Cloudflare Turnstile 验证后，页面自动重定向至高仿微软（Microsoft）品牌的钓鱼登录页面。
  2. 钓鱼登录窗在界面布局、Logo 与交互提示上高度模仿微软官方登录流程，诱导受害者输入其电子邮箱、手机号或 Skype 账号，点击 `Next` 后继续提交密码，完成 Microsoft 凭据收割。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Microsoft 钓鱼登录框文案（取自报告实景截图）】**
> * `"Sign in"`（登录）
> * `"Email, phone, or Skype"`（电子邮件、电话或 Skype）
> * `"No account? Create one!"`（没有账户？创建一个！）
> * `"Can't access your account?"`（无法访问你的账户？）
> * `"Next"`（下一步）
> * `"Sign-in options"`（登录选项）

![阶段 3-4 实景（报告原图）：Dropbox 链接跳转 Cloudflare Turnstile 人机验证后，重定向至高仿 Microsoft 凭据钓鱼登录页](../../assets/report_screenshots/p2_cred/abnormal-ai-0295311904_cc6ad33d.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Threat Actors Leverage PandaDoc and Dropbox to Deliver Decoy File and Phish for Microsoft Credentials - Abnormal AI](https://abnormal.ai/threat-intelligence/digest/pandadoc-dropbox-decoy-phishing-microsoft-credentials)
