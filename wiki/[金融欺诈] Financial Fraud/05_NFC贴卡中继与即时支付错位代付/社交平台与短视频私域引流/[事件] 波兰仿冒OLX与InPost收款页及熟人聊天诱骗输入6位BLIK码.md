# [事件] 波兰仿冒OLX与InPost收款页及熟人聊天诱骗输入6位BLIK码

* **攻击类型**：金融欺诈（仿冒电商/快递收款钓鱼页面、盗号冒充熟人社交工程索码、禁用其他支付通道的 BLIK 单一支付强迫诱导）
* **活跃时间与地区**：2022年5月–2025年12月（重点波次集中于 2025年4月–2025年9月） · 波兰全国（含比亚韦斯托克中央网络犯罪局 CBZC 侦办案件 `RSD.27/25`） · 2025年全年 CERT Polska 共处理 `260,783` 起安全事件（同比 2024 年 `103,449` 起大幅攀升），其中自然人受害者 `250,595` 起（占比 `96.1%`）、计算机欺诈 `253,238` 起（占比 `97.1%`，同比增长 `158%`）、钓鱼攻击 `78,391` 起（占比 `30%`）；全年最常被仿冒的交易平台为 OLX（`28,462` 起事件，警示名单收录 `28,562` 个域名，2024 年为 `9,714` 个）与 Allegro（`22,513` 起事件，收录 `22,613` 个域名）；危险网站警示名单全年新增 `244,341` 个域名（2025年9月单月接收举报 `57.3 tys.` 条、登记事件 `26.4 tys.` 起，其中钓鱼 `11.4 tys.` 起，警示名单 1–9 月累计收录 `160.6 tys.` 个域名）；`RSD.27/25` 专项打击团伙在 2022年5月–2024年5月期间窃取超过 `100,000` 组 Facebook 账号密码并用于索要 BLIK 码
* **涉事软件与样本**：仿冒平台与品牌 `OLX`、`InPost`、`DPD`、`DHL`、`Poczta Polska`（波兰邮政）、`eBilet`、`mticket`、`TicketShop`、`BLIK`、`Facebook` / `Messenger`；引流渠道 `WhatsApp`、`Facebook`、`Instagram`、SMS 短信及电子邮件；基础设施方面 2025 年警示名单收录的 `244,341` 个域名解析至 `53,544` 个独立 IP（其中 `43,843` 个 IP 前缀属于 Cloudflare `AS13335`），高频使用顶级域包括 `.com`（`77,483`）、`.pro`（`28,918`）、`.icu`（`18,946`）、`.cfd`（`14,741`）、`.net`（`10,884`）、`.sbs`（`10,875`）、`.top`（`8,602`）、`.shop`（`8,386`）、`.info`（`6,257`）、`.online`（`5,039`），`.pl` 域名仅 `2,887` 个；无本地样本哈希或恶意安装包

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（多渠道仿冒接触与盗号潜伏）

* **行为序列与强迫交互**：
  1. **OLX 卖家定向接触（WhatsApp 引流变体）**：攻击者盯准在波兰二手交易平台 OLX 发布商品的卖家，绕开平台站内聊天，直接通过 **WhatsApp** 即时通讯工具主动联系潜在受害者，表达购买意向并谎称已完成订单付款。
  2. **社媒演唱会门票广告引流（BLIK 专属支付变体）**：攻击者在 **Facebook** 与 **Instagram** 投放虚假广告，宣称可购买 Metallica 或 Dawid Podsiadło 等热门演唱会门票，点击后跳转至仿冒售票平台页面。
  3. **Facebook 盗号冒充熟人接触（CBZC 案号 `RSD.27/25` 变体）**：有组织犯罪团伙先通过钓鱼页面窃取大量 **Facebook** 登录凭据（2022年5月–2024年5月累计窃取逾 10 万组账号密码），随后登录受害者社交账号并利用平台内置聊天工具（Messenger）向其好友列表中的其他用户发起对话，索要 BLIK 付款码。
  4. **快递包裹投递异常 SMS/邮件引流（InPost / Poczta Polska 变体）**：攻击者通过虚假短信或电子邮件冒充 InPost 等快递公司，声称存在包裹派送问题；针对手机系统对陌生来信链接的自动禁用保护，短信变体专门诱导收件人**回复短信**以激活可点击链接（`reply to the message activates the embedded link`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（OLX 假买家接触阶段）】**
> * 攻击者经 WhatsApp 联系卖家后，先表达对挂牌商品的购买兴趣，随后声称已经支付了订单款项（`"Wyrażają zainteresowanie przedmiotem z ogłoszenia, następnie informują, że zapłacili za zamówienie"`），制造交易已成、只需卖家收款的心理预期。
>
> **【原文转述话术（社媒门票广告引流阶段）】**
> * 在 Facebook 与 Instagram 广告中宣称提供 Metallica 或 Dawid Podsiadło 等演唱会门票的购买入口（`"reklam informujących o możliwości zakupu biletów np. na koncert zespołu Metallica czy Dawida Podsiadło"`）。

#### 阶段 2：诱导进入高仿收款/售票页面或聊天索码

* **行为序列与强迫交互**：
  1. **发送仿冒物流/交易收款链接**：假买家在 WhatsApp 对话中向受害者发送伪造网页链接，声称通过该页面即可“提取/领取”买家已支付的货款。该网页视觉界面高仿 **OLX**、**InPost**、**DPD**、**DHL** 或 **Poczta Polska**（波兰邮政）官方网站。
  2. **跳转仿冒票务站**：点击社媒门票广告的用户被引导至视觉上高度模仿 **eBilet**、**mticket** 或 **TicketShop** 的仿冒购票网站。
  3. **熟人聊天框直接索码**：被盗 Facebook 账号内的攻击者直接利用平台即时通讯应用向受害者好友发送消息，以各种事由诱导或催促对方提供 BLIK 付款码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（OLX 假收款链接话术）】**
> * 假买家向受害者发送链接，声称通过该网页即可领取/提取订单款项（`"wysyłają link do strony internetowej, poprzez którą rzekomo można wypłacić środki"`）。

#### 阶段 3：端内强迫交互与支付通道锁定（仅激活 BLIK / 伪造支付面板）

* **行为序列与强迫交互**：
  1. **支付方式“伪多选、实锁定”设计**：在仿冒 eBilet、mticket、TicketShop 等购票网页中，页面表面列出多种常见支付方式图标以营造正规电商假象，但技术上除 **BLIK** 外的所有支付方式均处于不可用/未激活状态，强制用户只能通过 BLIK 渠道输入 6 位付款码完成支付。
  2. **虚假支付面板（`fałszywy panel płatniczy`）交互**：在仿冒 OLX、InPost、DPD、DHL、Poczta Polska 的“收款页”中，页面内嵌虚假支付面板，诱导本意为“收款”的卖家输入个人银行卡信息或支付验证凭据。
  3. **BLIK 索码交互**：在仿冒 BLIK 服务或 Facebook 盗号熟人聊天场景中，攻击者诱导受害者在手机银行 App 生成 6 位一次性 BLIK 付款码并填入钓鱼网页表单或直接发回聊天框。
* **真实诱骗原话 / 界面文案**：

> **【仿冒售票页面交互特征（原文披露）】**
> * `"Spreparowane witryny teoretycznie oferują kilka opcji płatności, jednak aktywna jest wyłącznie płatność przez BLIK."`（伪造网站理论上提供多种支付选项，但实际处于激活状态的仅有 BLIK 支付。）

#### 阶段 4：交易确认与资金即时盗刷

* **行为序列与强迫交互**：
  1. 受害者在仿冒页面确认 BLIK 交易、向聊天框发送 BLIK 码或在虚假支付面板提交银行卡数据。
  2. 攻击者实时利用获取的 BLIK 码或卡片信息发起扣款；一旦受害者完成交易确认，账户内资金随即直接转入攻击者控制账户（`"Gdy transakcja zostanie potwierdzona, pieniądze trafią do oszustów."`），造成银行账户存款被窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Podsumowanie Miesiąca CERT Polska / CSIRT NASK nr 1/2025 - CERT Polska](https://cert.pl/uploads/docs/Podsumowanie_CSIRT_NASK_2025_09.pdf)
  * [Annual report 2025 from the actions of CERT Polska](https://cert.pl/en/uploads/docs/Report_CP_2025.pdf)
