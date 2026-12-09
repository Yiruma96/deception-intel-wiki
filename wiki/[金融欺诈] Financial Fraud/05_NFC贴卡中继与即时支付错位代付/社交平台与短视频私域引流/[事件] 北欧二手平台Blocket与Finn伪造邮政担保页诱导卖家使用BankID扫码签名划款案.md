# [事件] 北欧二手平台Blocket与Finn伪造邮政担保页诱导卖家使用BankID扫码签名划款案

* **攻击类型**：金融欺诈 · 二手交易担保钓鱼与 BankID 电子身份授权劫持
* **活跃时间与地区**：2021 年 10 月披露持续高发（Säkerhetskollen 警示）及后续挪威 BankID 防骗通报 · 瑞典 / 挪威
* **涉事软件与样本**：瑞典二手交易平台 `Blocket.se`（报告截图涉及商品链接 `https://www.blocket.se/vi/973666`）、邮政物流服务名义 `PostNord`、即时通讯软件 `WhatsApp`、电子身份认证应用 `BankID`；伪造 `Budleverans blocket.se` 操作指南图及仿冒快递/担保收款网页（引导填报银行卡号 `kortnummer`、短信验证码及 BankID 确认；BankID.no 通报同时涵盖冒充 `politiet`、`banken` 或 `BankID` 的多渠道电话/SMS/邮件钓鱼与 `"sikker konto"` 安全账户诱导）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（二手平台挂单后转入 WhatsApp 联系）

* **行为序列与强迫交互**：
  1. 攻击者在北欧二手交易平台（如瑞典 `Blocket`）物色发布闲置出售广告的个人卖家。
  2. 攻击者不走平台内置聊天，而是直接通过 **WhatsApp** 主动联系卖家，贴出其商品广告链接（报告实录中为 `https://www.blocket.se/vi/973666`），确认物品仍在售且成色与描述、实拍照片一致。
  3. 随后假买家声称自己住在较远地区（截图对话中自称居住在 `"Enviken"`）无法当面自提，提议使用 Blocket 或 PostNord 的「安全支付 / 快递配送（`säker betalning` / `leveransen av Blocket eller PostNord`）」并由其本人先行承担运费。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 假买家搭讪与提议担保物流原话（瑞典语实拍截图）】**
> * `"Hej, jag är intresserad av din annons, är fortfarande relevant?)"`（你好，我对你的广告很感兴趣，东西还在吗？）
> * `"https://www.blocket.se/vi/973666"`
> * `"Tillståndet är detsamma som i beskrivningen? Foto original?"`（物品状态和描述一致吗？照片是实拍原图吗？）
> * `"Utmärkt, då kan jag erbjuda dig leveransen av Blocket eller PostNord, du är nöjd med dessa leveranstjänster?"`（太好了，那我可以为你提供 Blocket 或 PostNord 的快递服务，你对这些配送服务满意吗？）
> * `"Enviken"`（回复卖家询问居住地时称位于 Enviken）

![阶段 1 实景（报告原图）：假买家在 WhatsApp 发送 Blocket 广告链接并提出使用 Blocket 或 PostNord 担保配送](../../../assets/report_screenshots/p3_ff/sakerhetskollen-se-74823ea58a_d156df3d.png)

#### 阶段 2：发送伪造「担保配送操作指南」渲染收款流程合规性

* **行为序列与强迫交互**：
  1. 当卖家询问具体操作方式时，假买家声称自己已创建配送请求并准备支付货款与运费，同时在 WhatsApp 对话中直接发送一张伪造的 `blocket.se` 品牌头图操作说明（标题为 `Budleverans blocket.se`）。
  2. 该伪造指南分 5 步向卖家灌输错误认知：声称买家在线付款后系统会自动生成「收款链接」，卖家「必须（`skyldig att`）」打开该链接在银行卡上收款、填写银行卡信息并输入短信收到的验证码，且在底部附注中专门为「首次使用需验证银行账户（`verifiera ditt bankkonto`）」预先合理化，打消卖家对银行卡及身份验证动作的警惕。
* **真实诱骗原话 / 界面文案**：

> **【伪造 `Budleverans blocket.se` 操作指南图全文（瑞典语原文）】**
> * `"1. Köparen skapar en kurirorder, betalar för kurirtjänster och varor online."`（1. 买家创建快递订单，在线支付快递服务费和货款。）
> * `"2. Efter betalning för varorna skapar systemet «blocket.se» en länk för att ta emot pengar. Köparen måste ge säljaren en länk för att få pengar."`（2. 付款后，«blocket.se» 系统会生成一个收款链接。买家必须将该链接发给卖家以收取款项。）
> * `"3. Efter att ha fått länken är säljaren skyldig att följa länken och ta emot pengarna på sitt bankkort. Se till att de angivna bankkortuppgifterna är korrekta och ange verifieringskoden som mottagits via SMS."`（3. 收到链接后，卖家有义务点击链接并在自己的银行卡上收款。请确保填写的银行卡信息正确，并输入通过短信收到的验证码。）
> * `"4. Efter att ha fått pengarna, förvänta dig kurirens samtal inom 12 timmar."`（4. 收到款项后，请在 12 小时内等待快递员来电。）
> * `"5. Enas om platsen och tiden för mötet med kuriren för att leverera paketet."`（5. 与快递员约定取件交接的地点和时间。）
> * `"(Obs: Vanligtvis behöver du bara ett bankkortsnummer för att få pengar. Men om du använder vår leverans för första gången kan säkerhetssystemet be dig att verifiera ditt bankkonto. Om du återanvänder leveransen «blocket.se», ditt bankkontoverifiering krävs inte)."`（注：通常你只需提供银行卡号即可收款。但如果你是首次使用我们的配送服务，安全系统可能会要求你验证银行账户。若再次使用 «blocket.se» 配送，则无需进行银行账户验证。）

![阶段 2 实景（报告原图）：假买家在 WhatsApp 回复居住地 Enviken 后紧接着发送伪造的 Blocket 快递收款教程图](../../../assets/report_screenshots/p3_ff/sakerhetskollen-se-74823ea58a_32606929.png)

![阶段 2 实景（报告原图）：伪造的 Budleverans blocket.se 五步操作说明高清原图](../../../assets/report_screenshots/p3_ff/sakerhetskollen-se-74823ea58a_f5be350e.png)

#### 阶段 3：投放高仿担保收款钓鱼页诱导填卡与调用 BankID 认证

* **行为序列与强迫交互**：
  1. 完成流程灌输后，假买家向卖家发送高仿邮政（`PostNord`）或平台（`Blocket`）支付担保页面的钓鱼网站链接。
  2. 钓鱼页面要求卖家同时输入银行卡号（`kortnummer`）、短信验证码，并调用手机上的电子身份认证应用 **BankID** 完成操作，谎称此举系核验身份以释放买家「已预付」的运费与货款。
  3. 此外，BankID.no 披露同类针对北欧用户的 BankID 欺诈还会结合电话、短信（SMS）与电子邮件多渠道施压，利用「时间紧迫（`dårlig tid` / `raskt`）」催促受害者立即点击链接或按指示在 BankID 中输入密码与验证码，甚至冒充警察、银行或 BankID 工作人员以协助拦截欺诈为名诱导将资金转入所谓「安全账户（`"sikker konto"`）」。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Säkerhetskollen 瑞典报告与 BankID.no 挪威通报）】**
> * 钓鱼页面在引导中向卖家提出操作要求：`"på sidan uppmanas säljaren att både ange sitt kortnummer och använda sig av sitt BankId för att få sina pengar för frakten som köparen påstår sig ha betalat."`（页面要求卖家同时输入银行卡号并使用其 BankID，以收取买家声称已支付的运费款项。）
> * BankID.no 披露的跨渠道催促与冒充说辞：以电话、SMS 和邮件联动施压，强调事态紧急、时间所剩无几（`"dårlig tid"` / `"raskt"`），冒充警察或银行人员声称为帮受害者阻止诈骗而要求把资金转移到所谓的 `"sikker konto"`（安全账户），或发来含链接的 SMS 要求紧急登录并索要 BankID 密码与一次性验证码。

#### 阶段 4：窃密、盗刷与账户资金清空

* **行为序列与强迫交互**：
  1. 卖家误以为输入卡号、短信验证码并执行 BankID 确认是在「收款」，一旦在伪造页面提交卡密或完成 BankID 授权，攻击者即利用获取的银行卡凭证与 BankID 签名会话接管资金划转权限。
  2. 卖家不仅未收到任何货款或运费，其关联银行账户内的存款反而被直接转空（`töms säljarens konto på pengar`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ökning av bedrägerier på marknadsplatser - Säkerhetskollen](https://sakerhetskollen.se/aktuella-brott/okning-av-bedragerier-pa-marknadsplatser)
  * [Rådene som beskytter deg mot BankID-svindel - BankID.no](https://bankid.no/raadene-som-beskytter-deg-mot-bankid-svindel)
