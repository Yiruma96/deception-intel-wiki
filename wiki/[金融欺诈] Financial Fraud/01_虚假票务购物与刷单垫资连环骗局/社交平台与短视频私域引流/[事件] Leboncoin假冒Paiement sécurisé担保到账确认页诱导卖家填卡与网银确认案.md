# [事件] Leboncoin假冒Paiement sécurisé担保到账确认页诱导卖家填卡与网银确认案

* **攻击类型**：点对点二手交易平台社工欺诈 + 支付/确认钓鱼网站诱导 + 同伙冒充平台或支付服务顾问来电协同（账户劫持与银行账户盗窃）
* **活跃时间与地区**：2025 年全年（法国 Cybermalveillance.gouv.fr 2025 年度报告披露） · 法国 · 2025 年法国 17Cyber 服务针对「银行账户被盗」的援助搜索量同比上升 205%；在线账户劫持总体成为法国专业群体第 1 大威胁（援助请求同比 +45%，其中企业/协会 +52%，地方政府/行政机构 +14%）
* **涉事软件与样本**：被仿冒/利用交易平台：Leboncoin、Vinted、Facebook MarketPlace；涉事载体：假冒支付与支付确认钓鱼网站（sites d’hameçonnage）、同伙冒充平台或支付服务顾问的欺诈来电；恶意家族/样本哈希：原文未披露具体钓鱼域名、恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与交易沟通引流

* **行为序列与强迫交互**：
  1. 在点对点二手商品交易平台（包括 Leboncoin、Vinted 与 Facebook MarketPlace）上，攻击者注册或操控假冒买家/假冒卖家账号（de faux vendeurs ou acheteurs），针对平台上的普通交易用户发起沟通。
  2. 攻击者以完成「商品付款（le paiement）」或「确认收付款/支付状态（la confirmation du paiement）」为由，诱导交易对方脱离正常平台内置流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Sur les plateformes de vente entre particuliers (Leboncoin, Vinted, Facebook MarketPlace), de faux vendeurs ou acheteurs cherchent à pirater les comptes de leurs interlocuteurs en les orientant vers des sites d’hameçonnage pour le paiement ou la confirmation du paiement...`（在点对点二手交易平台 Leboncoin、Vinted、Facebook MarketPlace 上，假冒卖家或买家试图通过将对话方引导至用于支付或确认支付的钓鱼网站来劫持其账户。）

#### 阶段 2：诱导跳转高仿支付/确认钓鱼网站

* **行为序列与强迫交互**：
  1. 假冒交易方将外部钓鱼网站链接发送给受害者，引导其进入仿冒二手交易平台或关联支付服务的钓鱼页面，声称需在该页面完成付款或付款确认操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文字。

#### 阶段 3：同伙冒充平台/支付顾问来电协同诱骗

* **行为序列与强迫交互**：
  1. 受害者访问钓鱼页面期间或前后，攻击者通常安排同伙（un complice）拨打语音电话介入，冒充二手交易平台官方客服顾问（un conseiller de la plateforme）或支付服务顾问（un conseiller d’un service de paiement）。
  2. 假冒顾问在通话中配合钓鱼页面引导受害者提交账户认证凭据、支付或确认所需信息，消除受害者对外部钓鱼页面的戒心并促使其完成交互操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `...souvent avec l’appel d’un complice qui se fait passer pour un conseiller de la plateforme ou d’un service de paiement.`（……且通常伴随着一名同伙的电话来电，该同伙冒充平台顾问或支付服务顾问。）

#### 阶段 4：双重账户接管与银行资金窃取

* **行为序列与强迫交互**：
  1. 诈骗分子通过钓鱼页面收集的凭据与同伙假客服电话的配合，同时达成两类窃取目标：一方面接管受害者在 Leboncoin 等二手交易平台上的账号（可用于后续继续行骗或冒充身份）；另一方面直接攻破并盗取受害者的银行账户（leurs comptes bancaires），实施资金盗刷或非法转账。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Les escrocs ciblent ainsi les comptes des victimes sur les plateformes de vente mais également leurs comptes bancaires.`（诈骗分子借此不仅针对受害者在交易平台上的账户，也针对其银行账户。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Le piratage de comptes en ligne en 2025 - Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/donnees-perso-piratage-compte-ra25)
