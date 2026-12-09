# [事件] 法国Cybermalveillance警示仿冒Ameli医保卡换卡补费网页窃取账号与银行卡

* **攻击类型**：密码框诱导 · 仿冒法国医疗保险（Assurance Maladie / Ameli）、Service-Public.fr 与 FranceConnect 统一身份认证的邮件/短信钓鱼及银行卡信息窃取
* **活跃时间与地区**：2020年底（FranceConnect 仿冒变体初现）至 2022年1月、12月及后续全年持续多轮活跃 · 法国全境 · 属法国长期高发的公共服务仿冒钓鱼形态之一
* **涉事软件与样本**：仿冒 `Assurance Maladie` / `ameli.fr`（Compte Ameli）、`Service-Public.fr` 及衔接逾 1,000 项公共服务的统一认证入口 `FranceConnect`（`franceconnect.gouv.fr`）的高仿钓鱼网站；引流载体含 `+33 7` 移动号码短信、`bit.ly` 短链及仿冒医保卡（伪称「V3」「V4」版 Carte Vitale 或欧洲医疗保险卡）物流快递选择页面

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（三类仿冒医保与政务通知）

* **行为序列与强迫交互**：
  1. **变体 A（虚假待领报销款）**：攻击者批量向受害者发送伪装成 Assurance Maladie / Ameli 的电子邮件或 `+33 7` 短信，声称有一笔医疗报销款项（如 169.20 欧元或 509.90 欧元）待入账；部分邮件还伪造具体失败原因（如「个人空间登记的手机号与银行账户绑定号码不符」），要求点击内置链接（含 `bit.ly` 短链）更新个人资料以完成入账。
  2. **变体 B（虚假 Carte Vitale 医保卡换发/过期）**：2022年起密集观测到短信与邮件变体，冒用 Assurance Maladie 或行政门户 Service-Public.fr 名义，谎称受害者可领取新版「V3」「V4」Carte Vitale 或「欧洲医疗保险卡」，或警告旧卡即将过期、必须在 48 小时内强制更新，否则影响医保覆盖。
  3. **变体 C（仿冒 FranceConnect 登录通知）**：自 2020 年底起出现，模仿 FranceConnect 每次成功登录后的系统提醒邮件，诱骗目标误以为账号被异常使用或需核验，借此诱导重新登录最常关联的 Ameli 账户。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件原文片段（假报销通知，图 1 实景）】**
> * `"Nous vous informons que vous avez un remboursement en attente d'un montant de 169,20 € sur votre espace personnel."`（我们通知您，您的个人空间有一笔 169.20 欧元的待领报销款。）
> * `"Le numéro de mobile enregistré sur votre espace personnel ne correspond pas à celui associé à votre compte bancaire."`（您个人空间登记的手机号与银行账户关联号码不一致。）
>
> **【钓鱼短信原文片段（假报销与换卡通知，图 2 及报告列举）】**
> * `"Compte Ameli : Après la dernière vérification de votre dossier d'assurance maladie, nous avons déterminé que vous recevrez un remboursement de 509.90 euros."`（Ameli 账户：经核查您的医保档案，确定您将获得 509.90 欧元报销。）
> * `"Assurance Maladie : Votre nouvelle carte vitale est disponible. Remplissez ce formulaire afin de rester couvert"`（Assurance Maladie：您的新版医保卡已就绪，请填写此表单以维持保障）
> * `"Ameli : Votre carte vitale arrive à expiration. Veuillez la mettre à jour sous 48h via :..."`（Ameli：您的医保卡即将到期，请在 48 小时内通过以下链接更新：……）
> * `"ASSURANCE MALADIE : Renouvellement obligatoire de votre Carte Vitale à effectuer avant le..."`（ASSURANCE MALADIE：须于指定日期前完成您的 Carte Vitale 强制换发……）

![阶段 1 实景（报告原图）：仿冒 Assurance Maladie 待领 169.20 欧元报销款的钓鱼邮件截图](../../assets/report_screenshots/p2_cred/www-cybermalveillance-go-415a43c85c_b5d6880c.png)

![阶段 1 实景（报告原图）：仿冒 Compte Ameli 通知领取 509.90 欧元报销款并附带 bit.ly 短链的钓鱼短信截图](../../assets/report_screenshots/p2_cred/www-cybermalveillance-go-415a43c85c_877cd811.png)

#### 阶段 2：诱导进入高仿 Ameli / FranceConnect 钓鱼站点

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的按钮（如「Modifier mes informations personnelles」）或短信中的短链，被跳转至攻击者搭建的高仿网页。
  2. 钓鱼站点完整复制了 Assurance Maladie（蓝白主色调及「l'Assurance Maladie」标志、页脚 `ameli.fr` 导航栏）或 FranceConnect 统一登录门户的视觉布局，仅在浏览器地址栏域名上存在细微拼写差异或使用非官方域名。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件引导按钮原文（图 1 实景）】**
> * `"Pour accepter le paiement rapide en ligne, cliquez sur le lien suivant et sélectionnez une méthode de remboursement."` / `"Modifier mes informations personnelles."`（如需线上快速收款，请点击下方链接并选择报销方式 / 修改我的个人信息。）

#### 阶段 3：端内多步表单交互与敏感凭据采集

* **行为序列与强迫交互**：
  1. **个人身份与 Ameli 登录凭据采集**：在仿冒「DEMANDE DE REMBOURSEMENT EN LIGNE」（在线报销申请）或仿冒 FranceConnect 页面中，受害者被强制要求填写姓名、电子邮箱、出生日期、手机号、社保卡号，甚至直接输入 Ameli 账户登录密码（`Mot de passe`）。
  2. **物流选项伪装与银行卡密强索**：在假冒报销流程第二步，页面索要银行卡信息用于「收款入账」；而在假冒 Carte Vitale 换卡流程中，网站会在填完个人资料后展示多家常见快递运输公司供选择配送方式，随后以「支付制卡/邮寄运费」为由要求填写完整银行卡号、有效期及安全码。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Ameli 报销网页表单原文（图 3 实景）】**
> * `"DEMANDE DE REMBOURSEMENT EN LIGNE."` / `"Veuillez renseigner vos informations personnelles."`（在线报销申请 / 请填写您的个人信息。）
> * 表单必填项：`"Nom complet"`（全名）、`"Adresse email"`（电子邮箱）、`"Mot de passe"`（密码）、`"Date de naissance"`（出生日期）、`"Numéro de téléphone"`（电话号码）及提交按钮 `"CONTINUE"`。
>
> **【原文转述话术】**
> * 在选定配送承运商后，页面引导受害者输入银行卡信息以支付所谓的「邮寄费用」或完成「报销款项入账」。

![阶段 3 实景（报告原图）：高仿 Compte ameli 在线报销申请页面，强制采集电子邮箱与登录密码](../../assets/report_screenshots/p2_cred/www-cybermalveillance-go-415a43c85c_440c0ec9.png)

#### 阶段 4：窃密复用、身份冒用与线上盗刷

* **行为序列与强迫交互**：
  1. 攻击者后台实时汇总受害者的个人身份资料（姓名、出生日期、社保号、电话、邮箱）、Ameli / FranceConnect 登录凭据及银行卡数据。
  2. 利用窃取的银行卡信息直接进行欺诈性线上购物或扣款；同时借助 FranceConnect 可互通访问超 1,000 家法国政务与公共服务的特性，横向接管受害者其他在线账户。
  3. 窃取的个人资料还会被打包转售给其他网络犯罪团伙，用于实施更精准的定向钓鱼或后续二次身份冒用诈骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cybermalveillance.gouv.fr: L'hameçonnage aux couleurs d'Ameli / Carte Vitale](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/hameconnage-assurance-maladie-ameli)
