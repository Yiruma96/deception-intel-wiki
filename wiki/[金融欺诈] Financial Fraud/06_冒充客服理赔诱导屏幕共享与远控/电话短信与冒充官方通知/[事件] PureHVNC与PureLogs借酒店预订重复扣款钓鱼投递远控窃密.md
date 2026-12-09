# [事件] PureHVNC与PureLogs借酒店预订重复扣款钓鱼投递远控窃密

* **攻击类型**：高危权限诱导与命令执行诱骗（酒店业定向鱼叉钓鱼 · ClickFix 伪验证码诱导执行 · 无文件反射加载远控窃密 · 二次住客银行卡验证诈骗）
* **活跃时间与地区**：至少自 2025 年 4 月持续活跃至 2025 年 10 月初（相关 Booking.com 黑产论坛生态自 2022 年兴起，PureCoder 家族自 2021 年 3 月起售卖） · 面向全球酒店业及其住客 · 仅跳转基础设施即关联近百个域名，俄语黑产账户收购者（如 `moderator_booking`）单条高价值酒店后台日志报价 \$30–\$5,000（宣称团伙累计获利超 \$2,000 万），普通批量日志 \$0.20–\$2
* **涉事软件与样本**：远控与窃密生态为 `PureCoder` 团伙以 MaaS 售卖的 `PureRAT`（亦称 `PureHVNC` / `ResolverRAT`，经 `.NET Reactor` 保护）及同系窃密木马 `PureLogs`（`zgRAT`）、加壳工具 `PureCrypter`；恶意载荷经仿冒 Booking.com 后台域（含 `admin`、`extranet`、`booking.admin-extranet` 及统一 `/bomla` 路径）投放，压缩包常见名为 `updserc.zip`（含未签名侧载 DLL `jli.dll`），依托系统合法进程 `AddInProcess32.exe` 内存加载；代表 C2 为 `sqwqwasresbkng[.]com`、`85.208.84[.]94:56001`、`77.83.207[.]106:56001`；二次住客钓鱼域仿冒 Booking.com 与 Expedia（如 `confirmation887-booking[.]com`、`verifycard45625-expedia[.]com`），源站托管于俄罗斯抗投诉自治系统 `AS216341 (OPTIMA LLC)`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持企业邮箱仿冒 Booking.com 向酒店前台定向投毒

* **行为序列与强迫交互**：
  1. 攻击者通过前期窃密木马或地下论坛（LolzTeam 等）采购的酒店管理员邮箱库，利用被入侵的合法企业邮箱（部分伪造 `From` 发件头冒充 Booking.com），向多国酒店预订及管理部门群发含“临时新订单”或“住客新消息”主题的鱼叉邮件。
  2. 邮件正文复刻 Booking.com 品牌视觉并嵌入短路径跳转链接（`hxxps://{randomname}[.]com/[a-z0-9]{4}`）；受害员工点击后经商业流量分发系统（TDS）的 iframe 逃逸脚本与 HTTP 自动刷新，无感跳转至仿冒酒店外联网（Extranet）页面。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Booking.com 住客/预订通知钓鱼邮件主题（Sekoia SOC 实测原话）】**
> * `"New last-minute booking ({REF + DATE})"`（新的临时预订）
> * `"New guest message in reference to your unit – Tracking code:{ID}"`（涉及您房源的新住客消息——追踪码）
> * `"New guest message linked to your listing – Ref.{ID}"`（关联您房源的新住客消息——编号）
> * `"New guest message about the guest record Log:{ID}"`（关于住客记录的新消息）
> * `"New guest message about reservation – Tracking code:{ID}"`（关于预订的新住客消息）
> * `"New guest message related to your listing Ref:{ID}"`（与您房源相关的新住客消息）

#### 阶段 2：仿冒 Extranet 页面借 ClickFix 假验证码诱导执行命令

* **行为序列与强迫交互**：
  1. 着陆页高仿 Booking.com 订单详情后台，并在前景弹出假 reCAPTCHA 人机验证框；当酒店员工勾选“我不是机器人”后，页面秘密向剪贴板写入恶意 PowerShell 下载指令。
  2. 页面随即弹出 `"Booking Verification"` 操作指引，以保障连接安全为由诱骗受害者依次按下 `Win + R`、按 `Ctrl + V` 粘贴剪贴板命令并回车运行，完成跨边界代码执行。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Booking.com 人机验证与 ClickFix 操作指引弹窗】**
> * `"Please confirm you are not a robot"` / `"I'm not a robot"`（请确认您不是机器人）
> * `"Booking Verification — To ensure the security of your connection, please complete the verification steps below. Instructions: 1. Press Windows + R on your keyboard. 2. Paste the command using CTRL + V. 3. Press Enter to complete verification. After completing the steps, you will see a confirmation message. When done, click Verify below."`（Booking 验证：为确保您的连接安全，请完成以下验证步骤：1. 按键盘 Windows + R；2. 使用 CTRL + V 粘贴命令；3. 按回车完成验证。完成后将看到确认提示，随后点击下方 VERIFY。）

![阶段 2 实景（报告原图）：仿冒 Booking.com 订单后台的假 reCAPTCHA 弹窗与 ClickFix 剪贴板命令诱导界面](../../../assets/report_screenshots/p1_perm/www-sekoia-com-228c203364_38db367d.png)

#### 阶段 3：DLL 侧载与内存无文件加载部署 PureRAT（PureHVNC）

* **行为序列与强迫交互**：
  1. 受害者执行剪贴板指令后，脚本从 `/bomla` 路径拉取后续指令，收集主机名、当前用户、系统版本及杀软信息并分阶段上报 C2。
  2. 脚本从被入侵的合法站点下载压缩包（常见 `updserc.zip`）解压至用户 `AppData\Local` 目录，并借助启动项与快捷方式建立驻留。
  3. 解压后的可执行文件通过 DLL 侧载加载恶意 .NET 加载器，由加载器唤起系统合法组件 `AddInProcess32.exe` 将 PureRAT（PureHVNC）程序集直接反射加载至内存（磁盘不落主木马文件）。
  4. PureRAT 通过 TLS 信道（`56001–56003` 端口）连接 C2 并动态拉取插件，窃取酒店员工的 Booking.com / Expedia 后台凭据、浏览器 Cookie、密码管理器与双因素验证数据，同时提供隐藏远程桌面（HVNC）接管能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术（全程后台静默执行）。

![阶段 3 实景（报告原图）："I Paid Twice" 活动中从 ClickFix 命令经 DLL 侧载与 AddInProcess32.exe 反射加载 PureRAT 的完整感染链](../../../assets/report_screenshots/p1_perm/www-sekoia-com-228c203364_5e86cfee.png)

#### 阶段 4：酒店后台易手与“无需二次付款”反话术收割真实住客

* **行为序列与强迫交互**：
  1. 窃得的酒店 Extranet 凭据与会话 Cookie 被投入地下市场（LolzTeam、Exploit.in、WWHClub 及 Telegram 机器人），经专用账号检测器校验有效性与活跃订单规模后转售或由同伙直接接管。
  2. 攻击者借助被控酒店官方 Booking.com 账号邮件或 WhatsApp 联系真实入住旅客，精准报出旅客姓名、酒店名称与真实入住起止日期，谎称“安全核验时系统无法验证您的银行卡，否则预订将被取消”。
  3. 话术特意强调“这不是付款、您无需付两次钱”，诱导住客点击受 Cloudflare Turnstile 掩护的仿冒 Booking.com / Expedia 验卡页面填写银行卡详情并完成银行推送或验证码确认，实则盗刷房费导致住客重复扣款（报告即以受害住客申诉邮件主题 `"I Paid Twice"` 命名）。
* **真实诱骗原话 / 界面文案**：

> **【冒充酒店管理员发送给真实住客的 WhatsApp 钓鱼话术原话】**
> * `"Hello, {TARGET NAME}, I am the administrator of Hôtel {REDACTED}, my name is {FAKE NAME}. My assistant tried to contact you today regarding your reservation from 2025-11-03 to 2025-11-06. We noticed an issue During the security check, the system was unable to verify your card details. As part of Booking new policy to improve booking security, some guests are now required to confirm that they are the legitimate cardholders and that their booking is valid. Please complete the verification process to prevent your reservation from being canceled. ... You need to fill the details and complete the process via push notification or code. This is not a payment, you do not need to pay twice. After verification, you will receive a verification code. I will be with you online to assist you Best regards"`（您好，我是某酒店管理员。我的助手今天曾就您 2025-11-03 至 2025-11-06 的预订联系过您。我们在安全检查时发现系统无法核验您的银行卡信息。根据 Booking 提升预订安全的新政策，部分住客需确认自己是合法持卡人且预订有效。请完成验证以免预订被取消……您需要填写信息并通过推送通知或验证码完成流程。这不是付款，您无需支付两次。验证后您会收到验证码，我将在线协助您。）

![阶段 4 实景（报告原图）：攻击者盗用酒店订单数据后在 WhatsApp 冒充酒店管理员向真实住客发送的银行卡验证钓鱼对话](../../../assets/report_screenshots/p1_perm/www-sekoia-com-228c203364_8096f618.png)

---

### 真实样本静态逆向与代码对抗特征

* **多跳隐蔽加载与无文件驻留**：加载器采用类似 QuirkyLoader 的 AOT 编译 .NET 架构，以用户目录下的无签名伪造元数据 DLL 实施侧载，并滥用 Windows 合法组件 `AddInProcess32.exe` 在内存中反射加载主体载荷，规避传统落盘特征查杀；其异常父进程关系、非正常对外网络连接及对系统根证书库的访问构成关键行为检测面。
* **模块化远控与保护壳**：PureRAT（PureHVNC）经 `.NET Reactor` 混淆保护，基于压缩序列化的加密 TLS 通道按需下发并内存加载 `PluginRemoteDesktop`（远控与截屏）、`PluginExecuting`（远程下发与内存注入）及定向凭据/钱包窃取插件，并与同作者的 PureLogs 窃密木马形成生态协同。
* **高阶战术归类**：核心行为集中于初始访问（Initial Access）、防御规避与执行（Defense Evasion / Execution）以及凭据窃取与远程控制（Credential Access / Command and Control）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sekoia: 'I Paid Twice' Phishing Targeting Booking.com Hotels](https://www.sekoia.com/blog/phishing-campaigns-i-paid-twice-targeting-booking-com-hotels-and-customers)
