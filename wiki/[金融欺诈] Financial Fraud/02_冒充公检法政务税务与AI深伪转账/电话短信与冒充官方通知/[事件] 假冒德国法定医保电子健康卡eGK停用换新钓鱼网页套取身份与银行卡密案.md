# [事件] 假冒德国法定医保电子健康卡eGK停用换新钓鱼网页套取身份与银行卡密案

* **攻击类型**：金融欺诈（冒充德国法定医疗保险机构 AOK · 电子健康卡 `Gesundheitskarte` 换新升级与身份核验钓鱼邮件及仿冒网页窃取个人身份数据与网银凭据）
* **活跃时间与地区**：2024 年 7 月 – 2026 年 7 月（发件域名 `aok-krankenversicherung.com` 于 2024 年 7 月中旬注册；德国消费者中心 Phishing-Radar 于 2026 年 5 月 29 日披露冒充 AOK 索取网银登录的「身份核验」钓鱼邮件，并于 2026 年 7 月 14 日再度披露冒充 AOK「健康卡换新」钓鱼浪潮，设定 2026 年 7 月 15 日截止、8 月 1 日停用倒计时） · 德国（覆盖北威州等全德 AOK 法定医保参保人群，原文未披露具体受害人数与累计经济损失）
* **涉事软件与样本**：假冒德国法定医疗保险机构 **AOK**（官方域名为 `aok.de`，官方门户为 `Mein AOK`）；已披露钓鱼发件域 `aok-krankenversicherung.com`；仿冒在线申请与身份核验钓鱼网页（`Fake-Seite`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 AOK 发送健康卡停用换新或账户核验钓鱼邮件制造紧迫感

* **行为序列与强迫交互**：
  1. **换卡升级波次（2024 年 7 月起延续至 2026 年 7 月 14 日波次）**：诈骗分子利用非官方发件地址（如 2024 年 7 月中旬注册的 `aok-krankenversicherung.com`）向德国医保参保人批量发送邮件，采用无针对性的群发称谓（如 `"Sehr geehrte Versicherte, sehr geehrter Versicherter"`）。
  2. 邮件谎称参保人持有的旧版电子健康卡（`Gesundheitskarte`）已失效或因安全及兼容「新型数字读卡设备」（`neue digitale Lesegeräte`）原因必须更换为新版（2026 年 7 月 14 日波次专门针对「2023 年 1 月前签发的健康卡」），并设定极短截止期限（如要求在 `15. Juli 2026` 前完成更换，否则自 `1. August 2026` 起无法继续使用），威胁不更新将导致医疗费用不再报销、甚至产生额外自费支出。
  3. **关联「Mein AOK」身份核验波次（2026 年 5 月 29 日）**：同类冒充 AOK 的钓鱼邮件还以「`Mein AOK` 访问权限需要完成待处理的身份核验（`Identitätsprüfung`）」为借口，威胁自 `29.05.2026` 起封锁在线账户访问。
* **真实诱骗原话 / 界面文案**：

> **【2024 年起流传的 AOK 换卡威胁原话（inFranken 引述德国北威州消费者中心通报）】**
> * `"Wir informieren Sie, dass eine neue Version Ihrer Gesundheitskarte jetzt verfügbar ist. Es ist unbedingt erforderlich, dieses Update durchzuführen, um weiterhin Ihre Gesundheitskarte erstattet zu bekommen."`（谨通知您，您健康卡的新版本现已上线。必须执行此更新，方可继续享受健康卡报销待遇。）
> * `"Wenn Sie dieses Update nicht durchführen, werden Ihre Gesundheitskosten nicht mehr übernommen und die Nutzung Ihrer alten Karte könnte zusätzliche, nicht gedeckte Kosten verursachen."`（若您不执行此更新，您的医疗费用将不再被承担，继续使用旧卡可能会产生额外的未覆盖费用。）
>
> **【2026 年 7 月 14 日 AOK 健康卡换新波次主题与称谓（Verbraucherzentrale 披露）】**
> * 邮件主题：`"Wichtige Information zu Ihrer Gesundheitskarte"`（关于您健康卡的重要信息）
> * 群发称谓：`"Sehr geehrte Versicherte, sehr geehrter Versicherter"`（尊敬的参保女士、尊敬的参保先生）
> * **【原文转述话术】**：邮件称 2023 年 1 月之前签发的健康卡出于安全原因及为兼容新型数字读卡器必须更换；若未能在 2026 年 7 月 15 日前完成更换，健康卡自 2026 年 8 月 1 日起将无法继续使用。
>
> **【2026 年 5 月 29 日 AOK 身份核验波次主题（Verbraucherzentrale 披露）】**
> * 邮件主题：`"AOK: Bestätigung Ihrer Daten erforderlich"`（AOK：需要确认您的数据）

#### 阶段 2：诱导点击邮件内「提交申请」链接跳转仿冒医保网页

* **行为序列与强迫交互**：
  1. 邮件正文末尾嵌入高仿按钮或超链接（如 `"Senden Sie meine Anfrage"`），诱导急于保住医保报销资格的参保人直接点击。
  2. 点击后页面跳转至与正规 AOK 官网（`aok.de`）毫无关联的外部钓鱼网页（`Fake-Seite`），网页视觉高度模仿法定医保机构门户风格以降低受害人防备。
* **真实诱骗原话 / 界面文案**：

> **【邮件按钮 / 链接引导原话】**
> * `"Senden Sie meine Anfrage"`（发送我的申请）

#### 阶段 3：高仿表单套取个人身份资料并叠加诱导登录网银验证

* **行为序列与强迫交互**：
  1. 在换卡钓鱼网页（`Fake-Seite`）上，系统要求受害人逐项填写并提交各类个人敏感资料（`personenbezogene Daten`），以「申请新卡」或「确认保单信息」。
  2. 在 2026 年 5 月 29 日披露的冒充 AOK「身份核验」同类攻击流中，钓鱼页面在要求输入个人资料之后，进一步强迫或诱导受害人通过**网上银行登录（`Anmeldung über das Online-Banking`）**来完成所谓「身份确认」，从而将医保钓鱼直接升级为网银凭据收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在「AOK 数据确认」钓鱼页面中，声称访问 `Mein AOK` 必须通过待处理的身份核验，在输入个人资料后还需额外通过网上银行登录以确认身份，否则自 2026 年 5 月 29 日起封锁在线访问。

#### 阶段 4：滥用个人资料实施身份盗窃与金融凭据盗用

* **行为序列与强迫交互**：
  1. 参保人在钓鱼页面输入的所有个人数据均被幕后犯罪分子实时截获；德国消费者中心明确指出，不法分子会将收集到的个人身份信息用于**身份盗窃（`Identitätsdiebstahl`）**等违法犯罪活动。
  2. 若受害人在附加的「网银身份验证」环节输入银行登录凭据，则进一步面临网上银行账户被接管及资金被盗转（同档案库 2026 年 6 月 26 日 AOK 钓鱼变体亦存在直接给出收款 IBAN/BIC 诱导手动转账的手法）的风险。
* **真实诱骗原话 / 界面文案**：本阶段为后端数据滥用与盗用阶段，原文未披露新增界面话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing-Radar: Aktuelle Warnungen (Gesundheitskarte) - Verbraucherzentrale](https://www.verbraucherzentrale.de/phishingradar-archiv-71872)
  * [Vorsicht bei neuer Gesundheitskarte von der Krankenkasse: Betrugsversuche mit Phishing-Mails - inFranken](https://www.infranken.de/ratgeber/technik/internet-handy/vorsicht-bei-neuer-gesundheitskarte-von-der-krankenkasse-betrugsversuche-mit-phishing-mails-art-5903128)
