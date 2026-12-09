# [事件] 欧美与亚太假冒运营商 eSIM 到期续期与「取消未授权转移」钓鱼劫持手机号

* **攻击类型**：密码框诱导 / 电信账户接管与 eSIM 换卡劫持（Smishing 短信钓鱼、高仿运营商自助门户凭据窃取、运营商热线/门户鉴权绕过及官方换卡短号社工诱发）
* **活跃时间与地区**：2021 年 12 月–2026 年 5 月（集中爆发于 2023 年秋–2026 年） · 欧洲（德国、波兰、英国、俄罗斯/东欧）与亚太（印度、日本） · 英国反欺诈机构 Cifas 录得 2024 年未经授权 SIM 换卡案件同比暴增 **1,055%**（向国家欺诈数据库 NFD 上报近 **3,000 起**，电信产品身份欺诈上升 **87%** 逾 **16,000 起**，设施接管跃升 **76%**，其中 **48%** 涉及手机账户，61 岁以上人群占账户接管受害者 **29%**）；俄罗斯 F.A.C.C.T. 自 2023 年秋起仅在一家金融机构即监测到超 **100 次**利用 eSIM 劫持入侵网银的企图；德国联邦数据保护专员公署（BfDI）于 2025 年 6 月因代理商欺诈及 `MeinVodafone` 在线门户与热线组合认证漏洞导致第三方可未授权访问 eSIM 配置文件，对 **Vodafone GmbH** 开出总计 **4,500 万欧元**（其中 eSIM 认证缺陷专项罚金 **3,000 万欧元**）罚单
* **涉事软件与样本**：仿冒德国 O2 门户（`login.02-center.de`、`portal-o2.com`）、仿冒德国 Vodafone 语音信箱与 `MeinVodafone` 钓鱼页面（含伪装字段 `vodafonemvf` 与 `.ru` 恶意 APK 分发站）、仿冒波兰运营商 **Play** / **Plus** / **Orange** 取消 eSIM 门户（`play-esimpl.com`、`plusesimpl.com`）、印度运营商官方换卡短号滥用链（Airtel `121`、Jio/Vi `199`）及运营商自助门户 / `SM-DP+` eSIM 二维码签发系统

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（高紧迫感停机短信、反向“取消转卡”恐吓与假语音信箱/客服来电）

* **行为序列与强迫交互**：
  1. **德国 O2 / 号码停用钓鱼支线（2023 年 12 月–2026 年）**：攻击者伪造运营商发件名群发德语 Smishing 短信，谎称受害者的号码将被停用、O2 手机 SIM 卡“今日到期”或“将于 19:00 终止并封锁”，附带短链接或伪装域名诱导立即点击“延期/核验”。
  2. **德国 Vodafone 解除拦截与假语音信箱支线（2021 年 12 月–2024 年 3 月）**：攻击者冒充 `"Vodafone"` 发送短信，谎称受害者刚在 Google Play 商店购物失败是因为开启了第三方扣费拦截（`Drittanbietersperre`），诱导点击含 `vodafonemvf` 字样的链接在假 `"MeinVodafone"` 页面解除；或伪造未接来电/语音信箱通知短信及电子邮件（谎称“1 月 29 日安全部门录得一段 58 秒重要语音消息，若不立即收听账号将被封锁”），诱导访问 `.ru` 等域名的落地页。
  3. **波兰 Play / Plus / Orange 反向恐吓支线（2023 年 6 月–2025 年）**：由波兰国家级应急响应中心 CSIRT NASK（CERT Polska）披露，攻击者反向利用受害者对换卡的恐惧心理，发送短信“感谢您申请将实体 SIM 卡转移为 eSIM，若非本人操作请点击下方链接取消订单”，迫使慌乱中的受害者主动点击钓鱼链接。
  4. **亚太与东欧支线（2023 年秋–2026 年）**：在俄罗斯及东欧，攻击者先通过泄露库、撞库或钓鱼获取运营商账户初始凭据；在印度，假冒客服致电受害者，以“4G 升 5G / KYC 实名补录否则 2 小时内断网”施压；在日本，攻击者利用民众紧迫感与密码复用习惯针对运营商账户发起 eSIM 换卡接管。
* **真实诱骗原话 / 界面文案**：

> **【德国 O2 SIM 卡到期与停机倒计时短信】**
> * `"Ihre o2 Simkarte läuft Heute aus. Verlängern Sie Ihre Simkarte unter: Link. Ihr o2 Team"`（您的 o2 SIM 卡今日到期。请通过以下链接延长您的 SIM 卡：链接。您的 o2 团队）
> * `"Guten Tag, Ihre O2-Verträge werden um 19:00 Uhr gekündigt und gesperrt! Verifizieren Sie umgehend Ihre Daten auf: https://login.02-center.de."`（您好，您的 O2 合同将于 19:00 被终止并封锁！请立即在 https://login.02-center.de 核验您的数据。）
> * `"Lieber Kunde, Ihre Rufnummer wird deaktiviert. Für weitere Nutzung klicken Sie hier: Link"`（尊敬的客户，您的电话号码将被停用。如需继续使用请点击此处：链接）
>
> **【德国 Vodafone 第三方扣费拦截与假语音信箱邮件/短信】**
> * `"Lieber Vodafone-Kunde, Du hast gerade versucht, etwas im Google Play Store zu kaufen. Das geht leider nicht, weil Du die Drittanbieter-Sperre aktiviert hast. Willst Du die Sperre jetzt aufheben? Das kannst Du ganz einfach in der MeinVodafone-App: [Link] Freundliche Grüße, Dein Vodafone-Team"`（亲爱的 Vodafone 客户，您刚才尝试在 Google Play 商店购买内容，但由于您已开启第三方拦截而未能成功。想现在解除拦截吗？您可以在 MeinVodafone 应用中轻松操作：[链接] 谨致问候，您的 Vodafone 团队）
> * `"Wir möchten Sie darüber informieren, dass kürzlich Wartungsarbeiten durchgeführt wurden. Der Sicherheitsdienst teilt Ihnen mit, dass am 29. Januar eine wichtige Sprachnachricht von 58 Sekunden von der Nummer xxxxx aufgezeichnet wurde. Es ist dringend erforderlich, dass Sie sofort auf Ihre Voicemail zugreifen, um diese wichtige Nachricht anzuhören und eine Sperrung Ihres Kontos zu vermeiden. Klicken Sie dazu bitte auf den untenstehenden Link."`（谨此通知，近期进行了系统维护。安全部门告知您，1 月 29 日来自号码 xxxxx 的一条 58 秒重要语音消息已被录制。您亟需立即访问语音信箱收听该重要消息，以避免您的账户被封锁。请点击下方链接。）
>
> **【波兰 Play / Plus 反向“非本人转 eSIM 请点击取消”恐吓短信】**
> * `"Dziękujemy za przeniesienie Sima do eSim, jeśli nie pytałeś o to przeniesienie kliknij poniższy link aby anulować zamówienie"`（感谢您将 SIM 卡转移至 eSIM，如果您并未申请此转移，请点击下方链接取消订单）

---

#### 阶段 2：诱导进入与下载 / 落地页跳转（视觉混淆门户与恶意应用侧载诱导）

* **行为序列与强迫交互**：
  1. **视觉混淆假冒运营商门户**：欧洲受害者点击短信中的链接后，被定向至高度仿冒运营商官方登录界面的钓鱼网站，例如用数字 `0` 冒充字母 `O` 的 `login.02-center.de`、`portal-o2.com`，以及冒充波兰 Play、Plus 自助平台的 `play-esimpl.com`、`plusesimpl.com`。
  2. **恶意语音信箱 APK 侧载引导（德国支线变体）**：部分假语音信箱短信跳转至俄罗斯域名（`.ru`）网页，界面显示收件人手机号并谎称语音消息采用“高质量格式”，只能通过下载专用 `"Voicemail-App"` 收听，同时在下载按钮下方直接附上绕过 Android 系统拦截的操作指引。
  3. **客服语音引导打开短信编辑界面（印度支线）**：假冒客服在通话中引导受害者退出常规网银认知警惕，直接打开手机自带短信应用准备向运营商官方短号（`121` 或 `199`）发送指令。
* **真实诱骗原话 / 界面文案**：

> **【假语音信箱下载页侧载诱导文案（德语）】**
> * `"Wenn ein Fenster erscheint, das die Installation verhindert, wählen Sie 'Einstellungen' und aktivieren Sie die Installation von unbekannten Apps."`（如果出现阻止安装的弹窗，请选择“设置”并启用“安装未知应用”。——搭配 `"Voicemail-App herunterladen"` 按钮使用）

---

#### 阶段 3：端内强迫交互与凭据 / 换卡指令提交

* **行为序列与强迫交互**：
  1. **钓鱼门户窃取运营商账号密码、客服 PIN 与实时 OTP**：在 `login.02-center.de`、`play-esimpl.com`、`plusesimpl.com` 等高仿门户中，页面依次强制要求受害者输入运营商自助账户用户名/密码、客户服务 PIN 码（如德国 O2 的个人客户密码 **PKK**）以及实时下发的短信确认码；攻击者后台同步登录受害者真实运营商账户（或利用德国 Vodafone `MeinVodafone` 门户与客服热线间的认证缺陷），将受害者实体 SIM 卡替换为新的 eSIM。
  2. **诱导受害者亲手向官方短号发送换卡绑定指令（印度支线）**：攻击者不在自己手机直接操作，而是通过话术诱导受害者在自己手机上向运营商官方短号（Airtel 为 `121`，Jio/Vi 为 `199`）发送包含**攻击者邮箱**或**攻击者手机 32 位 `EID` 与 15 位 `IMEI`** 的官方换卡申请短信；当运营商风控系统下发二次确认短信时，攻击者继续电话指挥受害者回复 `1` 予以放行。
* **真实诱骗原话 / 界面文案**：

> **【印度支线诱导发送至官方短号的换卡指令文本】**
> * `eSIM <攻击者邮箱>`（发送至运营商官方短号 `121` / `199`，将新 eSIM 激活码邮件指向攻击者邮箱）
> * `GETESIM <攻击者32位EID> <15位IMEI>`（发送至运营商官方短号，直接将受害者手机号绑定至攻击者持有的 eUICC 硬件设备）
>
> **【原文转述话术】**
> * 假客服要求受害者在收到运营商官方下发的 eSIM 变更二次确认短信时回复 `"1"` 以完成所谓的“5G 升级或 KYC 实名校验”。

---

#### 阶段 4：窃密、盗刷与收割（空中写卡断网、短信 OTP 全拦截与网银/社交账户洗劫）

* **行为序列与强迫交互**：
  1. **eSIM 激活码生成与瞬时断网劫持**：运营商 `SM-DP+` 服务器签发 eSIM 激活二维码（或直接向攻击者预设的 EID 推送配置文件），攻击者在自有支持 eSIM 的手机上扫码完成空中写卡；几乎在同一瞬间，受害者原手机上的物理 SIM 卡或旧 eSIM 被运营商注销，屏幕状态变为「无服务（No Service）」彻底断网、无法接听电话与接收短信。
  2. **接管全部短信/语音 2FA 并洗劫网银与社交关系链**：攻击者完全接管受害者手机号的所有呼入通话与短信（包括银行、证券及各类应用的一次性动态验证码），立即触发网银密码重置并转空活期与定期存款；同时利用与手机号绑定的即时通讯软件（Messenger）账号接管受害者身份，向受害者通讯录好友群发消息进一步实施欺诈索款；若受害者此前在德国假语音信箱分支中侧载了恶意 APK，设备还会被用于后台窃取本地数据并静默群发高额扣费/钓鱼短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BleepingComputer: SIM swappers hijacking phone numbers in eSIM attacks (2024)](https://www.bleepingcomputer.com/news/security/sim-swappers-hijacking-phone-numbers-in-esim-attacks)
  * [Cifas UK: 1,055% surge in unauthorised SIM swaps hits telco and mobile sector (2025)](https://www.cifas.org.uk/newsroom/huge-surge-see-sim-swaps-hit-telco-and-mobile)
  * [BfDI Germany: Federal Commissioner imposes 30M EUR fines on Vodafone over eSIM authentication flaws (2025-06)](https://www.bfdi.bund.de/SharedDocs/Pressemitteilungen/EN/2025/06_Geldbu%C3%9Fe-Vodafone.html)
  * [CSIRT NASK Gov.pl: Warning on scammers impersonating telecom operators over fake eSIM transfer (2025)](https://www.gov.pl/web/baza-wiedzy/uwaga-csirt-nask-ostrzega---oszusci-podszywaja-sie-pod-operatorow-telekomunikacyjnych-i-platforme-allegro)
  * [Verbraucherzentrale: Fake O2 SMS SIM expiration phishing warnings (2025/2026)](https://www.verbraucherzentrale.de/wissen/digitale-welt/mobilfunk-und-festnetz/neue-voicemaildrittanbietersperre-betrugsversuche-per-sms-und-mail-61763)
  * [東洋経済オンライン：eSIMの利便性を悪用してSIMスワップが進化 (2026)](https://toyokeizai.net/articles/-/945187?page=3)
