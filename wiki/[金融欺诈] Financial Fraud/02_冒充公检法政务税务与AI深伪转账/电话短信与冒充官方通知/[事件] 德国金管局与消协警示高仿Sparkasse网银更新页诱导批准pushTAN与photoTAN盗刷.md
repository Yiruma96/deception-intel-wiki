# [事件] 德国金管局与消协警示高仿Sparkasse网银更新页诱导批准pushTAN与photoTAN盗刷

* **攻击类型**：金融凭据与强认证钓鱼（Smishing 短信钓鱼 / Phishing 邮件钓鱼 / Quishing 二维码信函钓鱼 / Vishing 语音钓鱼）
* **活跃时间与地区**：2021 年 11 月—2026 年 10 月（含 2026 年 3 月巴登-符腾堡州实发受害案与 2026 年 10 月最新预警） · 德国（覆盖巴登-符腾堡州等全德储户） · 德国消费者中心（Verbraucherzentrale NRW Phishing-Radar）收录数十起持续迭代的仿冒银行及税局/法院钓鱼样本；其中 2026 年 3 月一宗假冒 `Trade Republic` 的混合钓鱼案涉及虚假出金提示金额 `9.016,20 EUR` 并导致受害储户将全部资金转入攻击者控制的“托管账户”
* **涉事软件与样本**：
  * **仿冒金融机构与认证机制**：Sparkasse（`pushTAN`、`S-pushTAN`、`pushTAN 2.0`、`S-pushTan2`、`S-Identity`）、Volksbank / Raiffeisenbanken（`VR-SecureGo`、`VR SecureGo plus`）、Commerzbank（`photoTAN`）、Comdirect（`photoTAN`）、Deutsche Bank（`photoTAN`）、Postbank（`BestSign`）、Targobank（`easyTan`）、Santander（`SantanderSign`）、DKB、N26、LBB、Trade Republic
  * **仿冒政务与司法名义**：Finanzamt（德国税务局）、BMF（联邦财政部 / `FinanzOnline-ID`）、Amtsgericht / Pfändungsgericht HH / Gerichtsvollzieher（法院与执达官）、coeo Inkasso（催收机构）
  * **披露钓鱼域名（部分含防自动解析空格原样保留）**：`bafin-spk.com`、`onlinebanking-anmeldung.info/sparkasse/`、`berliner-sparkasse-de.com`、`push2.0-spk.de`、`sparkasse-stornieren.com`、`sparkasse.network/personendaten-aktualisieren`、`tan-verwaltung.com`、`ps-th23.online`、`spk-direct.com`、`sparkasse-at.online`、`sicher-sp.online`、`spk-tan.com.de`、`apptan-veri.info`、`help-sparkasse.de`、`s.id/SPARKASSE`、`spk-girokonto.de`、`sk-service-online.de`、`sparkasse-sptan2.info`、`volksbank.de-legitimierung-80.xyz`、`s.id/VR-Bank`、`volk-sichern.online`、`verwaltungsportal.site`、`vr-23-iban.online`、`vrihren-profil.online`、`volksbank.88234.de`、`vrvolksicher-2024.com`、`Vr.de-SecureUpdate.info`、`vr.de-login.app`、`commerzbank-phototan8922.web.app`、`comdirect-photoTAN-2873c.web.app`、`commerzbank-update.de`、`coba-sms.click/anmelden`、`Commerz.265268.com`、`db-syn-chronisierung.info`、`mein-db-service.online`、`dbmobile-web.app`、`comdi-update.biz`、`comd-fresher.com`、`c0m-u1.site`、`cobasystem.com`、`commerzbank.de-sv.info`、`de.zugangserneuerung.info`、`poba-zugang.com`、`dkb-de-service.de`、`dkb.zugangs-aktivierung.de`、`postbank.id471655.com`、`targobankdieinfo.info`、`easy-tan-targo.com`、`deutsche-aktivierung.ir`、`santander.de-sicherheit.in`、`finanzonline-vgbmf.net`、`finanz.at-datenaktualisierung.cc`、`finanzamt-bundesfinanzministerium-BZSt.info`、`Finanzamt24.info`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道触达与紧迫借口引流（Smishing / 邮件 / Quishing / Vishing）

* **行为序列与强迫交互**：
  1. **Smishing（银行 TAN 过期与异常交易短信）**：攻击者批量发送伪造银行发件人名称（如显示为 `Commerzbank` 或 `Trade Republic`，而非普通号码）或普通手机号的短信，谎称受害者的 `pushTAN` / `S-pushTAN` / `photoTAN` / `VR-SecureGo` / `BestSign` / `easyTan` 令牌即将在数小时或指定日期到期、受限或需配合 `BaFin`（德国联邦金融监管局）指令重新验证，或虚构信用卡大额消费与账户冻结通知，诱骗收件人点击高度包含银行品牌词的恶意链接或回拨客服电话。
  2. **Quishing（邮政挂号信/纸质银行信函二维码钓鱼）**：德国金管局 BaFin 与消协同时通报，攻击者通过实体邮政寄送伪造的银行信函（如冒充 Apobank、Volks- und Raiffeisenbanken 发送挂号信），以“客户身份核验（Überprüfung der Kundenidentität）”或“安全更新（Sicherheitsaktualisierung）”为由诱导受害者用手机扫描信中二维码，直接跳转钓鱼站点或触发银行木马下载。
  3. **跨主题配套引流（税局退税/法院扣押威胁）**：同一 Smishing 基础设施亦冒充德国税务局（Finanzamt / BMF）或地方法院执达官（Amtsgericht / Gerichtsvollzieher），以两天后即将上门查封家产或 `268,35 €` 退税入账需一次性验证账户为饵，导流至支付或银行凭据采集页。
* **真实诱骗原话 / 界面文案**：

> **【Sparkasse / pushTAN 停用与验证类钓鱼短信原文】**
> * `"Lieber Kunde im Auftrag der BaFin müssen wir Sie zwecks der PIBS Umstellung erneut verifizieren. Bitte folgen Sie den Anweisungen unter https:// bafin-spk .com"`（“尊敬的客户，受 BaFin 委托，因 PIBS 系统切换我们必须对您重新进行身份验证。请按照 https:// bafin-spk .com 上的指示操作”）
> * `"Ihre Registrierung für die pushTAN läuft in 12 Stunden ab. Hier erneuern https:// onlinebanking-anmeldung .info/sparkasse/"`（“您的 pushTAN 注册将在 12 小时后过期。请在此续期：https:// onlinebanking-anmeldung .info/sparkasse/”）
> * `"Hallo [Vorname], bitte steigen Sie bis spätestens 28.05.2022 auf pushTAN 2.0 um. Klicken Sie hier https:// push2.0-spk .de/?i=91968&h=cmUTexYf Ihre Sparkasse"`（“您好 [名字]，请最迟于 2022 年 5 月 28 日前切换至 pushTAN 2.0。点击此处……您的 Sparkasse”）
> * `"Bezahlung bestätigt. Nicht du? bitte kündigen Sie mit Link unter dem Link: http:// berliner-sparkasse-de .com"`（“付款已确认。非本人操作？请通过链接取消……”）
> * `"Wir haben Ihr Konto aufgrund einer mutmablichen betrugerischen Transaktion eingefroren. Besuchen Sie sparkasse-stornieren .com, um dies zu uberprufen."`（“因一笔涉嫌欺诈的交易，我们已冻结您的账户。请访问 sparkasse-stornieren .com 进行核查。”）
> * `"Ihre S-pushTAN Verbindung endet am 28.03.2023 Aktualisieren Sie Ihre Legitimation unter: https:// spk-tan .com .de Ihre Sparkasse"`（“您的 S-pushTAN 连接将于 2023 年 3 月 28 日终止，请在……更新您的身份认证，您的 Sparkasse”）
> * `"Sparkasse: Ihr Zugriff auf die S-pushTAN App endet am 4. Juni. Bitte verifizieren Sie sich hier: https:// help-sparkasse .de/de/645a8c7e6c2aa"`（“Sparkasse：您对 S-pushTAN 应用的访问将于 6 月 4 日结束。请在此验证……”）
> * `"(Sparkasse) Lieber Kunde, Ihre S-pushTan2 Registrierung läuft ab am 08.03.2024 zum erneuern: https:// sparkasse-sptan2 .info"`（“（Sparkasse）尊敬的客户，您的 S-pushTan2 注册将于 2024 年 3 月 8 日到期，续期请至……”）
>
> **【Volksbank / Commerzbank / photoTAN / SecureGo 钓鱼短信原文】**
> * `"Ihre VR SecureGo-Legitimation läuft am 01.05.2022 ab.Bitte verlängern sie diese unter https:// volksbank .de-legitimierung-80 .xyz/de/Kontrolle/volks/"`（“您的 VR SecureGo 身份认证将于 2022 年 5 月 1 日到期。请在……延长有效期”）
> * `"Commerzbank: Laut unserem System gab es auf Ihrem Konto unregelmäßige Aktivitäten. Aus diesem Grund wurde Ihr photoTAN-Verfahren eingeschränkt. Wir bitetn Sie daher, Ihr Verfahren über den unten stehenden Link wiederherzustellen. https:// commerzbank-phototan8922 .web .app/ Ihre Commerzbank AG"`（“Commerzbank：据我方系统显示您的账户存在异常活动。因此您的 photoTAN 验证程序已被限制。请通过下方链接恢复您的验证程序……”）
> * `"Sehr geehrter Commerzbank Kunde, bitte bestätigen Sie Ihre Telefonnummer, um eine Sperre Ihres Online Banking zu vermeiden. Bitte halten Sie Ihren Photo-Tan Aktivierungsbrief bereit, diese finden Sie in Ihren Unterlagen womit Sie Ihre Photo-Tan App aktiviert haben. https:// coba-sms .click/anmelden"`（“尊敬的 Commerzbank 客户，请确认您的电话号码以避免网上银行被锁定。请准备好您的 Photo-Tan 激活信，您可在当初用于激活 Photo-Tan 应用的文件中找到该信函……”）
> * `"Deutsche Bank: Ihre Synchronisierung für die photoTan App endet am 20.12.2023. Um Ihren Zugriff zu erneuern, verifizieren Sie sich unter: https:// db-syn-chronisierung .info"`（“Deutsche Bank：您的 photoTAN 应用同步将于 2023 年 12 月 20 日结束。如需续期访问权限，请至……验证”）
> * `"Der Zugriff auf Ihre VR-SecureGo-App App läuft am 12.10.2026 ab. Jetzt erneuern unter: http:// vr .de-login .app/ Ihre VR-Team"`（“您对 VR-SecureGo-App 的访问将于 2026 年 10 月 12 日到期。立即续期……”）
>
> **【伪造信函 / 邮件主题 / 司法退税施压原文】**
> * 邮件主题：`"Ihre Überweisung"`（“您的转账”）
> * 银行纸质信函称谓：`"Sehr geehrte Kundin, sehr geehrter Kunde"` / `"Sehr geehrte Kontoinhaberin, sehr geehrter Kontoinhaber"`（“尊敬的客户” / “尊敬的账户持有人”）
> * 执达官查封威胁短信：`"[FINANZEN] Ihre offene Forderung mit der Nummer R110223 wurde trotz mehrerer Mahnungen nicht beglichen. Am 1 Juni 2022 wird der Gerichtsvollzieher die vorsorgliche Pfändung Ihres Hausrats vornehmen. Sie können das Pfändungsverfahren vermeiden, indem Sie den vollen Betrag sofort über Ihren Zahlungslink bezahlen: https:// bom .so/zahlung-de"`（“【财政】编号 R110223 的未结欠款经多次催告仍未结清。2022 年 6 月 1 日执达官将对您的家庭财产实施预防性扣押。您可立即通过付款链接全额支付以避免扣押程序……”）
> * 退税验证诱饵：`"[BMF] Ihre FinanzOnline-ID läuft am 03.03.2026 ab. Ohne Verlängerung kann Ihre Steuererklärung nicht erfolgen: https:// finanzonline-vgbmf .net/"`（“【联邦财政部】您的 FinanzOnline-ID 将于 2026 年 3 月 3 日过期。若不延长有效期将无法提交纳税申报……”）

#### 阶段 2：诱导访问高仿网银登录页或安装恶意安全应用

* **行为序列与强迫交互**：
  1. 受害者在手机或电脑端点击短信链接或扫描信函二维码后，进入外观逼真、在域名中嵌入 `sparkasse`、`volksbank`、`commerzbank`、`phototan`、`pushtan` 等字样的伪造网银网页，或在电子邮件附件/链接诱导下在计算机或智能手机安装银行木马（Banking-Trojaner）及所谓“新安全应用”。
  2. 例如冒充 Postbank 的短信直接要求用户为避免封户在智能手机安装“新安全应用”，或由伪造网银输入遮罩（Eingabemaske）接管用户的常规交互路径。
* **真实诱骗原话 / 界面文案**：

> **【强制安装伪造安全应用诱骗短信原文】**
> * `"Um die Sperrung Ihres Kontos zu vermeiden, ist es erforderlich unsere neue Sicherheits-App auf Ihrem Smartphone zu installieren. http:// postbank. id471655 .com"`（“为避免您的账户被冻结，您必须在智能手机上安装我们的新安全应用……”）

#### 阶段 3：端内凭据、激活信与 TAN 认证要素采集（含 Vishing 电话协同）

* **行为序列与强迫交互**：
  1. **网页与木马表单采集**：攻击者在高仿网银页面或木马伪造输入遮罩中要求受害者输入网上银行 `PIN`、`TAN` 码、个人身份信息（Personendaten）、手机号，甚至要求提前备好或录入 `photoTAN` 纸质激活信信息，以完成所谓“同步”“合法性延长”或“取消可疑交易”。
  2. **Vishing 语音协同实战（2026 年 3 月巴登-符腾堡州真实案例）**：一名来自巴登-符腾堡州的女性消费者于 2026 年 3 月收到发件人显示为 `Trade Republic` 的短信，声称有一笔 `9.016,20 EUR` 的出金即将执行，若非本人操作须拨打短信所附电话。受害者拨通后接入攻击者搭建的虚假呼叫中心，被对方以“账户正处于危险之中”制造恐慌，并被一步步诱导在银行 App 中亲自生成一个所谓“托管账户（Treuhandkonto）”，随后将自己名下全部存款转入该账户。
  3. 德国金管局 BaFin 同时披露的 Vishing 变体还包括：攻击者利用 VoIP 篡改来电显示为银行真实号码，冒充银行职员致电（多针对老年群体），以“银行倒闭”或“犯罪团伙威胁资金安全”为由制造时间压力，或在语音信箱留言要求针对“黑客攻击”回电，并由自动语音提示直接索取银行或信用卡数据。
* **真实诱骗原话 / 界面文案**：

> **【巴登-符腾堡州 2026 年 3 月真实受害案例话术（原文转述）】**
> * 受害者自述收到的短信内容：`"Ich bekam eine SMS, dass eine Auszahlung über 9.016,20 Euro anstehen würde. Wenn ich diese Transaktion nicht veranlasst haben sollte, sollte ich eine Telefonnummer wählen."`（“我收到一条短信，称有一笔 9,016.20 欧元的提现即将进行。如果我没有发起这笔交易，就应该拨打一个电话号码。”）
> * 虚假银行客服通话话术：`"Mir wurde erklärt, dass mein Konto in Gefahr sei und ich in der Bank-App ein Treuhandkonto generieren sollte, wohin ich mein ganzes Geld überwiesen habe."`（“对方对我解释说我的账户处于危险之中，让我必须在银行 App 里生成一个托管账户，于是我把所有的钱都转了过去。”）
>
> **【BaFin 披露网银与 Vishing 诱骗话术转述】**
> * 网银钓鱼要求：`Darin fordern Kriminelle die Empfängerinnen und Empfänger auf, ihre PIN und TAN fürs Onlinebanking preiszugeben.`（“犯罪分子在其中要求收件人泄露其网上银行的 PIN 和 TAN。”）
> * Vishing 恐慌借口：攻击者声称受害者资金正面临银行倒闭（Bankschließungen）或犯罪组织（kriminelle Organisationen）的威胁，或语音留言称账户遭遇黑客攻击（von einem Hackerangriff betroffen sei），要求立即回拨并输入银行或信用卡数据。

#### 阶段 4：转账劫持、盗刷与直接借记（Lastschrift）收割

* **行为序列与强迫交互**：
  1. 攻击者利用窃取的 `PIN`、`TAN`、激活信息或受害者在电话诱导下完成的银行 App 转账，迅速将受害者账户资金转移或用于在线购物消费。
  2. 若受害者因点击钓鱼链接误装恶意 App，木马除在后台静默将正常转账重定向至攻击者控制账户（`Überweisungen auf Konten der Betrügerinnen und Betrüger umleiten`）外，还可能触发短时大批量群发钓鱼 SMS，给受害者造成高额移动通信账单损失。
  3. 攻击者亦将通过钓鱼获取的 `IBAN` 与银行信息用于网上购物“访客直接借记（Lastschriftbetrug）”无密码扣款，直接从受害者活期账户划扣资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [德国金管局 BaFin: Datendiebstahl durch Phishing Schutzhinweise](https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/finanzbetrug-erkennen/datendiebstahl/datendiebstahl.html)
  * [德国消费者中心 Verbraucherzentrale: Sparkasse pushTAN & photoTAN Fake-SMS](https://www.verbraucherzentrale.de/wissen/digitale-welt/mobilfunk-und-festnetz/fakesms-zu-onlinebanking-steuerbescheiden-und-gerichtsverfahren-67038)
