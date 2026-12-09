# [事件] 捷克通报Bazoš假冒Zásilkovna快递收款页套取网银凭据案

* **攻击类型**：密码框诱导（Credential Phishing） · 二手交易平台假买家冒充物流支付网关（Zásilkovna）诱导网银登录与银行卡凭据窃取
* **活跃时间与地区**：2021 年 10 月起持续监测并经捷克国家网络与信息安全局（NÚKIB）市民门户及 Zásilkovna 官方公告披露（归档核验于 2026 年） · 捷克 · 具体涉案发案数与损失金额原文未披露
* **涉事软件与样本**：仿冒物流与支付品牌 `Zásilkovna`（官方域名为 `zasilkovna.cz`）；已披露欺诈支付网关与虚假广告域名 `moneyget.shop`、`zasilkovna-cz.legaltransfer.store`；仿冒捷克网银登录页；涉及捷克二手交易集市网站（bazarové stránky，如 Bazoš 等）与部分电商虚假广告；高危敏感数据目标为银行卡号（číslo karty）、PIN 码、核验密码（ověřovací heslo）及网上银行登录凭据；原文未披露样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：二手平台或电商虚假广告接触与引流

* **行为序列与强迫交互**：
  1. **变体 A（二手集市交易场景，NÚKIB 通报）**：受害者在捷克二手交易网站（bazarové stránky）出售或购买商品时，收到自称「认真意向买家（vážný zájemce）」的攻击者主动联系。
  2. **变体 B（虚假电商广告场景，Zásilkovna 通报）**：攻击者在部分网店（e-shopy）投放误导性虚假广告，并在广告中植入假冒 Zásilkovna 品牌的恶意链接（如 `zasilkovna-cz.legaltransfer.store`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以「认真意向买家（vážný zájemce）」身份联系二手平台交易用户，声称需通过其提供的链接进行付款或收款结算；在虚假广告场景中则借用 Zásilkovna 的品牌名称与标识诱导点击欺诈网址 `zasilkovna-cz.legaltransfer.store`。

#### 阶段 2：发送高仿网银链接或冒牌 Zásilkovna 支付网关页面

* **行为序列与强迫交互**：
  1. 在二手交易沟通中，假买家直接向受害者发送伪造的网上银行或物流收付款跳转链接。
  2. 点击链接后，浏览器打开未经授权使用 Zásilkovna 名称与官方 Logo 的虚假支付网关（如 `moneyget.shop` 或 `zasilkovna-cz.legaltransfer.store`），或在外观上与合法银行官网高度一致的钓鱼页面。
  3. 假支付网关同时伪装为「用于付款或领取款项（k placení či získání peněz）」的官方渠道，降低受害者对输入银行信息的戒备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面原话。

#### 阶段 3：欺诈网关与高仿网银登录框诱骗填报核心凭据

* **行为序列与强迫交互**：
  1. 由于页面在第一眼外观上酷似合法银行页面或官方 Zásilkovna 支付通道，受害者误信其真实性。
  2. 伪造支付网关与高仿网银界面要求受害者填写敏感银行信息，包括银行卡号（číslo karty）、PIN 码、核验密码（ověřovací heslo）及其他网上银行敏感登录凭据，并引导受害者完成「确认付款（potvrzení platby）」操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 欺诈支付网关界面冒用 Zásilkovna 名称与徽标，以办理在线支付或收款（k placení či získání peněz）为由，索取银行卡号、PIN 码、核验密码及网上银行敏感登录凭据。

#### 阶段 4：断联失联与账户资金盗刷转移

* **行为序列与强迫交互**：
  1. 一旦受害者提交凭据并完成所谓付款/收款确认，假买家立即停止一切沟通（přestal komunikovat）。
  2. 攻击者利用窃取的网银凭据、卡号、PIN 码与核验密码接管或盗用受害者账户，受害者随后发现其银行账户资金开始陆续被盗转流失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stal/a jsem se obětí v bazarovém podvodu - Portál NÚKIB](https://portal.nukib.gov.cz/verejnost-obcan/stala-jsem-se-obeti-v-bazarovem-podvodu)
  * [Upozorňujeme na podvodné platební metody - Zásilkovna](https://www.zasilkovna.cz/blog/upozornujeme-na-podvodne-platebni-metody)
