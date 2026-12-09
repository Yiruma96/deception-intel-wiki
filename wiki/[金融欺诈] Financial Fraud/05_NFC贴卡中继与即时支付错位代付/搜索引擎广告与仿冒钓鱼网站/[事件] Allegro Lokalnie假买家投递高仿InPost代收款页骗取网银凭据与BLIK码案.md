# [事件] Allegro Lokalnie假买家投递高仿InPost代收款页骗取网银凭据与BLIK码案

* **攻击类型**：金融欺诈 · 仿冒波兰本地交易平台（Allegro Lokalnie / OLX / Vinted）、仿冒快递平台（InPost）代收款/配送费页面及克隆银行登录页窃取网银凭据、支付卡信息与 BLIK 支付码
* **活跃时间与地区**：2022 年 9 月（CSIRT KNF 首轮交易平台仿冒域名集中通报）至 2025 年 1 月（CSIRT KNF 月度欺诈报告披露仿冒 OLX Payments / InPost / 波兰多家商业银行持续活跃；InPost 配送费钓鱼自 2023、2024 年起反复复现） · 波兰全国 · 定量指标：CSIRT KNF 于 2025 年 1 月单月通报包含银行仿冒、政务平台仿冒、电信积分、InPost 配送费钓鱼及 OLX Payments 恶意应用在内的 10 类典型互联网欺诈活动（未披露具体发案数与涉案金额）
* **涉事软件与样本**：
  * **仿冒交易与物流品牌**：`Allegro Lokalnie`（`allegrolokalnie.pl`）、`OLX` / `OLX Payments`（`olx.pl`）、`Vinted`（`vinted.pl`）、`InPost`、`Poczta Polska`（波兰邮政）
  * **仿冒钓鱼域名（CSIRT KNF 2022 年通告披露）**：`allegrolokalnie.online`、`olx.pl-getpay.xyz`、`vinted.pl-site`
  * **关联恶意 Android 应用载体（2025 年 1 月通报）**：仿冒 `OLX Payments` 应用，运行后进一步引导安装仿冒 `Google Services` 应用
  * **同源仿冒银行与支付通道**：`Bank Pekao`、`Santander Bank Polska`、`PKO BP`、`Alior Bank`、`Bank BNP Paribas`；支付与窃取目标涵盖电子银行登录凭据（dane uwierzytelniające do bankowości elektronicznej）、支付卡信息（dane kart płatniczych）及波兰即时支付系统 **BLIK 码（kody BLIK）**

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒交易平台域名与社交/短信渠道触达

* **行为序列与强迫交互**：
  1. 攻击者注册与波兰主流二手及电商交易平台高度相似的钓鱼域名（如冒充 `allegrolokalnie.pl` 的 `allegrolokalnie.online`、冒充 `olx.pl` 的 `olx.pl-getpay.xyz` 以及冒充 `vinted.pl` 的 `vinted.pl-site`），或直接伪装成平台官方支付组件投放钓鱼入口。
  2. 在 2025 年 1 月波兰金融监管局计算机安全事件响应团队（CSIRT KNF）汇总的同源钓鱼生态中，攻击者还通过 SMS 短信（如冒充 InPost 要求补缴配送费、冒充 Alior Bank 警告账户因异常被锁定）、电子邮件（如冒充 Bank Pekao 声称密码过期需重置）以及 Facebook 广告（如冒充波兰多家银行以高息存款奖励和礼品券为诱饵）多渠道触达目标受害者。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒交易平台与银行/物流触达话术）】**
> * 冒充 `InPost` 发送短信，通知受害者所谓“必须缴纳一笔配送费用”（informowali o rzekomej konieczności uiszczenia opłaty dostawczej）。
> * 冒充 `Alior Bank` 发送短信，声称因发现异常情况已暂时冻结网银访问权限（informowali w nich o rzekomym zablokowaniu dostępu z powodu podejrzenia nieprawidłowości），催促点击钓鱼链接恢复。
> * 冒充 `Bank Pekao` 发送邮件，声称密码已过期必须立即更新，诱导点击 `"Zmień hasło"`（修改密码）按钮。
> * 冒充波兰银行在 Facebook 投放广告，宣称现有定期存款可额外获得 `+3%` 利息及礼品券（bon upominkowy）。

#### 阶段 2：诱导跳转仿冒物流/支付应用并展示 InPost 领款页面

* **行为序列与强迫交互**：
  1. **交易与物流代收款链路（2025 年 1 月 OLX Payments 变体）**：受害者进入并启动伪装成 `OLX Payments` 的钓鱼/恶意应用后，界面会进一步引导其下载安装另一个伪装为 `Google Services` 的恶意应用。
  2. 完成跳转后，系统向受害者呈现一个印有官方 **InPost 标志（logotyp InPost）** 的收款表单页面，页面以“可领取交易资金”为核心视觉引导，诱导卖家或买家继续输入敏感银行信息。
  3. **纯网页仿冒链路**：在 `allegrolokalnie.online`、`olx.pl-getpay.xyz`、`vinted.pl-site` 及高仿 InPost 配送费钓鱼页中，受害者点击链接后直接落地至复刻波兰邮政/快递或交易平台风格的支付与领款向导页面。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼应用与页面标题/引导文案（CSIRT KNF 原文披露）】**
> * `"Uiszczenie opłaty dostawczej"`（缴纳配送费用——仿冒 InPost 钓鱼主题）
> * `"Dodatkowe pieniądze czekają"`（额外资金等待领取——同类补贴/领款诱导模板）
>
> **【原文转述话术】**
> * 带有 InPost 标志的虚假表单页面向用户提示“可以领取资金”（formularz wykorzystujący logotyp InPost i informujący o możliwości odbioru środków finansowych）。

#### 阶段 3：克隆波兰网银登录面板与支付卡/BLIK 信息采集

* **行为序列与强迫交互**：
  1. 在仿冒 InPost 收款表单或假冒交易平台领款向导的下一步，页面弹出克隆的波兰商业银行网银登录入口（CSIRT KNF 报告中记录的同类克隆登录页涵盖 Bank Pekao、Santander Bank Polska、PKO BP、Alior Bank、Bank BNP Paribas 等主流银行）。
  2. 受害者根据页面提示点选自身开户行，或直接在仿冒快递费/账户验证表单中填写网络银行登录账号、密码、银行卡卡号/有效期/CVV 等支付卡信息，并在高仿银行验证页面输入手机银行生成的 **BLIK 六位即时支付码**（kody BLIK）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（银行登录与安全核验托词）】**
> * 冒充 `Bank BNP Paribas` 等银行克隆页面以所谓“出于安全原因及核验信息准确性的需要”（rzekomymi względami bezpieczeństwa i koniecznością weryfikacji poprawności danych）为由，要求用户输入电子银行登录凭据。

#### 阶段 4：网银接管与 BLIK / 银行卡资金盗刷

* **行为序列与强迫交互**：
  1. 受害者在仿冒 InPost 代收款表单、假银行登录页或假支付卡校验页提交的电子银行登录凭据、支付卡信息与 BLIK 支付码被实时回传至攻击者后台。
  2. 攻击者随即利用窃取的网银会话或 BLIK 支付码完成资金划转或消费盗刷，清空受害者银行账户余额。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Przegląd wybranych oszustw internetowych - Styczeń 2025 | CSIRT KNF](https://cebrf.knf.gov.pl/component/content/article/przeglad-wybranych-oszustw-internetowych-styczen-2025?catid=14:ostrzezenia-csirt&Itemid=101)
  * [Uwaga na fałszywe strony popularnych portali sprzedażowych - PAP](https://www.pap.pl/aktualnosci/news%2C1431470%2Cuwaga-na-falszywe-strony-popularnych-portali-sprzedazowych-jest)
