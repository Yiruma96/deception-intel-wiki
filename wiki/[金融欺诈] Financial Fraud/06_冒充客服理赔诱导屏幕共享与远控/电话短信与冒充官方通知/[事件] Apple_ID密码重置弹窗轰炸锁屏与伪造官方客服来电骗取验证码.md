# [事件] Apple ID 密码重置弹窗轰炸锁屏与伪造官方客服来电骗取验证码

* **攻击类型**：密码框诱导 / MFA 疲劳弹窗轰炸与冒充官方客服语音/网关钓鱼（`iforgot.apple.com` 速率限制绕过锁屏轰炸、真实 Apple Support 工单滥用、主叫号码伪造、`FaceTime` 冒名来电及假冒结单网关 OTP 窃取）
* **活跃时间与地区**：2024 年 2 月–2026 年 7 月 · 全球 iPhone、iPad、Mac 与 Apple Watch 用户（高净值人群、科技创业者与加密资产持有者高发） · 已披露多起典型实战案件：2024 年 2–3 月出现单轮 **30 至 100+ 次**连续系统级弹窗锁死全生态设备（即使更换全新 iPhone 与新 iCloud 邮箱、或启用 28 位 Apple Recovery Key 仍持续触发）；2025 年 11 月演进为冒用官方接口创建真实支持工单（如 Case ID `102750168703`）触发官方 `@apple.com` 确认邮件并诱导访问假结单页，导致攻击者成功登录受害者 iCloud；2026 年 7 月演进为直接发起显示 `"Apple Support"` 或银行名称的 `FaceTime` 冒名来电，诱骗套取银行卡、网银凭据及一次性验证码洗空银行账户（或与 `DarkSword` 等未修复 iOS 浏览器漏洞组合实现全设备接管）
* **涉事软件与样本**：滥用官方密码找回入口 `iforgot.apple.com`、Apple 官方支持工单创建流程（触发真实 `@apple.com` 邮件与真实 Case ID `102750168703`）、数据经纪商档案库 `PeopleDataLabs`、伪造 Apple 官方客服主叫号码 `1-800-275-2273`、亚特兰大涉诈主叫号码 `(404) 926-3085`、冒名 `FaceTime` 通话（显示 `"Apple Support"` 或银行名）及持有效 HTTPS 证书的高仿结单网关 `https://appeal-apple.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（系统级密码重置弹窗轰炸与 2FA 警报制造恐慌）

* **行为序列与强迫交互**：
  1. **绕过速率限制触发 30–100+ 次阻塞式弹窗（2024 年 2–3 月多起案例）**：攻击者获取受害者邮箱与绑定手机号（经测试 `iforgot.apple.com` 在输入邮箱并完成 CAPTCHA 后会回显手机号末两位，填入完整手机号提交即会向所有关联设备推送重置弹窗），疑似绕过苹果速率限制在短时间内连续发起 **30 至 100+ 次**请求，使受害者名下所有 iPhone、Mac 与 Apple Watch 瞬间弹出系统级阻塞模态框——不逐一点完 `"Allow"` 或 `"Don't Allow"` 便无法正常使用设备。
     * **案例 A（Parth Patel，对话式 AI 创业者，2024 年 3 月 23 日）**：其 Apple Watch、MacBook 与 iPhone 同时被上百条系统弹窗淹没，手机完全无法执行其他操作，被迫逐一拒绝了 **100 余条**重置通知。
     * **案例 B（化名 Chris，加密货币对冲基金负责人，2024 年 2 月底）**：点击第一条弹窗的 `"Don't Allow"` 后紧接着连续收到约 **30 条**弹窗且持续数日；即便其前往 Apple Store 购买全新 iPhone 并用全新邮箱注册新 iCloud 账号，在 Genius Bar 现场仍继续收到系统弹窗——证实攻击锁定的是其账户关联的**手机号**。
     * **案例 C（化名 Ken，安全行业资深人士，2024 年初）**：凌晨 **12:30** 被 Apple Watch 弹窗震醒（尽管手表已开启夜间静音模式）；由于表盘屏幕尺寸限制，第一屏仅露出顶部按钮 **`"Allow"`**，受害者必须手动滚动表冠才能看到并点击下方的 **`"Don't Allow"`**，极易在半梦半醒或慌乱中误触。即便后续按苹果高级工程师建议开启了 28 位 **Apple Recovery Key**，弹窗仍每隔数日重复袭来。
  2. **多通道同步 2FA 验证码轰炸预热（2025 年 11 月 Eric Moret 案）**：2025 年 11 月 12 日（周三）**15:17**，受害者先收到一条真实 Apple 短信验证码，同时 iPhone、iPad 与 Mac 全线弹出 Apple ID 登录验证提醒；**15:18** 立即接到苹果官方免费号码打来的自动语音 2FA 播报电话——短信、弹窗与语音来电三管齐下，让受害者深信“账号正在被黑客疯狂爆破”。
* **真实诱骗原话 / 界面文案**：

> **【iOS / watchOS 系统级阻塞式密码重置弹窗（2024 轰炸样本）】**
> * `"Reset Password. Use this device to reset your Apple ID password."`（重置密码。使用此设备重置您的 Apple ID 密码。——按钮仅为 `"Allow"` 与 `"Don't Allow"`，Apple Watch 首屏优先露出 `"Allow"`）
>
> **【2025 年 11 月 15:17 触发的官方真实 2FA 短信（被攻击者借作恐慌前奏）】**
> * `"Your Apple Account Code is: 994977. Don’t share it with anyone."`（您的 Apple 账户验证码为：994977。请勿向任何人分享。）

![阶段 1 实景（报告原图）：Apple Watch 夜间收到的系统级 Apple ID 密码重置模态框，首屏仅显示 Allow，需滚动表冠才能露出 Don't Allow](../../../assets/report_screenshots/p2_cred/krebsonsecurity-com-ae0ffbc555_3739c4cf.png)

---

#### 阶段 2：诱导进入与权威背书建立（伪造官方客服来电、真实工单邮箱背书与冒名 `FaceTime`）

* **行为序列与强迫交互**：
  1. **伪造苹果官方热线来电与社工库精准报底（2024 变体）**：在受害者强忍烦躁拒绝上百条弹窗后，攻击者立即伪造苹果官方客服号码 **`1-800-275-2273`** 呼入手机（Parth Patel 案与 Chris 案均接获此类来电）；通话中，假客服听到受害者质疑后一边急促敲击键盘一边准确报出其大量个人隐私信息以博取信任（但 Parth Patel 要求核对账号姓名时，对方却报出了数据经纪商 `PeopleDataLabs` 档案库中错误关联给他的别名 `"Anthony"`，从而暴露了社工库来源）。
  2. **冒名创建真实 Apple Support 工单获取 `@apple.com` 官方确认邮件（2025 年 11 月 Eric Moret 案）**：
     * **15:21**：受害者接到来自亚特兰大号码 `(404) 926-3085` 的 28 秒短通话，对方自称 Apple Support，告知其账号正遭攻击并已为其建单，稍后回电。
     * **15:31**：同一号码再次呼入并展开长达 **25 分钟**的精准诱导；最关键的是攻击者**提前在苹果官网以受害者名义提交了真实的支持工单（Case ID: `102750168703`）**，并引导受害者打开邮箱核验刚刚收到的真实 `@apple.com` 官方建单确认邮件。随后假客服还先指导受害者“自行重置 iCloud 密码”且全程刻意**不索要**任何 2FA 验证码，彻底打消受害者疑虑。
  3. **无恶意代码直连 `FaceTime` 冒名来电（2026 年 7 月变体）**：攻击者直接向目标发起显示来电名称为 **`"Apple Support"`** 或受害者开户银行名称的 `FaceTime` 视频/音频通话，配合紧急账户告警或退款通知短信，利用 `FaceTime` 自带的苹果官方感建立比普通电话更高的可信度。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Apple Support 建单通知话术（Eric Moret 案，15:21 来电）】**
> * `"Your account is under attack. We’re opening a ticket to help you. Someone will contact you shortly."`（您的账户正遭受攻击。我们正在为您开启一份支持工单以提供协助，稍后将有专人联系您。）
>
> **【原文转述话术】**
> * 2024 年案例中，假客服在来电时向受害者声称其 Apple 账户正遭到攻击，需要通过电话“核验（verify）”一次性验证码来拦截恶意请求；2026 年 `FaceTime` 变体中，冒名来电者宣称受害者账户存在欺诈活动或技术故障，催促其立即配合核验。

---

#### 阶段 3：端内强迫交互与假结单网关 / `FaceTime` 验证码收割

* **行为序列与强迫交互**：
  1. **直接电话套取短信重置码（2024 变体）**：假客服在赢得信任后，后台同步触发真实的 Apple ID 密码重置短信一次性验证码（OTP），并要求受害者在通话中口述该 6 位数字“用于核验拦截”。
  2. **短信推送假冒 HTTPS 结单网关诱填“结单确认码”（2025 年 11 月 Eric Moret 案）**：在受害者完成自主改密并放下戒心后，假客服以“需要关闭刚才的官方支持工单”为由发送含钓鱼链接的短信，引导进入带有有效 HTTPS 证书的高仿苹果支持页面 **`https://appeal-apple.com`**；页面先要求输入真实工单号（假客服还主动念出工单号后 4 位与官方邮件核对以强化真实感），随后动态展示实时进度条营造“正在安全闭环”的心理暗示：
     * `✅ Ticket Opened`
     * `✅ Account Frozen`
     * `✅ Password Changed`
     * `➡️ Ticket Closing`
     紧接着假客服预告即将收到“关闭工单确认码”，网页同步切换为熟悉的 **6 位数字输入框**，受害者将手机收到的真实 Apple Validation 短信验证码填入网页提交。
  3. **`FaceTime` 施压套取银行卡、网银凭据与远程控制权限（2026 年 7 月变体）**：假客服在 `FaceTime` 通话中施压要求受害者“核验”银行卡号、网上银行登录凭据或 Apple ID 信息、交出一次性验证码，或在部分案例中诱导安装远程访问软件。
* **真实诱骗原话 / 界面文案**：

> **【诱导进入假结单网关与提交验证码的短信及话术（Eric Moret 案）】**
> * `"You should receive a text with a link to close your case."`（您很快会收到一条包含关闭工单链接的短信。——通话话术）
> * `"The agent on the line has initiated a ticket closing gateway: https://appeal-apple.com"`（在线客服已为您发起工单关闭网关：https://appeal-apple.com ——短信原文）
> * `"You will now receive a confirmation code to close the ticket."`（您现在将收到一条用于关闭该工单的确认码。——假客服诱填 OTP 原话）
>
> **【假结单页 `appeal-apple.com` 状态列表文案】**
> * `✅ Ticket Opened`（工单已开启）
> * `✅ Account Frozen`（账户已冻结）
> * `✅ Password Changed`（密码已更改）
> * `➡️ Ticket Closing`（工单关闭中）

---

#### 阶段 4：窃密、盗刷与接管收割

* **行为序列与强迫交互**：
  1. **异地设备瞬时登录 iCloud（Eric Moret 案，15:47）**：受害者在 `https://appeal-apple.com` 填入真实 6 位验证码数秒后，立即收到苹果官方邮件告警，显示一台不属于自己的 `Mac mini (2024)` 已成功登录其 iCloud 账户；假客服仍强辩称这是安全流程中的预期环节和标准程序，但受害者察觉 `appeal-apple.com` 并非 `apple.com` 子域名，当即再次独立修改密码并拒绝继续操作，攻击者随即挂断电话、退出 `Mac mini` 并将钓鱼站跳转至 Google。
  2. **篡改密码、远程抹除锁机与资金洗空**：一旦受害者未及时警觉，攻击者在拿到一次性验证码后立即重置 Apple ID 密码并开启 Apple Recovery Key 或踢出原机主全部受信设备，远程触发 **Find My 抹除锁定**使受害者彻底失联；进而接管 **iCloud 钥匙串（Keychain）**中保存的密码、绑定的加密钱包与银行账户凭据，或在 `FaceTime` 线直接凭借套取的网银凭据与 OTP 转空银行账户资金。
* **真实诱骗原话 / 界面文案**：

> **【官方异地登录告警邮件与假客服临场敷衍话术（Eric Moret 案，15:47）】**
> * `"Your Apple Account was used to sign in to iCloud on a Mac mini (2024)."`（您的 Apple 账户已被用于在 Mac mini (2024) 上登录 iCloud。——苹果官方邮件告警原文）
> * `"expected as part of the security process"` / `"standard procedure"`（属于安全流程中的预期操作 / 标准程序——假客服掩盖异地设备登录的辩解原话）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [KrebsOnSecurity: Recent 'MFA Bombing' Attacks Targeting Apple Users (2024-03-26)](https://krebsonsecurity.com/2024/03/recent-mfa-bombing-attacks-targeting-apple-users)
  * [Malwarebytes: MFA Bombing Taken to the Next Level Against Apple Users (2024-03)](https://www.malwarebytes.com/blog/news/2024/03/mfa-bombing-taken-to-the-next-level)
  * [Eric Moret Incident Write-Up: Apple Support Real Case ID & Ticket Closing Gateway Phishing (2025-11)](https://medium.com/@eric.moret/i-almost-lost-my-apple-account-to-the-most-sophisticated-phishing-attack-ive-ever-seen-cff92a470950)
  * [Malwarebytes: Warning — Scammers Are Using FaceTime Impersonating Apple Support to Empty Bank Accounts (2026-07)](https://www.malwarebytes.com/blog/news/2026/07/warning-scammers-are-using-facetime-to-empty-bank-accounts)
