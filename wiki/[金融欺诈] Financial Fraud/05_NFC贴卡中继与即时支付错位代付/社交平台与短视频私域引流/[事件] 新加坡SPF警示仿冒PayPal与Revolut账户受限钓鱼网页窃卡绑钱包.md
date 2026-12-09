# [事件] 新加坡SPF 2025年报钓鱼网页窃取银行卡凭据与OTP并绑定Apple Pay及Revolut等电子钱包盗刷态势

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 仿冒低价消费广告、假买家物流收款及冒充官员话术诱骗提交银行卡详情与 OTP/数字令牌，并绑定第三方移动钱包（NFC 刷卡）与电子钱包盗刷
* **活跃时间与地区**：2025年全年（新加坡警察部队 SPF 2025 年报披露） · 新加坡 · 关键定量指标：
  * **钓鱼诈骗总体规模**：2025 年全年共录得 **6,264 起**（较 2024 年 8,552 起下降 26.8%），占全年诈骗案件总数（37,308 起）的 **16.8%**，位居各类诈骗案件数第 2 位；总损失约 **3,990 万新元**（S$39.9M，较 2024 年 S$59.4M 下降 32.8%），案均损失 **S$6,384**；30–49 岁受害者占比最高（**37.7%**）。
  * **社媒广告钓鱼子集**：2025 年共有 **2,670 起**钓鱼案件通过社交媒体广告诱骗受害者点击钓鱼链接，累计损失达 **460 万新元**（S$4.6M）。
  * **跨国打击成效**：2025 年反诈骗指挥处（ASCom）联合海外执法机构共捣毁 17 个跨国诈骗团伙，其中包括 **1 个 NFC 钓鱼团伙**。
* **涉事软件与样本**：引流社交与电商平台 Facebook、TikTok、Instagram、Carousell、Facebook Marketplace；高仿品牌与支付/配送实体网页（含仿冒 Carousell、Lalamove 收款/配送验证页面及社媒虚假折扣优惠页面）；被盗刷绑定的移动钱包 **Apple Pay、Google Pay、Samsung Pay**（用于线下 NFC 消费及电商/加密货币平台线上交易）与支付/电子钱包服务 **Grab、YouTrip、Revolut**；被冒充政府机构包括新加坡警察部队（SPF）、人力部（Ministry of Manpower, MOM）、新加坡金融管理局（MAS）。原文为警方年报，未披露独立钓鱼域名清单或样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒低价广告、二手平台假买家及冒充官员多路引流

* **行为序列与强迫交互**：
  1. **变体 A（社交媒体低价广告引流，2,670 起）**：Facebook 与 TikTok 是钓鱼诈骗分子最常使用的接触渠道。诈骗分子在 Facebook、TikTok、Instagram 等平台投放极具吸引力的优惠广告（如大幅折扣的交通卡、美食优惠等），诱导受害者点击广告中的钓鱼链接。
  2. **变体 B（二手交易平台假买家私信引流）**：受害者在 Carousell 或 Facebook Marketplace 发布待售商品后，诈骗分子冒充有意向的买家通过平台内消息（in-app messenger）或电子邮件联系受害者，谎称已完成商品付款及/或配送安排，并向卖家发送钓鱼链接。
  3. **变体 C（冒充政府官员致电或应用内通话接触）**：受害者接获自称来自 SPF、人力部（MOM）或金管局（MAS）等政府机构的陌生电话或应用内通话，对方虚构银行账户异常或调查核验事由，进一步诱骗套取敏感信息或引导访问指定流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **社媒广告诱饵**：在 Facebook、TikTok、Instagram 展示大幅折扣交通卡或美食促销等高性价比优惠（原文叙述：`"enticing deals (e.g. heavily discounted transport cards, food-related advertisements)"`）。
> * **二手平台假买家话术**：声称已支付货款并安排好配送，催促卖家点击所发链接领取货款（原文叙述：`"claim that they have already settled the payment and/or delivery for the item"` / `"claiming the victims can receive the proceeds of the sales via the link"`）。
> * **冒充官员来电话术**：自称 SPF、MOM 或 MAS 官员，谎称受害者银行账户存在问题，或需要提供个人与银行资料以配合调查或进一步核验（原文叙述：`"claim that there were issues with victims’ bank accounts or that they require the victims’ details for purposes of investigation or further verification"`）。

#### 阶段 2：点击恶意链接跳转高仿交易结算、物流或核验钓鱼网页

* **行为序列与强迫交互**：
  1. **社媒广告落地页**：点击优惠广告后，受害者跳转至外观看似正规线上购物结算的钓鱼网站，准备支付小额商品款项。
  2. **二手交易收款/配送仿冒页**：点击假买家发送的链接后，卖家进入高度仿冒相关支付或物流平台（如 **Carousell**、**Lalamove**）的钓鱼网页，页面伪装成待卖家确认收款的结算流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒 Carousell、Lalamove 等支付或配送实体界面，诱导卖家相信点击并填写信息即可接收销售货款；广告落地页则伪装为正常商品结账流程（原文叙述：`"impersonating the relevant payment/delivery entities (e.g. Carousell, Lalamove), claiming the victims can receive the proceeds of the sales via the link"`）。

#### 阶段 3：诱导提交银行卡详情、网银凭据与 OTP / 数字令牌认证

* **行为序列与强迫交互**：
  1. 在社媒广告钓鱼页及仿冒 Carousell/Lalamove 收款页中，受害者为了“完成看似正常的购买”或“接收买家支付的货款”，在不知情的情况下将自己的借记卡/信用卡详情（card details）或网上银行凭据填入钓鱼表单，并把银行发送的一次性验证码（OTP）或数字令牌（Digital Token）认证码一并提交给诈骗分子。
  2. 在冒充政府官员来电场景中，受害者同样被说服直接向诈骗分子披露网银登录凭据、借记卡/信用卡信息、个人身份信息以及 OTP / 数字认证操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼页面或话术引导受害者输入银行卡详情与 OTP / 数字令牌认证信息，以完成所谓购买或收款确认（原文叙述：`"the victims unknowingly submitted their card details and authentication codes (via OTP/digital token) to the scammers, to complete the seemingly legitimate purchases"` / `"unknowingly relinquish their bank/card details and authentication (OTP/Digital Token) to scammers"`）。

#### 阶段 4：窃卡绑定 Apple Pay 等移动钱包及 Revolut / Grab / YouTrip 等电子钱包盗刷收割

* **行为序列与强迫交互**：
  1. 获取受害者银行卡详情及 OTP / 数字令牌后，诈骗分子主要通过以下三种方式实施资金收割：
     * **绑定至诈骗分子控制的移动钱包**：将受害者银行卡绑定至攻击者设备上的 **Apple Pay**、**Google Pay** 或 **Samsung Pay**，继而在实体门店开展近场通信（NFC）刷卡消费，或在电商与加密货币平台上进行线上大额交易（2025 年执法行动亦专门打掉 1 个 NFC 钓鱼团伙）。
     * **直接线上盗刷**：直接使用窃取到的银行卡信息在网络商户消费。
     * **关联至支付服务与电子钱包充值盗刷**：将受害者银行卡关联至 **Grab**、**YouTrip**、**Revolut** 等支付服务与电子钱包账户，实施未经授权的充值（top-ups）与消费交易。
  2. 受害者通常直到在银行对账单或通知中发现银行账户或借记卡/信用卡出现未经授权的扣款交易时，才察觉自己已落入钓鱼陷阱。（针对上述绑卡盗刷链条，新加坡主要零售银行在 2025 年已为数字令牌用户逐步取消借记卡/信用卡交易的短信 OTP，并对将银行卡绑定至移动钱包增加额外验证环节。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Singapore Police Force: Annual Scam and Cybercrime Brief 2025 (PDF)](https://www.police.gov.sg/docs/spf/SPF/Advisories/Scams/Annual-Scam-and-Cybercrime-Brief-2025.pdf)
