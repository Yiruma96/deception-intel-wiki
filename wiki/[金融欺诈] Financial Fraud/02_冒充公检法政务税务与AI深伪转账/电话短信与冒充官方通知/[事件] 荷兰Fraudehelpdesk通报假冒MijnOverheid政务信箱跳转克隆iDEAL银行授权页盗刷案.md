# [事件] 荷兰Fraudehelpdesk通报假冒MijnOverheid政务信箱跳转克隆iDEAL银行授权页盗刷案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 仿冒政务电子信箱与在线支付迁移核验邮件诱导跳转登录窃密
* **活跃时间与地区**：2026 年 11 月（Fraudehelpdesk 分别于 2026 年 11 月 12 日与 2026 年 11 月 27 日发布两起虚假邮件样本通报） · 荷兰 · 原始通报未披露具体受影响人数或涉案金额
* **涉事软件与样本**：
  * **仿冒政务与支付机构名义**：荷兰政务电子信箱 `MijnOverheid`（邮件发件署名 `Mijnoverheid` / `MijnOverheid`，假借荷兰税务局 `Belastingdienst` 名义）；荷兰在线支付体系 `iDEAL` 与欧洲支付倡议 `Wero`（邮件发件署名 `iDEALNL` / `iDEAL | Wero – Nederland`）
  * **诱骗载荷形态**：仿冒政务通知与支付身份验证电子邮件（内嵌钓鱼跳转按钮 `[Bekijk het bericht in MijnOverheid]` 与 `START VERIFICATIE`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：群发仿冒政务信箱与 iDEAL/Wero 迁移通知邮件

* **行为序列与强迫交互**：
  1. **变体 A（仿冒 MijnOverheid 政务信箱通知，2026 年 11 月 27 日通报）**：攻击者以 `Mijnoverheid` 为发件人向目标邮箱群发主题为“您的 MijnOverheid 收件箱收到新消息”的邮件，正文中植入荷兰国家机构视觉标识（Rijksoverheid 徽章），声称荷兰税务局（`Belastingdienst`）发来重要通知，若不及时处理可能造成延误或产生额外费用（`vertraging ... of extra kosten`）。
  2. **变体 B（仿冒 iDEAL / Wero 身份验证通知，2026 年 11 月 12 日通报）**：攻击者以 `iDEALNL` 为发件人发送主题为“请在 2026 年 11 月 15 日前完成您的 iDEAL 验证”的邮件，假借欧洲新规 `PSD2` 与“iDEAL 向 Wero 过渡”为由，要求收件人在 2026 年 11 月 15 日前完成一次性身份确认，并威胁逾期将无法把账户安全迁移至 Wero 且会丧失在线支付功能。
* **真实诱骗原话 / 界面文案**：

> **【变体 A：仿冒 MijnOverheid 政务税务通知邮件原文】**
> * 发件人与主题：`Van: Mijnoverheid` / `Onderwerp: Nieuw bericht in uw Berichtenbox van MijnOverheid`（发件人：Mijnoverheid / 主题：您的 MijnOverheid 电子信箱收到新消息）
> * `"Geachte heer/mevrouw, Waarom ontvangt u dit bericht? U heeft een nieuw bericht van de Belastingdienst ontvangen in uw Berichtenbox van MijnOverheid."`（尊敬的先生/女士，您为何收到此消息？您在 MijnOverheid 电子信箱中收到一封来自税务局的新消息。）
> * `"Wat moet u doen? Mogelijk moet u actie ondernemen naar aanleiding van dit bericht. Als u niets doet, kan dit gevolgen hebben — bijvoorbeeld vertraging als u iets moet regelen, of extra kosten. Lees het bericht daarom zo snel mogelijk."`（您需要做什么？您可能需要根据此消息采取行动。如果您不采取任何措施，可能会产生后果——例如您在办理事务时出现延误，或产生额外费用。因此请尽快阅读该消息。）

![阶段 1 实景（报告原图）：荷兰 Fraudehelpdesk 披露的假冒 MijnOverheid 税务通知钓鱼邮件截图](../../../assets/report_screenshots/p2_cred/www-fraudehelpdesk-nl-5c7d9e7cba_2a0ac478.png)

> **【变体 B：仿冒 iDEAL | Wero 迁移验证邮件原文】**
> * 发件人与主题：`Van: iDEALNL` / `Onderwerp: Voltooi je iDEAL-verificatie vóór 15 november 2026`（发件人：iDEALNL / 主题：请在 2026 年 11 月 15 日前完成您的 iDEAL 验证）
> * `"BELANGRIJK: VERIFICATIE VOOR iDEAL EN WERO"`（重要：iDEAL 与 WERO 验证）
> * `"Wij vragen u vriendelijk om uw identiteit eenmalig te bevestigen. Dit is nodig vanwege de nieuwe Europese regelgeving (PSD2) en de overgang van iDEAL naar Wero."`（我们诚请您进行一次性身份确认。这是由于新的欧洲法规 PSD2 以及从 iDEAL 向 Wero 过渡的需要。）
> * `"WANNEER: Graag vóór 15 november 2026. Zonder deze eenmalige bevestiging kunnen wij uw account niet veilig overzetten naar Wero."`（时间：请务必在 2026 年 11 月 15 日前完成。若没有此次一次性确认，我们无法将您的账户安全迁移至 Wero。）
> * `"Wat als u dit niet doet? – Wij kunnen uw account niet veilig overzetten naar Wero – U verliest na 15 november 2026 de toegang tot online betalingen – Om te voorkomen dat uw betalingen vastlopen, is het belangrijk dit op tijd te regelen"`（如果您不完成会怎样？– 我们无法将您的账户安全迁移至 Wero – 您将在 2026 年 11 月 15 日后失去在线支付权限 – 为避免您的支付受阻，务必按时办理）

![阶段 1 实景（报告原图）：荷兰 Fraudehelpdesk 披露的假冒 iDEAL 与 Wero 身份验证钓鱼邮件截图](../../../assets/report_screenshots/p2_cred/www-fraudehelpdesk-nl-c3b7dbf730_e556a4d0.png)

#### 阶段 2：限期施压与“仅限移动端”诱导点击外跳链接

* **行为序列与强迫交互**：
  1. 在 MijnOverheid 仿冒邮件末尾，攻击者设置高辨识度超链接 `[Bekijk het bericht in MijnOverheid]`，促使担心税务延误或额外罚费的用户直接点击。
  2. 在 iDEAL / Wero 仿冒邮件中，攻击者除设置紧迫截止日期（2026 年 11 月 15 日）并安抚用户“所有数据与交易记录均会保留”外，还刻意添加设备限制指令——要求用户**仅可在移动设备上完成验证**（`dit kan alleen op een mobiel apparaat`），诱导受害者在手机端点击醒目的洋红色按钮 `START VERIFICATIE` 进入下一跳钓鱼页面（移动端窄屏界面与跳转至手机银行 App 的视觉惯性更利于隐藏伪造域名）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼按钮与移动端操作限制文案】**
> * MijnOverheid 诱导链接：`"[Bekijk het bericht in MijnOverheid]"`（在 MijnOverheid 中查看消息）
> * iDEAL / Wero 移动端限制话术：`"Klik op de knop hieronder om de verificatie in enkele stappen af te ronden. Let op: dit kan alleen op een mobiel apparaat. Zorg daarnaast voor een stabiele internetverbinding, zodat het proces zonder onderbrekingen verloopt."`（点击下方按钮分几步完成验证。请注意：此操作仅可在移动设备上完成。此外请确保网络连接稳定，以便流程无中断进行。）
> * iDEAL / Wero 截止威胁与按钮：`"[START VERIFICATIE]"`（开始验证）；`"Deze verificatie moet worden voltooid uiterlijk 15 november 2026. Na deze datum kunnen wij uw verificatie helaas niet meer verwerken."`（此验证必须最迟于 2026 年 11 月 15 日完成。该日期之后我们将无法再处理您的验证。）

#### 阶段 3：跳转克隆身份核验与银行/政务凭据输入页

* **行为序列与强迫交互**：
  1. 受害者在移动端或桌面端点击邮件内嵌链接后，脱离正规政务或银行官方入口，被导向攻击者搭建的仿冒登录/核验落地页面，界面要求提交身份核验或支付渠道授权凭据。
  2. （注：Fraudehelpdesk 两份原始简报主要收录并曝光上述两类虚假电子邮件全文及邮件截图，未进一步披露跳转后钓鱼落地页的页面截图或表单字段源码。）
* **真实诱骗原话 / 界面文案**：原文未披露点击邮件外跳链接后落地页面的具体界面文案。

#### 阶段 4：窃取身份与网银授权凭据实施盗刷

* **行为序列与强迫交互**：
  1. 受害者在仿冒页面提交政务登录或银行/支付验证信息后，相关敏感凭据与交易授权即被攻击者实时获取。
  2. 攻击者借此接管受害者在线支付或银行账户权限实施未授权资金转移。（原始简报未公布具体受害人个案经过及损失金额。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fraudehelpdesk: Nieuw bericht in uw Berichtenbox van MijnOverheid](https://www.fraudehelpdesk.nl/valse-email/nieuw-bericht-in-uw-berichtenbox-van-mijnoverheid)
  * [Fraudehelpdesk: Voltooi je iDEAL-verificatie voor 15 november 2026](https://www.fraudehelpdesk.nl/valse-email/voltooi-je-ideal-verificatie-voor-15-november-2026-2)
