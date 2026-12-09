# [事件] 爱尔兰仿冒An Post快递与eFlow高速过路费短信缴费页窃取卡密

* **攻击类型**：短信钓鱼（Smishing）与高仿缴费网页凭据窃取 · 仿冒国家邮政（An Post）包裹补费及高速公路运营商（eFlow）欠费催缴钓鱼
* **活跃时间与地区**：2020年4月（FraudSMART 于 2020-04-03 通报新冠疫情网购激增期间的 An Post 短信钓鱼）、2023年2月起持续数月（爱尔兰银行 Bank of Ireland 于 2023 年通报 eFlow 短信钓鱼浪潮，**诈骗团伙单日新建多达 10 个仿冒 eFlow 钓鱼网站**） · 爱尔兰全国 · 消费者收到大量持续投递的仿冒短信，同时预警后续将扩大仿冒爱尔兰电力、燃气等知名本土品牌
* **涉事软件与样本**：仿冒品牌为爱尔兰国家邮政 `An Post` 及爱尔兰高速公路运营商 `eFlow`（另有波次仿冒公用事业公司、政府机构与银行）；载体为 SMS 钓鱼短信、短信内嵌仿冒官网缴费链接及短信预留虚假电话号码（原文未披露具体钓鱼域名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（批量投递“欠费快递”与“未缴过路费”短信）

* **行为序列与强迫交互**：
  1. **变体 A（仿冒 An Post 快递短信，2020年4月）**：趁新冠疫情期间网购与居家收寄激增，攻击者冒充 `An Post` 群发短信，谎称收件人有一件未投递包裹存在未付运费（outstanding shipping costs），同时可能在短信中附带虚假联系电话。
  2. **变体 B（仿冒 eFlow 高速通行费短信，2023年2月起持续多月）**：攻击者冒充高速公路运营商 `eFlow` 大规模发送短信，催促收件人支付所谓未结清的高速通行费（outstanding toll charges / unpaid toll）或更新确认账户信息；近期实际经过收费站的驾驶人更易受情景麻痹而误信。
* **真实诱骗原话 / 界面文案**：

> **【An Post 钓鱼短信按钮 / 链接文案】**
> * `"Track your package"`（追踪您的包裹）
>
> **【原文转述话术】**
> * **An Post 变体**：短信声称受害者有未投递包裹并需支付额外或未结清运费（outstanding shipping costs），诱导点击追踪链接或拨打短信内附带的虚假电话号码。
> * **eFlow 变体**：短信冒充高速公路运营商 `eFlow`，催促受害者立即支付未缴过路费（outstanding toll charges）或更新/确认账户资料。

#### 阶段 2：诱导进入（点击短信外链跳转高仿品牌网页）

* **行为序列与强迫交互**：
  1. 受害者点击短信中的 `"Track your package"` 链接或 `eFlow` 催缴链接后，浏览器跳转至攻击者搭建的高仿品牌钓鱼着陆页（landing page）。
  2. 在 2023 年的 `eFlow` 攻击浪潮中，诈骗分子基础设施部署极为频繁，单日可新搭建多达 10 个仿冒 `eFlow` 网站以逃避封堵。
* **真实诱骗原话 / 界面文案**：原文未披露跳转着陆页的逐字标题或导航文案。

#### 阶段 3：端内强迫交互与凭据输入（高仿支付表单套取银行卡、网银及 PIN 码）

* **行为序列与强迫交互**：
  1. **An Post 钓鱼页交互**：进入仿冒 `An Post` 品牌钓鱼页面后，网页呈现虚假的投递与付款请求界面（fraudulent landing page and payment request），要求客户依次填入个人身份信息、银行账户详情、银行卡信息以及安全凭据（PIN 码或网银登录密码）。
  2. **eFlow 钓鱼页交互**：进入仿冒 `eFlow` 网站后，页面引导受害者提交机密银行卡信息、银行账户详情及网上银行（online banking）登录凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒 `An Post` 与 `eFlow` 钓鱼页面以“补缴运费”“支付未缴过路费”或“确认账户与付款信息”为名，要求用户输入个人信息、银行卡号、银行账户信息、PIN 码及网上银行登录密码。

#### 阶段 4：窃密、盗刷与收割（回收卡密与网银凭据实施资金盗用）

* **行为序列与强迫交互**：
  1. 攻击者后台直接收集受害者在钓鱼表单提交的全部银行卡号、个人资料、PIN 码及网上银行账户凭据。
  2. 银行及反诈机构预警一旦上述敏感信息被提交，受害者面临银行账户与资金遭非法盗刷或侵入的风险，需立即联系银行处置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FraudSMART Alert: An Post Delivery Text Message Scam - FraudSMART](https://www.fraudsmart.ie/2020/04/03/fraudsmart-alert-an-post-delivery-text-message-scam)
  * [Security Hub - An Post](https://www.anpost.com/Security)
  * [Fraudulent eFlow text messages still being circulated widely - Bank of Ireland](https://www.bankofireland.com/about-bank-of-ireland/press-releases/2023/fraudulent-eflow-text-messages-still-being-circulated-widely)
