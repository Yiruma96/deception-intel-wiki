# [事件] 奥地利通报假冒FinanzOnline与ÖGK退费网银签名盗转案

* **攻击类型**：金融欺诈（政府财税/社保退费主题钓鱼邮件、制造截止期限紧迫感、诱导跳转仿冒门户窃取网银登录凭据与信用卡数据并实施转账）
* **活跃时间与地区**：2026 年 10 月（2026-10-07 接报 ÖGK 退费钓鱼；2026-10-13 接报 BMF 气候奖金钓鱼） · 奥地利 · 定量指标：单封钓鱼邮件诱饵金额分别为「2026 年气候奖金（Klimabonus 2026）**145 至 400 欧元**」与「ÖGK 退费 **2,998.00 欧元**」（未披露受害总人数与实际损失总额）
* **涉事软件与样本**：仿冒奥地利联邦财政部（BMF / FinanzOnline）与奥地利健康保险基金（ÖGK）的钓鱼邮件及关联仿冒网页表单/网银登录页面（具体钓鱼 URL 与域名未在通报中公开）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递（冒充奥地利 BMF 与 ÖGK 发送补贴/退费钓鱼邮件）

* **行为序列与强迫交互**：
  1. **变体一（假冒 BMF 气候奖金通知，2026-10-13 接报）**：攻击者冒充奥地利联邦财政部「气候保护与公民事务处（Bundesministerium für Finanzen, Referat Klimaschutz & Bürgerangelegenheiten）」群发主题为 `BMF | Hinweis: Bearbeitungsfrist Klimabonus 2026 endet bald` 的钓鱼邮件，谎称收件人在奥地利的主要居住地尚未登记 2026 年气候奖金（Klimabonus 2026）申请，且申请截止日期（2026 年 12 月 31 日）临近，并以二氧化碳定价收入直接返还、每人可领 145 至 400 欧元（18 岁以下额外加发半档地区标准）诱使收件人「核对已存银行账户数据」。
  2. **变体二（假冒 ÖGK 高额退费通知，2026-10-07 接报）**：攻击者冒充奥地利健康保险基金（ÖGK，邮件内错写为 `OGK Österreich`）群发主题为 `ÖGK | Rückerstattung` 的钓鱼邮件，直接宣称收件人的 **2,998.00 欧元**退费已获「官方批准」，将立即汇入其指定银行账户，并刻意加注「重要提示」排斥信用卡、强调仅接受银行转账入账，以此定向引导至网银凭据窃取链路。
* **真实诱骗原话 / 界面文案**：

> **【变体一：假冒 BMF 气候奖金钓鱼邮件全文（2026-10-13）】**
> * `"BMF | Hinweis: Bearbeitungsfrist Klimabonus 2026 endet bald"`（BMF | 提示：2026 年气候奖金受理期限即将结束）
> * `"Klimabonus 2026 / Die Antragsfrist endet am 31. Dezember 2026. Ihr Antrag wurde bisher nicht registriert."`（2026 年气候奖金 / 申请截止日期为 2026 年 12 月 31 日。您的申请尚未登记。）
> * `"BMF-Mitteilung · Klimabonus 2026 · Frist: 31.12.2026"`（BMF 通知 · 2026 年气候奖金 · 截止期限：31.12.2026）
> * `"Guten Tag, Anträge gehen im Alltag schnell unter — das ist völlig verständlich. Für Ihren Hauptwohnsitz in Österreich liegt allerdings noch kein Antrag auf den Klimabonus 2026 vor, und die Frist rückt näher. Dabei handelt es sich um eine direkte Rückerstattung aus den Einnahmen der CO₂-Bepreisung, die grundsätzlich allen in Österreich gemeldeten Personen zusteht."`（您好，日常生活中很容易遗漏申请——这完全可以理解。然而，您在奥地利的主要居住地目前仍未提交 2026 年气候奖金申请，且截止日期已日益临近。该款项系碳定价收入的直接返还，原则上所有在奥地利登记居住的人士均有权领取。）
> * `"Wie viel Sie erhalten, hängt von Ihrer Wohngemeinde und der dortigen Anbindung an öffentliche Verkehrsmittel ab — konkret sind das 145 bis 400 Euro . Für Personen unter 18 Jahren kommt noch die halbe Regionalstufe obendrauf."`（您可领取的金额取决于您所居住的市镇及当地公共交通接驳情况——具体为 145 至 400 欧元。18 岁以下人员还将额外获得半档地区标准补贴。）
> * `"Die Auszahlung läuft direkt über das bei uns hinterlegte Bankkonto. Bevor Sie den Antrag absenden, lohnt sich ein kurzer Blick darauf, ob Ihre Kontodaten noch aktuell und korrekt gespeichert sind."`（款项将直接通过您在我方登记的银行账户发放。在提交申请前，建议您简要核对您的银行账户数据是否仍为最新且保存无误。）
> * `"Voraussetzungen auf einen Blick: Hauptwohnsitz in Österreich erforderlich / Antragsfrist: 31. Dezember 2026"`（申领条件一览：须在奥地利拥有主要居住地 / 申请截止日期：2026 年 12 月 31 日）
> * `"Mit freundlichen Grüßen / Bundesministerium für Finanzen / Referat Klimaschutz & Bürgerangelegenheiten"`（谨致问候 / 联邦财政部 / 气候保护与公民事务处）
>
> **【变体二：假冒 ÖGK 退费钓鱼邮件全文（2026-10-07）】**
> * `"ÖGK | Rückerstattung"`（ÖGK | 退费）
> * `"Sehr geehrte Kundin, sehr geehrter Kunde, Ihre Rückerstattung wurde von der OGK Österreich offiziell genehmigt. Sie haben Anspruch auf eine Rückzahlung in Höhe von 2.998,00 EUR. Diese Rückerstattung wird sofort auf das von Ihnen angegebene Bankkonto überwiesen – eine Gutschrift erfolgt umgehend."`（尊敬的客户：您的退费已获奥地利 OGK 官方批准。您有权获得 2,998.00 欧元的退款。该笔退费将立即汇入您指定的银行账户——款项将即时入账。）
> * `"Wichtiger Hinweis: Die OGK akzeptiert für diese Rückerstattung keine Kreditkarten. Die Auszahlung erfolgt ausschließlich per Banküberweisung und wird sofort auf Ihr hinterlegtes Bankkonto gutgeschrieben."`（重要提示：OGK 本次退费不接受信用卡。款项仅通过银行转账支付，并将立即计入您已登记的银行账户。）

#### 阶段 2：诱导点击邮件行动按钮与外部钓鱼页跳转

* **行为序列与强迫交互**：
  1. **变体一（BMF 钓鱼按钮）**：邮件在「核对银行账户信息」话术后设置高对比行动按钮 `[Jetzt Antrag stellen]`，并在按钮下方加注伪装说明文字，谎称点击后将跳转至联邦财政部（BMF）官方申请入口。
  2. **变体二（ÖGK 钓鱼按钮）**：邮件在声明「仅支持银行转账即时到账」后设置 `[Rückerstattung bestätigen]` 行动按钮，催促收件人点击确认银行入账信息。
* **真实诱骗原话 / 界面文案**：

> **【BMF 钓鱼邮件按钮与跳转说明】**
> * `"Jetzt Antrag stellen"`（立即提交申请）
> * `"Weiterleitung zur offiziellen Antragsstelle des BMF."`（跳转至 BMF 官方申请入口。）
>
> **【ÖGK 钓鱼邮件按钮文案】**
> * `"[Rückerstattung bestätigen]"`（[确认退费]）

#### 阶段 3：钓鱼表单端内凭据与银行账户数据窃取

* **行为序列与强迫交互**：
  1. 受害人点击邮件内嵌按钮或链接后，被导流至仿冒奥地利税务门户（FinanzOnline）、医保服务机构（ÖGK / 养老保险机构 PV）或伪造在线银行登录的钓鱼表单页面。
  2. 据 Watchlist Internet 通报披露，同类假冒财政部/FinanzOnline 与 ÖGK 钓鱼活动还常配合「有退税可领」「需更新数据」「会员资格即将到期/延长」或「FinanzOnline 注册即将失效」等诱饵，诱使受害人在链接表单内提交用户账号登录信息、个人银行账户详情、信用卡数据或在线网银（Onlinebanking）登录凭据。
* **真实诱骗原话 / 界面文案**：原文未披露跳转后钓鱼落地页的逐字表单标签（仅摘要通报常见关联诱饵关键词 `"Steuerrückerstattung verfügbar"`（有退税可领）、`"Daten müssen aktualisiert werden"`（数据须更新）、`"Frist läuft ab"`（期限即将届满）、`"Rückerstattung genehmigt"`（退费已批准）、`"Versicherungsdaten aktualisieren"`（更新保险数据）、`"Mitgliedschaft verlängern"`（延长会员资格））。

#### 阶段 4：盗用凭据与诱导实施银行转账收割

* **行为序列与强迫交互**：
  1. 据 Watchlist Internet 针对 BMF 气候奖金钓鱼案的警示，攻击者的直接企图为窃取受害人的**信用卡数据（Kreditkartendaten）**、**在线网银登录凭据（Logins für Onlinebanking）**，或直接诱导受害人**执行银行转账（Durchführung von Überweisungen）**。
  2. 针对 ÖGK 退费钓鱼案，攻击者重点收割用户账号访问信息（Zugangsinfos zu Nutzer:innenkonten）、信用卡数据及网银登录凭据，进而实施资金盗取与账户入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BMF | Hinweis: Bearbeitungsfrist Klimabonus 2026 endet bald - Watchlist Internet](https://www.watchlist-internet.at/phishing/bmf-hinweis-bearbeitungsfrist-klimabonus-2026-endet-bald)
  * [ÖGK | Rückerstattung - Phishing - Watchlist Internet](https://www.watchlist-internet.at/phishing/oegk-rueckerstattung)
