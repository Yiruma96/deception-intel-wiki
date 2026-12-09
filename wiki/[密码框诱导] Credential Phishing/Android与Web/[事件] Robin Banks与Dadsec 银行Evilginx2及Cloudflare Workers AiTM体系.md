# [事件] Robin Banks与Dadsec 银行Evilginx2及Cloudflare Workers AiTM体系

* **攻击类型**：中间人钓鱼（AiTM, Adversary-in-the-Middle）与钓鱼即服务（PhaaS, Phishing-as-a-Service）凭据及 MFA 会话令牌劫持；后续延伸至商业邮件妥协（BEC, Business Email Compromise）资金欺诈
* **活跃时间与地区**：2022 年 7 月 – 2026 年 3 月（Robin Banks 于 2022-07 由 IronNet 首次披露，2022-08 完成基础设施与 hCaptcha 重构，2022-11 被曝光后转入地下并持续活跃至 2023-09；Dadsec 衍生分支 Tycoon 2FA 于 2023-08 出现，以约 120 美元起步价在私人 Telegram 频道售卖，直至 2026-03-04 遭 Cloudflare 与微软联合打击） · 全球范围（重点波及北美、英国及欧洲银行与信用社客户、加密货币用户，以及房地产与建筑/工程/施工行业企业） · 定量指标：2026 年 3 月打击行动中 Cloudflare 封禁并清除了数千个关联域名及 Cloudflare Workers 项目（其中涉约 24,000 个分布于不同司法辖区注册商的恶意域名，无法司法扣押的部分由 Cloudflare 部署高可见度拦截警示页）
* **涉事软件与样本**：
  * **恶意平台/家族**：`Robin Banks`（PhaaS）、`Dadsec`（旧档案记录其衍生 `Rockstar 2FA` 与 `Tycoon 2FA`；Cloudflare 报告指出 `Tycoon 2FA` 广泛被视为早期 `Dadsec` 钓鱼套件的分支）
  * **仿冒目标机构与服务**：
    * **银行与信用社（Robin Banks）**：Bank of America、Chase、Citibank、Capital One、TD Bank、HSBC、Santander、Wells Fargo、USAA、Citizens Bank、Navy Federal Credit Union、America First Credit Union（AFCU）、Randolph-Brooks Federal Credit Union（RBFCU）、Digital Federal Credit Union（DCU）、Service Credit Union、BFCU、Truist、Huntington Bank、M&T Bank、Regions Bank、Fifth Third Bank、PNC、Barclays 等
    * **加密货币与消费服务（Robin Banks）**：Coinbase、Amazon、Netflix
    * **企业身份与邮件服务（Tycoon 2FA）**：Microsoft 365、Gmail / Google、GoDaddy、Okta，以及地方住房管理机构（local housing authorities）、HR 与 IT 部门
  * **核心基础设施与代表性域名**：
    * **Robin Banks 早期域名与内容域**：`dumb1[.]su`、`dumb1[.]ru`、主机名含 `robinbanks`/`rb`/`ironnet` 的域名（2022-10 起不可解析）；`dfsajsk[.]php` 路径最后活跃域名 `notify39se-chse[.]com`（活跃至 2023-02-03）
    * **Robin Banks 后期路径与代表性域名（`klssza[.]php` 与 `klsnew[.]php`）**：`auth.nfix[.]online`、`usr-mfa-coinbse[.]com`、`recrovrcoinbase-help[.]com`、`coinbase-profile00[.]com`、`coinbase-usrrecovrg[.]com`、`servicecu-verif01a[.]com`、`servicecreditunion02a[.]com`、`bfcu01a[.]com`、`02auth-bankofamerica[.]com`、`1bofasecured[.]us`、`chase-07secure[.]com`、`secure01a-chase-onlines1[.]com`、`auth07cit[.]com`、`capitalone-onlinebanking01c[.]com`、`td-onlinebank1[.]com`、`hsbc-uk-live01a[.]com`、`aidme-santanderbnk[.]com`、`secure08-wells[.]online`、`usaahelp[.]online`、`client-navyfederal[.]ddns[.]net`、`afcu-onlinebanking01[.]com`、`client-rbfcu[.]org`、`dcuaccount-auth[.]ddns[.]net`、`truist-help[.]me`（完整域名清单见 Lookout 报告 IoCs）
    * **Robin Banks 代理与托管 IP**：最初使用 Cloudflare 代理（2022-11 被清除后切换至 DDoS Guard）；托管服务器涉及 Google Cloud（`34.106.52[.]239`、`34.168.100[.]202`、`34.168.242[.]7`、`34.172.242[.]32`）、DigitalOcean（`143.198.100[.]29`、`137.184.72[.]148`、`167.71.203[.]211`、`139.59.108[.]187`）、Orange Romania（`109.122.221[.]156`、`109.122.221[.]135`、`103.212.81[.]230`）及 Kamatera Inc（`81.28.6[.]5`）
    * **Tycoon 2FA 滥用节点与代表性域名**：滥用 Cloudflare Workers 作为边缘反向代理，代表性域名包括 `chiohe[.]biz[.]id`、`serviciosdrc[.]com`、`agousa[.]org`、`hpcbjoukzdlx[.]es`、`wvhjkdig[.]ru`、`hrcbods[.]es`、`qkmuadvkc[.]es`、`rkbfoavkwgn[.]es`、`djxrc[.]ru`、`kfrutc[.]ru`、`uywwpjlanfv[.]ru` 及子域 `nwd[.]hpcbjoukzdlx[.]es`、`x5l4l[.]wvhjkdig[.]ru`、`xiuwx[.]hpcbjoukzdlx[.]es`、`y9oln[.]wvhjkdig[.]ru`
  * **HTML 结构 SHA-256 哈希与 EDF 指标（Tycoon 2FA）**：
    * **HTML Structure Hashes (SHA-256)**：`c46289f3f7c486d684783ec50a01a437252eabd0159e7efd7594afcaf242c7bb`、`9f6d91dda0a3c4d5054e78e90f30d2f0c98c79a03cb16d58819f0cb58d9c3abb`、`66a5b9c0d963dd910a502749eec42d6660b27aafa09b9ce01d73e3f73754b707`、`0499fdfcb2fddfd2e5d3f3eab2910ff2854208a8140e514cf5f1f39e12b7c55b`
    * **Email Detection Fingerprints (EDF)**：`2b8e9ee98cc7addb50f3b101f78157ad0a9f:f64406156750c40cbdedcd9bec33`、`f747790170959f314805d60a8a128bbd4a20:d1319d8cfc9d439493bded0d3c86`、`e8a50f92ea2215ea8d19772c549555ca423a:5b3569164caed5175d0746b9f657`、`79bd63a413f63b37cfba99975b1403d2d0e6:4455c9d316072f822988e6bc12cb`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准投递与主题诱饵引流

* **行为序列与强迫交互**：
  1. **Robin Banks 银行与加密用户短信/邮件引流**：运营者面向全球银行客户（美国、英国及欧洲多家大型银行与信用社）及加密货币用户群发短信（SMS）与电子邮件，诱导受害者点击带有特定 PHP 路径（早期为 `dfsajsk.php`，2022 年 11 月后迁至 `klssza.php`，2023 年 4 月起新增专门针对 Coinbase 等加密资产的 `klsnew.php`）的高仿钓鱼链接。
  2. **Tycoon 2FA 分发与行业定制诱饵**：Tycoon 2FA 在私人 Telegram 频道以约 120 美元起步价售卖交钥匙钓鱼生态。订阅者针对房地产以及建筑/工程/施工（AEC）等高资金往来行业发送定制邮件或附件：包括伪装成“结清函”与“抵押贷款对账单”的贷款文件诱饵、冒充地方住房管理机构并在 PDF 附件中嵌入恶意二维码（QR code）引导扫描跳转的 HR 主题诱饵、诱导打开恶意 HTML 附件的语音信箱通知，以及使用法语界面的仿冒 IT 服务拦截告警。
* **真实诱骗原话 / 界面文案**：

> **【Tycoon 2FA 钓鱼邮件与 PDF/HTML 附件诱饵文案】**
> * `"Payoff Letters"`（“结清函”）
> * `"Mortgage Statements"`（“抵押贷款对账单”）
> * `"Compensation Review"`（“薪酬评估”）
> * `"Payroll Benefits"`（“薪资福利”）
> * `"updated compensation information"`（“更新的薪酬信息”，冒充住房管理机构针对员工薪酬调整的诱饵）
> * `"New Voicemail Notification"`（“新语音信箱通知”，诱导受害者打开恶意 HTML 附件）
> * `"blocked messages"`（“被拦截的邮件”，以法语 IT 客服界面向受害者制造邮件受阻的紧迫感）
>
> **【原文转述话术（Robin Banks）】**
> * 原文未引述 Robin Banks 短信及邮件的逐字正文，但披露其通过短信与邮件仿冒 Bank of America、Chase、HSBC、Santander、Coinbase 等金融机构发送账户安全核验、登录告警或账户恢复通知（其钓鱼域名广泛使用 `verify`、`auth`、`unlock`、`recovery`、`support` 等关键词构造紧迫场景）。

#### 阶段 2：人机验证遮蔽与云端边缘反分析校验

* **行为序列与强迫交互**：
  1. **Robin Banks 验证码前置与基础设施隐匿**：自 2022 年 8 月重塑工具链后，Robin Banks 将早期使用的 `reCaptcha` 全面替换为 `hCaptcha` 前置保护所有钓鱼页面，并切断与历史内容域（`dumb1[.]su`、`dumb1[.]ru`）的关联加载。安全扫描器或自动化爬虫访问页面时仅能停留在人机验证界面，无法获取后端高仿银行登录页；同时其代理节点在被 IronNet 曝光被 Cloudflare 封禁后迁移至 DDoS Guard，服务器亦在 Google Cloud、DigitalOcean、Orange Romania 与 Kamatera 之间轮换。
  2. **Tycoon 2FA Cloudflare Workers 反调试与良性站点分流**：受害者点击链接或扫码后，请求首先抵达恶意控制的 Cloudflare Workers 边缘节点（如通过 `chiohe[.]biz[.]id` 等域名代理）。Workers 返回混淆后的 HTML 并加载重度混淆脚本，先在浏览器端执行严格环境检测：核查 `navigator.webdriver`、PhantomJS、Burp Suite 等自动化分析标志；禁用鼠标右键菜单及 `F12`、`Ctrl+U` 快捷键；运行包含 `debugger` 语句的反调试循环以测量执行耗时，若检测到超过 100ms 的延迟（通常意味着开发者工具处于打开状态），脚本立即将访客重定向至 Amazon、Tesla 或 Overstock 等正常商业网站以隐藏真实钓鱼载荷。
* **真实诱骗原话 / 界面文案**：

> **【Robin Banks 前置人机验证遮蔽】**
> * 受害者访问钓鱼域名后首先面对 `hCaptcha`（早期版本为 `reCaptcha`）人机验证页，必须手动完成验证方能解锁后续仿冒银行或交易所登录界面；原文未引述挑战页具体按钮文案。

#### 阶段 3：AiTM 透明反向代理与人工实时会话中继

* **行为序列与强迫交互**：
  1. **Robin Banks `evilginx2` 中继与“Manage Session”人工操控**：通过反分析校验后，Robin Banks 利用内置的 `evilginx2` AiTM 反向代理呈现仿冒网银或 Coinbase 登录页。Lookout 在剖析一个 2023 年 2 月遗留未受保护实例的后端时发现，该套件配备“Live Panel”与“Manage Session”实时控制面板：受害者一旦在前端输入用户名、密码，后台实时列表立即出现脱敏邮箱、密码、IP 地址与 User-Agent 记录；攻击者点击对应条目打开“Manage Session”对话框，即可查看登录状态、IP、账密与 2FA 字段，并通过右侧多个实时交互按钮（含 2FA 捕获与 Gmail 访问按钮）向受害者端实时下发并抓取 2FA 验证请求。
  2. **Tycoon 2FA 无缝镜像真实企业登录与认证页**：当受害者通过 Cloudflare Workers 的反分析检测后，核心代理脚本并非展示静态伪造页，而是将真实的 Microsoft 365、Gmail、GoDaddy 或 Okta 登录界面实时透传给受害者浏览器。受害者输入的账户密码以及收到的短信验证码、认证器动态口令或推送确认，均经由 Tycoon 代理节点实时转发至正版服务端。
* **真实诱骗原话 / 界面文案**：

> **【Robin Banks 后端实时会话控制台界面文案（Lookout 实测捕获）】**
> * `"Manage Session"`（“管理会话”，攻击者后端面板单条活跃受害者会话控制对话框标题，包含登录状态、IP、用户名、密码、2FA 字段及 2FA 捕获 / Gmail 访问等实时操作按钮）
>
> **【原文转述界面交互（Tycoon 2FA）】**
> * 报告指出 Tycoon 2FA 向受害者实时代理呈现正版 Microsoft 365、Gmail、GoDaddy 或 Okta 登录与 MFA 提示页面，而非自制静态仿冒表单。

#### 阶段 4：短窗口截码接管、令牌劫持与 BEC 资金欺诈收割

* **行为序列与强迫交互**：
  1. **Robin Banks 短窗口抢占认证**：由于 2FA 一次性口令存在极短的有效时间窗口，Robin Banks 操作员必须在“Manage Session”实时面板中保持在线盯防，在受害者提交 2FA 验证码的瞬间人工触发认证动作，从而绕过 2FA 接管受害者的网上银行或 Coinbase 加密货币账户（Lookout 团队在短暂交互测试后即被后台断开连接且无法重新接入）。
  2. **Tycoon 2FA 令牌拦截、加密外传与 BEC 发票欺诈**：一旦正版 Microsoft 365 或 Google 服务返回“身份已确认（Identity Confirmed）”并下发有效会话令牌/Cookie，Tycoon 2FA 在令牌到达受害者浏览器之前将其截获，同时收集受害者浏览器指纹与地理位置信息，调用 `CryptoJS` 库以 AES 算法加密凭据并回传至远程 C2 服务器。攻击者随即将窃取的会话令牌导入自己的浏览器，由于会话已完成认证，无需密码或再次触发 MFA 即可直接控制受害者企业邮箱。
  3. **潜伏监控与商业邮件妥协（BEC）变现**：攻击者借助接管的企业邮箱深入监控内部通信与财务审批流程，随后以被盗的受信任真实邮箱向第三方合作伙伴或供应商发送外观合法的虚假发票（Invoice）。由于邮件源自真实已认证账户，可绕过常规邮件安全过滤，成功诱使合作方将款项汇入犯罪分子控制的“钱骡（mule）”账户造成重大经济损失。
* **真实诱骗原话 / 界面文案**：

> **【原文转述欺诈话术（Tycoon 2FA 后续 BEC）】**
> * 攻击者在接管企业邮箱后，冒充原账户持有人向第三方合作伙伴或供应商发送外观合法的付款发票与结算请求，诱使对方将业务款项转入其控制的“钱骡（mule）”账户。

---

### 真实样本静态逆向与代码对抗特征

* **Tycoon 2FA 前端反分析与防调试对抗机制（Cloudflare Cloudforce One 逆向披露）**：
  * **环境与自动化工具指纹检测**：Cloudflare Workers 返回的混淆 HTML 与 JS 代理脚本会主动探测 `navigator.webdriver`、`PhantomJS` 及 `Burp Suite` 特征，命中即终止会话。
  * **开发者工具封锁与时延陷阱**：脚本禁用右键上下文菜单以及 `F12`、`Ctrl+U` 等快捷键，并嵌入 `debugger` 语句循环测量代码执行滞后；当执行延迟超过 `100ms`（判定为 DevTools 开启调试）时，强制将页面重定向至 Amazon、Tesla 或 Overstock 等无害商业站点。
  * **加密回传与特征规则**：通过 `CryptoJS` 库对采集的凭据与浏览器/地理指纹执行 AES 加密外传至 C2；Cloudflare Email Security 在邮件接入层提取出 `RVT.CSRF.HTML_Base64_Ratio_Compression.JS_DOM_SCRIPT.Phishing`、`Tycoon2FA.Downloader.Link`、`Tycoon2FA.Downloader.Link.2`、`Tycoon2fa_Bing_Redirect`、`Tycoon2fa_Campaign.Recipient_Email_On_Parent_Url.Decode_Diagnostic`、`Tycoon2fa_Campaign.Parameters_Farnlly`、`Tycoon2fa_Campaign.ClientDomain_Subject.Recipient_Email_On_Parent_Url`、`Tycoon2fa_Campaign.Email_Address_On_Url.Encoded.Phishing` 及 `Tycoon2fa_Mixpanel_Phishing_Campaign` 等高置信度检测规则。
* **Robin Banks 套件路径演进与控制面结构（Lookout 分析披露）**：
  * 钓鱼 URL 入口文件名按时间线依次演变为 `dfsajsk[.]php`（活跃至 2023-02-03）→ `klssza[.]php`（2022-11-05 起）与 `klsnew[.]php`（2023-04 起，专攻加密货币目标）。
  * 后端采用交互式 Web 面板（Live Panel + “Manage Session”弹窗），配合前端 `hCaptcha` 人机验证与 DDoS Guard 代理层隐藏真实 AiTM (`evilginx2`) 节点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Robin Banks Phishing as a Service - Lookout](https://www.lookout.com/threat-intelligence/article/robin-banks-phishing)
  * [Tycoon 2FA Takedown (Dadsec lineage) - Cloudflare Cloudforce One](https://www.cloudflare.com/threat-intelligence/research/report/tycoon-2fa-takedown)
