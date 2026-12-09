# [事件] 意大利CERT-AgID警示仿冒PagoPA政务支付平台交通罚单催缴网页窃取信用卡

* **攻击类型**：政务支付平台仿冒钓鱼（PagoPA 伪造交通违章罚单催缴收银台窃取个人与信用卡信息）
* **活跃时间与地区**：2025 年 4 月（CERT-AgID 于 `2025/04/22` 发布通报） · 意大利（全国范围迅速扩张，接到大量市民上报）
* **涉事软件与样本**：
  * **被仿冒机构与品牌**：PagoPA S.p.A.（`Team PagoPA Veloce` / 意大利公共行政数字支付平台）、ATAC S.p.A.（罗马公共交通公司版权落款）、Guardia Costiera（意大利海岸警卫队徽标被盗用）
  * **实测钓鱼网址（来自官方通报截图）**：`https://d.r5.wbsprt.com/drevoexpres.sk/index/info.php`、`www.luxuryonlochlomond.co.uk/wp-admin/css/govit/govit/`（利用被入侵的第三方 WordPress 等站点路径托管仿冒页）
  * **涉案金额与编号特征**：违章罚款原额 `174 €`（或另一变体 `125 €`）、威慑逾期加倍金额 `450 €`、虚构案卷编号 `[81768902]`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：群发带逼真案卷号与紧迫期限的违章催缴邮件/短信

* **行为序列与强迫交互**：
  1. 攻击者通过电子邮件或短信（`via email o SMS`）大规模发送冒充意大利国家级政务支付平台 `PagoPA` 的违章催款通知（自称 `Team PagoPA Veloce` / `Il Servizio Sanzioni Stradali a Sua disposizione`）。
  2. 消息采用正式公文口吻并附带看似可信的案卷编号（如 `[81768902]`）和具体金额（`174 €`），以“本日内未缴将于次日自动上调至 `450 €`”制造极度紧迫的财务恐吓，诱导车主点击 `"Accedi al Pagamento Sicuro Online"` 链接。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 PagoPA 道路违章催缴钓鱼邮件全文（官方通报截图原文）】**
> * 邮件标题：`"Gentile Sollecito di Pagamento Relativo a Sanzione Stradale - Team PagoPA Veloce"`（“关于道路交通违章处罚的友善付款催告 —— PagoPA 快速团队”）
> * 正文内容：`"Egregio/a proprietario/a del veicolo, Le scriviamo da Team PagoPA Veloce con la presente per richiamare la Sua attenzione su un importo ancora dovuto per una sanzione relativa a una violazione del codice della strada, identificata dal numero di riferimento [81768902]. L'importo attualmente in attesa di pagamento ammonta a 174 €. La preghiamo di considerare che, in caso di mancata ricezione del pagamento entro la fine della giornata odierna, l'importo complessivo sarà automaticamente aggiornato alla cifra di 450 €. Al fine di agevolare la Sua regularizzazione ed evitare l'applicazione dell'importo maggiorato, Le mettiamo a disposizione la nostra piattaforma sicura per il pagamento online tramite il seguente collegamento: Accedi al Pagamento Sicuro Online"`（“尊敬的车主：我们是 PagoPA 快速团队，特此提请您注意一笔尚未结清的违反道路交通法规罚款，参考编号为 [81768902]。当前待缴金额为 174 欧元。请注意，若今日结束前未收到付款，总金额将自动更新为 450 欧元。为便于您办理合规缴费并避免适用加倍金额，我们通过以下链接为您提供安全在线支付平台：进入安全在线支付”）
> * 金额对比与底部免责声明：`"Importo attuale: 174 € (Valido fino ad oggi) | Importo successivo (a partire da domani): 450 €"`；底部伪造系统落款：`"*Questo messaggio è stato generato automaticamente dal sistema PagoPA..."`（“*本消息由 PagoPA 系统自动生成……”）

![阶段 1 实景（报告原图）：冒充 Team PagoPA Veloce 的交通罚单催缴钓鱼邮件，以当日内 174 欧元逾期升至 450 欧元胁迫点击支付链接](../../../assets/report_screenshots/p2_cred/cert-agid-gov-it-7df7497076_b91aff0d.png)

#### 阶段 2：跳转驻留在被黑域名的像素级高仿 PagoPA 缴费门户

* **行为序列与强迫交互**：
  1. 受害者点击链接后，浏览器跳转至被攻击者控制的第三方被黑域名子路径，例如 `https://d.r5.wbsprt.com/drevoexpres.sk/index/info.php` 或 `www.luxuryonlochlomond.co.uk/wp-admin/css/govit/govit/`。
  2. 页面顶部高仿 `pagoPA` 官方蓝色回环徽标，甚至拼贴了意大利海岸警卫队（Guardia Costiera）徽章及底部 `© 2025 - ATAC S.p.A. PagoPA.` 或完整罗马总部地址与税号（`PagoPA S.p.A. ... P.IVA 15376371009`）等真实机构信息以假乱真（部分模板甚至混杂残余法语导航栏 `"Vous êtes : Un particulier..."`）。
  3. 蓝色横幅再次强调违章事由（如违停罚单 `Pagamento verbale TPL`）及 5 日内未缴从 `174€` 飙升至 `450€` 的警告，或直接展示待缴金额 `125€`。
* **真实诱骗原话 / 界面文案**：

> **【变体 A 钓鱼落地页文案（d.r5.wbsprt.com 截图原文）】**
> * 顶部横幅：`"Pagamento verbale TPL"` / `"Hai ricevuto una sanzione di 174€ per sosta non autorizzata. È possibile effettuare il pagamento entro 5 giorni dalla data della violazione."` / `"⚠️ Dopo tale termine, l'importo salirà a 450€."`（“TPL 罚单支付 / 您因未经授权停车收到 174 欧元罚单。可在违章之日起 5 日内完成付款。⚠️ 超过该期限后，金额将升至 450 欧元。”）
> * 页脚：`"© 2025 - ATAC S.p.A. PagoPA."`
>
> **【变体 B 钓鱼落地页文案（luxuryonlochlomond.co.uk 截图原文）】**
> * 主标题与引导语：`"Effettuare il pagamento di 125€"` / `"Vi preghiamo gentilmente di compilare le informazioni richieste qui sotto con attenzione e precisione."` / `"Confermare le informazioni"`（“支付 125 欧元 / 请仔细、准确填写以下所需信息。/ 确认信息”）

![阶段 2 实景（报告原图）：托管于 d.r5.wbsprt.com 的高仿 PagoPA 违停罚单页面，拼贴海岸警卫队徽标与 174€/450€ 恐吓横幅](../../../assets/report_screenshots/p2_cred/cert-agid-gov-it-7df7497076_11a01d47.png)

![阶段 2 实景（报告原图）：托管于被黑 WordPress 站点 www.luxuryonlochlomond.co.uk 的高仿 PagoPA 125€ 缴款信息确认页](../../../assets/report_screenshots/p2_cred/cert-agid-gov-it-7df7497076_4f61b871.png)

#### 阶段 3：分步采集个人身份信息与信用卡敏感凭据

* **行为序列与强迫交互**：
  1. 在首屏表单中，钓鱼页面先要求受害者逐项填写个人身份与联络信息：变体 A 要求填写 `Cognome`（姓）、`Nome`（名）、`E-mail`（电子邮箱）、`Numero di telefono`（电话号码）并点击 `"Continua"`；变体 B 要求填写 `Cognome *`、`Nome *`、出生日期（`mm / dd / yyyy`）、邮政编码（`CAP *`）、`Email *` 并点击 `"Confermare"`。
  2. 提交个人信息后，流程进入伪装成“安全支付平台”的信用卡信息采集界面，诱导受害者在恶意网页中输入信用卡完整凭据（`inserire gli estremi della propria carta di credito`）。
* **真实诱骗原话 / 界面文案**：

> **【表单字段与按钮原文】**
> * 变体 A 字段：`"Cognome"`、`"Nome"`、`"E-mail"`、`"Numero di telefono"`、按钮 `"Continua"`（继续）
> * 变体 B 字段：`"Cognome *"`、`"Nome *"`、`"mm / dd / yyyy"`、`"CAP *"`、`"Email *"`、按钮 `"Confermare"`（确认）

#### 阶段 4：信用卡资料窃取与资金盗刷收割

* **行为序列与强迫交互**：
  1. 受害者提交信用卡信息后，攻击者实时窃取持卡人完整个人资料与银行卡信息，进而用于未授权交易或资金盗刷；由于站点本身为恶意收银台，并不实际销账所谓交通罚单。
  2. CERT-AgID 与 PagoPA 安全团队持续监测并协同处置关停上述恶意域名，同时向认证机构分发相关 IoC 指标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [意大利 CERT-AgID: Campagne di Phishing a tema PagoPA False Sanzioni Stradali](https://cert-agid.gov.it/news/campagne-di-phishing-a-tema-pagopa-false-sanzioni-stradali)
