# [事件] 假冒Expedia与Agoda信用卡验证失败限时取消酒店预订跳转克隆页盗刷案

* **攻击类型**：供应链信息窃密接管 + 平台内站内信/邮件高仿钓鱼（冒充酒店与在线旅游预订平台窃取信用卡及 3DS 验证信息）
* **活跃时间与地区**：2024 年 10 月–2026 年初持续活跃（Akamai 披露二阶段酒店住客钓鱼链；Lock Pub 统计显示 2025 年酒店预订类钓鱼邮件激增逾 **45%**）· 全球范围（重点在节假日与旅游旺季针对在线酒店预订平台旅客）
* **涉事软件与样本**：
  * **被冒充与波及的预订平台**：`Booking.com`、`Expedia`、`Hotels.com`、`Airbnb`（以及各涉事酒店自身客服身份）
  * **核心钓鱼域名与恶意基础设施（Akamai 披露 IOC）**：
    * 攻击者 IP：`91.215.40[.]30`、`91.215.40[.]22`
    * 仿冒 Booking / Expedia / Airbnb 钓鱼域名与隧道：`booking.guest-approve[.]info`（示例钓鱼链接 `https://booking.guest-approve[.]info/reservation/606667156`）、`static.wakkofkznmartyxa3244[.]site`、`booking.id3410894[.]com`、`booking.id90152861[.]com`、`booking.id48088277[.]date`、`com-id809712[.]com`、`booking.id301628951[.]date`、`booking.com-id2435142[.]info`、`booking.id61189387[.]date`、`booking.id11853502[.]date`、`booking.transaction-accept[.]info`、`booking.id60157261[.]date`、`booking.request-reservation[.]cloud`、`booking.com.id8535029[.]date`、`booking.check-reservation[.]info`、`booking.reservation-approve[.]info`、`booking.com.id17825117[.]date`、`booking-confirmation[.]date`、`booking.transaction-confirmation[.]info`、`expedia.id23725813[.]top`、`expedia-book[.]cloud`、`booking.id19045617[.]info`、`booking.id90134267[.]com`、`booking.reserved-operation[.]info`、`booking.transaction-confirm[.]com`、`booking.operation-3ds[.]one`、`7870512.ngrok[.]io`、`booking.account-guest[.]com`、`booking.transaction-secure[.]info`、`booking-verification[.]su`、`98link[.]cc`、`booking.reservation-3ds[.]info`、`booking.reservation-accept[.]info`、`airbnb-reservation[.]cloud`、`booking.approve-reservation[.]info`、`booking.check-request[.]info`、`95link[.]cc`、`Booking.request-reservation[.]info`
    * 形近邮箱伪造域示例（Lock Pub）：`@b00king.com`、`@booking-verify.com`
  * **恶意脚本哈希（SHA-256）**：`1076c3e6437cab5975064c1525c516e2b1707c1f0fdc5edbadd6610e6a13d275`（攻击者混淆 JavaScript）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：信息窃密木马先行攻陷酒店端预订系统（或批量发送仿冒确认邮件）

* **行为序列与强迫交互**：
  1. **精准供应链前哨（Akamai 披露二阶段机制）**：攻击者首先在在线预订平台提交真实订房请求并选择“到店付款（pay at hotel）”选项，随后向目标酒店发送一系列语气紧急、看似诚恳的邮件，附带所谓“照片（photos）”链接——实为可执行的**信息窃密木马（Infostealer）**。
  2. **劫持官方站内信权限**：酒店员工运行恶意程序后，攻击者成功窃取酒店后台凭据，从而直接接管了**预订平台内部与真实住客沟通的官方消息通道**。这也导致“只在平台官方站内信沟通”这一传统安全建议在本次攻击中失效。
  3. **大规模仿冒邮件平行投放（Lock Pub 补充变体）**：除劫持酒店站内信外，同类团伙亦使用 `@b00king.com`、`@booking-verify.com` 等形近域名及短链接，在夏季、圣诞及春假等旅游高峰期大批量发送伪造订单确认或修改通知邮件。
* **真实诱骗原话 / 界面文案**：

> **【攻击者诱骗酒店运行的木马邮件话术】**
> * **【原文转述话术】**：攻击者伪装成预订住客，以“到店付款”下单后发送语气紧急且看似真挚的邮件，诱导酒店工作人员点击查看所谓的 `"photos"`（照片）附件链接以触发信息窃密木马。

#### 阶段 2：在官方消息通道或高仿邮件中以“24 小时内取消预订”制造恐慌

* **行为序列与强迫交互**：
  1. **冒充酒店发起可信直连**：拿到酒店后台权限的攻击者，直接通过预订平台自身的官方站内信系统向已真实下单的旅客发送消息。由于消息确确实实来自平台内部对话框，且专业度极高、模仿酒店真实客服措辞，住客极易放下戒备。
  2. **限时取消与多变体话术逼迫**：消息核心围绕“信用卡预授权/重新验证失败”展开，威胁若不在 **24 小时内** 完成验证，其即将成行的酒店预订将被自动取消，并在正文中嵌入指向克隆验证域（如 `https://booking.guest-approve[.]info/reservation/606667156`）的按钮或链接。
  3. **衍生平行诱骗变体（Lock Pub 归类）**：同类酒店钓鱼还同时采用“重复扣费退款/补偿代金券”、“冒充民宿/酒店要求平台外转账享折扣”、“撰写评价赚取积分”等分支剧本，诱导旅客点击链接或脱离官方担保支付。
* **真实诱骗原话 / 界面文案**：

> **【假冒平台/酒店客服站内信与钓鱼邮件原话】**
> * `"Your reservation will be cancelled in 24 hours unless you verify your payment details."`（除非您验证您的付款信息，否则您的预订将在 24 小时内被取消。）
> * `"Your Booking.com reservation requires card re-verification. Complete within 24h or your booking will be cancelled."`（您的 Booking.com 预订需要重新验证银行卡。请在 24 小时内完成，否则您的预订将被取消。）
> * `"Expedia: Payment processing error for reservation #1234567. Update payment method now."`（Expedia：预订号 #1234567 付款处理错误。请立即更新付款方式。）
> * `"re-confirm their credit card"`（重新确认其信用卡信息——Akamai 披露站内信核心诉求）
>
> **【衍生退款/平台外交易/刷评钓鱼原话】**
> * `"You were double-charged"` / `"Claim your compensation voucher"`（您被重复扣款了 / 领取您的补偿代金券）
> * `"pay outside the platform for a discount."`（通过平台外付款可享折扣）
> * `"Write a review and earn reward points"`（撰写评价即可赚取奖励积分）
> * `"Dear Customer"` / `"Within 24 hours,"` / `"Immediately"` / `"last room available"` / `"limited-time special rate"`（尊敬的客户 / 24 小时内 / 立即 / 最后一间可用客房 / 限时特惠价）

#### 阶段 3：点击链接触发混淆脚本与环境指纹反分析校验

* **行为序列与强迫交互**：
  1. 住客担心预订作废，点击站内信或邮件中的伪造验证链接（如 `https://booking.guest-approve[.]info/reservation/606667156`）。
  2. 页面加载一段经过复杂 Base64 与变量名混淆的恶意 JavaScript 脚本（SHA-256：`1076c3e6437cab5975064c1525c516e2b1707c1f0fdc5edbadd6610e6a13d275`）。
  3. 该脚本在浏览器端执行多重环境探测与反分析校验，采集 `window`、`document`、屏幕尺寸及浏览器能力特征并回传攻击者服务器，确认访问者为真实目标终端而非安全沙箱或分析人员后，才放行重定向至高仿支付钓鱼页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高仿克隆支付页套取信用卡与 3DS 验证码，辅以假客服实时固信

* **行为序列与强迫交互**：
  1. 通过前置环境校验后，受害者浏览器渲染出高仿 **Booking.com**（或对应平台如 Expedia、Airbnb）官方支付结账界面的钓鱼网页，要求重新填写并提交信用卡号等全套支付信息（IOC 域名中亦包含 `booking.operation-3ds[.]one`、`booking.reservation-3ds[.]info` 等专门针对 3D Secure 动态验证的页面域）。
  2. 为打消住客在输入敏感卡密时的最后疑虑，攻击者还在克隆钓鱼网站内集成了**智能聊天客服通道（smart-chat support channel）**，实时应答受害者提问以增强页面真实感与可信度。
  3. 受害者一旦提交卡密或平台账号凭据，资金即遭盗刷或账户被接管。
* **真实诱骗原话 / 界面文案**：原文未披露克隆页表单内更细粒度的逐字文案（其核心诉求与步骤 2 保持一致，即要求重新输入并确认信用卡付款信息）。

---

### 真实样本静态逆向与代码对抗特征

* **反分析与环境指纹混淆脚本（Akamai 逆向解析）**：
  * **样本哈希（SHA-256）**：`1076c3e6437cab5975064c1525c516e2b1707c1f0fdc5edbadd6610e6a13d275`
  * **Base64 与混淆控制流**：脚本整体采用复杂的 JavaScript Base64 编码混淆。第一部分为接收两个参数（`_0x372138` 与 `_0x55e2f4`）的自调用函数，内部在 `try-catch` 代码块中嵌入复杂数学运算循环，并依赖恒真条件 `!![]` 控制持续执行流程，以此干扰静态分析与动态调试。
  * **浏览器指纹采集与回传**：函数内部声明 `_0x178a26`、`_0x4c868a` 等变量并定义 `_0x36fa19` 函数，专门读取客户端 `window` 与 `document` 对象属性及屏幕/浏览器特征，汇总存入 `_0x4c868a` 数据对象后通过 `POST` 请求发送至攻击者后端；只有通过后端安全校验的客户端才会被下发重定向路径并展示仿冒支付页。
* **伪造设施命名模式**：大量利用 `booking.<动作/状态>-<id>.<tld>`（如 `guest-approve[.]info`、`transaction-accept[.]info`、`operation-3ds[.]one`、`expedia.id23725813[.]top`、`airbnb-reservation[.]cloud`）及 `7870512.ngrok[.]io`、`98link[.]cc`、`95link[.]cc` 等内网穿透与短链服务进行轮换托管。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unmasking a Sophisticated Phishing Campaign That Targets Hotel Guests - Akamai](https://www.akamai.com/blog/security-research/sophisticated-phishing-campaign-targeting-hospitality)
  * [Hotel Booking Confirmation Phishing — How to Spot Fake Reservation Emails - Lock Pub](https://lock.pub/en/blog/hotel-booking-phishing-prevention)
