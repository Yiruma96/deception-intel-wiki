# [事件] 阿根廷仿冒ARCA与AFIP税务欠款通知钓鱼页窃取税务密钥

* **攻击类型**：仿冒政务税务机构邮件/社媒钓鱼与凭据窃取（Credential Phishing / Government Impersonation）
* **活跃时间与地区**：2025 年 6 月至 2026 年 3 月（ARCA 分别于 2025 年 6 月 19 日与 2026 年 3 月 5 日发布官方欺诈预警） · 阿根廷 · 原文披露已收到多名纳税人受骗报案（varios contribuyentes），未披露具体涉案金额
* **涉事软件与样本**：仿冒阿根廷税务与海关总署 `ARCA`（Agencia de Recaudación y Control Aduanero）及已依第 953/2024 号法令解散的原联邦公共收入管理局 `AFIP`（Administración Federal de Ingresos Públicos）；载体为盗用官方名称、徽标与仿冒发件地址的欺诈电子邮件及虚假社交媒体消息；窃取目标为 `CUIT/CUIL` 税号、`Clave Fiscal` 税务密钥、个人数据及款项；原文未披露具体钓鱼域名或样本哈希，无本地归档样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒用 ARCA 与原 AFIP 名义群发涉税欠款与稽查欺诈通知

* **行为序列与强迫交互**：
  1. 攻击者盗用阿根廷税务与海关总署 `ARCA` 的名称、官方徽标（logo）以及与官方域名高度相似的伪造电子邮件地址，并在社交媒体平台同步铺设仿冒账号与欺诈消息。
  2. 在 2025 年 6 月波次中，欺诈邮件伪装成来自“官方”账户，部分旧模板甚至继续冒用已于第 953/2024 号法令后被解散的原 `AFIP` 名义发送涉税通知。
  3. 邮件与社媒消息谎称纳税人在所谓“税务稽查（una supuesta fiscalización）”中产生未缴税务欠款，或声称需就司法情况（situaciones judiciales）紧急联系/付款，以此诱导受害者点击邮件中嵌入的外部链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 欺诈电子邮件与社交媒体消息冒用 ARCA（及已解散的原 AFIP）名称、徽标与高仿邮箱地址，声称收件人因一场所谓的“税务稽查（una supuesta fiscalización）”欠缴税款，要求直接通过邮件支付欠款、提交个人资料或处理所谓司法状况，并附带外部钓鱼链接诱导点击。

#### 阶段 2：诱导点击外部钓鱼链接离开正规电子税务通道

* **行为序列与强迫交互**：
  1. 受害者在轻信“官方稽查催缴”话术后，直接点击欺诈邮件或社媒消息内嵌的外部链接，而非自行访问官方门户 `www.arca.gob.ar` 登录电子税务信箱（Domicilio Fiscal Electrónico）核验通知。
  2. 浏览器跳转至攻击者控制的仿冒税务处理或登录页面，脱离 ARCA 官方基础设施保护。
* **真实诱骗原话 / 界面文案**：原文未披露跳转页面具体文字。

#### 阶段 3：端内诱导提交 Clave Fiscal 税务密钥、税号及付款信息

* **行为序列与强迫交互**：
  1. 进入仿冒页面后，受害者被要求直接完成补缴税款或身份核验流程。
  2. 攻击者借此套取纳税人的个人身份识别与税务登录核心凭据（即用于访问电子税务信箱的 `CUIT/CUIL` 税号与个人唯一 `Clave Fiscal` 税务密钥），以及银行卡或付款与个人敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼表单页面的具体字段提示文案。

#### 阶段 4：税务密钥失窃与财产欺诈收割

* **行为序列与强迫交互**：
  1. 受害者提交个人资料、支付款项或泄露唯一且私密的 `Clave Fiscal` 税务密钥后，攻击者完成凭据与资金窃取。
  2. 多名纳税人随后向 ARCA 举报遭受钓鱼与网络欺诈，官方同步通过 `phishing@arca.gob.ar` 收集涉案邮件线索并提起网络犯罪报案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tres formas simples para detectar una estafa en nombre de ARCA](https://servicioscf.afip.gob.ar/publico/sitio/contenido/novedad/ver.aspx?id=4410)
  * [Alerta: estafas por correo electrónico - AFIP - ARCA](https://servicioscf.afip.gob.ar/publico/sitio/contenido/novedad/ver.aspx?id=4671)
