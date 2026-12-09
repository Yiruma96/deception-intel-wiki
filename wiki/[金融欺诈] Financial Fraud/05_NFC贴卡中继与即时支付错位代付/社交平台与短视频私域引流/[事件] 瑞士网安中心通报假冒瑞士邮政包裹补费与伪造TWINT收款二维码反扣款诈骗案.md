# [事件] 瑞士网安中心通报假冒瑞士邮政包裹补费与伪造TWINT收款二维码反扣款诈骗案

* **攻击类型**：假冒瑞士邮政担保收款与酒店 7.5% 返现钓鱼（仿冒收款页 + 伪造 TWINT 银行选择与克隆网银登录页 + 实时双因素认证中继劫持 TWINT/网银账户 + 信用卡兜底盗刷）
* **活跃时间与地区**：2024 年至 2026 年 10 月持续演化（瑞士 NCSC 于 2025 年 4 月 8 日发布第 14 周分类广告钓鱼通报，2026 年 10 月 20 日发布第 42 周酒店预订 TWINT 钓鱼通报）· 瑞士 · 分类广告交易后钓鱼举报量一年内**暴增五倍（fivefold increase）**，由 2024 年初的**每月不足 50 起**飙升至 2025 年 2 月的**超过 250 起**；第 42 周披露真实酒店返现钓鱼页面诱导金额为 **93.84 瑞士法郎（CHF 93.84）**
* **涉事软件与样本**：
  * **被冒充品牌与场景**：瑞士邮政（`Swiss Post` 担保收款流程）、瑞士本地移动支付工具 `TWINT`（含多家瑞士银行的 TWINT / 网银入口，截图显示涵盖 `PostFinance`、`RAIFFEISEN`、`UBS`、`Aargauische Kantonalbank`、`BLKB`、`MIGROS BANK`、`valiant`、`BCGE`、`baloise` 等）、本地分类广告平台卖家场景及被入侵的酒店预订/邮件系统（使用相似仿冒域名 Lookalike domain names 克隆酒店官网）
  * **外联与引流载体**：分类广告平台私信转至 `WhatsApp` 沟通并发送伪造瑞士邮政链接或二维码（QR code）；针对酒店住客则利用窃取的真实入住信息发送高度定制化钓鱼邮件
  * **窃密目标**：电子银行（e-banking）合同号/用户名/密码、读卡器双因素动态验证码（2FA）、预付版 TWINT 账户手机号与 **6 位数 TWINT PIN 码**及短信验证码、信用卡卡号与安全码

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：分类广告伪装买家或入侵酒店系统精准触达

* **行为序列与强迫交互**：
  1. **分支 A（二手分类广告卖家收款场景，2025 年高发）**：受害者在瑞士分类广告网站发布商品广告后不久，诈骗分子冒充意向买家主动联系并迅速谈妥价格，随后将付款方式讨论引流至 `WhatsApp`。
  2. **分支 B（酒店预订返现场景，2026 年 10 月新变体）**：诈骗分子首先入侵某酒店的预订系统或邮件系统，窃取前任及现任住客的真实信息（包括姓名、电子邮箱、入住日期与具体酒店详情），随后注册外观近似的仿冒域名（lookalike domain names）并一比一克隆该酒店官网。
  3. 基于窃取的真实订单数据，诈骗分子向住客发送高度个性化的钓鱼邮件，冒充酒店方宣称其已支付的房费可享受 `7.5%` 专属直订返现，要求点击邮件链接前往酒店网页领取退款。
* **真实诱骗原话 / 界面文案**：

> **【真实克隆酒店返现页德文原话（来源：Swiss NCSC 第 42 周报告实拍截图）】**
> * `"Guten Tag, Herr [打码]"`（“您好，[打码]先生”）
> * `"Vielen Dank für Ihren Aufenthalt im Hotel [打码] Für Ihre Buchung steht Ihnen ein exklusiver Direktbucher-Cashback in Höhe von 7.5% auf Ihren Übernachtungsbetrag zur sofortigen Auszahlung bereit."`（“感谢您入住[打码]酒店。针对您的预订，您可立即领取相当于住宿金额 7.5% 的专属直订返现。”）
> * `"VERFÜGBARER CASHBACK-BETRAG: CHF 93.84 (Berechnet auf Basis Ihres Aufenthalts (7.5% Rückvergütung))"`（“可领取返现金额：93.84 瑞士法郎（按您的入住金额 7.5% 返现计算）”）
> * 按钮文案：`"MIT TWINT AUSZAHLEN"`（“使用 TWINT 提现/收款”）
>
> **【原文转述话术（分类广告买家场景）】**
> * 假装对所售商品感兴趣，建议通过知名机构“瑞士邮政（Swiss Post）”完成付款，并声称自己已经完成支付，即将发送用于收取货款的链接或二维码。

![阶段 1 实景（报告原图）：瑞士 NCSC 第 14 周报告披露的分类广告交易后钓鱼举报量月度增长趋势图（2024年1月至2025年3月，2025年2月突破250起）](../../../assets/report_screenshots/p3_ff/www-bacs-admin-ch-d42312dca5_20bbc0df.png)

![阶段 1 实景（报告原图）：冒充酒店官网的 7.5% 直订返现钓鱼页截图，诱导点击“MIT TWINT AUSZAHLEN”领款 CHF 93.84](../../../assets/report_screenshots/p3_ff/www-bacs-admin-ch-61c0f8005e_c53dfe30.png)

#### 阶段 2：投递高仿瑞士邮政收款链接/二维码或引导进入 TWINT 银行选择页

* **行为序列与强迫交互**：
  1. 在分类广告场景中，攻击者通过 `WhatsApp` 向卖家发送带有“Swiss Post”字样的高仿真链接或二维码（QR code），谎称扫码或点击即可直接收款到账；为消除卖家疑虑，钓鱼网站会动态适配，精准展示双方谈妥的商品价格，有时甚至嵌入该二手商品的真实照片。
  2. 在酒店返现场景中，克隆网页向受害者展示“立即领取 7.5% 返现”的操作步骤指引（点击按钮 → 在 TWINT 中选择开户银行 → 通过 Touch ID、Face ID 或 PIN 确认收款）。
  3. 无论通过上述哪个入口进入，受害者点击领取款项并选择将资金转入 `TWINT` 账户后，均会被引导至一个汇集了瑞士各大银行徽标的高仿 `TWINT` 交易确认页面（截图可见同一套页面模板甚至同时保留了分类广告卖家指示“订单已确认，请按指引将商品寄给买家”与酒店返现金额 `93,84`）。
* **真实诱骗原话 / 界面文案**：

> **【真实克隆酒店页操作指引德文原话（来源：Swiss NCSC 第 42 周报告实拍截图）】**
> * `"SO FUNKTIONIERT DIE AUSZAHLUNG: 1. Auf die Schaltfläche tippen: Klicken Sie auf «Mit TWINT auszahlen», um die Gutschrift auf Ihr Bankkonto zu starten. 2. Ihre Bank auswählen: Wählen Sie in Ihrer TWINT-App das entsprechende Institut (z. B. UBS, PostFinance, Raiffeisen). 3. Authentifizierung durchführen: Bestätigen Sie die Auszahlung wie gewohnt per Touch ID, Face ID oder PIN in Ihrer Bank-App."`（“提现流程如下：1. 点击按钮：点击‘使用 TWINT 提现’以启动向您银行账户入账；2. 选择您的银行：在您的 TWINT 应用中选择对应机构（如 UBS、PostFinance、Raiffeisen）；3. 完成身份验证：在您的银行应用中照常通过 Touch ID、Face ID 或 PIN 码确认提现。”）
>
> **【真实高仿 TWINT 银行选择页德文原话（来源：Swiss NCSC 第 42 周报告实拍截图）】**
> * `"Empfangen Sie Ihr Geld. 93,84 | Läuft ab: 12. Oktober 2026"`（“接收您的款项。93.84 | 过期时间：2026 年 10 月 12 日”）
> * `"Bestätigung der Transaktion — Wählen Sie Ihre Bank:"`（“交易确认 — 请选择您的银行：”）
> * `"Bestellung bestätigt! Nehmen Sie das Geld entgegen und befolgen Sie die Anweisungen, um das Produkt an den Käufer zu senden."`（“订单已确认！请收取款项并按照指引将商品发送给买家。”）
> * `"Wichtige Informationen: Möglicherweise werden Sie bei Erhalt des Geldes nach weiteren Informationen gefragt. Machen Sie sich keine Sorgen, das ist völlig sicher. Ihre Daten werden nicht an Dritte weitergegeben. Warum sollte ich Ihnen meine Daten mitteilen?"`（“重要信息：您在收款时可能会被要求提供更多信息。请不用担心，这完全安全，您的数据不会透露给第三方。为什么我需要向您提供我的数据？”）

![阶段 2 实景（报告原图）：伪造的 TWINT 银行选择与交易确认钓鱼界面截图，诱导受害者选择开户行以“接收款项”](../../../assets/report_screenshots/p3_ff/www-bacs-admin-ch-61c0f8005e_36677a69.png)

#### 阶段 3：克隆银行登录页窃取网银凭据或直接劫持预付版 TWINT

* **行为序列与强迫交互**：
  1. **路径 A（电子银行与 TWINT 联动登录钓鱼）**：受害者在伪造的 TWINT 页面点击自己开户银行的图标后，页面立即跳转至与该银行官网一模一样的克隆电子银行（e-banking）登录页面，要求输入合同号（contract number）、登录用户名及密码。
  2. **路径 B（直接针对预付版 Prepaid TWINT 账户的接管攻击）**：若受害者使用预付版 TWINT 账户，冒充买家的诈骗分子会指示卖家“将款项转入其预付 TWINT 账户”，并直接索要其注册手机号与 6 位数 TWINT PIN 码，随后骗取受害者收到的短信验证码，直接将受害者的 TWINT 账户迁移绑定至攻击者自己的设备。
  3. **路径 C（信用卡直采）**：在分类广告收款选项中，若受害者一开始选择“收款至信用卡”而非 TWINT，页面会直接弹出表单套取完整信用卡资料。
* **真实诱骗原话 / 界面文案**：原文未披露克隆网银登录页及预付版 TWINT 钓鱼页的逐字输入框标签文本。

#### 阶段 4：拖延等待并实施实时双因素认证中继、改绑 TWINT 及信用卡兜底盗刷

* **行为序列与强迫交互**：
  1. **三分钟拖延弹窗与后台实时登录**：受害者一旦在克隆银行页提交网银账号密码，页面会立即弹出提示窗口，要求受害者“等待三分钟且切勿关闭页面，否则交易流程将中断”，以此拖延受害者；与此同时，诈骗分子在后台立即使用刚窃取的凭据登录受害者的真实电子银行账户。
  2. **双因素认证（2FA）实时中继欺诈**：当真实银行系统触发第二重身份验证（如要求输入读卡器 Access card reader 生成的确认码）时，钓鱼网站会弹出一个伪装的“帮助窗口”，将真实网银向攻击者下发的挑战码展示给受害者（或在酒店返现场景中由假冒客服指示受害者用读卡器生成验证码并转告给客服），欺骗受害者用实体读卡器计算并回填响应码，从而使攻击者完成真实网银登录授权。
  3. **账号接管与资金划转**：取得电子银行完全控制权后，攻击者的首要目标是将受害者 TWINT 账户关联的手机号码改绑为自己的手机号，同时也可直接通过电子银行发起直接扣款（direct debit）或未授权转账。
  4. **兜底信用卡收割**：针对分类广告钓鱼页面，若后台因故失败或攻击者当时不在线，钓鱼站点还内置了兜底陷阱，会自动跳转至信用卡信息钓鱼页面要求受害者填写卡号与安全码，确保至少窃取信用卡信息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（拖延窗口与读卡器验证码骗局）】**
> * 弹出提示要求受害者等待（如等待三分钟）且不要关闭浏览器窗口，否则收款/退款流程将被中止。
> * 弹出所谓“帮助窗口”询问受害者是否持有银行读卡器（access card reader），并提供一串挑战代码指示受害者输入读卡器后回传新生成的确认码（或冒充客服人员向受害者索要读卡器生成的验证码）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Swiss BACS NCSC: Week 42 New hotel booking phishing scam targets TWINT accounts](https://www.bacs.admin.ch/en/26w42-en)
  * [Swiss BACS NCSC: Week 14 Classifieds phishing fivefold increase in reports in a year](https://www.bacs.admin.ch/en/25w14-en)
