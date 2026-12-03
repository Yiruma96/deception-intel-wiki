# [事件] 欧美与亚太假冒运营商 eSIM 到期续期与「取消未授权转移」钓鱼劫持手机号

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 欧洲（德国/波兰/英国/东欧）与亚太（印度/日本）
* **涉事软件与样本**：仿冒德国 O2 门户（`login.02-center.de`、`portal-o2.com`）、仿冒波兰 Play/Plus 取消 eSIM 门户（`play-esimpl.com`、`plusesimpl.com`）及印度运营商官方换卡短号（Airtel `121`、Jio/Vi `199`）滥用链

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 群发高紧迫感短信或拨打客服电话：欧洲支线谎称「SIM 卡今日到期停机」或反向恐吓「感谢办理实体卡转 eSIM，若非本人操作请立即点击链接取消」；印度与东欧支线则以「4G 升 5G / KYC 实名补录否则 2 小时内断网」施压。 | **【停机倒计时与反向“非本人转卡请点取消”恐吓】**<br>「Ihre o2 Simkarte läuft Heute aus. Verlängern Sie Ihre Simkarte unter: Link. Ihr o2 Team」<br>「Guten Tag, Ihre O2-Verträge werden um 19:00 Uhr gekündigt und gesperrt! Verifizieren Sie umgehend Ihre Daten auf: https://login.02-center.de.」<br>「Dziękujemy za przeniesienie Sima do eSim, jeśli nie pytałeś o to przeniesienie kliknij poniższy link aby anulować zamówienie」 |
| **2. 诱导进入/下载** | 受害者点击视觉混淆域名（如用数字 `0` 冒充字母 `O` 的 `02-center.de`）进入高仿运营商自助门户页面，或按假客服语音引导打开手机短信编辑界面。 | — |
| **3. 端内强迫交互** | 钓鱼门户依次要求输入运营商自助账户密码、客户服务 PIN（PKK）及实时下发的短信确认码；印度支线则诱骗受害者亲手向运营商官方短号 `121`/`199` 发送含攻击者邮箱或攻击者设备 32 位 `EID` 的官方换卡指令，并在收到运营商二次确认短信时按 `1` 放行。 | **【诱导发送官方换卡指令绑定攻击者邮箱/EID】**<br>诱导发送「eSIM <攻击者邮箱>」或「GETESIM <攻击者32位EID> <15位IMEI>」至官方短号。 |
| **4. 盗刷/收割** | 运营商 `SM-DP+` 服务器签发 eSIM 激活二维码并由攻击者在其自有 eUICC 手机扫码空中写卡，受害者手机瞬间变为「无服务（No Service）」彻底断网失联；攻击者接管全部短信与语音 OTP，立即重置网上银行密码盗空定期存款与账户余额。 | — |

### 汇聚信源与样本
* [BleepingComputer: SIM swappers hijacking phone numbers in eSIM attacks (2024)](https://www.bleepingcomputer.com/news/security/sim-swappers-hijacking-phone-numbers-in-esim-attacks/)
* [Cifas UK: 1,055% surge in unauthorised SIM swaps hits telco and mobile sector (2025)](https://www.cifas.org.uk/newsroom/huge-surge-see-sim-swaps-hit-telco-and-mobile)
* [BfDI Germany: Federal Commissioner imposes 30M EUR fines on Vodafone over eSIM authentication flaws (2025-06)](https://www.bfdi.bund.de/SharedDocs/Pressemitteilungen/EN/2025/06_Geldbu%C3%9Fe-Vodafone.html)
* [CSIRT NASK Gov.pl: Warning on scammers impersonating telecom operators over fake eSIM transfer (2025)](https://www.gov.pl/web/baza-wiedzy/uwaga-csirt-nask-ostrzega---oszusci-podszywaja-sie-pod-operatorow-telekomunikacyjnych-i-platforme-allegro)
* [Verbraucherzentrale: Fake O2 SMS SIM expiration phishing warnings (2025/2026)](https://www.verbraucherzentrale.de/wissen/digitale-welt/mobilfunk-und-festnetz/neue-voicemaildrittanbietersperre-betrugsversuche-per-sms-und-mail-61763)
* [東洋経済オンライン：eSIMの利便性を悪用してSIMスワップが進化 (2026)](https://toyokeizai.net/articles/-/945187?page=3)
