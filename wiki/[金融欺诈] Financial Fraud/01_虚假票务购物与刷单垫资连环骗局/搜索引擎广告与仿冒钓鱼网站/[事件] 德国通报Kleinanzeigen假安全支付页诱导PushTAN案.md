# [事件] 德国通报Kleinanzeigen假安全支付页诱导PushTAN案

* **攻击类型**：金融欺诈（二手交易平台仿冒担保支付钓鱼、Quishing 二维码钓鱼、银行卡与网银 PIN/TAN 凭据窃取及跨渠道三角诈骗）
* **活跃时间与地区**：2025 年 9 月通报（并延续至 2026 年预警） · 德国（Kleinanzeigen、Vinted、Markt.de 等二手分类信息平台及德国网上银行与支付用户） · 德国消费者中心（Verbraucherzentrale）与联邦金融监管局（BaFin）联合发布高频欺诈手法风险通报（原文未披露单一汇总涉案金额与发案数）
* **涉事软件与样本**：Kleinanzeigen、Vinted、Markt.de 等二手分类信息平台（被假冒官方「Sicher bezahlen」担保支付流程）、PayPal（被诱导切换为无保护的「Freunde & Familie」通道或仿冒登录页）、Wise（外部垫付转账渠道）、Western Union（不可逆汇款通道）；高仿担保收款钓鱼网页、带钓鱼 URL 的 Quishing 二维码图片、冒充银行的钓鱼邮件/短信/WhatsApp/挂号信件以及窃取银行输入界面数据或暗中改写转账收款账户的银行木马（Banking-Trojaner）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（在二手交易平台伪装高意向买家或卖家）

* **行为序列与强迫交互**：
  1. **针对二手卖家的钓鱼引流（Verbraucherzentrale 通报）**：攻击者在 Kleinanzeigen、Vinted 或 Markt.de 上联系商品卖家，主动提出使用平台官方担保功能「Sicher bezahlen」（安全支付）进行付款，或先营造“认真买家”形象降低卖家戒心；另一变体则声称自己此前付款因卖家资料有误而失败，甚至提出额外承担运输费用要求卖家先通过 Wise 等外部服务垫付或直接转账。
  2. **针对二手买家的钓鱼与篡改引流**：假卖家以低价或紧俏商品为饵，要求买家放弃担保而使用 PayPal「Freunde & Familie」（亲友转账）或 Western Union 汇款；或者在被盗号的正常卖家资料及聊天中篡改收款银行账号（Manipulierte Kontodaten / Dreiecks-Betrug）。
  3. **跨渠道银行钓鱼与 Quishing 扩散（BaFin 通报）**：德国境内同步高发冒充银行发送的钓鱼邮件（如以「Ihre Überweisung」为邮件主题）、VoIP 伪造银行来电显示号码的 Vishing 语音钓鱼（谎称账户遭遇黑客攻击或银行停业）、以及以核验客户身份或安全更新为由寄出带二维码的伪造银行挂号信/短信/WhatsApp 消息（Quishing）。
* **真实诱骗原话 / 界面文案**：

> **【二手平台担保支付与银行钓鱼常见诱骗词条】**
> * `"Sicher bezahlen"`（“安全支付”——仿冒平台官方担保支付选项名义）
> * `"Freunde & Familie"`（“亲友转账”——诱导买家放弃 PayPal 买家保护）
> * `"Ihre Überweisung"`（“您的转账”——钓鱼邮件常用诱导点击主题）
> * `"Sehr geehrte Kundin, sehr geehrter Kunde"` / `"Sehr geehrte Kontoinhaberin, sehr geehrter Kontoinhaber"`（“尊敬的客户”/“尊敬的账户持有人”——伪造银行二维码信件常用非实名模板称呼）
>
> **【原文转述话术】**
> * **„Sicher bezahlen“-Falle**：假买家主动表示希望通过平台「Sicher bezahlen」选项完成付款；一旦卖家同意，随即发出外部网页链接。
> * **Kreditkarten-Falle**：假买家谎称付款因数据错误失败（`"die Zahlung sei wegen falscher Daten fehlgeschlagen"`），诱导卖家点击官方外观的假支付链接以“用正确数据确认收款”。
> * **Transportkosten-Falle**：假买家声称愿意额外承担运费，要求卖家通过 Wise 等外部服务先行垫付或转账运费。
> * **BaFin 语音/二维码银行钓鱼托词**：来电或信件谎称账户遭到黑客攻击、资金受到威胁，或需要进行客户身份核验与安全更新（Überprüfung der Kundenidentität / Sicherheitsaktualisierung）。

#### 阶段 2：脱离平台跳转高仿收款页面或扫码落地（Phishing-Link & Quishing）

* **行为序列与强迫交互**：
  1. **外跳高仿支付链接**：一旦卖家同意使用「Sicher bezahlen」，攻击者便在站内聊天或站外消息中发送指向高仿页面（nachgebaute Seite）的钓鱼 URL，使其视觉外观与 Kleinanzeigen 官方担保页面或银行登录界面高度相似。
  2. **二维码图片引流（Quishing）**：为规避纯文本链接拦截，攻击者直接向卖家发送一张包含二维码的图片，谎称这是“已付款确认凭证”（angebliche Zahlungsbestätigung），诱导卖家用手机扫描后跳转至钓鱼站点（或在银行木马场景中触发恶意软件下载）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者向卖家发送附带外部链接的消息或二维码图片，将其包装为“付款确认凭证”，声称需进入该页面完成后续步骤方能收到货款。

#### 阶段 3：高仿页索要信用卡、PayPal 或网银 PIN/TAN 凭据与授权

* **行为序列与强迫交互**：
  1. **信用卡与 PayPal 凭据收割**：受害卖家在仿冒的「Sicher bezahlen」或“付款失败重填”页面上，被明确要求输入完整信用卡号/安全码或 PayPal 账户登录凭据，网页谎称这些信息仅用于“确认收款”或“接收货款”。
  2. **网银 PIN 与 TAN 窃取及木马劫持（BaFin 通报）**：在关联的银行钓鱼及银行木马（Banking-Trojaner）链路中，钓鱼页面或恶意软件会仿冒银行登录与转账输入框，诱导用户直接交出网上银行 PIN 及用于交易放行的 TAN 授权码；部分银行木马还在后台静默运行，将用户发起的正常转账暗中改道至诈骗分子控制账户。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒支付页面要求受害卖家输入信用卡信息或 PayPal 账户凭据，谎称此举用于“以正确数据确认付款”（`"mit richtigen Daten zu bestätigen"`）或“接收货款”（`"um die Zahlung zu erhalten"`）；银行钓鱼页则直接索要网银 PIN 与 TAN。

#### 阶段 4：即时盗刷、不可逆资金转移与三角背锅收割

* **行为序列与强迫交互**：
  1. **卡密盗刷与转卖**：由于受害者原本的货款从始至终根本不存在，攻击者一旦在后台获取卖家提交的信用卡信息或 PayPal 凭据，立即将其用于线上大额盗刷消费或地下转卖；银行通常难以对此类经过用户主动输入与验证环节产生的交易办理退单追回（Rückbuchung）。
  2. **跨账户三角诈骗（Dreiecks-Betrug）延伸收割**：在另一种高发变体中，攻击者使用事先通过钓鱼盗取的第三方被黑银行账户向卖家支付货款；卖家看到账户初期入账后按约发货，随后真正被盗账户持有人向银行申诉撤回款项，银行强制扣回资金，导致卖家“货财两空”；或如 `Lastschriftbetrug` 场景下，攻击者利用窃得的受害者 IBAN 在支持访客结账的电商平台直接发起 SEPA 直接借记扣款。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Betrug mit Kleinanzeigen: Diese Maschen sollten Sie kennen - Verbraucherzentrale](https://www.verbraucherzentrale.de/wissen/digitale-welt/onlinehandel/betrug-mit-kleinanzeigen-diese-maschen-sollten-sie-kennen-110389)
  * [Datendiebstahl durch Phishing & Co.: So schützen Sie sich! - BaFin](https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/finanzbetrug-erkennen/datendiebstahl/datendiebstahl.html)
