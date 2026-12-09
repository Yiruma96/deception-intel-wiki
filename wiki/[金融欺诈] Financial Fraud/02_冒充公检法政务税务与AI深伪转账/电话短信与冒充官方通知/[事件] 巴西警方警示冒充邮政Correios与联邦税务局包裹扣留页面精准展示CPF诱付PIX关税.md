# [事件] 巴西警方警示冒充邮政Correios与联邦税务局包裹扣留页面精准展示CPF诱付PIX关税

* **攻击类型**：金融欺诈 · 仿冒物流与海关税务扣留通知钓鱼诈骗（结合泄露真实网购数据诱导通过 Pix 支付“清关放行费”）
* **活跃时间与地区**：巴西全国范围（原文提及该骗局正在全巴西欺骗消费者 `em todo o país`，由巴西里约热内卢民事警察 Polícia Civil do Rio 发布警报；原文未披露具体发布日期、发案数及涉案金额）
* **涉事软件与样本**：
  * 被冒用品牌与机构：巴西邮政（Correios）、美客多（Mercado Livre）、巴西海关（Alfândega）、巴西联邦税务局（Receita Federal）
  * 触达通道：消息推送（多通过 WhatsApp 发送）及仿冒通知（simulam notificações）
  * 支付通道：Pix（巴西即时支付系统）
  * 域名/包名/哈希/C2：原文未披露具体钓鱼域名、应用包名、样本哈希或收款账户标识

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用泄露网购数据并冒充电商、邮政与税务机构发送扣留通知

* **行为序列与强迫交互**：
  1. 犯罪分子掌握或利用受害者的真实网购订单信息，涵盖完整姓名（nome completo）、巴西个人税号（CPF）、下单日期（data do pedido）以及物流追踪码（código de rastreio）。
  2. 犯罪分子冒充美客多（Mercado Livre）、巴西邮政（Correios）等知名企业名义伪造通知，并通过 WhatsApp 等消息渠道向受害消费者发送包裹被海关或联邦税务局扣留的虚假警报。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（WhatsApp 等消息通知）】**
> * 犯罪分子发送消息通知受害者，声称其网购包裹被扣留 `"na Alfândega"`（“在海关”）或 `"pela Receita Federal"`（“被联邦税务局”），并称需要支付一笔税费才能放行商品（原文间接引语：`e que é necessário pagar uma taxa para liberar o produto`）。

#### 阶段 2：核验式回显个人敏感信息以博取信任并诱导 Pix 转账

* **行为序列与强迫交互**：
  1. 欺诈方在发送的仿冒通知中准确列明受害者的真实姓名、CPF 税号、下单日期及物流追踪码，使通知外观高度可信，大幅降低受害者戒备。
  2. 要求受害者支付所谓的包裹“放行税费”（taxa para liberar o produto），并通常指定通过巴西即时支付系统 Pix 完成付款，从而完成资金收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Pix 缴费诱导）】**
> * 欺诈方在出示完整真实购买信息（完整姓名、CPF、下单日期及物流追踪码）取得信任后，要求受害者缴纳包裹放行费用，且付款通常被要求通过 Pix 进行（原文间接引语：`O pagamento é geralmente solicitado via Pix.`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [巴西里约州政府警务通报: Polícia Alerta para Novo Golpe da Compra Retida Correios PIX](https://www.rj.gov.br/radioroquettepinto/node/11307)
