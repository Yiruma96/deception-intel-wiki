# [事件] 意大利CERT-AgID通报仿冒税务局SPID登录页交互钓鱼窃密案

* **攻击类型**：国家数字身份（SPID / CIE）与税务门户交互式凭据钓鱼（Telegram 控制面板驱动的实时 MFA 绕过）
* **活跃时间与地区**：2026 年 4 月—2026 年 11 月（CERT-AgID 分别于 `2026/04/10` 通报 SPID 仿冒活动、于 `2026/11/26` 通报 CIE 交互式钓鱼活动） · 意大利（定向攻击公共行政机构 `Pubbliche Amministrazioni`、私营企业及普通公民）
* **涉事软件与样本**：
  * **被仿冒机构与数字身份体系**：Agenzia delle Entrate / Agenzia delle Entrate–Riscossione（意大利税务局与征收局）、SPID（公共数字身份系统）、AgID（意大利数字局 `Agenzia per l'Italia Digitale`）、CIE（电子身份证 `Carta di Identità Elettronica` 2 级与 3 级认证）及意大利内政部（`Ministero dell'Interno`）
  * **实测钓鱼网址与被黑托管站点**：`www.mbahenendream.online/wp-content/plug...`（2026 年 4 月 SPID/税务局仿冒页）、`comunidad.prevenirsst.com/assets/js/jsf/a/index2.php`（2026 年 11 月 CIE 2 级仿冒页）
  * **攻击者后端控制渠道**：意大利语实时 Web 会话控制面板（`Pannello di Controllo`，按 `ID Sessione` 索引）配合 Telegram 机器人/频道分发会话激活链接

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递仿冒税务局专属区通知诱饵

* **行为序列与强迫交互**：
  1. **定向公共行政机构活动（2026 年 4 月）**：攻击者向意大利公共行政部门（`Pubbliche Amministrazioni`）及私营企业人员发送欺骗性通知（`comunicazioni ingannevoli`），邀请收件人登录其 `Agenzia delle Entrate`（意大利税务局）个人专属区（`area riservata`），并在邮件中嵌入经个性化定制的钓鱼链接（预先绑定目标邮箱地址）。
  2. **广谱 CIE 身份钓鱼活动（2026 年 11 月）**：攻击者继续以 `Agenzia delle Entrate` 为借口，诱导市民点击链接进入所谓的 `Carta di Identità Elettronica (CIE)` 2 级身份认证流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 通知内容邀请收件人访问其在意大利税务局的专属受限区域（`invitano gli utenti ad accedere alla propria area riservata dell'Agenzia delle Entrate`），并附带指向所谓身份核验登录页面的链接。

#### 阶段 2：跳转托管于被黑域名的高仿 SPID / CIE 登录界面

* **行为序列与强迫交互**：
  1. **SPID 仿冒登录页（2026 年 4 月 10 日通报，`www.mbahenendream.online`）**：网页顶部使用 `Agenzia Entrate Riscossione` 标志，底部嵌入 `AgID Agenzia per l'Italia Digitale` 官方标识，蓝色主表单模拟 SPID 登录框，且**通过链接参数预先填好受害者的电子邮箱（不可编辑态灰底框）**，大幅降低受害者警觉，仅要求输入密码。
  2. **CIE 2 级仿冒登录页（2026 年 11 月 26 日通报，`comunidad.prevenirsst.com`）**：页面托管在被入侵的第三方域名 `/assets/js/jsf/a/index2.php` 路径下，顶部左右两侧分别盗用意大利内政部（`MINISTERO DELL'INTERNO`）和电子身份证（`CARTA DI IDENTITÀ ELETTRONICA`）官方徽标，居中以大号蓝色标题标注 `RICHIESTA D'ACCESSO CIE LIVELLO 2` / `Agenzia delle Entrate`，完整复刻了“凭 CIE 账号密码登录”“App CieID 扫码登录（带动态倒计时 `Validità codice: 1'43"` 与占位码图形）”以及“读卡器（CIE 3 级）登录”三栏官方布局。
* **真实诱骗原话 / 界面文案**：

> **【2026 年 4 月 SPID 仿冒登录页原文（mbahenendream.online 截图）】**
> * 引导文案：`"PER ACCEDERE A QUEST'AREA DEVI EFFETTUARE L'ACCESSO CON IL TUO INDIRIZZO EMAIL."`（“要访问此区域，您必须使用您的电子邮箱地址登录。”）
> * 表单与按钮：`"Email"`（预填）、`"Password"`、`"Mostra password"`（显示密码）、`"Prosegui"`（继续）
>
> **【2026 年 11 月 CIE 2 级仿冒登录页原文（prevenirsst.com 截图）】**
> * 页头提示：`"RICHIESTA D'ACCESSO CIE LIVELLO 2"` / `"Agenzia delle Entrate"`（“CIE 2 级访问请求 / 税务局”）
> * 左侧凭据登录区：`"Entra con le tue credenziali CIE"`（“使用您的 CIE 凭据登录”）→ `"Numero CIE o Codice fiscale o Email"`（CIE 号码、税号或邮箱）、`"Password"`、`"Hai dimenticato la password? Richiedine una nuova."`（忘记密码？申请新密码）、按钮 `"Annulla"`（取消） / `"Procedi"`（继续）
> * 右侧扫码区与底部读卡区：`"Entra con App CieID"` / `"Se hai attivato le Credenziali CIE (livello 2) e hai certificato il dispositivo, apri l'App CieID ed inquadra il QR Code."` / `"Validità codice: 1'43\""`（“使用 CieID 应用登录 / 若您已激活 CIE 凭据（2 级）并认证设备，请打开 CieID 应用扫描二维码 / 二维码有效期：1分43秒”）；`"Entra con lettura carta"`（“使用读卡方式登录”）

![阶段 2 实景（报告原图）：2026 年 4 月托管于 mbahenendream.online 的高仿税务局 SPID 登录页，预填邮箱并套用 AgID 标识](../../assets/report_screenshots/p2_cred/cert-agid-gov-it-9789557e78_7848b7bf.png)

![阶段 2 实景（报告原图）：2026 年 11 月托管于 comunidad.prevenirsst.com 的高仿内政部 CIE 2 级认证页面](../../assets/report_screenshots/p2_cred/cert-agid-gov-it-3f22d8021d_aaa80df9.png)

#### 阶段 3：提交第一因子凭据并由 Telegram 驱动的交互式控制面板实时绕过 MFA

* **行为序列与强迫交互**：
  1. 在 SPID 钓鱼页中，受害者输入邮箱密码点击 `Prosegui` 后即交出机构邮箱与系统入口密码；在 CIE 钓鱼页中，受害者输入 `CIE 号码 / 税号 / 邮箱` 与 `Password` 点击 `Procedi` 后，钓鱼站点随即在后端生成一条带有唯一 `ID Sessione` 的实时会话，并通过 **Telegram** 向攻击者推送会话控制链接。
  2. **Telegram 运营链路特征**：CERT-AgID 分析发现，若直接访问控制面板而不附带有效的会话 ID，页面会返回错误提示，要求操作员返回通过 Telegram 收到的链接重新进入。
  3. **交互式面板动态诱导 MFA（`Pannello di Controllo`）**：攻击者通过该全意大利语控制面板与正在线等待的受害者进行**实时交互（phishing interattivo）**，根据需要向受害者浏览器动态推送下一屏伪造验证页或报错提示，以套取 CIE 2 级所依赖的第二因素认证及额外敏感信息：
     - 下发个人详细信息核验页或报错页（`Details (Verde)` / `Details Error (Rosso)`）；
     - 分别触发邮箱验证、短信一次性验证码或 App 推送确认交互与错误重试（`Email (Verde)` / `Email Error (Rosso)`、`SMS (Verde)` / `SMS Error (Rosso)`、`App (Verde)`）；
     - 在输入框自由编写并向当前受害者推送**自定义问题**（`Fai una domanda all'utente`，例示问题为索要意大利税号 `"Es: Qual è il tuo codice fiscale?"`，点击 `"Invia Domanda"` 发送）；
     - 完成窃密后点击 `Finalizza (Success)` 结束会话。
* **真实诱骗原话 / 界面文案**：

> **【攻击者交互式控制面板界面原文（Pannello di Controllo 截图）】**
> * 面板标题与会话标识：`"Pannello di Controllo"` / `"ID Sessione: ..."`（“控制面板 / 会话 ID”）
> * 自定义实时提问模块：`"Fai una domanda all'utente"` / 输入占位符 `"Es: Qual è il tuo codice fiscale?"`（“向用户提问 / 例如：您的税号是什么？”） / 按钮 `"Invia Domanda"`（“发送问题”）
> * 会话流控按钮：`"Details (Verde)"`、`"Details Error (Rosso)"`、`"Email (Verde)"`、`"Email Error (Rosso)"`、`"SMS (Verde)"`、`"SMS Error (Rosso)"`、`"App (Verde)"`、`"Finalizza (Success)"`

![阶段 3 实景（报告原图）：与 Telegram 通知联动的全意大利语实时交互式钓鱼控制面板 Pannello di Controllo](../../assets/report_screenshots/p2_cred/cert-agid-gov-it-3f22d8021d_dbf3294e.png)

#### 阶段 4：公共部门账号接管、数字身份跨域滥用与数据外泄

* **行为序列与强迫交互**：
  1. 在面向公共行政机构（PA）与企业的活动中，攻击者利用窃取的登录凭据未经授权访问机构电子邮箱与内部业务系统，进而外泄敏感政务/商业数据或篡改官方文件，造成法律、声誉及运营层面的严重后果。
  2. 在 CIE 活动中，由于单一公民数字身份（无论 SPID 还是 CIE）均可用于登录意大利海量公共行政服务及合作私营机构在线平台，攻击者借助实时套取的密码与二因子认证信息接管受害者数字身份后，可突破 `Agenzia delle Entrate` 诱饵范围，跨域访问其他政务/金融服务、窃取个人及税务资料并实施后续欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Agenzia delle Entrate – campagna di phishing mirata alle Pubbliche Amministrazioni - CERT-AGID](https://cert-agid.gov.it/news/agenzia-delle-entrate-campagna-di-phishing-mirata-alle-pubbliche-amministrazioni)
  * [L'identità digitale CIE nel mirino dei criminali con phishing interattivo - CERT-AGID](https://cert-agid.gov.it/news/lidentita-digitale-cie-nel-mirino-dei-criminali-con-phishing-interattivo)
