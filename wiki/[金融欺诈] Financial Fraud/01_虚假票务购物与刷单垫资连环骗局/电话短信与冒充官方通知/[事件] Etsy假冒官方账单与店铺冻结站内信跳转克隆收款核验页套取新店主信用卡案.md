# [事件] Etsy假冒官方账单与店铺冻结站内信跳转克隆收款核验页套取新店主信用卡案

* **攻击类型**：金融欺诈 · 仿冒平台官方账单/站内信钓鱼与银行卡信息窃取（Fake Invoice / Impersonation Phishing）
* **活跃时间与地区**：2025 年 2 月披露活跃 · 欧美及全球 Etsy 电商卖家群体 · 原文未披露具体发案数及涉案总金额，Malwarebytes 公开了 32 个 `.cfd` 仿冒钓鱼域名 IOC
* **涉事软件与样本**：
  * **被仿冒平台与合法滥用载体**：Etsy（`etsy.com`、`etsystatic.com` 静态资源域名被用于托管诱饵 PDF 账单）
  * **仿冒身份**：`Etsy Support`（无官方 `From Etsy` / `Etsy staff` 徽章）
  * **已披露仿冒钓鱼域名（IOC，共 32 个 `.cfd` 域名及 Etsy 官方安全指引示例假域名）**：
    * Malwarebytes 披露 IOC：`com-etsy-verify[.]cfd`、`etsy-car[.]switchero[.]cfd`、`etsy[.]1562587027[.]cfd`、`etsy[.]3841246[.]cfd`、`etsy[.]39849329[.]cfd`、`etsy[.]447385638[.]cfd`、`etsy[.]57434[.]cfd`、`etsy[.]5847325245[.]cfd`、`etsy[.]6562587027[.]cfd`、`etsy[.]6841246[.]cfd`、`etsy[.]72871[.]cfd`、`etsy[.]7562587027[.]cfd`、`etsy[.]8841246[.]cfd`、`etsy[.]92875[.]cfd`、`etsy[.]9438632572[.]cfd`、`etsy[.]948292[.]cfd`、`etsy[.]97434[.]cfd`、`etsy[.]984323[.]cfd`、`etsy[.]checkid1573[.]cfd`、`etsy[.]chekup-out[.]cfd`、`etsy[.]coinbox[.]cfd`、`etsy[.]fastpay[.]cfd`、`etsy[.]offer584732[.]cfd`、`etsy[.]offer62785[.]cfd`、`etsy[.]offer684732[.]cfd`、`etsy[.]paylink[.]cfd`、`etsy[.]paymint[.]cfd`、`etsy[.]paywave[.]cfd`、`etsy[.]requlred-verlfication[.]cfd`、`etsy[.]requstlon-verflcation[.]cfd`、`etsy[.]web-proff-point[.]cfd`、`verlflcation-etsy[.]cfd`
    * Etsy 官方安全指引列举的常见伪造地址样式：`etsy.verify`、`login-etsy.com`、`etsy.com.@offer`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒“Etsy Support”发送钓鱼邮件或站内信并附带官方样式账单 PDF

* **行为序列与强迫交互**：
  1. 攻击者向 Etsy 卖家发送伪装成“Etsy 支持团队（Etsy support team）”的电子邮件或 Etsy 站内消息（Messages），发件人邮箱并不以 `@etsy.com` 结尾或包含可疑拼写变体（多余数字或字母）。
  2. 在 Etsy 站内信变体中，攻击者将账号显示名设为 `Etsy Support` 并使用 Etsy 徽标头像，但其消息落在普通收件箱（`Inbox`）而非官方 `From Etsy` 专属收件箱，主题下方缺少 `From Etsy` 徽章，发件人个人资料页亦无 `Etsy staff` 徽章。部分攻击者会声称 `From Etsy` 文件夹存在故障或编造其他借口以掩饰缺少官方徽章的异常。
  3. 在虚假账单钓鱼邮件中，攻击者附带看似官方的 PDF 账单文件，并将该 PDF 托管于 Etsy 合法的静态内容域名 `etsystatic.com` 上以增强欺骗性。
  4. 邮件或站内信常使用缺乏个性化称呼的通用开场白、异常排版（混用多种字体或突兀加粗），并以“立即采取行动否则关闭/封停账户”等情绪化、限时威慑话术制造紧迫感；部分变体还会发送二维码要求卖家扫码联系客服或“确认购买/核验信息”，或以“买家”身份索要卖家邮箱、提出脱离 Etsy 结账流程或支付高于标价的金额以规避平台保护机制。
* **真实诱骗原话 / 界面文案**：

> **【站内信仿冒客服招呼语（来自报告截图）】**
> * `"Hi, this is Etsy Support!"`（嗨，这里是 Etsy 客服支持！）
>
> **【通用称呼与紧迫封号威胁话术】**
> * `"Dear Seller"` / `"Hello Etsy Member"` / `"Dear Buyer"`（亲爱的卖家 / 你好 Etsy 会员 / 亲爱的买家——未直呼店铺名或用户名）
> * `"immediate action required"`（需要立即采取行动）
> * `"your account will be closed"`（你的账户将被关闭）
> * `"respond immediately or your account will be suspended."`（立即回复，否则你的账户将被暂停使用。）
>
> **【原文转述话术】**
> * 攻击者向卖家发送看似来自 Etsy 支持团队的邮件或站内信，谎称 `From Etsy` 文件夹出现故障或以其他借口解释为何消息缺少官方 `From Etsy` 徽章；或在买家交易场景下发送二维码，声称卖家必须扫码才能确认买家付款，同时坚持要求通过个人邮箱回复或在 Etsy 平台外完成沟通与收款。

![阶段 1 实景（报告原图）：仿冒“Etsy Support”发送的站内钓鱼私信界面，消息出现在普通收件箱 Inbox 而非“From Etsy”官方文件夹且缺少“From Etsy”徽章](../../../assets/report_screenshots/p3_ff/help-etsy-com-ad4980e786_53faca86.png)

![阶段 1 实景（报告原图）：官方“Etsy Support”账号资料页真伪对照示例（账号名下方带有橙色“Etsy staff”官方徽章，钓鱼仿冒账号不具备此徽章）](../../../assets/report_screenshots/p3_ff/help-etsy-com-ad4980e786_32fe5302.png)

#### 阶段 2：诱导点击 PDF 内嵌链接或外链脱离 Etsy 跳转高仿核验页面

* **行为序列与强迫交互**：
  1. 在托管于 `etsystatic.com` 的虚假账单 PDF 内（或钓鱼站内信正文内），攻击者嵌入可点击外链，敦促卖家立即点击以“确认身份”或“验证账户”。
  2. 若受害者在 Etsy 站内信点击此类外链，Etsy 客户端会弹出离开站点的警示横幅（`"You’re about to leave Etsy."`），但受恐吓话术催促的卖家往往忽略提示并继续访问。
  3. 页面最终跳转至高仿 Etsy 官方支持/核验界面的外部钓鱼网站（如 `verlflcation-etsy[.]cfd` 等 `.cfd` 域名，利用字母替换如 `l` 替代 `i`、`verlflcation`、`requlred` 混淆视听）。这些仿冒站点在外观上高度还原 Etsy 支持页面，但除核心钓鱼表单外，常规导航栏与页内其他链接往往损坏或无法正常跳转。
* **真实诱骗原话 / 界面文案**：

> **【PDF 账单与链接诱导文案】**
> * `"confirm your identity"`（确认你的身份）
> * `"verify your account"`（验证你的账户）

#### 阶段 3：克隆核验表单以“核验账单/激活卖家资格”套取完整信用卡详情

* **行为序列与强迫交互**：
  1. 进入高仿 Etsy 支持/核验页面后，站点向卖家索取远超正常身份核验所需的敏感资料，包括个人全名与完整账单地址。
  2. 在最终核验步骤中，仿冒页面以“确认账单信息”或“验证卖家账户”为借口，直接弹出信用卡信息采集框，诱导受害者输入完整信用卡卡号及安全验证详情（而正常 Etsy 流程除标准安全收款设置外，绝不会通过邮件/PDF 外链要求提供信用卡信息进行身份核验）。
* **真实诱骗原话 / 界面文案**：

> **【克隆核验页信用卡采集提示文案】**
> * `"confirm your billing information"`（确认你的账单信息）
> * `"validate your seller account"`（验证你的卖家账户）

#### 阶段 4：窃取信用卡信息实施未授权盗刷或地下黑市倒卖

* **行为序列与强迫交互**：
  1. 卖家在伪造表单提交全名、地址与信用卡详情后，攻击者后台即时截获全部银行卡数据。
  2. 犯罪团伙利用窃取的信用卡信息直接发起未授权消费盗刷，或将卡片信息打包出售至地下黑市获利；若受害者在仿冒站点同时输入了 Etsy 登录密码，还将引发店铺账号被未授权接管的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Etsy invoice scam tricks sellers into sharing credit card information - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/02/fake-etsy-invoice-scam-tricks-sellers-into-sharing-credit-card-information)
  * [How to Help Protect Yourself from Phishing Scams - Etsy Help](https://help.etsy.com/hc/en-us/articles/360000343128-How-to-Help-Protect-Yourself-from-Phishing-Scams)
