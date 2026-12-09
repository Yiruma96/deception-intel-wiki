# [事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT

* **攻击类型**：ClickFix 命令诱导、商旅平台凭据窃密与二次银行卡盗刷欺诈（“I Paid Twice” 双重扣款连环骗局）
* **活跃时间与地区**：2025-04 至 2025-10 持续活跃（Sekoia TDR 跟踪；地下论坛针对 Booking.com 凭据的产业链自 2022 年起活跃；本地关联实样捕获于 2026-03-28、2026-04-22 与 2026-04-24） · 波及全球多国酒店管理方与真实入住旅客；已观测数百个恶意域名持续运作（单台重定向 IP 关联近百域名），论坛团伙 `moderator_booking` 宣称相关黑产累计获利超 `2,000` 万美元（单条高价值酒店后台日志售价 `5–5,000` 美元，含联盟项目日志 `30–5,000` 美元，批量日志 `0.20–2` 美元，账号检测工具 `40` 美元起）；公开报告未披露本次单一行动受影响酒店与旅客的精确总损失
* **涉事软件与样本**：
  * **仿冒平台**：`Booking.com`（酒店 Extranet 后台与账单验证页面）及关联变体 `Expedia`（地下收售链同时涵盖 `Airbnb`、`Agoda`）
  * **恶意家族与投递组件**：`PureRAT`（又称 `PureHVNC` / `ResolverRAT`，开发者 `PureCoder` 商业 MaaS，采用 `.NET Reactor` 混淆保护，模块化插件含 `PluginRemoteDesktop` 与 `PluginExecuting`）、类 `QuirkyLoader` AOT `.NET` 加载器（利用合法 `AddInProcess32.exe` 内存反射加载，搭配伪造描述 DLL `jli.dll` 与可执行体 `microserciasmb32rv1.exe`）、压缩归档 `updserc.zip` / `upseisser.zip`
  * **涉诈域名与通信基础**：TDS 重定向 URL `hxxps://{randomname}[.]com/[a-z0-9]{4}`（如 `headkickscountry[.]com/lz1y`、`cquopymaiqna[.]com/bomla`）；ClickFix 仿冒后台域（含 `admin`/`extranet` 模式，如 `ctrlcapaserc[.]com/bomla`、`bknqsercise[.]com/bomla`、`bkngssercise[.]com/bomla`、`bkngpropadm[.]com/bomla`、`admin-extranet-reservationsinfos[.]com` 等）；载荷托管站点 `emprotel[.]net[.]bo/updserc[.]zip`、`cabinetifc[.]com/upseisser[.]zip`；`PureRAT` C2 `sqwqwasresbkng[.]com`、`85.208.84[.]94:56001`、`77.83.207[.]106:56001`（TLS TCP 56001–56003）；住客二次欺诈钓鱼域（托管于俄罗斯 AS216341 `OPTIMA LLC` / `reg[.]ru` 并套用 Cloudflare Turnstile）：`confirmation887-booking[.]com/17149438`、`guestverifiy5313-booking[.]com/67122859`、`cardverify0006-booking[.]com/37858999`、`verifycard45625-expedia[.]com/67764524` 等
  * **SHA-256 哈希**：Sekoia 披露载荷 `703355e8e93f30df19f7f7b8800bd623f1aee1f020c43a4a1e11e121c53b5dd1`、`5301f5a3fb8649edb0a5768661d197f872d40cfe7b8252d482827ea27077c1ec`、`64838e0a3e2711b62c4f0d2db5a26396ac7964e31500dbb8e8b1049495b5d1f3`；侧载 DLL `jli.dll` SHA-256 `9BAB404584F6A0D9D82112D6E017CFA37D0094D97E510101D6A0132FD145DD32`（MD5：`D4845669F7F56C6C4EB82147A1F82615`）；本地实样 `df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e`（`bkng-id2958572165912.com.html`，`19,821` B，关联域 `surosystem[.]net`）、`894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08`（`PureHVNC-ClickFix-Dynamic`，`20,092` B，标签 `halfmillion-iq-com` / `nisuwyyyqsafdas-com`）、`21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935`（`PureRAT-BookingClickFix-HTML`，`20,176` B，接口 `send_telegram.php`）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_df31bc866298_df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip` 与 `payloads/ClickFix-Booking-FakeCaptcha_df31bc8662984ef8.html`；`raw_archives/PureHVNC-ClickFix-Dynamic_894e0c11f59e_894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip` 与 `payloads/PureHVNC-ClickFix-Dynamic_894e0c11f59eef69.html`；`raw_archives/PureRAT-BookingClickFix-HTML_21c07c68a32d_21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip` 与 `payloads/PureRAT-BookingClickFix-HTML_21c07c68a32d37b4.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借失陷企业邮箱向酒店前台发送“新住客消息”鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者预先在地下论坛采购或提取高价值酒店行政/前台邮箱列表，利用已遭入侵的合法企业邮箱向多国多家酒店预订部门群发鱼叉邮件，并将部分邮件 `From` 头伪造为 `Booking.com`。
  2. 邮件主题围绕“临近新订单”或“住客新留言（附追踪号/订单编号）”，正文复刻 Booking.com 品牌视觉规范并内嵌跳转链接，迫使前台员工急于点击查看住客诉求。
* **真实诱骗原话 / 界面文案**：

> **【仿 Booking.com 酒店前台鱼叉邮件主题列表】**
> * `"New last-minute booking ({REF + DATE})"`（英语：“新的临时预订通知（{参考号 + 日期}）”）
> * `"New guest message in reference to your unit – Tracking code:{ID}"`（英语：“关于您房源的新住客消息——追踪码：{ID}”）
> * `"New guest message linked to your listing – Ref.{ID}"`（英语：“关联您房源的新住客消息——参考号 {ID}”）
> * `"New guest message about the guest record Log:{ID}"`（英语：“关于住客记录的新住客消息 日志：{ID}”）
> * `"New guest message about reservation – Tracking code:{ID}"`（英语：“关于预订的新住客消息——追踪码：{ID}”）
> * `"New guest message related to your listing Ref:{ID}"`（英语：“与您房源相关的新住客消息 参考号 {ID}”）

#### 阶段 2：多跳 TDS 重定向并渲染高仿 Extranet 后台与预检屏蔽页

* **行为序列与强迫交互**：
  1. 酒店员工点击邮件链接后先进入商业化流量分发系统（TDS）域名（`hxxps://{randomname}[.]com/[a-z0-9]{4}`）；脚本检测页面是否位于 `iframe` 中，若是则强行跳出顶层框架并降级重定向至同路径 HTTP 页面，随后通过 `meta http-equiv='refresh'` 瞬时转发至 ClickFix 钓鱼域。
  2. 落地页网址包含 `admin`、`extranet` 字样，页面背景仿造 Booking.com 订单详情后台（`Reservation Details`），本地实样同步先向后端请求命令并展示安全审查加载提示或对非目标地区展示地域拦截页面。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Booking.com 安全审查加载与地域筛选提示（本地实样 `df31bc86` / `894e0c11` / `21c07c68`）】**
> * `"Checking if you are human. This may take a few seconds."`（英语：“正在检查您是否为真人，这可能需要几秒钟。”）
> * `"booking.com needs to review the security of your connection before proceeding."`（英语：“booking.com 需要在继续前审查您的连接安全性。”）
> * `"Access Denied"` / `"This service is not available in your region."`（英语，地域过滤触发时展示：“拒绝访问” / “此服务在您所在地区不可用。”）

#### 阶段 3：弹出假人机校验框劫持剪贴板并诱导运行 PowerShell

* **行为序列与强迫交互**：
  1. 仿冒订单详情界面中央浮出伪造的 reCAPTCHA / Cloudflare 校验框，提示员工确认“我不是机器人”。
  2. 员工勾选复选框后，页面静默将远端动态下发（或嵌入）的隐藏 PowerShell 下载命令写入系统剪贴板并向上报端回传访客域名、来源页及验证编号，同时展开 `"Booking Verification"` 指引弹窗要求员工按 `Win + R` → `Ctrl + V` → `Enter` 完成验证，最后点击 `"VERIFY"` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【Sekoia 观测仿 Extranet 订单页假验证弹窗原话】**
> * `"Please confirm you are not a robot"` / `"I'm not a robot"`（英语：“请确认您不是机器人” / “我不是机器人”）
> * `"Booking Verification"` / `"To ensure the security of your connection, please complete the verification steps below."`（英语：“Booking 验证” / “为确保您的连接安全，请完成下方验证步骤。”）
> * `"Instructions:"` -> `"1. Press Windows + R on your keyboard."` / `"2. Paste the command using CTRL + V."` / `"3. Press Enter to complete verification."`（英语：“操作说明：1. 在键盘上按 Windows + R。2. 使用 CTRL + V 粘贴命令。3. 按 Enter 完成验证。”）
> * `"After completing the steps, you will see a confirmation message"` / `"When done, click Verify below."` / `"VERIFY"`（英语：“完成步骤后您将看到确认消息。完成后点击下方 Verify。” / 按钮：“验证”）
>
> **【本地实样 `df31bc86` / `894e0c11` / `21c07c68` 扩展回显文案】**
> * `"To better prove you are not a robot, please:"` / `"You will observe and agree: \"I am not a robot - Booking Verification ID: 146820\""`（英语：“为更好地证明您不是机器人，请：……您将看到并同意：‘我不是机器人 - Booking 验证 ID：146820’”）
> * `"Platform performance and security booking"`（英语，页脚仿冒说明：“平台性能与安全保障 booking”）

![阶段 3 实景（报告原图）：仿 Booking.com Extranet 订单详情页弹出假 reCAPTCHA 与 ClickFix 运行框指引](../assets/report_screenshots/p4_cf/www-sekoia-com-228c203364_38db367d.png)

#### 阶段 4：DLL 侧载与内存反射加载 PureRAT 盗取酒店后台权限

* **行为序列与强迫交互**：
  1. 酒店员工在系统运行框执行剪贴板命令后，PowerShell 从 `/bomla` 接口拉取下一阶段指令，收集主机名、当前用户、系统版本及杀软信息并向 C2 实时回传各阶段状态与 GUID。
  2. 脚本随后从被黑合法网站下载 ZIP 归档（如 `updserc.zip`）解压出 1 个 `.exe` 与 3 个 `.dll` 至 `AppData\Local`，建立 `Run` 注册表启动项与启动菜单 `.lnk` 快捷方式；可执行体触发 DLL 侧载，由恶意 DLL 借合法系统组件 `AddInProcess32.exe` 在内存中无文件反射加载经 `.NET Reactor` 保护的 `PureRAT` 程序集。
  3. `PureRAT` 连向 TLS C2（如 `56001` 端口）并按需加载远控桌面、屏幕截图、插件执行及凭据/钱包/2FA 窃密模块，将窃取的酒店 `Booking.com` Extranet 会话 Cookie 与账密上传至地下黑产市场（如 LolzTeam、Exploit.in、WWHClub 及 Telegram 机器人）交易，或直接转交下游欺诈团伙使用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）："I paid twice" 行动多阶段下载、DLL 侧载与 AddInProcess32 内存加载 PureRAT 感染链](../assets/report_screenshots/p4_cf/www-sekoia-com-228c203364_5e86cfee.png)

#### 阶段 5：劫持失陷酒店后台向真实住客发起二次银行卡盗刷欺诈

* **行为序列与强迫交互**：
  1. 欺诈分子登录已攻陷的酒店 `Booking.com` 后台或导出住客预订档案，掌握真实住客姓名、入住离店日期与预订编号，随即通过酒店受控官方通道邮件或 WhatsApp 主动联系已付款的真实住客。
  2. 话术谎称因“Booking 安全新政”在安全核验中未能验证住客银行卡信息，威胁若不立即重新校验将导致订单取消，并刻意安抚“这不是付款，您无需支付两次”，诱导住客点击仿冒 `Booking.com` 或 `Expedia` 的银行卡验证钓鱼页（受真实 Cloudflare Turnstile 防爬保护）。
  3. 住客在钓鱼页面提交卡号并完成手机推送或验证码确认后，资金被二次扣划至犯罪团伙账户（即“I Paid Twice”）。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 冒充酒店管理员二次验证盗刷原话（报告实景截获）】**
> * `"Hello, {TARGET NAME}, I am the administrator of Hôtel {REDACTED}, my name is {FAKE NAME}."`（英语：“您好，{目标姓名}，我是 {酒店名} 的管理员，我叫 {假名}。”）
> * `"My assistant tried to contact you today regarding your reservation from 2025-11-03 to 2025-11-06. We noticed an issue During the security check, the system was unable to verify your card details."`（英语：“我的助理今天尝试就您 2025-11-03 至 2025-11-06 的预订联系您。我们在安全检查中发现问题，系统无法验证您的银行卡信息。”）
> * `"As part of Booking new policy to improve booking security, some guests are now required to confirm that they are the legitimate cardholders and that their booking is valid. Please complete the verification process to prevent your reservation from being canceled."`（英语：“作为 Booking 提升预订安全性的新政策的一部分，部分住客现需确认其为合法持卡人且预订有效。请完成验证流程以免您的预订被取消。”）
> * `"https://guestverifiy5313-booking.com/67122859"`（英语，钓鱼校验链接）
> * `"You need to fill the details and complete the process via push notification or code. This is not a payment, you do not need to pay twice. After verification, you will receive a verification code."`（英语：“您需要填写详细信息并通过推送通知或验证码完成流程。这不是付款，您无需支付两次。验证后您将收到验证码。”）

![阶段 5 实景（报告原图）：攻击者冒充酒店管理员通过 WhatsApp 向真实住客发送带假验证链接的二次盗刷话术](../assets/report_screenshots/p4_cf/www-sekoia-com-228c203364_8096f618.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地 HTML 样本动态接口解耦与反留存设计（`df31bc86` / `894e0c11` / `21c07c68`）**：三份在野钓鱼页均在头部设置 `no-cache`、`no-store` 与 `Expires: 0` 抑制本地缓存取证，并热链 Wikimedia、WorldVectorLogo 官方 `Booking.com` 徽标及 FontAwesome 样式渲染界面；恶意命令行不写死在静态源码中，而是于加载期向同源高熵端点（`?get_command=1`、`send_telegram.php?get_command=1` 或隐蔽相对路径）异步拉取命令与 `verification_id`，支持服务端按区域返回 `blocked` 状态过滤分析沙箱。
* **多通道剪贴板拦截与事件屏蔽**：本地实样除在勾选复选框时借隐藏文本域写入剪贴板并回传访客域名、`referrer` 与 `User-Agent` 外，还注册全局 `copy` 事件监听器（同时兼容标准 `clipboardData` 与旧版 IE `window.clipboardData`）覆写任何手动复制行为，并监听 `contextmenu` 事件阻断右键源码审查。
* **无文件侧载与内存插件化架构（`PureRAT`）**：中继加载器利用合法系统工具 `AddInProcess32.exe` 从 `AppData` 异常父进程链内存反射激活 `.NET` 程序集，规避载荷落地；`PureRAT` 本体经 `.NET Reactor` 混淆，将动态扩展模块序列化存储于注册表 `HKCU\Software{VictimID}` 并经加密 TLS 通道加载 `PluginRemoteDesktop` 与 `PluginExecuting`。
* **防御缓解要点**：在酒店前台工作站严格限制对运行框及命令行解释器的调用权限，阻断网页自动写入剪贴板后紧邻拉起终端的交互链；在身份与运行监测层重点防范 `AppData` / `Temp` 目录下的非签名 DLL 侧载、`AddInProcess32.exe` 异常外连与证书库访问行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sekoia: 'I Paid Twice' Phishing Targeting Booking.com Hotels](https://www.sekoia.com/blog/phishing-campaigns-i-paid-twice-targeting-booking-com-hotels-and-customers)
* **真实下载样本**：
  * MalwareBazaar 样本检索（`df31bc86`，`MalwareBazaar_Live_2026`，SHA-256：`df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e`）：本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-Booking-FakeCaptcha_df31bc866298_df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-Booking-FakeCaptcha_df31bc8662984ef8.html`（关联解析：`[sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86.md`）
  * MalwareBazaar 样本检索（`894e0c11`，SHA-256：`894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08`）：[bazaar.abuse.ch/sample/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08/](https://bazaar.abuse.ch/sample/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureHVNC-ClickFix-Dynamic_894e0c11f59e_894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureHVNC-ClickFix-Dynamic_894e0c11f59eef69.html`（关联解析：`[sample] Web_202604_PureHVNC_ClickFix_DynamicGetCommandAPI_HTML_894e0c11.md`）
  * MalwareBazaar 样本检索（`21c07c68`，SHA-256：`21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935`）：[bazaar.abuse.ch/sample/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935/](https://bazaar.abuse.ch/sample/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/PureRAT-BookingClickFix-HTML_21c07c68a32d_21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/PureRAT-BookingClickFix-HTML_21c07c68a32d37b4.html`（关联解析：`[sample] Web_202604_PureRAT_BookingCom_FakeTurnstile_GlobalCopyIntercept_ClickFixHTML_21c07c68.md`）
