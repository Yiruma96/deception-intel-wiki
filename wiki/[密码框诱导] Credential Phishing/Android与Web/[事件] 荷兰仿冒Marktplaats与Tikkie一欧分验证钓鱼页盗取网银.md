# [事件] 荷兰仿冒Marktplaats与Tikkie一欧分验证钓鱼页盗取网银

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 假冒二手买家以“1 欧分转账验证身份”诱导访问克隆网银页面窃取账密
* **活跃时间与地区**：2019 年起持续活跃并见于荷兰反诈通报（原始档案归档于 2026 年 2 月） · 荷兰 · 原始通报为通用手法警示，未披露具体发案数量与涉案金额
* **涉事软件与样本**：
  * **滥用交易场景与仿冒对象**：荷兰二手交易平台 `Marktplaats` 等在线交易网站；受害者常用网上银行登录页面（`website van uw bank` / `nep-website`）
  * **诱骗载体**：虚假“1 欧分”付款请求链接（`betaallinkje` / `betaalverzoek voor 1 cent`）与高仿银行登录网页

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒二手买家在交易平台搭讪并渲染受骗顾虑

* **行为序列与强迫交互**：
  1. 受害者在 `Marktplaats` 等荷兰在线交易平台发布待售商品。
  2. 攻击者伪装成有意向购买的买家向卖家发送消息，主动表达交易意向。
  3. 为打消受害者对后续反常要求的戒心，假买家先声称自己过去网购曾遭遇糟糕受骗经历，因此必须先确认卖家是否真实可信。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假买家身份核验试探：`"De zogenaamde koper wil wel eerst weten of u te vertrouwen bent. Hij of zij zegt namelijk een nare ervaring te hebben gehad met online aankopen."`（所谓买家声称想先确认您是否值得信赖，自称此前有过糟糕的网购经历。）

#### 阶段 2：以“1 欧分转账核验全名/账号”为由发送钓鱼付款链接

* **行为序列与强迫交互**：
  1. 假买家进一步向卖家提出“一欧分（或几欧分）验证”要求：声称只要卖家向其转账 1 欧分，对方就能在转账记录中看到卖家的完整姓名，从而确认卖家身份真实；或以“借此确认卖家提供了正确的收款银行账号”为借口。
  2. 部分案件中，诈骗者还会同时向卖家索要身份证件复印件（`een kopie van uw identiteitsbewijs`）。
  3. 假买家并不通过平台内置担保通道交易，而是向受害者发送一个专门用于支付这 1 欧分的外部“付款链接”（`betaallinkje`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 1 欧分验证与索要证件借口：`"Om zeker te weten wie u bent, vraagt de ‘koper’ u een (paar) cent over te maken. Want bij de overschrijving ziet de ‘koper’ uw volledige naam. En daardoor kan hij/zij controleren of u het echt bent. Ook wordt wel de smoes gebruikt dat u op deze manier het juiste rekeningnummer doorgeeft. Soms vraagt de oplichter om een kopie van uw identiteitsbewijs."`（为确认您的身份，“买家”要求您转账一（几）欧分，称通过转账可以看到您的全名从而核实身份；或编造借口称以此确认您提供的是正确银行账号。有时诈骗者还会索要您的身份证件复印件。）

#### 阶段 3：跳转仿冒网银登录界面诱导输入银行账号与登录凭据

* **行为序列与强迫交互**：
  1. 受害者点击假买家发来的 1 欧分付款链接后，页面在视觉上高度伪装为受害者开户银行的官方网上银行网站，使其误以为正处于安全的银行页面内。
  2. 实际上该链接将受害者导向攻击者控制的仿冒钓鱼网站（`nep-website`），页面诱导受害者填写银行账号（`bankrekeningnummer`）以及网上银行登录凭据（`inloggegevens`）以完成所谓小额校验。
* **真实诱骗原话 / 界面文案**：原文未披露伪造银行登录页面的逐字按钮或表单字段文案；据 Fraudehelpdesk 转述，该 1 欧分付款链接在视觉上仿冒受害者开户行官方网站，使卖家误以为正在本人网银页面内操作并提交银行账号与登录凭据。

#### 阶段 4：实时回传网银凭据接管网上银行并盗空账户

* **行为序列与强迫交互**：
  1. 受害者在仿冒页面上填写的所有数据——包括银行账号与网上银行登录凭据——均直接落入攻击者手中。
  2. 攻击者随即利用窃取到的凭据直接登录受害者的网上银行系统（`internetbankieren`），接管账户权限并实施资金盗转（若受害者此前还应要求提供了身份证件复印件，攻击者还可进一步冒用受害者身份实施其他欺诈）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ik krijg een betaalverzoek voor 1 cent - Fraudehelpdesk](https://www.fraudehelpdesk.nl/fraude/ik-krijg-een-betaalverzoek-voor-1-cent)
