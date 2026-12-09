# [事件] Mamba 2FA 基于Socket.IO双向WebSockets实时中继M365与ADFS钓鱼

* **攻击类型**：中间人对手（AiTM）实时钓鱼即服务（PhaaS），利用隐藏重定向 HTML 附件与双层中继架构，通过 Socket.IO（WebSockets）实时中继企业账号密码、动态品牌界面及非抗钓鱼 MFA 会话 Cookie
* **活跃时间与地区**：2023 年 11 月起在野用于钓鱼活动 · 2024 年 3 月起在 Telegram 公开售卖（此前疑似在 ICQ 售卖直至 2024 年 6 月 ICQ 关停）· 截至 2024 年 10 月持续演进 · 波及全球 Microsoft 365（Entra ID）、AD FS 及第三方 SSO 企业租户 · 原文未披露具体感染数量或涉案金额
* **涉事软件与样本**：PhaaS 套件 `Mamba 2FA`（Telegram 订阅价 `$250 / 30 天`）；仿冒目标涵盖 `Microsoft 365`（`Entra ID`）、`OneDrive`、`SharePoint Online`、`AD FS` 及第三方 SSO；依赖开源库 `Socket.IO`（`cdn.socket.io/4.7.5/socket.io.min.js`）；HTML 附件常托管于 `Cloudflare R2` 或 `IPFS`；2024 年 10 月起中继端经 `IPRoyal` 商用数据中心代理（代表 IP：`23.26.35[.]67`、`23.26.206[.]99`、`45.86.54[.]206`、`45.9.153[.]102`）接入微软认证服务器；报告披露链接域 URL 模式 `https://{domain}/{m,n,o}/?{Base64}`（示例 `tubope[.]com/n/?...`）及中继域（如 `drensyoons1sedt[.]com`、`sandoom2notnt[.]com`、`grastoonm3vides[.]com`、`ccokies1cakes[.]com`、`m1tis-apicookies[.]com`、`tenetur[.]top` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（HTML 附件与云存储链接投递）

* **行为序列与强迫交互**：
  1. 订阅 `Mamba 2FA` 的攻击者通过 Telegram 机器人按需生成钓鱼链接或 HTML 钓鱼附件，随邮件直接发送或托管于 `Cloudflare R2`、`IPFS` 等对象存储服务。
  2. 为规避安全扫描，HTML 附件内部填充从随机正常网页抓取的良性文本并通过 CSS 隐藏，页面打开后短暂呈现空白并立即跳转至带有 Base64 查询参数的钓鱼链接域，同时在 URL 末尾通过分隔符 `N0123N` 或 `#` 附带目标员工邮箱地址（明文或 Base64 编码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：反沙箱校验与动态企业品牌登录页渲染

* **行为序列与强迫交互**：
  1. 访客请求到达短期轮换的链接域（约十余个域名每周轮换一次）时，服务端首先核验 URL 是否包含有效 Base64 参数（`sv`、`rand`、`uid`），缺失或无效则仅返回空白页；若识别为自动化浏览器或安全沙箱，则强制重定向至 `https://google.com/404/`。
  2. 确认正常目标后，链接域下发一个 `<body>` 为空的极简 HTML 骨架并加载 `Socket.IO` 与对应模板脚本（`jsdrive.js` 仿 OneDrive、`jsnom.js` 仿通用 Microsoft 登录、`jssp.js` 仿 SharePoint Online 安全链接、`jsv.js` 仿语音邮件通知），随后由中继服务器经 Socket.IO 动态回传受害者所属企业的真实品牌元素（`bannerLogo`、`backgroundImage`、`boilerText`）并自动预填邮箱地址。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（四大伪装模板诱饵形态）】**
> * `sv=o365_#_one`（`jsdrive.js`）：伪装为 `OneDrive` 共享文档访问与登录界面。
> * `sv=o365_#_sp`（`jssp.js`）：伪装为 `SharePoint Online` 安全链接验证登录界面。
> * `sv=o365_#_voice`（`jsv.js`）：伪装为企业语音邮件（voice mail）通知页，诱导用户点击查看后跳转至通用 Microsoft 登录框。
> * `sv=o365_#_nom`（`jsnom.js`）：呈现通用 `Microsoft` / 企业单点登录界面，并自动预填链接中携带的受害者邮箱与企业定制 Logo。

#### 阶段 3：基于 WebSockets 的账密与 MFA 实时双向中继

* **行为序列与强迫交互**：
  1. 受害者在伪造登录框输入密码并提交后，模板脚本通过 `Socket.IO` 双向 WebSockets（不可用时降级为 HTTP 长轮询）向长期存活的中继服务器发送 `password_command` 事件；2024 年 10 月起中继端经 `IPRoyal` 商用代理向微软 Entra ID 或 AD FS 发起真实认证请求，隐藏中继服务器真实 IP。
  2. 中继端根据微软服务器返回状态向前端持续下发 `s2c` 更新指令（覆盖 `RQ_EMAIL`、`RQ_PASSWORD`、`RQ_OTP_NOPASS_APP`、`RQ_OTP_APP`、`RQ_OTP_APP_CODE`、`RQ_OTP_PHONE` 等多类状态），引导受害者输入一次性验证码或完成非抗钓鱼认证器推送验证，并通过 `otp_command` 实时回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：会话 Cookie 捕获、无感重定向与 Telegram 秒级回传

* **行为序列与强迫交互**：
  1. 一旦中继服务器成功获取目标账号的合法认证会话 Cookie，即向受害者浏览器发送 `s2c_cookies` 指令，将页面自动重定向至预设的正常目标地址（`endUrl`）以掩盖异常。
  2. 与此同时，窃取到的账号密码与已通过 MFA 校验的会话 Cookie 会由平台通过 Telegram 机器人实时推送给攻击者，使攻击者可直接复用会话接管企业 M365 邮箱与云端资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层基础设施与抗检测设计**：`Mamba 2FA` 采用“短寿命链接域（`/{m,n,o}/?{Base64}`）+ 长寿命中继域 + `IPRoyal` 商用数据中心代理”三段隔离架构，将直接暴露在受害者面前的入口域名与核心 AiTM 中继服务解耦。HTML 附件通过隐藏填充大量随机网页良性文本绕过邮件内容检测；入口页本身不包含静态钓鱼表单 DOM，仅在通过反爬虫检测后由外链模板脚本动态注入界面，增加静态特征提取难度。
* **Socket.IO 实时通信协议结构**：链接域返回骨架在 `<html>` 标签中通过 `sti`（经双重 Base64 编码的客户唯一编号 `USER...`）与 `vic`（目标邮箱）属性传递上下文，前端与中继服务器之间围绕三类上行事件（`new-session`、`password_command`、`otp_command`）和三类下行指令（`s2c`、`s2c_cookies`、`s2c_restart`）完成端侧界面状态机驱动与实时凭据中继。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mamba 2FA: A new contender in the AiTM phishing ecosystem - Sekoia](https://www.sekoia.com/blog/mamba-2fa-a-new-contender-in-the-aitm-phishing-ecosystem)
