# [事件] 滥用Canva与Figma共享协作邀请诱导登录高仿微软SSO门户

* **攻击类型**：密码框诱导（Credential Phishing）——滥用合法在线设计与图表协作平台（Canva、Figma、Lucidchart、Whimsical）托管共享文档并发送邀请通知以绕过邮件网关，叠加 Cloudflare Turnstile 人机校验屏蔽安全爬虫，最终导向高仿 Microsoft / Outlook 登录门户窃取企业单点登录（SSO）凭据
* **活跃时间与地区**：2025 年 1 月（Canva 实景邮件时间戳为 2025 年 1 月 17 日）至 2025 年 3 月（Abnormal Security 披露）；波及全球企业用户，其中部分案例明确针对建筑总包业务往来方、法律从业人员（冒充律师事务所）及病虫害防治等行业供应商（原始报告未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **被滥用合法协作与防护平台**：Canva（`canva.com/design/...`）、Figma、Lucidchart、Whimsical、Cloudflare Turnstile（机器人检测跳转门控）
  * **仿冒目标界面**：Microsoft / Microsoft Outlook 官方登录门户（`Microsoft sign-in portal`）
  * **投递载体**：被控合法供应商邮箱账号及合法平台内置共享通知邮件（无恶意附件或本地安装包，原始报告未披露具体钓鱼落地域名与哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以项目协作、机密文档或询价单（RFP）名义投递合法平台共享链接

* **行为序列与强迫交互**：
  1. **案例一（Canva 工程项目诱饵，2025 年 1 月 17 日）**：攻击者冒充某总承包公司的商务顾问，向目标发送主题为 `"New Project PRJ165044765"` 的邮件，邮件正文附带企业保密免责声明以营造商务真实感，并放置指向真实 `canva.com` 域名的蓝色 `"VIEW PROJECT [canva.com]"` 按钮，诱导收件人点击下载所谓的 PDF 项目文档。
  2. **案例二（Whimsical 转 Lucidchart 法律机密文档诱饵）**：攻击者首先入侵某合作供应商的真实邮箱账号（从而通过域名认证检查与传统邮件网关），针对法律从业人员冒充律师事务所发送声称包含 `"confidential documents"` 的 **Whimsical** 共享文档通知；当收件人无法访问并主动联系询问替代打开方式时，攻击者顺势切换至 **Lucidchart** 重发声称“已加密保护”的文档链接，进一步打消受害者疑虑。
  3. **案例三（Figma 询价单 RFP 诱饵）**：同一时期，攻击者利用另一个被控账号冒充虫害防治公司发出商业询价单（RFP）请求邮件，正文中嵌入两个指向真实 **Figma** 共享文件的链接。由于恶意落地页链接被隐藏在协作文档内部而非邮件正文中，依赖邮件正文内联 URL 扫描与发件域名信誉检查的传统安全邮件网关（SEG）均未能拦截。
* **真实诱骗原话 / 界面文案**：

> **【Canva 钓鱼邮件正文文案（2025-01-17 实景截图）】**
> * `"New Project PRJ165044765"`（邮件主题：新项目 PRJ165044765）
> * `"Project PRJ165044765"`（正文标题）
> * `"Click below to download the PDF project."`（点击下方以下载 PDF 项目文件。）
> * `"VIEW PROJECT [canva.com]"`（蓝色横幅按钮：查看项目 [canva.com]）
> * `"Trouble viewing order? Copy/paste the URL below into your browser:"`（无法查看订单？请复制/粘贴下方 URL 至浏览器中打开：）
> * `"Disclaimer: The information contained in this communication from the sender is confidential. It is intended solely for use by the recipient and others authorized to receive it. If you are not the recipient, you are hereby notified that any disclosure, copying, distribution or taking action in relation of the contents of this information is strictly prohibited and may be unlawful."`（免责声明：本通信包含发件人的机密信息，仅供收件人及授权人员使用……）
>
> **【原文转述话术（Lucidchart / Whimsical 与 Figma 案例）】**
> * 冒充律所通过被控供应商账号分发所谓的“机密文件”（`"confidential documents"`），并在切换 Lucidchart 时声称文档为安全起见已加密（`"claimed was encrypted for security"`）；Figma 案例则冒充虫害防治公司发送商业询价单（RFP）共享通知。

![阶段 1 实景（报告原图）：2025 年 1 月 17 日投递的 Canva 诱饵邮件截图，以 New Project PRJ165044765 及下载 PDF 项目文档为由诱导点击 VIEW PROJECT [canva.com]](../../assets/report_screenshots/p2_cred/abnormal-ai-b649a344da_b2ec1b4c.png)

#### 阶段 2：在真实 Canva / Figma / Lucidchart 页面内展示仿冒文件通知页并诱导外跳

* **行为序列与强迫交互**：
  1. **Canva 托管页**：受害者点击邮件内的 `"VIEW PROJECT"` 后，浏览器直接打开合法的 `canva.com/design/...` 共享项目页面，页面内部伪造成 SFTP 文件传输提示界面，列出文件名 `Project PRJ165044765.pdf`、时间戳 `1/17/2025 9:30:24 AM`、大小 `52KB` 与参考编号 `882739559`，并在最下方放置 `"VIEW COMPLETE DOCUMENT"` 超链接。
  2. **Lucidchart 与 Figma 托管页**：点击对应邮件链接后，受害者同样先进入真实的 Lucidchart 或 Figma 共享页面——其中 Lucidchart 页面展示访问共享加密文档的操作指引，Figma 页面则伪装成 RFP 待阅通知页面，均在页面内部隐藏指向外部钓鱼链路的按钮。
* **真实诱骗原话 / 界面文案**：

> **【Canva 共享文档内部伪装界面文案（2025-01-17 实景截图）】**
> * `"1 New File Available"`（有 1 个新文件可用）
> * `"/Document-Site_File-SFTP-US-C/FromPDF"`（伪造存储路径）
> * `"File Name Date and Time Size Reference"`（表头：文件名、日期与时间、大小、参考号）
> * `"Project PRJ165044765.pdf"`
> * `"1/17/2025 9:30:24 AM 52KB 882739559"`
> * `"VIEW COMPLETE DOCUMENT"`（查看完整文档——外跳超链接）

![阶段 2 实景（报告原图）：真实 canva.com/design/ 域名下展示的仿冒 SFTP 文件列表页，以 Project PRJ165044765.pdf（52KB）诱导点击 VIEW COMPLETE DOCUMENT 外跳](../../assets/report_screenshots/p2_cred/abnormal-ai-b649a344da_213addaa.png)

#### 阶段 3：Cloudflare Turnstile 人机验证门控拦截自动化 URL 扫描

* **行为序列与强迫交互**：
  1. 在 Canva、Lucidchart 与 Figma 三个案例中，当受害者点击共享页面内部的外跳链接（如 `"VIEW COMPLETE DOCUMENT"`）时，均不会直接进入目标登录页，而是先被重定向至 **Cloudflare Turnstile**（无传统图形验证码的机器人检测验证页）。
  2. 该门控机制有效阻止安全邮件网关与自动化 URL 爬虫追踪并分析最终钓鱼页面，仅放行完成人机核验的真实人类浏览器会话。
* **真实诱骗原话 / 界面文案**：原文未披露 Turnstile 验证页面的逐字自定义文案。

#### 阶段 4：重定向至高仿 Microsoft 登录门户窃取企业 SSO 凭据

* **行为序列与强迫交互**：
  1. 通过 Cloudflare Turnstile 检测后，浏览器先展示 Microsoft Outlook 标识（Canva 案例），随后将受害者重定向至外部托管的高仿 **Microsoft 登录门户**（Lucidchart 与 Figma 案例同样经 Turnstile 跳转至仿冒微软登录框）。
  2. 受害者在“急需审阅合同提案、机密律所文件或项目图纸”的紧迫心理驱使下，误以为查看上述共享文档需验证企业微软账号身份，从而在假登录框中提交账号密码；所有输入信息随即被实时回传给攻击者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段假冒 Microsoft 登录框内的逐字界面台词（页面整体仿冒 Microsoft / Microsoft Outlook 官方登录门户样式）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inside the New Wave of Phishing Attacks Exploiting Trusted Design and Diagramming Tools - Abnormal Security](https://abnormal.ai/blog/phishing-attacks-using-design-diagramming-tools)
