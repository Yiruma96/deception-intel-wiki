# [事件] Vinted假买家发送高仿收款验证页诱导卖家填卡并在手机银行确认扣款案

* **攻击类型**：金融欺诈 · 二手闲置平台「假买家」场外引流 + 克隆担保收款验证页钓鱼 + 银行账户/SMS 验证码与手机银行出账授权劫持
* **活跃时间与地区**：2026 年 7 月 – 2026 年 8 月（Watchlist Internet 于 2026 年 8 月 6 日发布预警，奥地利消费者事务门户 Konsumentenfragen 于 2026 年 8 月 17 日跟进通报，假账单截图标注日期 `25.07.2026`） · 奥地利及欧洲德语区二手交易平台（主要波及 `Vinted`，同手法变体亦波及 `Willhaben` 等平台） · 披露真实受骗拦截案例涉案商品为一件 38 码传统连衣裙（`Dirndl Gr.38`），标注金额 **95.20 欧元**
* **涉事软件与样本**：伪装平台为欧洲二手交易平台 `Vinted`（伪造收款单据抬头 `Vinted-Etikett №278473340` / `Rechnung Nr. 278473340`，手机银行扣款商户名显示为 `VINTED.AT`）；引流外联通讯工具为 `WhatsApp` 与短信（SMS）；交互载体包括伪造的「买家已付款」标签/二维码截图及克隆 `Vinted` 担保收款网页表单

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借索要实拍视频为由将卖家诱出平台至 WhatsApp）

* **行为序列与强迫交互**：
  1. 受害卖家（报告案例中为奥地利卖家 `Julia`）刚刚在二手闲置平台 `Vinted` 上架出售一件 38 码连衣裙（`Dirndl Gr.38`，标价 `95.20 EUR`），一名假冒意向买家便迅速在平台内主动搭讪咨询。
  2. 假买家以“想提前查看衣物真实成色状态”为借口，要求卖家通过站外即时通讯工具 `WhatsApp` 向其发送一段实拍视频，以此获取卖家手机号码并规避 `Vinted` 官方聊天系统的可疑链接过滤与风控拦截。
  3. 同步期同类变体中，另有诈骗分子直接在平台向卖家发送 QR 二维码图片要求扫码收款，或在奥地利平台 `Willhaben` 抓取新发帖卖家公开的手机号后自动群发伪造付款链接短信。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（站内搭讪与场外引流）】**
> * 假买家在 `Vinted` 联系卖家 `Julia`，谎称“想确认衣物成色状况（sich vom Zustand der Kleidung überzeugen zu wollen）”，要求卖家添加或切换至 `WhatsApp` 发送一条该连衣裙的视频。

#### 阶段 2：发送伪造已付款单据与高仿 Vinted 收款验证链接

* **行为序列与强迫交互**：
  1. 转入 `WhatsApp` 后，假买家很快向卖家发来一张伪造的「`Vinted` 购买订单与账单标签截图」（标注 `Vinted-Etikett №278473340`、`Rechnung Nr. 278473340`、`Data: 25.07.2026`、商品 `Dirndl Gr.38` 总价 `95.20 EUR`），截图内赫然写明“订单与运费已支付”，仅缺卖家的电子邮箱或需卖家在 12 小时内点击「`Zahlungsempfang`（收款）」按钮 / 扫描左下角二维码确认收款，否则款项将退还买家且商品下架。
  2. 假买家同时声称「`Ich habe bezahlt`（我已付款）」，催促卖家打开 `Vinted` App 确认收款。当卖家在官方 App 内未查到任何交易记录并产生疑惑时，假买家随即发送一条指向高仿 `Vinted` 官方支付界面的钓鱼网站链接，谎称需前往该页面补充信息方能接收款项。
* **真实诱骗原话 / 界面文案**：

> **【聊天关键诱骗原话（报告标题与正文实录）】**
> * `"Ich habe bezahlt"`（“我已付款”）
>
> **【伪造 Vinted 已付款账单截图文案（`Vinted-Etikett №278473340` 实录）】**
> * 订单状态宣称：`"Die Bestellung und der Versand sind bezahlt."`（“订单与运费已支付。”）
> * 12 小时限时施压文案：`"Der Verkäufer muss die Zahlung akzeptieren und den Verkauf mit der untenstehenden Schaltfläche bestätigen. Die Bestätigung ist innerhalb von 12 Stunden gültig. Wenn die Bestellung nicht bestätigt wird, wird die Zahlung an den Kunden zurückerstattet und die Verkaufsanzeige wird gelöscht."`（“卖家必须接受付款并通过下方按钮确认销售。该确认在 12 小时内有效。若未确认订单，款项将退还给买家且商品发布将被删除。”）
> * 按钮与扫码指引：`"Zahlungsempfang"`（“收款”） / `"Wie kann eine Zahlung empfangen werden? 1. Scannen Sie den QR-Code mit der Kamera Ihres Mobiltelefons 2. Bestätigen Sie den Abschluss des Verkaufs. 3. Nehmen Sie die Zahlung entgegen."`（“如何接收付款？1. 使用手机摄像头扫描二维码 2. 确认完成销售 3. 接收款项。”）
>
> **【原文转述话术】**
> * 假买家发来仅显示“只缺少卖家电子邮箱”的虚假购买报价截图，声称资金已经汇出，卖家只需在 `Vinted` App 中确认即可；在卖家反馈 App 内查无此单后，便发出高仿 `Vinted` 支付网页链接要求卖家前去填写资料以收取货款。

![阶段 2 实景（报告原图）：假买家发送的伪造 Vinted-Etikett №278473340 已付款账单、12小时限期确认威胁及扫码收款引导截图](../../../assets/report_screenshots/p3_ff/www-watchlist-internet-a-a585be5cf6_bb9cf436.png)

#### 阶段 3：端内强迫交互与钓鱼表单填写 / SMS 与手机银行授权诱骗

* **行为序列与强迫交互**：
  1. 受害卖家点击钓鱼链接后，进入视觉高度仿冒 `Vinted` 风格的高仿收款网页，页面预先填好商品名称 `Dirndl Gr.38` 与价格 `95.20 €`，以红色警示框强制要求填入「发件方电子邮箱（`E-Mail Adresse des Absenders*`）」并在下方引导「选择支付方式（`Zahlungsart auswählen`）」及添加/填写银行卡或信用卡信息。
  2. 提交资料后，假买家谎称卖家将收到一笔用于“确认收款”的银行 `Push-TAN` 推送认证；但卖家手机实际并未收到常规收款推送，反而收到一条银行发来的 **SMS 短信验证码**，假买家随即要求卖家将该短信验证码直接发在聊天框中（或用于后续盗取网银权限）。
  3. 紧接着，假买家继续催促卖家在仿冒网页填写完整信用卡/银行卡信息，并声称一旦录入完毕款项就会立即转入卖家账户。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Vinted 收款网页界面文案（报告截图实录）】**
> * 顶部操作提示：`"Geben Sie die Daten ein und folgen Sie den Anweisungen"`（“输入数据并按照指示操作”）
> * 必填邮箱诱导说明：`"E-Mail Adresse des Absenders* — Dieses Feld ist obligatorisch. Um Ihren Kauf zu bestätigen, geben Sie bitte Ihre E-Mail-Adresse ein, an die die Zahlungsbenachrichtigung gesendet werden soll."`（“发件人电子邮箱地址* — 此栏为必填项。为确认您的交易，请输入接收付款通知的电子邮箱地址。”）
> * 银行卡表单栏：`"Zahlungsart auswählen"` / `"VORHANDENE KARTEN"` / `"Eine neue Zahlungsmethode hinzufügen +"`（“选择付款方式” / “已有银行卡” / “添加新的付款方式 +”）
>
> **【原文转述话术】**
> * 攻击者告知卖家随后会收到用于确认的 `Push-TAN`，并要求卖家将手机收到的一条含验证码的短信直接输入到聊天对话中；随后又称“只要输入您的信用卡信息，款项就会立刻转账给您”。

![阶段 3 实景（报告原图）：高仿 Vinted 收款验证网页界面（预填 Dirndl Gr.38 / 95.20 € 并强制索要邮箱及银行卡选择）](../../../assets/report_screenshots/p3_ff/www-watchlist-internet-a-a585be5cf6_fef11ee7.png)

#### 阶段 4：窃密、盗刷与收割（银行账户接管与出账扣款）

* **行为序列与强迫交互**：
  1. 攻击者拿到受害者填写的银行卡/信用卡信息与诱导索取的短信验证码后，在后台实时尝试登录受害者的网上银行账户，或直接发起一笔冒充 `VINTED.AT` 名义的 **出账扣款请求**（如流水单显示的 `- 95,20 EUR`），若受害者将银行推送的交易授权误认为“收款确认”并在手机银行 App 内点击批准，资金将立即被划扣。
  2. 在报告披露的 `Julia` 亲历案例中，`Julia` 在被索要短信验证码及信用卡信息时起疑并及时中断了操作；事后向银行核查发现，犯罪分子确已试图直接登录入侵其银行账户，仅因 `Julia` 最终未交出关键验证码而被银行风控成功拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增施害方独立文字话术（手机银行账单端显示 `VINTED.AT` `- 95,20 EUR` 扣款记录）。

![阶段 4 实景（报告原图）：受害者手机银行流水界面显示的 VINTED.AT -95,20 EUR 扣款记录与伪造 Vinted-Etikett №278473340 账单对照](../../../assets/report_screenshots/p3_ff/www-watchlist-internet-a-a585be5cf6_ae9b3f63.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Diese Vinted-Masche zielt auf Verkäufer:innen ab - Watchlist Internet](https://www.watchlist-internet.at/news/vinted-masche-zielt-auf-verkaeuferinnen-ab)
  * [Neue Betrugsmasche auf Vinted - Konsumentenfragen Österreich](https://www.konsumentenfragen.at/konsumentenfragen/Aktuelles/Konsumentenfragen/Neue-Betrugsmasche-auf-Vinted.html)
