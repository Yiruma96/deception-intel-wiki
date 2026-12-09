# [事件] Rockstar 2FA（Storm-1575）OneDrive快捷方式与汽车诱饵AiTM套件

* **攻击类型**：密码框诱导（PaaS 化 AiTM 中间人凭证与 2FA 会话 Cookie 窃取、可信云服务 FUD 跳板链接、Cloudflare Turnstile 人机过滤与前端 AES-CBC 解密动态分流）
* **活跃时间与地区**：2023 年底—2025 年（前身 DadSec 始于 2023 年 5 月，2023 年底迭代为 Phoenix 后演进为 Rockstar 2FA；2024 年 8 月起邮件钓鱼活动大幅激增并持续活跃至 2024 年 11 月及 2025 年） · 全球跨行业 Microsoft 365（O365）用户（非单一行业定向，广泛波及多地区多行业）
  * 自 2024 年 5 月起在 `urlscan.io` 录得**逾 5,000 次**关联“汽车主题”诱饵页面命中、**逾 3,700 次**关联 Cloudflare Turnstile 前置拦截页命中（`https?://{URLDOMAIN}/{RANDOM_4-5_LETTERS}/`）。
  * 官方 Telegram 推广频道截至 2024 年 8 月拥有**逾 1,500 名订阅者**；PaaS 服务低至 **US\$200 / 两周**（API 续费 US\$180 / 两周），并提供包月与一次性订阅方案。
* **涉事软件与样本**：
  * **威胁组织与 PaaS 套件**：**Rockstar 2FA**（微软追踪代号 **Storm-1575**，系 **DadSec / Phoenix** 钓鱼套件升级版，通过 ICQ、Telegram 与 Mail.ru 营销并集成 Telegram Bot 实时通知与 Web 管理后台）。
  * **滥用可信云服务与开放重定向跳板**：Microsoft OneDrive（`https://[TenantName]-my.sharepoint.com/personal/[UserPrincipalName]` 托管 `.url` 快捷方式）、OneNote（`1drv[.]ms`）、Dynamics 365 Customer Voice（`customervoice[.]microsoft[.]com`、`emea[.]dcv[.]ms`）、Atlassian Confluence（`[redacted][.]atlassian[.]net/wiki/external/...`）、Google Docs Viewer（`docs[.]google[.]com/viewerng/viewer?url=...`）、LiveAgent（`[redacted][.]ladesk[.]com`）、DocSend、Cloudflare Workers / Pages（`tekot88473[.]workers[.]dev`、`rainblessings[.]pages[.]dev`、`docsecureatt-docdrive-filedoc[.]pages[.]dev`）、Cloudflare R2（`pub-fe581134d7ae4857a97443270a27e0fa.r2[.]dev/0nedrive.html`）、AWS S3（`callcenter838685d0747612ac193e85fcb5ae45287b09e8a0mailvoice.s3.us-east-2.amazonaws[.]com`）、Bing 重定向（`r[.]g[.]bing[.]com`）、SendGrid、Glitch、Trustpilot 跳转链等。
  * **落地页与 AiTM 服务器代表域名**：`bluntchiefei[.]za[.]com/XTCfX/`、`botolaasprop[.]sa[.]com/N26Vu/`、`synthchromal[.]ru/Vc51/`、`apexaurora[.]ru/SDoHg/`、`swiftsparkmon[.]ru/F4CQo/`、`googlesecurityforums[.]moscow`、`entertainmentcircuitss[.]ru`、`fruechtebox-expresszsnu[.]ru`、`recambioselecue[.]ru`、`entertaingadgetop[.]ru`、`ponnet[.]msk[.]su`、`mieten[.]com[.]ru`、`albumilustrado[.]msk[.]ru`、`cotsworld[.]com[.]ru`、`txjudge-mentsol[.]com[.]pl`、`lifestreamtechho[.]ru`、`payment-confirmation-to-your-bank-account-s-dabringhaus-licatec.packinqsystems[.]de`。
  * **关联本地 Web 实样**：SVG 走私与 Google DoubleClick 开放重定向载荷（原始交付文件名 `ACHStub_XNZSCHPTIF.svg`，`2,293` 字节），SHA-256 `25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad`；本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-DoubleClick-Phish_25657c170ef4_25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-DoubleClick-Phish_25657c170ef416de.svg`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：可信云文档与合法服务跳板投递（FUD 链接、Quishing 与失陷账号）

* **行为序列与强迫交互**：
  1. **失陷账号与邮件营销平台发信**：攻击者利用被劫持的合法企业/个人邮箱（例如劫持教师邮箱向其通讯录发送付款核验钓鱼邮件）或滥用 SendGrid 等合法邮件营销服务投递钓鱼邮件，借发件人信誉绕过传统邮件网关。邮件主题涵盖七大高频社工模板：文档与文件共享通知、电子签名平台消息、HR 与薪资通知、MFA 异常诱饵、IT 部门密码过期告警、语音邮件通知、付款确认。
  2. **多平台“完全不可检测（FUD）”链接跳转矩阵**：为绕过仅审查首跳 URL 的安全检测，Rockstar 2FA 管理后台内置的 URL 与附件生成器批量滥用可信云平台承载中转页面：
     * **Microsoft OneDrive `.url` 快捷方式**：邮件伪装 ShareFile 项目提案通知，首跳链接指向合法企业域 `https://[TenantName]-my.sharepoint.com/personal/[UserPrincipalName]`，打开后引导受害者点击 OneDrive 目录中名为 `ACCESS PROPOSAL HERE.url` 的互联网快捷方式文件，点击后自动在新标签页无缝跳转至钓鱼落地页并隐藏真实目标域；
     * **Microsoft OneNote 纯图避检**：以“Complete review of contract.”为主题，将邮件正文全部渲染在一张图片内以规避文本关键词检测，整图超链接至 `1drv[.]ms` 托管的 OneNote 页面“Complete Document for Review”，页面展示 Adobe PDF 图标与跳转超链接；
     * **Dynamics 365 Customer Voice & Atlassian Confluence**：利用 `customervoice[.]microsoft[.]com`（或 `emea[.]dcv[.]ms`）及 Confluence 企业协作维基页面作为中间跳板——其中一例仿冒 Microsoft Excel 共享通知以斯洛伐克语 `"STIAHNUT’ DOKUMENT"` 诱导点击跳转 Confluence 页面，再由维基页引导至仿冒 Office 365 登录页；
     * **Google Docs Viewer & LiveAgent**：借助 `https://docs.google.com/viewerng/viewer?url=[外部URL]` 在线加载含恶意链接的外链 PDF；或借失陷账号将受害者引向 LiveAgent 客服帮助台域 `[redacted][.]ladesk[.]com` 跳转钓鱼页。
  3. **二维码钓鱼（Quishing）与超长旧邮件拼接稀释**：在伪造 DocuSign 电子签名的邮件中，正文留空仅附带高仿 DocuSign 界面的 PDF 附件，诱导用户使用手机摄像头扫描 PDF 中的二维码完成签署（绕过邮件链接扫描）；另将此前窃取的无关历史邮件往来（如英语 IT 密码过期正文后拼接法语无关长讨论）塞入邮件尾部膨胀体积，并以随机 HTML 注释、隐藏元素及字符串数组拆分混淆 HTML 源码。
* **真实诱骗原话 / 界面文案**：

> **【OneDrive / OneNote / Confluence 诱饵文件名与界面文案】**
> * OneDrive 快捷方式文件名：`"ACCESS PROPOSAL HERE.url"`（“在此访问提案.url”）
> * OneNote 邮件主题与落地页标题：`"Complete review of contract."`（“完成合同审阅。”）、`"Complete Document for Review"`（“待审阅的完整文档”）
> * 仿 Microsoft Excel 通知按钮（斯洛伐克语）：`"STIAHNUT’ DOKUMENT"`（“下载文档”）
>
> **【原文转述话术】**
> * 伪造 DocuSign 的 PDF 附件内含二维码并附带操作指引，敦促收件人使用智能手机摄像头扫描二维码以对文档进行电子签名；另有假冒 IT 密码过期告警（英文正文）与付款确认通知等主题。

#### 阶段 2：Cloudflare Turnstile 反爬过滤与前端 AES-CBC 动态解密分流

* **行为序列与强迫交互**：
  1. **Cloudflare Turnstile 前置人机挑战**：受害者经由上述跳板进入落地页（典型路径格式为 `https?://{URLDOMAIN}/{RANDOM_4-5_LETTERS}/`）后，页面首先弹出 **Cloudflare Turnstile** 人机验证组件以阻断自动化安全爬虫与沙箱抓取（2024 年 5 月起此类页面在 `urlscan.io` 累计命中逾 3,700 次）。
  2. **前端 AES-CBC 解密 AiTM 域并请求服务端决策**：用户通过 Turnstile 验证后，落地页内嵌 JavaScript 执行第一函数解密硬编码密文（JSON 结构含 `a`：AES-CBC 密文、`b`：PBKDF2 盐、`c`：IV、`d`：PBKDF2 口令），还原出真实的 AiTM 中继服务器域名，随即调用第二函数向该 AiTM 服务器发起 AJAX POST 请求获取后续页面 HTML（服务端响应同样为加密 JSON）。
  3. **IP 校验与“汽车主题”诱饵页动态分流**：AiTM 服务器对访问者来源 IP 及环境进行校验——若判定为安全扫描器、研究沙箱或非目标区域流量，则返回与钓鱼毫无关联的**汽车主题诱饵网页（car-themed webpage）**或静态占位页（该特征自 2024 年 5 月起在 `urlscan.io` 命中逾 5,000 次）；仅当判定为真实目标受害者时，前端 JS 才解密渲染高仿登录页 HTML。
  4. **关联本地 Web 走私与白域跳板对照（实样 `25657c17`）**：在同赛道的离线附件走私链路中，攻击者亦常投递内嵌 `application/ecmascript` 的 `.svg` 文件（实样 `25657c17` 仅 2,293 字节，首尾填充英文散文 XML 注释稀释特征），打开后经由自定义仿射十六进制解码守卫激活隐藏 `<a target="_blank">` 锚点，并通过合法 Google DoubleClick 广告点击追踪域 `adclick[.]g[.]doubleclick[.]net/pcs/click?...&adurl=` 将目标企业邮箱（如 `#Xjessica[.]mason@puffer[.]com`）无缝透传至凭据收割页。
* **真实诱骗原话 / 界面文案**：原文未披露 Turnstile 验证框及汽车诱饵页之外的额外诱骗文本（汽车诱饵页系面向安全扫描器的正常汽车主题屏蔽页面）。

![阶段 2 实景（本机实拍）：同序列 Web 脱机文档附件前置跳板（Secure Document Viewer 虚线卡片与蓝色查看按钮）实测界面参照](../../assets/samples/web/a7184bef3952_offline_browser.png)

#### 阶段 3：零字号混淆高仿 Microsoft 365 密码框与 MFA 交互

* **行为序列与强迫交互**：
  1. **高仿 O365 登录页渲染与零字号防检测混淆**：对于通过服务端校验的真实目标浏览器，解密后的 HTML 在当前页面直接渲染高度仿真的 Microsoft 365（O365）登录界面；源码层采用语法混淆与**近乎零字号（font size of nearly zero）的隐藏字符插入**（如在 `"Sign-in"` 字符串内部嵌入极小不可见混淆词），使视觉呈现与微软原版完全一致的同时破坏基于 DOM 文本关键词的静态/动态检测规则。
  2. **多因子认证（MFA）状态同步探测**：受害者在仿冒登录框输入企业邮箱与密码后，页面即刻将数据 POST 至 AiTM 中继服务器；根据目标账号实际配置的 MFA 方式，前端在 JSON 数据字段 `service` 中通过字母 `'a'` 至 `'e'` 标识并拉起对应的伪造 MFA 验证输入或推送等待界面，引导受害者完成动态口令、短信验证码或认证器批准交互。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Microsoft 365 登录页核心提示】**
> * 登录主标识：`"Sign-in"`（源码内混插近零字号隐藏混淆词）

![阶段 3 实景（本机实拍）：同序列 Web 预填企业邮箱与加密文档口令验证模态框（Enter password / Download）实测界面参照](../../assets/samples/web/8f04100e8545_offline_browser.png)

#### 阶段 4：AiTM 实时中继窃取 2FA 会话 Cookie 与 Telegram Bot 分发收割

* **行为序列与强迫交互**：
  1. **实时会话令牌（Session Cookie）接管**：AiTM 服务器在后台充当反向代理，将捕获的受害者账号、密码及 MFA 响应实时转发给微软真实认证接口，在受害者完成二次验证的同时直接截获有效的已认证 **2FA 会话 Cookie**，彻底绕过 MFA 防护。
  2. **Telegram Bot 实时回传与后台运营**：被盗凭据与有效 2FA Cookie 自动推送至攻击者绑定的 **Telegram Bot**，并在 Rockstar 2FA 管理后台仪表盘（实时统计已拦截 Bot 数、总访问量、有效/无效账号数）汇总；攻击者随后利用有效会话 Cookie 直接登录目标企业邮箱或 Microsoft 365 租户，进而实施商业电子邮件诈骗（BEC）、内部二次钓鱼扩散或敏感数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的话术。

---

### 真实样本静态逆向与代码对抗特征

1. **Rockstar 2FA 前端 AES-CBC 解密与 MFA 路由逻辑（Trustwave 逆向披露）**：
   * 落地页通过 Cloudflare Turnstile 后，嵌入式 JavaScript 利用 PBKDF2 与 AES-CBC 解密载荷：JSON 字段约定 `a` 为 AES-CBC 密文、`b` 为 PBKDF2 盐值（salt）、`c` 为 AES 初始向量（IV）、`d` 为派生口令（passphrase），解密出硬编码 AiTM 服务器域名后通过 AJAX POST 拉取二阶段钓鱼页或汽车主题诱饵页。
   * 凭据提交接口的 POST JSON 使用键名 `service` 并以单字母 `'a'`–`'e'` 编码区分受害者触发的 MFA 验证类型；HTML 源码对 `"Sign-in"` 等高敏登录词采用“近零字号不可见字符插入”的语法混淆。

2. **关联本地 Web SVG 实样（SHA-256 `25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad`）实测字节特征**：
   * 全明文 2,293 字节 SVG/XML（文件头 `<?xml version="1.0" encoding="UTF-8"?>`），首尾填充无关英文散文 XML 注释（`<!-- He composed a beautiful painting in the woods. . -->` 与 `<!-- A writer created a beautiful painting in the desert. -->`）稀释哈希与词袋聚类。
   * 通过 `<![CDATA[ ... ]]>` 包裹 `<script type="application/ecmascript">`，内置解码函数 `yoluqo()` 对字符串 `seyuvo` 执行反转、正则剔除 `[xqzmv]`、按 `-` 分割并做仿射变换 `(parseInt(hex, 16) - 7) / 3`，实测解码为构建测试桩 `http://localhost/kratos/panel-test` 作为非空守卫（`if (qoruza)`）；文件本体不含 `<input type="password">`，而是将 `window.location.href` 与隐藏锚点 `<a id="xicebi" target="_blank">`（执行时置为 `style.display = "block"`）指向合法广告域开放重定向链 `https://adclick.g.doubleclick.net/pcs/click?...&adurl=https://0z1.irtickli.com/oVeNZAkenTon/#Xjessica.mason@puffer.com`，以 URL Fragment 携带目标受害者邮箱进入下一阶段钓鱼落地页：
   ```javascript
   function yoluqo(str) {
     let riqufo = str.split("").reverse().join("");
     let wijuro = riqufo.replace(/[xqzmv]/g, "");
     let wakili = wijuro.split("-").map(hex => String.fromCharCode((parseInt(hex, 16) - 7) / 3)).join("");
     return wakili;
   }
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rockstar 2FA: A Driving Force in Phishing-as-a-Service (PaaS) - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/rockstar-2fa-a-driving-force-in-phishing-as-a-service-paas)
  * [Rockstar 2FA Noteworthy Email Campaigns - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/rockstar-2fa-phishing-as-a-service-paas-noteworthy-email-campaigns)
* **真实下载样本**：
  * Web SVG 走私与 DoubleClick 开放重定向实样：SHA-256 `25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad` · 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Kratos-SVG-DoubleClick-Phish_25657c170ef4_25657c170ef416de6eeb41082ada598435d18c790ebbdadcf7321d818bdb07ad.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Kratos-SVG-DoubleClick-Phish_25657c170ef416de.svg`
