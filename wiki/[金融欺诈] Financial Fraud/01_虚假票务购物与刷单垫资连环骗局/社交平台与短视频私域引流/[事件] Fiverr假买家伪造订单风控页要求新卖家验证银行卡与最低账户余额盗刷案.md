# [事件] Fiverr假买家伪造订单报错截图与假客服诱导验证银行卡及二维码站外钓鱼案

* **攻击类型**：自由职业平台社工钓鱼（Platform Phishing） / 二维码绕过过滤外链引导、伪造付款报错索要隐私与假冒官方客服“银行卡验证”盗刷
* **活跃时间与地区**：2024 年 11 月至 2025 年 11 月（Bitdefender 与 Norton LifeLock 持续披露活跃于 Fiverr 自由职业者生态的复合型欺诈手法） · 全球范围（面向全球 Fiverr 买家与卖家，案例主要出自国际自由职业者社区） · 定量指标：典型站外引流骗局开出高达 `$4,000`（约 4,000 美元视频剪辑外包报价）或每页 `$25`（批量文档项目）的高额虚假报酬；另有买家下单纠纷与拒付案件涉及 `40,000` 词非虚构书籍代写（其中 `30%` 为抄袭内容）及单笔订单多达 `5` 次恶意无理改稿
* **涉事软件与样本**：
  * **涉事平台与引流渠道**：合法自由职业交易平台 `Fiverr` 站内收件箱（Inbox）、第三方即时通讯引流目标 `Telegram`（`@name`）与 `WhatsApp`、外部电子邮件
  * **关键欺诈载体**：伪造买家付款报错截图（含虚构“卖家邮箱”必填输入框）、消息内嵌钓鱼二维码（QR Codes，用于绕过 Fiverr 站内 URL 链接拦截过滤器）、无官方“绿色认证徽章（green badge）”的假冒 Fiverr 官方客服账号、外部信用卡/借记卡验证钓鱼表单
  * **平台真实收款与安全机制对照**：Fiverr 官方支持 `Fiverr Balance`、`Credit card`、`Debit card`、`Apple Pay`、`Google Pay`、`iDeal`、`PayPal`、`PayPal Pay Later`、`Venmo` 与 `Wire Transfer`，属 Level 1 PCI-DSS 认证平台，正常收款与账务核验绝不向卖家索要邮箱或要求绑定/验证银行卡

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准筛查目标与“试探/高薪招聘”站内破冰

* **行为序列与强迫交互**：
  1. **试探响应（Fishing for a response）**：欺诈者使用新注册且缺乏历史卖家评价的买家账号，在 Fiverr 站内向自由职业者发送仅包含简短问候语（如 `"hey"` 或 `"hi"`）的消息试探活跃度，筛选回复意愿强的新手或急于接单的卖家。
  2. **高薪外包群发诱饵（Fake Job Offers）**：欺诈者批量群发看似正式的招聘私信，谎称浏览过卖家资料并认定其非常适合手头的“待定自由职业项目”，开出诱人的固定单价（如每页 `$25`）或接近 `$4,000` 的整包大单，并制造紧迫感促使卖家尽快对接。
* **真实诱骗原话 / 界面文案**：

> **【站内首轮试探消息原话】**
> * `"hey"` / `"hi"`
>
> **【Bitdefender 披露的 Fiverr 站内虚假高薪招聘私信原话样本】**
> * `"Hello 👋 I'm a recruiter from _____, I'm sorry I had to text you this way, I checked your profile and got to notice you will be perfect for our pending freelance job. Briefly, the Projects are different pages with same price of $25 per page, we hope to hire you! If you are interested kindly reach our manager on Telegram (@name). He will direct you on the Project. We hope to hear from you soon. Thank you 😊"`（你好 👋 我是来自 _____ 的招聘专员，抱歉以这种方式给你发消息，我查看了你的个人主页，发现你非常适合我们手头待开展的自由职业项目。简而言之，该项目包含不同页面，统一按每页 25 美元计价，我们希望能聘用你！如果你感兴趣，请通过 Telegram（@name）联系我们的经理，他会为你指导项目细节。期待尽快收到你的回复。谢谢 😊）

#### 阶段 2：借“结账报错截图”与二维码绕过平台风控并诱导脱离平台

* **行为序列与强迫交互**：
  1. **伪造付款报错截图索要联系信息（Reddit 真实案例）**：当卖家按流程准备接单时，假买家在 Fiverr 消息中声称自己在平台付款环节遇到了报错，并直接发来一张**伪造的结账页面截图**——图中刻意修图添加了一个提示“需要填写卖家电子邮件地址”的表单栏，以此逼迫卖家交出个人邮箱、电话或住址（另有话术谎称因“税务目的（tax purposes）”或“更高效沟通项目细节”需要获取卖家邮箱/WhatsApp）。
  2. **消息发送二维码（QR Codes in Messages）绕过链接过滤**：由于 Fiverr 平台消息系统会对直接发送的可疑外部钓鱼网址进行自动拦截，攻击者将钓鱼网站链接编码为**二维码图片**发送至站内聊天框，诱导卖家使用手机扫码访问外部恶意站点或下载恶意附件。
  3. **高额报价诱骗切换 WhatsApp/PayPal 交易（Reddit 真实案例）**：一名新注册的 Fiverr 买家账号联系一名视频剪辑自由职业者，提出将沟通转移至 WhatsApp，并承诺支付近 `$4,000` 的视频剪辑报酬，声称将通过 PayPal 或银行转账直接打款，一旦脱离平台监管，卖家既失去 Fiverr 托管保障，又暴露于后续钓鱼攻击之下。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪造付款报错与税务索密说辞）】**
> * 假买家声称在支付过程中遇到错误（`"faced an error during payment"`），并发送一张显示需要填写卖家邮箱栏位的伪造截图向卖家索要邮箱地址；另有欺诈者声称需要卖家的邮箱、电话或地址用于“税务目的”（`"tax purposes"`）、“解决付款问题”或“更高效地分享项目细节并沟通”。
> * 新注册买家账号以近 `$4,000` 视频剪辑项目为诱饵，要求卖家转移至 WhatsApp 继续沟通并承诺通过 PayPal 或银行转账付款。

#### 阶段 3：假冒官方客服与“银行卡验证”钓鱼页窃取金融凭据

* **行为序列与强迫交互**：
  1. **假冒 Fiverr 官方客服（Fiverr support scams）**：攻击者通过私信或被引导至的外部渠道冒充 Fiverr 官方支持团队（实际账号用户名旁并无 Fiverr 官方新增的绿色认证徽章），以“账户存在异常问题”或“账户需要完成核验”为由制造紧急氛围，诱导卖家提交账户登录凭据或个人敏感信息（PII）。
  2. **信用卡/借记卡验证骗局（`"Verify your card scam"`）**：在成功将卖家引导至外部钓鱼网站（通过二维码或伪造客服工单外链）或邮件回复链后，攻击者声称卖家账户/收款功能必须通过信用卡或借记卡进行身份或账户验证，诱导受害者在钓鱼界面输入完整的银行卡号及金融凭据。
* **真实诱骗原话 / 界面文案**：

> **【假冒客服与“银行卡验证”骗局话术标签】**
> * `"Verify your card scam."`（“验证你的银行卡”骗局）
>
> **【原文转述话术（假冒客服与索要卡信息说辞）】**
> * 欺诈者冒充 Fiverr 官方支持人员发送直邮消息，声称需要受害者的账户细节来“验证您的账户或解决账户问题”（`"need details to verify your account or resolve an account problem"`）。
> * 欺诈者告知卖家“您的账户需要通过您的信用卡或借记卡进行验证”（`"your account needs verification through your credit or debit card"`），诱导其提交完整银行卡金融信息。

#### 阶段 4：金融盗刷、账号接管与恶意拒付/白嫖收割

* **行为序列与强迫交互**：
  1. **卡密窃取与账号接管**：一旦卖家在钓鱼页面提交了信用卡/借记卡信息、个人身份信息（邮箱、住址、电话）或 Fiverr 登录口令，攻击者立即盗取其银行卡资金实施盗刷，并接管卖家 Fiverr 账号或利用窃取的 PII 开展身份盗窃与二次精准社工诈骗。
  2. **站外交付白嫖与恶意拒付（Chargeback fraud / 恶意改稿）**：对于被引至站外免费试做或交付作品的卖家，假买家收货后直接失联拒付；即使在站内，部分恶意买家也在工作完成后向发卡行申请撤单拒付（Chargeback），导致卖家同时损失货款与劳动成果（甚至通过恐吓留下差评、威胁取消订单或向平台举报小问题，强迫卖家免费超额改稿达每单 `5` 次）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（差评威胁与恶意拖延拒付说辞）】**
> * 恶意买家在交付后暗示将留下差评、取消订单或举报卖家微小瑕疵，以此胁迫卖家提供免费额外工作或无偿修改；或声称“没有时间审阅”（`"didn't have time to review"`）作品以拖延验收并阻滞卖家收款。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What is Fiverr? How to Secure Your Account if You are a Freelancer - Bitdefender](https://www.bitdefender.com/en-gb/blog/hotforsecurity/what-is-fiverr-how-to-secure-your-account-if-you-are-a-freelancer)
  * [Is Fiverr legit? A safety guide for buyers and sellers - Norton](https://lifelock.norton.com/learn/fraud/is-fiverr-legit)
