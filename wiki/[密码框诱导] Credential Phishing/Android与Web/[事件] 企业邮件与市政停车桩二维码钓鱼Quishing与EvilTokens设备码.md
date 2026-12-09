# [事件] 企业邮件与市政停车桩二维码钓鱼Quishing与EvilTokens设备码

* **攻击类型**：密码框诱导（跨端二维码钓鱼 Quishing / 物理贴纸覆贴 + 开放重定向与 Cloudflare Turnstile 反爬门禁 + AiTM 反向代理与 OAuth 设备码授权劫持）
* **活跃时间与地区**：2023 年 8 月 – 2026 年 9 月（`Tycoon 2FA` 自 2023 年 8 月起活跃并在 2024 年 2 月迭代新版；Unit 42 自 2024 年底追踪欧美跨行业 Quishing；Proofpoint 于 2025 年 9–12 月追踪多起设备码钓鱼战役；`EvilTokens` 于 2026 年 2 月出现、4 月大规模部署短生命周期轮询节点、9 月被微软披露与阻断；FTC 于 2026 年 9 月发布市政停车二维码警示）· 全球范围（重点波及美国、加拿大、英国、澳大利亚、印度、法国及欧洲多国；覆盖批发分销、建筑、金融服务、房地产、医疗、汽车、教育、能源与政府智库）· `EvilTokens` 攻陷全球超 10,000 家组织的 12,000 余个邮箱；Sekoia 追踪到 `Tycoon 2FA` 超 1,200 个钓鱼域名，其关联比特币地址自 2023 年 8 月起记录约 700 笔入账、总额超 25 万美元（含 530+ 笔高于 120 美元套餐价的交易）
* **涉事软件与样本**：
  * **核心钓鱼套件与团伙**：`Tycoon 2FA`（运营者 `Tycoon Group` / `SaaadFridi` / `Mr_XaaD` / `Saad Tycoon Group`，Telegram `t.me/tycoon_2fa_Link`，网站 `tycoongroup[.]ws`）、`Dadsec OTT`、`EvilProxy`、`Caffeine`、`NakedPages`、`EvilTokens`（`Storm-2992`，Telegram 售卖初装费 $1,500 + 月费 $500，含 44 套主题模板）、`SquarePhish` / `SquarePhish2`、`Graphish`、金融钓鱼团伙 `TA2723`、疑似俄方背景团伙 `UNK_AcademicFlare`、工资卡劫持团伙 `Storm-2755`
  * **恶意域名、中继与钱包 IOC**：`i9152.cisele0[.]com`、`7374.ginvet9[.]com`、`codecrafterspro[.]com`、`codecrafters[.]su`、`devcraftingsolutions[.]com`、`docuusign[.]statementquo[.]com`、`ebjv[.]com[.]au`、`gracious-tranquility-production[.]up[.]railway[.]app`、`onedrive[.]gov-zm[.]workers[.]dev`、`virtoshare.com`、`sharefile.progressivesharepoint.top`、`portal.msprogresssharefile.cloud`、`bluegraintours[.]com`（Storm-2755）；滥用 `.vercel.app`、`.workers.dev`、AWS Lambda、Azure `z13.web.core.windows.net`、S3；比特币收款地址 `19NReVFKJsYYCCFLq1uNKYrUqQE2bB4Jwx`
  * **恶意 PDF 样本 SHA-256（Unit 42 披露 32 个，节选）**：`b6130b45131035bec8d9b0304e934f2db0ee092ccaa709c3c2e8dd93770527bb`、`e2cdd7eb0ea24c22d1e3dfea557a5a47dfdcd7c6b00b05bd5d099e0c8633ac25`、`fa38f31ed09774cfd2627bff376c27c44611b842b96f3215b0a491805d525a40`、`0209e93d568da3cd33f7af9e8733dd6eb56b3957b19622126f5115f36c2433dd`、`6963820a6dadba2779a4b3999c5fde88faf8cf2dfa55d032b307217d9a80b77c`、`bc5e4ad38e324d742af28a2302bc6f59ec5f603f69b72bec7149b2cfbb50d980`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨端视觉逃逸与物理覆贴引流

* **行为序列与强迫交互**：
  1. **企业邮件 Quishing 跨端绕过（Unit 42 / Sekoia / Proofpoint）**：攻击者将钓鱼 URL 编码进邮件正文图片或 PDF 附件二维码中，伪装成 `DocuSign`、`Adobe Acrobat Sign` 电子签章文件、薪酬福利更新或密码过期告警，诱导员工使用未受企业 EDR 与邮件安全网关监控的**个人智能手机**扫码访问，直接避开桌面端 URL 过滤与文本扫描。
  2. **长期社交铺垫与高危主题投递（EvilTokens / TA2723 / UNK_AcademicFlare）**：`EvilTokens` 提供 44 套主题模板并集成 AI 助手生成贴合目标岗位的工程投标书、合作协议、语音信箱/eFax、薪酬福利及密码过期通知；`TA2723` 于 2025 年 10 月发起主题为 `"[organization name] OCTOBER_SALARY_AMENDED"` 的共享文档钓鱼；`UNK_AcademicFlare` 自 2025 年 9 月起先用被盗政府/军方邮箱与美欧智库及高校学者进行无害寒暄建立信任，随后以分享会议/采访问题清单为由发送恶意 OneDrive 仿冒链接（`onedrive[.]gov-zm[.]workers[.]dev`）。
  3. **线下物理二维码覆贴（U.S. FTC 2026-09 警示）**：诈骗分子在路边市政停车计费表等公共支付点上直接粘贴伪造二维码贴纸覆盖原厂合法收款码，诱导车主扫码进入欺诈站点。
* **真实诱骗原话 / 界面文案**：

> **【薪酬福利与密码过期主题邮件文案（Proofpoint / EvilTokens）】**
> * `"Salary Bonus + Employer Benefits Reports 25"`（2025 年薪资奖金与雇主福利报告）
> * `"[organization name] OCTOBER_SALARY_AMENDED RefID:6962_yslFRVQnQ"`（[机构名称] 十月薪资修订）
> * `"Action Required: Password Expiration"`（需要操作：密码即将过期）
>
> **【仿冒电子签章与薪酬 PDF 附件文案（Unit 42）】**
> * 仿冒 Adobe Acrobat Sign：`"All parties finished"` / `"QUOTE AGREEMENT"`（各方已完成 / 报价协议），附二维码及使用手机扫码审阅待批准报价的提示。
> * 仿冒薪酬通知：`"...and Payroll Update for 2025"`（2025 年薪酬更新），祝贺工作表现并提及加薪，要求扫码选择对应响应框。

#### 阶段 2：开放重定向隐匿、Cloudflare Turnstile 门禁与邮箱预填

* **行为序列与强迫交互**：
  1. **多层合法重定向与无服务器中继（Unit 42 / EvilTokens / Proofpoint）**：由于手机扫码界面通常仅预览入口域名，攻击者滥用合法站点开放重定向（如 Google 重定向链接内混入随机干扰文本及受害者邮箱 `{user_email}`）或托管于 `.vercel.app`、`.workers.dev`、AWS Lambda、Azure Blob 的跳板节点掩盖最终钓鱼域名。
  2. **人机验证门禁拦截扫描器（Tycoon 2FA / Unit 42 / EvilTokens）**：跳转落地前强制经过自定义 Cloudflare Turnstile 校验页；未通过校验的安全爬虫或数据中心/Tor 流量将被重定向至正常登录页或 Google 404 错误页，仅放行真实用户浏览器。
  3. **URL 传参自动预填与账号校验（Tycoon 2FA / Unit 42）**：链接常以明文或 Base64 携带受害者邮箱（如 `/X<base64(email)>`），进入仿冒 SharePoint 或 Microsoft 365 登录页时已自动预填员工邮箱并加载企业品牌 Logo；同时对随意输入的虚假测试用户名返回精准错误拒绝，提升逼真度并实施定向筛选。
* **真实诱骗原话 / 界面文案**：

> **【Tycoon 2FA 与 Unit 42 钓鱼页伪装安全检查提示】**
> * `"this page is running browser checks to ensure your security"`（本页面正在运行浏览器检查以确保您的安全——Tycoon 2FA 2024 新版固定特征文案；旧版与 Dadsec OTT 为 `"While we are checking your browser..."`）
> * `"Success! Running browser security checks for your protection."`（成功！正在运行浏览器安全检查以保护您的安全。）
>
> **【仿冒 Microsoft 365 拒绝任意账号的报错文案（Unit 42）】**
> * `"We couldn't find an account with that username. Try another account."`（我们找不到使用该用户名的账户，请尝试其他账户。）

#### 阶段 3：端内强迫交互（AiTM 实时中继 vs. 动态 OAuth 设备码授权）

* **行为序列与强迫交互**：
  1. **路径 A — AiTM 反向代理实时中继（Tycoon 2FA / EvilProxy / Graphish）**：
     * 受害人在高仿 M365 页面输入密码后，后端商业代理实时转发至微软认证接口，并通过 WebSocket 动态下发多因素认证界面——支持微软 Authenticator 数字匹配推送、App/SMS 一次性验证码（OTP）以及电话语音核验。
     * 用户一旦在手机上批准数字匹配或输入 OTP，反向代理即刻截获完整会话 Cookie，并在最终阶段将页面重定向至 `login.microsoftonline[.]com/common/SAS/ProcessAuth` 或不存在的 WeTransfer 文档报错页（`wetransfer[.]com/invoicedocument`）以打消疑虑。
  2. **路径 B — 动态 OAuth 设备码授权劫持（EvilTokens / SquarePhish2 / TA2723 / UNK_AcademicFlare）**：
     * 受害人访问落地页（或在页面输入邮箱点击按钮）后，后台 Node.js 脚本实时向微软身份平台申请一个有效期 15 分钟的 8 位动态设备码（Device Code），并展示在弹窗中，常配合脚本自动将设备码写入剪贴板。
     * 页面提供 `"Copy Code"`、`"Continue"`、`"Continue with Microsoft"`、`"Access Document"` 或 `"Next"` 按钮，诱导用户跳转至**真实合法的微软官方页面** `https://microsoft.com/devicelogin`（或 `login.microsoftonline[.]com/common/oauth2/deviceauth`）粘贴该代码并确认授权。
     * 全程攻击者后台通过 `checkStatus()` 函数每 3–5 秒轮询 `/state` 端点（SquarePhish2 亦支持通过钓鱼服务自动向微软发起设备授权并轮询令牌）；一旦用户在官方页确认，攻击者会话即刻免密免 MFA 获得授权访问。
* **真实诱骗原话 / 界面文案**：

> **【Tycoon 2FA 诱导完成 Authenticator 数字匹配文案】**
> * `"Open your Authenticator app, and enter the number shown to sign in."`（打开您的 Authenticator 应用，输入显示的数字以登录。）
> * `"I can't use my Microsoft Authenticator app right now"`（我现在无法使用 Microsoft Authenticator 应用）
>
> **【EvilTokens / Proofpoint 设备码页面诱导授权文案】**
> * `"complete secure authentication"`（完成安全认证——将动态设备码伪装为 MFA 安全认证令牌）
> * 引导按钮文案：`"Copy Code"`（复制代码）、`"Continue with Microsoft"`（使用 Microsoft 继续）、`"Access Document"`（访问文档）、`"Next"`（下一步）

#### 阶段 4：令牌接管、邮箱隐匿、工资卡改绑与线下盗刷

* **行为序列与强迫交互**：
  1. **设备注册持久化与 AI 筛选高价值目标（EvilTokens / Storm-2992）**：窃取 OAuth 令牌后，攻击者最快在 10 分钟内为受害账号注册新设备以签发主刷新令牌（PRT）实现长期驻留；利用 EvilTokens 内置 AI 助手自动检索并筛选财务、高管、行政岗位账号，通过 Microsoft Graph API 绘制组织架构与权限图谱，定向导出电汇细节、待付发票与高管往来邮件，并创建时间延迟数小时的隐藏收件箱规则遮蔽痕迹。
  2. **向下游串联“薪酬海盗”改绑工资卡（Storm-2755）**：如微软 DART 披露，取得企业邮箱与 M365 会话控制权的团伙进一步设置规则将含 `"direct deposit"` 或 `"bank"` 的邮件移入会话历史隐藏，发信至 HR 询问直接存款变更（`"Question about direct deposit"`）或直接登录 `Workday` 篡改员工银行卡账户截留薪资。
  3. **线下停车假码盗刷（FTC）**：车主扫描被贴纸覆盖的市政停车桩假码后，在伪造缴费网页提交的银行卡与个人身份信息被直接窃取用于盗刷。
* **真实诱骗原话 / 界面文案**：

> **【下游关联案件冒充员工请求变更工资卡邮件主题（Storm-2755）】**
> * `"Question about direct deposit"`（关于直接存款发薪的问题）

---

### 真实样本静态逆向与代码对抗特征

* **Tycoon 2FA 新版（2024 年 2 月起）多阶段加载与反分析架构（Sekoia 逆向）**：
  * **早期版本特征**：使用特征文件名 `/myscr[0-9]{6}.js`、CSS 资源 `pages-godaddy.css` 与 `pages-okta.css`，以及 `/web6/assets/js/pages-head-top-web.min.js`、`/web6/assets/js/pages-head-web.min.js`、`/web6/assets/js/pages.min.js` 与 `/web6/info` 接口。
  * **新版隐藏与指纹收集机制**：
    * **Stage 1（Turnstile 门禁）**：先向中央 C2（如 `7374.ginvet9[.]com`）发起请求，返回 `"0"`（SHA-256 `5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9`）时才经 Base64+XOR 解密渲染 Cloudflare Turnstile 页面；通过后向钓鱼域 POST 提交 `pagelink`、`bltdip`（IP）、`bltdref`（来源 URL）、`bltdua`（User-Agent）及 `bltddata`，返回 `"success"` 后重载。
    * **Stage 2–4（邮箱提取与 WebSocket 信道）**：正则提取 URL 明文或 Base64 邮箱后拼接 `?r` / `?rr` 重定向至随机长路径；解码生成含 260+ 行 JS 的仿冒登录页，引入 `socket.io.min.js`（4.6.0）与 `jquery-3.6.0.min.js`，通过 `/web6socket/socket.io/?type=User&appnum=1&EIO=4&transport=websocket` 通道收发 `send_to_browser`（`enteremail` / `enterpassword` / `waitauth`）与 `response_from_browser`（含 `authappcode` 数字匹配码及跳转目标）帧。
    * **Stage 5–6（2FA 混淆脚本与收尾上报）**：动态加载经 `javascript-obfuscator` 处理的脚本（大量 `_0x` 十六进制变量与字符串拆分拼接）处理推送、App/SMS OTP 与电话验证；认证完成后查询 `urlo` 端点获取重定向地址，并调用 `httpbin[.]org` 回传受害者 IP 与 `pagelink`。
* **EvilTokens 动态设备码轮询逻辑（Microsoft 披露）**：
  * 落地页前端运行 `checkStatus()` 函数，通过 `setInterval` 每 3–5 秒向攻击者 `/state` 端点提交秘密会话标识轮询 `"pending"` 状态直至用户在官方页面完成 15 分钟窗口内的授权；服务端采用大规模短生命周期 Node.js 轮询节点与无服务器跳板配合。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Threat Intelligence: Unmasking EvilTokens — Getting to the Root of Device Code Phishing (2026-09-22)](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing)
  * [Microsoft Threat Intelligence: Q1 2026 Email Threat Landscape — QR Code Phishing Up 146% (2026-04-30)](https://www.microsoft.com/en-us/security/blog/2026/04/30/email-threat-landscape-q1-2026-trends-and-insights)
  * [Microsoft DART: Investigating Storm-2755 “Payroll Pirate” Attacks (2026-04-09)](https://www.microsoft.com/en-us/security/blog/2026/04/09/investigating-storm-2755-payroll-pirate-attacks-targeting-canadian-employees)
  * [Palo Alto Unit 42: Evolution of Sophisticated Phishing Tactics — The QR Code Phenomenon (2025-04-01)](https://unit42.paloaltonetworks.com/qr-code-phishing)
  * [Sekoia TDR: Tycoon 2FA AiTM Phishing Kit In-Depth Analysis (2024-03-25)](https://www.sekoia.com/blog/tycoon-2fa-an-in-depth-analysis-of-the-latest-version-of-the-aitm-phishing-kit)
  * [Proofpoint: Access Granted — Phishing with Device Code Authorization (SquarePhish2) (2025-12-18)](https://www.proofpoint.com/us/blog/threat-insight/access-granted-phishing-device-code-authorization-account-takeover)
  * [U.S. FTC Consumer Alert: See a QR Code Parked Somewhere? Don't Scan It Yet! (2026-09-03)](https://consumer.ftc.gov/consumer-alerts/2026/09/see-qr-code-parked-somewhere-dont-scan-ityet)
