# [事件] 印度滥用UPI收款请求界面错觉诱骗输入UPI PIN反向付款

* **攻击类型**：滥用印度统一支付接口（UPI）收款请求（Collect Request）交互机制的界面语义错觉欺诈，常结合语音钓鱼（Vishing）、虚假客服号码及未授权二维码诱导
* **活跃时间与地区**：2022 年 1 月（印度储备银行 RBI 发布安全数字银行警示公告 `2021-2022/1630`）至 2024 年 2 月（RBI 发布《金融意识信息》FAME 第四版持续宣教预警） · 印度全国 · RBI 官方针对全国数字银行与移动支付公众发布专题风险警示（原始公告未披露具体发案数及单案涉案金额统计）
* **涉事软件与样本**：印度统一支付接口（**UPI**, Unified Payments Interface）生态支付应用（含 **BHIM** 及各类银行/第三方 UPI 应用，支持基于虚拟支付地址 VPA 如 `mobile number@upi` 发起的 Collect Request 交互）、短信与电子邮件钓鱼载体、搜索引擎/网页/社交媒体中伪造的银行与电子钱包虚假客服电话、以及未授权条形码/二维码（QR Codes）与远程访问类未知移动应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒/网页伪冒客服或来电/短信虚构收款与解冻事由

* **行为序列与强迫交互**：
  1. 犯罪分子在网页、社交媒体上发布虚假的银行或非银行电子钱包客服号码（部分虚假号码甚至通过互联网搜索引擎展示），或在电话语音钓鱼（Vishing）中冒充银行、非银行电子钱包机构或电信服务商人员，甚至以仿冒邮件或短信（Phishing）伪装为官方通知。
  2. 施害方以“协助向银行或金融服务机构争取优惠/加急处理”、“账户扣款退回（crediting debited amount）”、“更新 KYC 信息（KYC-updation）”、“解除账户或 SIM 卡封锁（unblocking of account / SIM-card）”、或“海外汇款保证金/佣金/彩票中奖”等名义博取受害者信任或制造紧迫感，并声称将通过 UPI 向其打款或退费。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 施害方发来欺诈性消息、虚假来电、未知链接、伪造通知及未授权二维码，承诺可协助从银行及金融服务机构获取优惠或加急响应；或冒充银行/电子钱包/电信服务商人员，以退还已扣款项（crediting debited amount）、KYC 更新（KYC-updation）、解封账户或 SIM 卡（unblocking of account / SIM-card）、代为向 RBI 存入款项以办理境外汇款、领取佣金或彩票奖金等借口诱导受害者配合资金操作。

#### 阶段 2：滥用 UPI「Collect Request」发送附诱导备注的反向付款请求

* **行为序列与强迫交互**：
  1. 在正常的 UPI 支付体系中，向他人收款并不需要收款方输入 MPIN/UPI PIN 或扫描二维码，而仅在付款授权环节才需验证 UPI PIN；但犯罪分子刻意滥用 UPI 应用内的 **「收款请求（Collect Request）」** 功能（该功能本质上是由收款方发起、要求对方付款的扣款请求）。
  2. 犯罪分子向受害者的 UPI 虚拟支付地址发送虚假的付款/收款请求（fake payment requests），并在请求附言栏填入极具误导性的收款提示文案，制造“点击同意并验证即可收钱”的界面语义错觉。
  3. 在部分关联变体中，犯罪分子还会向受害者发送未授权的二维码/条形码，或诱导点击钓鱼链接、下载可秘密访问设备全部机密数据的远程访问未知应用，试图同步窃取登录/交易密码、OTP、借记卡/信用卡 PIN、CVV 及有效期。
* **真实诱骗原话 / 界面文案**：

> **【UPI Collect Request 伪造附言文案】**
> * `"Enter your UPI PIN"`（“输入您的 UPI PIN”——请求以收取款项〔to receive money〕为名义诱导输入 PIN）

#### 阶段 3：界面方向错觉诱骗受害者确认请求并输入 UPI PIN

* **行为序列与强迫交互**：
  1. 受害者在手机 UPI 应用内收到 Collect Request 通知或弹出确认界面时，受施害方前期“退费/收款”话术及请求附带文案 `"Enter your UPI PIN"`（以领取款项）的引导，未能识别该界面实际上处于**向对方付款（扣款授权）**的交互流向。
  2. 受害者按照常规输入密码的肌肉记忆点击确认，并在 UPI 安全键盘界面中亲自输入自己的 **UPI PIN**（或扫描对方提供的未授权二维码并输入 MPIN）。
* **真实诱骗原话 / 界面文案**：

> **【UPI 请求界面诱导提示】**
> * `"Enter your UPI PIN"`（“输入您的 UPI PIN”）

#### 阶段 4：UPI 反向扣款瞬间完成与资金划出银行账户

* **行为序列与强迫交互**：
  1. 由于 UPI 体系中“输入 UPI PIN”在密码学与协议层面等价于付款人本人授权扣款，受害者完成 PIN 输入后，交易指令立即生效，资金瞬间从受害者绑定的银行账户反向划转至施害方控制的账户。
  2. 受害者直至收到银行发来的借记扣款短信（debit SMS）或交易提示后，才发觉并非“收款”而是账户资金遭到未授权扣划。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RBI Press Release: Safe Digital Banking Practices - Reserve Bank of India](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=53185)
  * [Financial Awareness Messages (FAME) - Reserve Bank of India](https://www.rbi.org.in/commonman/images/FAME202426022024.pdf)
  * [Financial Awareness Messages (FAME) Portal - Reserve Bank of India](https://www.rbi.org.in/financialeducation/fame.aspx)
