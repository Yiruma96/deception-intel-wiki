# [APT] Void Blizzard伪造欧洲防务与北约会议邀请引导目标在克隆登录框输入凭据案

* **攻击类型**：俄罗斯关联 APT 中间人代理钓鱼（AiTM Phishing / Evilginx 克隆登录框劫持会话令牌）、零日 Webmail XSS 自动填充隐藏密码框窃密（CVE-2025-66376 / *Ulej*）及窃密凭据批量滥用
* **活跃时间与地区**：2024 年 4 月 – 2026 年 3 月以后（2024 年 4 月起利用窃密市场凭据与密码喷洒；2025 年 4 月转向欧洲防务峰会 AiTM 鱼叉钓鱼；2025 年 7 月起利用 Zimbra 零日漏洞部署 *Ulej*，2025 年 11 月起改用既往受害者失陷邮箱二次投递；Flowerbed 服务器持续观测至 2026 年 3 月 30 日） · 重点针对北约成员国及乌克兰（欧洲与北美），涵盖国防工业基础（DIB）、联邦与地方政府、执法机构、交通运输（含航空与空管）、能源、媒体、教育、医疗健康、IT、政府间组织及非政府组织（NGO） · 2025 年 4 月单轮 AiTM 鱼叉活动针对欧美超过 **20 家** NGO 组织；2024 年 10 月侵入乌克兰某航空机构多个账户；Zimbra 行动单次触发即自动外泄目标最近 **90 天**非垃圾邮件及完整全局地址列表（GAL，20 批共 1521 次双字符检索），VPS 基础设施每 **7–60 天**轮换一次，每 60 秒自动连接服务器将命中结果回传内部网络
* **涉事软件与样本**：
  * **涉事威胁组织**：Void Blizzard（荷兰情报机构 AIVD/MIVD 命名为 **LAUNDRY BEAR**；与 Forest Blizzard、Midnight Blizzard、Secret Blizzard、Seashell Blizzard 存在部分目标重叠）
  * **AiTM 钓鱼域名与附件样本（2025 年 4 月）**：
    * 发件域名：`ebsumrnit[.]eu`（视觉混淆仿冒欧洲防务与安全峰会）
    * 克隆认证域名：`micsrosoftonline[.]com`、`outlook-office[.]micsrosoftonline[.]com`（部署修改版开源框架 **Evilginx / Evilginx2**）
    * 恶意 PDF 邀请函附件（SHA-256）：`06a5bd9cb3038e3eec1c68cb34fc3f64933dba2983e39a0b1125af8af32c8ddb`
  * **Zimbra Collaboration Suite（ZCS）零日 XSS 行动（2025 年 7 月 – 2026 年 3 月）**：
    * 漏洞与载荷：**CVE-2025-66376**（CWE-79，CSS `@import` 过滤不当；ZCS 10.1.13 / 10.0.18 于 2025 年 11 月修补）、定制数据外泄载荷 **“Улей” / “Ulej”**（俄语意为“蜂巢”）、基于 Docker 的四容器接收框架 **Flowerbed**（含 Catcher、Certbot、Nginx、Gardener）
    * 投递与资源采购邮箱：投递邮箱 `c.laurent.ejfa@proton[.]me`、`j.moreau.epsc@proton[.]me`、`liberty.insights@proton[.]me`，以及被控乌克兰受害者域邮箱 `@isofts.kiev[.]ua`、`@navs.edu[.]ua`；资源采购邮箱 `ivanka.zurabishvili@proton[.]me`、`zmul1@buildandconsulting[.]com`、`garrysmithme@pinmx[.]net`、`hostingclient@pinmx[.]net`
    * 恶意邮件样本 SHA-256：`98df604ecc57f884a2e6ce3266a0013ad64455cac48442c2312cfa4765007aaf`、`60db9abae75cd8ccc49dd7ea5feb41677566dcd442f12ebc5745ffd2810fb874`、`b1f5beb1175fc5c7d1806a2f0d900eb124c54f0286c5c52b66eea7a6633adb1d`、`1517b3caa495f6c4e832df9c75fc94667e3c233773f7fa4e056d5e30e5ead760`
    * Catcher `pixel.gif`（1×1 GIF）SHA-256：`ef1955ae757c8b966c83248350331bd3a30f658ced11f387f8ebf05ab3368629`
    * Flowerbed 基础设施与 IP：
      * `zmailanalytics[.]com`（`216.252.238[.]104`，2025-07-08 ~ 2025-10-15）
      * `zimbra-metadata[.]com`（`216.252.238[.]18`，2025-08-20 ~ 2025-10-14）
      * `analyticemailmeter[.]com`（`37.120.247[.]228`，2025-09-24 ~ 2026-03-18）
      * `emailanalytics.com[.]ua`（`185.86.79[.]95`，2025-09-24 ~ 2026-03-18）
      * `mailnalysis[.]com`（`104.248.134[.]194`，2025-11-11 ~ 2026-02-17）
      * `zimbrastat[.]com`（`64.226.124[.]190`，2025-12-18 ~ 2026-03-18）
      * `zimbrasoft.com[.]ua`（`193.238.152[.]66`，2026-01-20 ~ 2026-03-18）
      * `synacorzimbra[.]nl`（`216.252.238[.]64`，2026-02-03 ~ 2026-03-30）
      * `istc-cloud[.]com`（`194.156.103[.]193`，2026-02-05 ~ 2026-03-30）
    * Let's Encrypt X.509 证书 SHA-1：`2e4f314bc9943cab5005d6fde0b271c74d47bc9d`（`zmailanalytics[.]com`）、`50a87d926621dd06389ba50d86e0ff574ed713a8`（`*.i.zmailanalytics[.]com`）、`c5a72420e7bb308d078e62128430897f82194c95`（`*.i.zimbra-metadata[.]com`）、`8959c4d29e29f02ea94ea8bb21c8df2594c5549d`（`*.i.analyticemailmeter[.]com`）、`62eb76432597694edb01c1fe57aab0cfe03a7178`（`*.i.emailanalytics.com[.]ua`）、`cddf5c3be1e07f28140aed165b929bf2d614922a`（`*.i.mailnalysis[.]com`）、`18b3ad442ce73cc8656d51d75bbd7c855f2cb7e8`（`*.i.zimbrastat[.]com`）、`1b25041ececf2457eef0270fc1d785cec8ec9ded`（`*.i.zimbrasoft.com[.]ua`）、`e4fe6466a4f9a4249fe330651e914e45bbdca44a`（`*.i.synacorzimbra[.]nl`）、`b6b77c9a455225d525834a403ca9ef5481ed0447`（`*.i.istc-cloud[.]com`）
  * **后渗透工具**：AzureHound（枚举 Microsoft Entra ID 配置）、Mullvad VPN（操作员匿名连接 VPS）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标侦察与双形态钓鱼邮件投递

* **行为序列与强迫交互**：
  1. **峰会会议邀请 AiTM 鱼叉邮件（2025 年 4 月）**：此前 Void Blizzard 主要依赖黑市购买窃密木马 Cookie 与密码喷洒获取云邮箱访问权限；2025 年 4 月起，该组织演进至定向鱼叉攻击，利用注册域 `ebsumrnit[.]eu`（以 `rn` 拼写混淆 `m`）冒充「欧洲防务与安全峰会（European Defense and Security Summit）」主办方，向欧美超过 20 家 NGO 组织发送包含虚假参会邀请函 PDF 附件（`06a5bd9cb3038e3eec1c68cb34fc3f64933dba2983e39a0b1125af8af32c8ddb`）的电子邮件。
  2. **Zimbra 零日“半点击/仅浏览”邮件投递（2025 年 7 月起）**：2025 年 7 月起，该组织针对公网暴露的 Zimbra Collaboration Suite（ZCS）服务器（通过端口扫描、商业指纹库与 OSINT 锁定目标及用户邮箱），以虚假身份租用 VPS 并通过 Mullvad VPN 运维 Flowerbed 容器框架；早期通过 ProtonMail（`c.laurent.ejfa@proton[.]me` 等）投递嵌入恶意外链脚本的邮件，自 2025 年 11 月起进一步切换为直接劫持既往受害者邮箱（`@isofts.kiev[.]ua`、`@navs.edu[.]ua`）发信，绕过发件人信誉过滤与反钓鱼训练识别。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（欧洲防务与安全峰会伪造邀请函）】**
> * 微软与 CISA 报告披露：`"In this campaign, the threat actor posed as an organizer from the European Defense and Security Summit and sent emails containing messages with a PDF attachment that lured targets with a fake invitation to the Summit."`（攻击者冒充欧洲防务与安全峰会主办方，发送附带 PDF 文件的电子邮件，以虚假的峰会参会邀请诱骗目标。）
> * CISA 进一步指出该伪造站点模仿“欧洲防务与安全峰会注册门户，要求注册参会人员登录其 Microsoft 账户方可查看（`resembled a European Defence & Security Summit registration portal that required registrants to sign in to their Microsoft account to view`）”。

#### 阶段 2：二维码跳转高仿门户或浏览邮件触发零日脚本

* **行为序列与强迫交互**：
  1. **路线 A（峰会 PDF 二维码跳转）**：受害者打开 PDF 邀请函附件后，文件内嵌的恶意二维码将其浏览器重定向至攻击者控制的混淆域名 `micsrosoftonline[.]com`（及 `outlook-office[.]micsrosoftonline[.]com`）。
  2. **路线 B（ZCS Webmail 浏览即触发）**：受害者在存在 CVE-2025-66376 漏洞的 ZCS Webmail 客户端中**仅需查看该邮件**（无需点击链接或下载附件），邮件内利用 CSS `@import` 清洗缺陷与 `<svg onload=...>` 隐藏的 Base64/XOR 加密 JavaScript 载荷 *Ulej* 即自动在当前认证浏览器会话上下文中执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：克隆登录框诱导提交凭据或注入隐藏密码框窃取自动填充口令

* **行为序列与强迫交互**：
  1. **路线 A（Evilginx AitM 克隆 Microsoft Entra 登录框）**：页面由修改版 **Evilginx / Evilginx2** 反向代理托管，向受害者呈现高仿 Microsoft Entra 单点登录框；受害者为“注册查看峰会信息”而手动输入用户名、密码并正常完成 MFA 验证流程，其凭据与服务端下发的会话认证令牌（Cookies）被 Evilginx 中间人代理实时截获。
  2. **路线 B（ZCS 隐藏密码框诱导浏览器自动填充）**：在 *Ulej* 载荷执行至第 8 阶段 `gather_autocomplete_password` 时，脚本在被害者毫无察觉的情况下，向当前 Webmail 网页可视区域之外（off-screen）连续注入**两个伪造的登录 HTML `<div>` 表单元素**，刻意诱导浏览器内置密码管理器自动填充（autocomplete）已保存的账号口令；脚本静默等待 **5 秒**后依次读取两个输入框内的自动填充值并立即外传。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（峰会注册门户登录要求）】**
> * 克隆页面以查看会议注册与议程内容为由，要求访问者通过高仿 Microsoft Entra 门户登录框完成身份认证。

#### 阶段 4：会话令牌劫持、应用密码持久化与云邮箱全量收割

* **行为序列与强迫交互**：
  1. **Microsoft 365 云端批量外泄（路线 A）**：Void Blizzard 利用 Evilginx 截获的会话 Cookie（及此前采购的窃密凭据）绕过 MFA 登录目标 Microsoft 365 租户，滥用 **Exchange Online** 与 **Microsoft Graph API** 自动化批量导出受害者邮箱及所有具备读取权限的共享邮箱、SharePoint Online 文档，并在少数案例中通过 **Microsoft Teams** 网页客户端翻阅对话记录，同时调用 **AzureHound** 枚举租户内用户、角色、组、应用与设备配置。
  2. **Zimbra 权限持久化与全量收割（路线 B）**：*Ulej* 利用 `localStorage.getItem("csrfToken")` 冒充当前登录用户向 ZCS 发送一系列 SOAP API 请求：
     * **持久化接管**：通过 `ModifyPrefsRequest` 将 `zimbraPrefImapEnabled` 强制设为 `TRUE` 以开启 IMAP 访问；利用 `CreateAppSpecificPasswordRequest` 生成名为 `"ZimbraWeb"` 的专用应用密码以绕过常规 2FA（ZCS 原生 Webmail 支持 2FA，而 IMAP 等客户端不走 2FA 流程）；并通过 `GetScratchCodesRequest` 窃取全部有效 2FA 备用恢复码（Scratch Codes）。
     * **通讯录与 90 天邮件收割**：通过 20 批共 1,521 次 `SearchGalRequest` 双字符组合暴力检索导出全组织全局地址列表（GAL）；按日发起 `/home/~/?fmt=tgz&meta=0&query=date:-{DAY_OFFSET}d AND (not in:junk)`（`0` 到 `89` 天）拉取最近 90 天非垃圾邮件并写入 `localStorage` 键 `zd_comp_YYYY-MM-DD` 避免重复拉取（但始终抓取当天邮件）。
     * **双通道回传与上游转移**：经 Base32 分片 DNS A 记录查询（`d-` 前缀）与 HTTPS POST（`/v/p` JSON 及 `/v/d` GZIP 二进制流）传回 Flowerbed VPS；Catcher 服务将日志暂存于 `/root/hits/tmp` 并移入 `/root/hits/ready`，每 60 秒由自动化 SSH 进程抽走至不可归因的内部存储，并每小时清理两日前旧文件。

---

### 真实样本静态逆向与代码对抗特征

1. **ZCS 零日 XSS 载荷（*Ulej*）注入与混淆机制（CVE-2025-66376）**：
   * 利用 ZCS 邮件解析对 CSS `@import` 指令过滤不严的缺陷触发脚本执行，将外层解密器置于 `<svg>` 元素的 `onload` 属性中，内部载荷先经硬编码密钥 XOR 加密再做 Base64 编码；攻击者通过轮换 XOR 密钥或填充无功能 `@import` 指令即可快速变更文件指纹绕过特征检测。
   * 完整 12 个异步执行阶段（按代码出现顺序）：
     `sendStartPing` → `gather_email` → `gather_environment` → `gather_2fa_codes` → `gather_app_password` → `gather_device_status` → `gather_oauth_consumers` → `gather_autocomplete_password` → `enable_mail_protocols` → `gather_gal` → `sendArchives` → `sendFinishPing`。
2. **隐藏密码框窃取与客户端识别逻辑**：
   * `gather_autocomplete_password` 在页面可视范围外动态插入 2 个登录 `<div>` 节点，延时 5000 ms 后按序读取密码字段，若均为空则发送 `{"autocomplete_password": null}`。
   * `gather_environment` 依据 URL 识别 ZCS 客户端版本并映射载荷标识：`?client=advanced` → `c`、`/h/` → `h`、`/modern/` → `m`；`gather_email` 优先解析网页脚本变量 `batchInfoResponse`，若获取到 `csrfToken` 则改用 `GetIdentitiesRequest` SOAP 请求核实。
3. **SOAP 接口滥用与错误遥测**：
   * 核心 SOAP 命令涵盖：`GetIdentitiesRequest`、`GetInfoRequest`、`GetScratchCodesRequest`、`CreateAppSpecificPasswordRequest`（应用名 `"ZimbraWeb"`）、`ModifyPrefsRequest`（`zimbraPrefImapEnabled=TRUE`）、`GetOAuthConsumersRequest`、`SearchGalRequest`（字符集 `abcdefghijklmnopqrstuvwxyz1234567890.-_` 两两组合，前 19 批每批 77 条、末批 58 条），以及 `zimbraSync` 命名空间下的 `GetDeviceStatusRequest`。
   * 辅助函数内置异常遥测，按阶段拼接错误上下文（如 `gather_gal:{0-19}:api`、`gather_autocomplete_password:dom`、`sendArchive:day-{0-89}`）通过 `/v/p`（`subtype: start | finish | error`）上报。
4. **双通道外传与 Flowerbed 容器化架构**：
   * **DNS 隧道**：遵循 RFC 1035，将载荷 Base32 编码并每 60 字符插入 `.` 切分子域，构造 `<data>.<type>.d-<10/11位随机受害者ID>...` 触发浏览器生成 Image 对象发出 DNS A 查询；数据类型标识包括 `e`（邮箱）、`c`（客户端）、`v`（版本）、`url`、`2fa`、`pa`（应用密码）、`pw`（自动填充密码）。
   * **HTTPS 外传**：`/v/p`（`application/json`）回传邮箱、环境与密码字段；`/v/d`（`application/octet-stream`）附带伪装头部 `X-Filename`（`zimbra_batch_analytics.json`、`telemetry_{1-20}.json`、`telemetryData_{0-89}.json`）传输原始 SOAP 响应与 GZIP 邮件归档。
   * **Flowerbed 服务端**：由 **Catcher**（监听 HTTP 8000 / DNS 53，访问 `/pixel.gif` 返回固定 1×1 GIF）、**Certbot**（经 Cloudflare DNS 质询自动签发 Let's Encrypt 证书）、**Nginx**（校验 TLS SNI 是否含 `*.i.*`，不匹配返回 HTTP 444 断连）与 **Gardener**（Python 健康检查脚本）四个 Docker 容器构成，代码结构简陋且显现 AI 辅助开发特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Russia-affiliated actor Void Blizzard targets critical sectors for espionage | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/05/27/new-russia-affiliated-actor-void-blizzard-targets-critical-sectors-for-espionage)
  * [Russian State-Supported Cyber Actors Conduct Phishing Campaign Targeting Users of Zimbra Collaboration Suite | CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-204a)
