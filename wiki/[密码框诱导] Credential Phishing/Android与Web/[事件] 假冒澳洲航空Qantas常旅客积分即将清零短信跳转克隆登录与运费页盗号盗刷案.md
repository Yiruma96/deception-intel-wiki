# [事件] 假冒澳洲航空Qantas常旅客积分即将清零短信跳转克隆登录与运费页盗号盗刷案

* **攻击类型**：密码框诱导（Credential Phishing）· 品牌仿冒 SMS/邮件/WhatsApp/社媒多渠道钓鱼、多步常旅客登录及支付信息套取
* **活跃时间与地区**：2025年1月–2026年10月（Scamwatch 于 2026年2月9日发布专项警报并追溯自 2025年8月起的仿冒浪潮；Qantas 官方安全通告完整记录自 2025年1月延续至 2026年10月的各波次变体） · 澳大利亚为主，波及新西兰及日本等全球 Qantas 旅客 · 原文未披露总发案数与总涉案金额，但披露诱饵中出现 `30,152` 奖励积分（2026年4月）、`7,500` 与 `30,000` 奖励积分（2025年2月）、`$99.5 AUD` / `$99.50 AUD` 礼品券（2025年5月）以及 `$2,240.00` 虚假理赔和解金（2026年7月，附伪造保单参考号格式如 `QTP-2026-449182` 与 `QF-INS-27501`）
* **涉事软件与样本**：伪装品牌涵盖 Qantas（澳洲航空）、Qantas Frequent Flyer（澳航常旅客计划）、Qantas Marketplace、Qantas Pay / Qantas Money（Qcard）、Qantas Hotels & Holidays 住宿合作伙伴及 Qantas Travel Protection（旅游保险）；仿冒发件显示名包含 `Qantas`、`QANTAS`、`QFF`、`QantasMoney`（澳大利亚 ACMA 实施 Sender ID 强制注册后，未注册仿冒短信在设备端显示为 `Unverified`）、`Qantas-Digital-Services`、`Q.A.N.T.A.S`；捕获的非官方发件域名与钓鱼域名包括 `https://qantascredit-home.my/info`、个人 Gmail 邮箱、`no-reply@wufoo.com`、`erami@capdata-osmozium[.]com`、`drcoindreau[.]com`、`novatools[.]com`、`mssqatar.com`、`customeer-serviceeee@somedomain[.]com`，以及官网预警的典型仿冒域名形式 `qantas.net`、`qantas.biz`、`qantas-secure.com`；同步存在高仿 X 账号（`Qantas`）、高仿 Facebook 客服页（`Qantas Airlines Customer Service`）及投放于搜索引擎与社媒的虚假客服电话；窃取目标包括常旅客会员号、姓氏、账户密码、安全 PIN 码、一次性验证码（OTP）、Passkey 与关联的个人 Google/Apple 账号凭据、Qantas Pay 卡片详情与信用卡/银行账户信息

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（短信、邮件、WhatsApp、虚假社媒与搜索电话）

* **行为序列与强迫交互**：
  1. **SMS 短信与 Sender ID 伪装（含链接激活绕过）**：不法分子利用未注册或被滥用的品牌 Sender ID（如伪装 `Qantas`、`QANTAS`、`QFF`、`QantasMoney`，在澳大利亚监管新规下未注册发送方会显示为 `Unverified`）群发常旅客积分即将过期、已中奖神秘礼盒待安排配送、专属礼遇或卡片暂时冻结等紧急短信；部分“卡交易冻结”短信甚至直接出现在用户手机上合法 Qantas 历史短信会话的同一线程下方以混淆视听。在 2026年4月的积分过期短信变体中，短信还特意要求收件人回复 `'Y'` 后关闭并重新打开短信界面以激活链接，借由用户主动交互绕过设备端对陌生发送方链接的拦截限制。
  2. **高仿品牌钓鱼邮件**：攻击者盗用 Qantas、Qantas Pay 及 Qantas Money 官方徽标与配色，将发件人显示名伪装为 `Qantas-Digital-Services` 或 `Q.A.N.T.A.S`，但实际从个人 Gmail 或无关域名（如 `wufoo.com`、`capdata-osmozium[.]com`、`drcoindreau[.]com`、`novatools[.]com`、`mssqatar.com`）发信，围绕“奖励积分待确认”“待处理退款”“账户即将被删除或停用”“服务中断预警”“异常登录验证”“服务条款更新”“$99.50 AUD 礼券”及“$2,240.00 旅游保险理赔和解（附带绿色的 'approved' 认证样式及伪造参考号 `QTP-2026-449182` / `QF-INS-27501`）”等主题制造紧迫感。
  3. **WhatsApp 酒店核验、虚假社媒与搜索广告电话**：2026年9月起新增针对 Qantas Hotels & Holidays 旅客的 WhatsApp 消息，引用真实入住/预订情境并附倒计时或取消威胁催促点击验证；另有团伙在 X（原 Twitter）、Facebook 运营高仿客服账号，或在 Google 搜索结果及社媒帖子中投放虚假 Qantas 客服电话诱使旅客主动拨打。
* **真实诱骗原话 / 界面文案**：

> **【2026年4月积分过期钓鱼短信逐字原话】**
> * `"Your QANTAS plus rewads points will be expired soon. Check https://qantascredit-home.my/info before its gone."`（您的 QANTAS plus 奖励积分即将过期。请在失效前访问 https://qantascredit-home.my/info 查看。）
> * `"Qantas Frequent Flyer: Your 30,152 Award Points Expire"`（澳洲航空常旅客：您的 30,152 奖励积分即将过期）
> * 短信主题：`"Award Points Expire"`（奖励积分过期）
>
> **【2025年6月–2026年5月其他波次钓鱼短信原话与主题】**
> * 2026年5月银行卡冻结短信：`"Your card has been temporarily suspended..."`（您的卡片已被暂时停用……） / `"Your card has been frozen..."`（您的卡片已被冻结……）
> * 2025年10月特权短信：`"Congrats your Perk! Due to your Record, you are entitled to a New MVP W.P.! Claim it here: <link>"`（恭喜您的专属礼遇！根据您的记录，您有资格获得一份新的 MVP W.P.！点击此处领取：<链接>）
> * 2025年6月短信主题及催促语：`"You've won our mystery box this week"`（您赢得了本周我们的神秘礼盒）、`"Notification from Qantas Marketplace"`（来自 Qantas Marketplace 的通知）、`"You have uncollected Points"`（您有未领取的积分）、`"Click the link"`（点击该链接）、`"Open/Click the link"`（打开/点击该链接）
>
> **【2025年1月–2026年10月各波次钓鱼邮件主题原话】**
> * 2026年7月奖励积分：`"Your Bonus Points Allocation Is Pending - Ref [reference number]"`（您的奖励积分分配待确认 - 参考号 [编号]）
> * 2026年6月退款与删号：`"Update regarding your recent refund"`（关于您近期退款的更新）、`"Your account is set for deletion"`（您的账户已安排删除）
> * 2026年5月账户停用与资料完善：`"Your profile has been deactivated"`（您的个人资料已被停用）、`"Accordingly, you will be unable to use your points"`（因此您将无法使用您的积分）、`"Please complete your profile"`（请完善您的个人资料）
> * 2026年2月账户安全：`"Avoid Service Interruption."`（避免服务中断。）
> * 2025年10月异常登录：`"Loyal Traveller – Unexpected Login"`（尊贵旅客——异常登录）、`"Alert: Login Attempt Unrecognized – Qantas Frequent Flyer"`（警报：未识别的登录尝试——澳洲航空常旅客）
> * 2025年8月旅行积分兑现：`"Convert to Cash Now"`（立即兑换为现金）、`"Important Information about Expired Travel Credit"`（关于已过期旅行积分的重要信息）、`"Loyalty Reward"`（忠诚度奖励）、`"Take action now and Claim your refund"`（立即行动并申请您的退款）、`"The details of your reward"`（您的奖励详情）
> * 2025年5月礼券：`"$99.5 AUD Gift Coupon is waiting!"`（99.5澳元礼品券正等待领取！）、`"Claim Your Exclusive $99.50 AUD Gift Today!"`（今日立即领取您的专属99.50澳元礼品！）、`"Your Exclusive vouchers still unredeemed"`（您的专属代金券尚未兑换）
> * 2025年2月奖励积分：`"Thank You! Claim Your 7,500 Bonus Points"`（感谢您！领取您的 7,500 奖励积分）、`"Big News! You've just won an amazing 30,000 Qantas Points!"`（重磅消息！您刚刚赢得了惊人的 30,000 澳航积分！）
> * 2025年1月条款更新：`"Update to our new terms of service"`（更新至我们的新服务条款）、`"Our New terms and conditions"`（我们的新条款与条件）、`"Important message about your account"`（关于您账户的重要消息）、`"Updated privacy terms"`（已更新的隐私条款）、`"Essential details about your account"`（关于您账户的关键详情）
>
> **【原文转述话术】**
> * 短信或邮件以紧迫口吻催促收件人立即点击链接，以办理申请退款（`"claim a refund"`）、领取礼物（`"claim a gift"`）或兑换即将过期的积分（`"redeem points that are about to expire"`）；2026年10月 Qantas Pay 邮件则威胁称若不立即验证邮箱激活资料，账户将继续处于停用状态或被删除；2026年6月 Qantas Money 邮件威胁称若未在 7 月 1 日前完成强制更新，账户将被删除且资金将被冻结；2026年4月部分短信指示收件人回复 `'Y'` 并关闭重开短信以激活链接。

#### 阶段 2：诱导点击并跳转至高仿品牌钓鱼门户

* **行为序列与强迫交互**：
  1. 受害者点击短信中的恶意链接（如 `https://qantascredit-home.my/info`），或点击邮件/WhatsApp 中的高仿行动号召按钮，被重定向至非 Qantas 官方的钓鱼网站（外观完全复刻 Qantas Frequent Flyer、Qantas Pay 或 Qantas Travel Protection 的页面视觉风格、Mastercard 卡片图标或“已批准”证书样式）。
  2. 在 2026年7月旅游保险理赔变体中，克隆网页向受害者展示伪造的和解证书、参考号、理赔金额（如 `$2,240.00`）与追踪信息，诱导点击审阅与接收按钮进入后续表单；在 2026年6月退款变体中，页面先展示“退款金额处于暂扣/待处理状态（on hold）”的提示界面，引导进入多步验证流程。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件与克隆着陆页按钮及催促文案】**
> * `"Verify Now"`（立即验证）
> * `"Review Settlement"`（审阅和解协议）
> * `"View My Points"`（查看我的积分）
> * `"Verify & Claim Refund"`（验证并申请退款）
> * `"Update now"`（立即更新）
> * `"Unlock Qcard"`（解锁 Qcard）
> * `"Claim Now"`（立即领取）
> * `"Claim My Bonus Points"`（领取我的奖励积分）
> * `"Click this link"`（点击此链接）
> * 常见紧迫警告语：`"action required"`（需要操作）、`"your account will be locked"`（您的账户将被锁定）、`"claim your prize now"`（立即领取您的奖品）

#### 阶段 3：克隆登录框与多步身份认证凭据套取

* **行为序列与强迫交互**：
  1. 在跳转后的高仿 Qantas 登录界面或“账户验证”表单中，页面按步骤向受害者索取常旅客账户登录信息。以 2026年6月退款钓鱼页为例，攻击者设计了高度还原 Qantas 界面的多步页面（登录页 → 验证表单 → 支付方式页），首先采集**常旅客会员号（Frequent Flyer membership number）、姓氏（last name）与账户安全 PIN 码**，并在短信/邮件及网页交互中同步套取密码及**一次性动态验证码（OTP）**。
  2. 在 2026年9月“虚假账户限制（fake account restriction）”电话与邮件联动骗局中，克隆登录页不仅伪装成 Qantas Frequent Flyer 登录框，还同时提供 **Passkey、Google 或 Apple 账号一键登录**入口，诱导受害者输入其个人 Google 或 Apple 账户凭据，从而将攻击面从航司账户延伸至受害者的第三方主流生态账号。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2026年9月账户受限变体：攻击者通过电话与邮件冒充 Qantas 告知客户其账户已被施加限制（restriction），引导访问高仿 Qantas 网站，页面提示客户通过 Passkey、Google 或 Apple 登录其账户以解除或核验账户状态。
> * 2026年6月退款变体：克隆网页展示高仿登录页与验证表单，声称需要核验常旅客会员号、姓氏及安全 PIN 码以确认账户身份。

#### 阶段 4：支付方式核验与信用卡/资金双重收割

* **行为序列与强迫交互**：
  1. 完成常旅客登录凭据输入后，多步克隆网站（如 2026年6月退款钓鱼页、2026年10月 Qantas Pay 验证页、2026年2月账户保护页及 2025年6月神秘礼盒配送短信页）进一步弹出“确认支付方式（confirm your payment method）”或“更新信用卡详情 / 核验 Qantas Pay 卡片 / 安排礼盒配送”表单，采集受害者的**信用卡号、Qantas Pay 卡片详情与银行账户信息**，实现账号盗取（常旅客里程与积分盗用）与银行卡资金盗刷的双重收割。
  2. 在“虚假 Qantas 客服电话”变体中，若受害者拨打搜索结果或社媒帖子中的假客服号码，冒充客服的诈骗分子会在通话中直接以办理**航班改签（flight changes）**或其他服务为由要求受害者现场付款，直接实施资金诈取。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2026年6月退款钓鱼页在完成登录与验证表单后，在第三步“支付方式”页面要求受害者确认其支付方式（`"confirm your payment method"`）以收取所谓的待领退款，借此套取信用卡详细信息。
> * 2025年6月神秘礼盒短信催促受害者点击链接以安排中奖神秘礼盒的配送（`"schedule the delivery of a mystery box they have won"`）；2026年2月“Avoid Service Interruption”邮件及 2026年10月 Qantas Pay 邮件则要求客户快速更新个人资料与支付卡详情以避免账户服务中断或被永久停用；虚假客服电话中则要求客户为航班改签或其他服务支付费用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam alert: Qantas impersonation scam - Scamwatch Australia](https://www.scamwatch.gov.au/about-us/news-and-alerts/scam-alert-qantas-impersonation-scam)
  * [Cyber safety and latest scams | Qantas Official](https://www.qantas.com/en-jp/help/cyber-safety-scams)
