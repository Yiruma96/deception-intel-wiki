# [事件] 欧美二手车虚假eBay Motors托管发票与仿冒车商官网电汇诈骗

* **攻击类型**：金融欺诈 · 虚假线上车辆销售托管诈骗（Virtual Vehicle Vendor Escrow Scam）与 AI 仿冒正规汽车经销商官网诈骗
* **活跃时间与地区**：2011–2026（含 2018–2020 BBB 专项调查及 2026 年 9 月 FTC 仿冒车商预警）· 美国、加拿大、英国及欧洲多国（及哥伦比亚、韩国、黎巴嫩等受害者）；核心跨国团伙主要源自罗马尼亚（如瓦尔恰 Valcea，并在西班牙、爱尔兰等地设分部）及喀麦隆。定量指标：FBI IC3（2014 年 5 月—2017 年 12 月）接报 26,967 起、损失 5,700 万美元；加拿大反欺诈中心 CAFC（2017—2020 年 7 月）接报 1,386 起、损失 2,926,034 美元（均损 5,124 美元）；BBB 统计 2018 年 435 份报告损失 897,235 美元、2019 年 315 份损失 829,867 美元、2020 年前 7 个月 264 份损失 646,744 美元（Scam Tracker 报案者中 41% 发生实际资金损失，55–64 岁占比最高达 20%）；BBB 东南佛罗里达追踪至少 39 家虚假公司、69 名受害者、损失 86.6 万美元；英国 Action Fraud 仅 2020 年 7 月单月接报 2,094 起、损失 2,137,160 英镑；跨国执法披露爱尔兰 Operation Omena（2020 年 8 月）涉案 2,200 万欧元（130 名嫌犯分 5 个小组）、Europol 西班牙行动（2018 年 5 月）至少 800 万欧元（33 人被捕、700 个银行账户）、肯塔基 RICO 案（2019 年 2 月）20 人被诉且至少 180 万美元转入罗马尼亚并换汇、2011 年 7 月 DOJ 行动逾百人被捕且损失超 1,000 万美元、2012 年布鲁克林起诉 13 人损失至少 300 万美元
* **涉事软件与样本**：分类广告与社交平台（Craigslist、Kijiji、Facebook Marketplace、Autotrader、CycleTrader.com、eBay Motors、免费本地报纸 Pennysaver）；仿冒基础设施（AI 克隆真实汽车经销商官网、伪造 eBay "buy it now" 钓鱼链接、虚假托管与物流网站如 `Missouri Auto Shippers`、圣路易斯 BBB 12 个月内识别的 30 个套壳虚假物流站点——多在巴拿马域名商 Namecheap 与 Cnobin Information Technology Limited 注册、伪造点击跳转到虚假档案的 BBB 认证徽章 `BBB Accredited Business Seal`）；支付与洗钱通道（银行间电汇至伪造护照/盗用身份开设的「钱骡 / arrows」账户、eBay 礼品卡、Greendot MoneyPak、早期 Western Union / MoneyGram、比特币兑换）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗图或 AI 克隆官网，发布远低于市价的虚假车源广告

* **行为序列与强迫交互**：
  1. **全平台投放低价诱饵广告（BBB 专项调查）**：罗马尼亚与喀麦隆跨国团伙分工协作，部分小组专门在 Craigslist、Kijiji、Facebook Marketplace、Autotrader、CycleTrader.com、eBay Motors 及地方免费报刊批量发布盗用实拍照片与文字描述的虚假车源（除乘用车外，还涵盖房车 RV、摩托车、高尔夫球车、马匹拖车、船只、摩托艇、草坪拖拉机、滑移装载机、全地形车 ATV、餐车甚至复古名表），标价远低于市场行情（如圣路易斯 BBB 集中监测到的报价多在 3,200 至 9,500 美元区间，部分皮卡、跑车甚至低至 800 至 2,200 美元）。
  2. **使用 AI 克隆正规汽车经销商官网（FTC 2026-09-01 预警）**：团伙利用 AI 高度复制真实汽车经销商的官方网站，连同品牌 Logo、在售车辆清单、实拍照片乃至虚假客户好评一并照搬，并用稀有肌肉车（rare muscle cars）或难觅的经典老爷车吸引买家。
  3. **多起真实案件引流实例**：
     * **Paul 案（伊利诺伊州西芝加哥，2018 年 5 月）**：在 Facebook Marketplace 看到一辆仅售 2,200 美元的 2016 款 Toyota Tacoma 皮卡。
     * **Ronald 案（密苏里州布兰森，2018 年 5 月）**：在免费周刊广告看到 1995 款 Winnebago Rialta 房车，拨号留言两天后收到短信，被要求联系「无法接听电话」的卖家姨妈「Leisha Duggar」。
     * **Clifton 案（旧金山，2020 年 5 月）**：看到一辆标价 1,200 美元的 2004 款 Ford Mustang SVT Cobra 跑车后发邮件询价。
     * **Melvin 案（得克萨斯州威奇托福尔斯，2019 年 11 月）**：退伍老兵在 Facebook Marketplace 看到市值约 5,000–6,000 美元、仅售 1,000 美元的皮卡。
     * **Maria 案（南达科他州）**：因车坏急需就医用车，在 Facebook 看到仅售 800 美元的 GMC 皮卡。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体广告原话；仿冒官网及广告均以远低于市场价的稀有车辆或急售车辆信息结合详尽购车流程与灵活退货条款作为诱饵。

#### 阶段 2：编造海外服役、丧偶或离异悲情剧本，彻底封堵线下验车

* **行为序列与强迫交互**：
  1. **剧本化人设与悲情急售借口**：几乎所有案件中，假卖家均在广告或邮件/短信回复中解释低价急售的原因，主要集中于三类话术——即将海外军事派遣、刚经历离婚，或车辆属于近期亡故的丈夫/子女（引发伤心回忆），以此压低买家的价格警惕并制造必须迅速成交的紧迫感。圣路易斯 BBB 追踪到同一批女性人设使用了至少 22 个化名（包括借用女演员 Michelle Williams、Glenda Jackson、Shirley Booth、Natalie Wood 之名），肯塔基 RICO 案中团伙甚至专门为「Sergeant Judith Lane」搭建了虚假 Facebook 主页。
  2. **以疫情或封存物流为由拒绝见面看车**：当买家要求实地看车或当面交易时，对方一律以海外驻防、搬去与家人同住、疫情安全顾虑或车辆已封存于运输公司/平台仓库为由拒绝见面与现场验车。
  3. **具体案例对应话术与操作**：
     * **Paul 案**：自称「Lacy Kennedy」的卖家称卡车属于上月去世的丈夫，目前存放在内布拉斯加州的「Facebook 安全仓储点」，拒绝 Paul 前往检查，承诺付款后用平板拖车运往伊利诺伊州。
     * **Melvin 案**：自称「Melissa Dobson」的护士称下周即将在附近空军基地海外派遣，且车属已故丈夫。
     * **Maria 案**：自称住在美国东海岸的「Diana Blake」称丈夫去世后搬去与父母同住，车况极佳一直停在车库。
     * **Clifton 案**：自称「Sgt. Sylvia Schumacher」的卖家发来长篇邮件，详述车况完美、丈夫 4 个月前去世、本月底将随医疗队赴海外服役一年故降价至 1,200 美元急售。
* **真实诱骗原话 / 界面文案**：

> **【Clifton 案假卖家 Sgt. Sylvia Schumacher 邮件原话】**
> * `"My name is Sylvia, I'm emailing you about 2004 Ford Mustang 2dr Conv SVT Cobra with an gas engine, manual transmission and only 60k miles. Never had or need any paint/body work done, garaged keep always, without any mechanical problems, tires and wheels are in great shape as well, electric is working perfectly. The engine on gas, runs very good and the manual transmission shifts perfectly. Has a clean and clear title in my name and there are no liens or loans on it. This car has been used by my husband who died 4 month ago. The price was reduced to $1,200 because I'm in a hurry to find a buyer. I need to sell it before the end of the month, when I will be leaving on military duty with my medical team out of the country for a year and do not want to store it. Hate to sell it but its not worth keeping insurance and paying storage fees for a year.Also, my daughter have another car so there's no use on keeping it. If you are interested reply to email."`
>   （我叫 Sylvia，来信是关于这辆 2004 款福特 Mustang 2 门敞篷 SVT Cobra，汽油发动机、手动挡，仅行驶 6 万英里。从未做过也无需任何喷漆/车身修复，始终停在车库，无任何机械故障，轮胎和轮毂成色极佳，电路工作完美……车辆产权证在我名下且无任何抵押或贷款。这辆车原由我四个月前去世的丈夫使用。因急于寻找买家，价格已降至 1,200 美元。我必须在月底前售出，届时我将随医疗队赴海外执行为期一年的军事任务，不想寄存车辆。虽舍不得卖，但花一年保险费和仓储费不划算。而且我女儿另有车，留着也没用。如感兴趣请回复邮件。）

#### 阶段 3：发送伪造 eBay Motors / 虚假物流托管发票与克隆站点，确立虚假担保幻觉

* **行为序列与强迫交互**：
  1. **冒用 eBay Motors 名义及发送钓鱼链接**：卖家声称交易全程受 eBay 车辆买家保护计划（VPP）或第三方运输托管公司担保，买方可先获得 5 天或 7 天的试驾/验车期，不满意可由卖家承担运费退货；实际交易已被拉出 eBay 官方站外。部分团伙发送带 eBay 抬头的伪造发票、冒牌邮件或指向高仿 eBay 网站的 `"buy it now"` 钓鱼链接。
  2. **虚构独立第三方托管与物流公司**：团伙利用模板批量搭建虚假航运/托管公司网站，冒用美国各地真实城镇地址（如圣路易斯 BBB 发现多个涉案发票共用密苏里州斯普林菲尔德同一处住宅地址，且网站违规粘贴伪造的 BBB 认证徽章，点击后跳转至假冒 BBB 商户档案）。
  3. **真实案例细节**：
     * **Ronald 案**：「Leisha Duggar」发来房车内饰图链接，并称由密苏里州斯普林菲尔德的 `Missouri Auto Shippers` 负责托管，随后通过邮件发来发票，承诺托管资金并给予 7 天验车退货期，但付款指引要求必须在收到指令后 **2 小时内**完成打款。
     * **Maria 案**：「Diana Blake」称特意选择 eBay 交易以防受骗，Maria 随后收到署名为「eBay」的发票，宣称交付后若不满意将由 eBay 承担退货运费。
     * **Clifton 案**：同意购车后收到伪造为 eBay 发来的发票邮件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（BBB 归纳虚假托管发票常见承诺）】**
> * 宣称买方资金将由 eBay Motors 或独立第三方物流公司安全托管，直至买方收车并验收满意后才会放款；承诺提供 5 天或 7 天试驾/评估期，若不满意可由卖家承担全部运费退车；仿冒车商网站则详述购车流程并提供灵活退货政策以消除顾虑。

#### 阶段 4：诱导预付礼品卡或不可逆银行电汇，收款后迅速提现失联

* **行为序列与强迫交互**：
  1. **要求高风险不可逆支付方式**：
     * **银行电汇至钱骡账户**：虚假物流/托管公司在发票中指定财务代表姓名并催促银行间电汇；部分团伙在发票中直接给出「钱骡（money mules / arrows）」利用伪造护照或被盗身份开设的银行账户，资金到账即被迅速提现或转入比特币汇往境外。在 **Ronald 案**中，银行柜员核查发现发票所列汇款路由号与账号实际指向加利福尼亚州而非密苏里州斯普林菲尔德，当场识破骗局；Ronald 致电「物流方」质问时对方直接挂断电话。
     * **批量购买礼品卡并回传背面卡密照片**：引导受害者前往沃尔玛（Walmart）、CVS 等线下零售店购买 eBay 礼品卡或 Greendot MoneyPak，并拍照发送卡号与刮开后的 PIN 码（**Paul 案**中 Paul 故意只拍了一张 Visa Gold 卡正面照片发送测试，对方回复「未通过验证」；**Melvin 案**中 Melvin 前往本地 CVS 药房购买 5 张 200 美元 eBay 礼品卡时被店长识破并拒绝售卡；**Maria 案**中假发票要求购买 4 张 200 美元 eBay 礼品卡，她购入 2 张后起疑核实并成功退卡）。
  2. **Clifton 案首轮收割**：Clifton 按假 eBay 发票指令购买了单张 200–500 美元不等、总额 1,200 美元的 eBay 礼品卡，拍照发回背面卡号，对方通知他周日（5 天后）收车。
* **真实诱骗原话 / 界面文案**：原文未单独摘录本阶段除 Clifton 案外其他发票的逐字英文文本，具体支付话术见阶段 5 展示的同系列伪造 eBay 邮件全文。

#### 阶段 5：二次连环加码勒索（「运输保险费」与「清关税费」连环收割）

* **行为序列与强迫交互**：
  1. **Clifton 案交车前夕二次勒索**：在约定交车的周日前一天，Clifton 再次收到冒充「eBay」发来的邮件，对方谎称付款已通过验证，但因系「首次使用服务」必须额外支付 **1,000.00 美元**「运输保险费」，并刻意编造卖家已在「eBay 托管买家保护账户中冻结 5,000.00 美元保证金达 30 天」的虚假背书，承诺 5 天试驾期结束后全额退还 1,000 美元；同时还贴心「指导」受害者若遇门店每日限购 eBay 礼品卡，可**多跑几家当地门店分批购卡**，并将收据与刮开背面的卡密照片发回。
  2. **三次加码索要「跨州清关费」**：Clifton 照办并再付 1,000 美元后，对方又进一步以将车辆运出所在州需缴纳「customs fees（关税/清关费）」为由索要更多钱款。Clifton 此时意识到受骗停止付款，拨打发票上的「eBay 客服电话」威胁举报电信欺诈，对方立即挂断且该号码随即注销停机。
* **真实诱骗原话 / 界面文案**：

> **【Clifton 案假冒「eBay」二次勒索 1,000 美元运输保险邮件原话】**
> * `**"The payment was authenticated.**`
>   `Before we contact the seller to start the shipping process you must make the shipping insurance since is the first time you are using our services. All you have to do to have our insurance is to pay **$1,000.00** using **eBay Gift Card**. You will have your money back $1,000.00 (fully refund) at the end of your 5 days of test driving period.`
>   `**This is a one time payment. From the moment you will do that you will never be asked for this payment again.**`
>   `Currently, this seller has a $5,000.00 deposit in an eBay managed purchase protection account. Transactions with this seller are covered by purchase protection against fraud and description errors. For your safety, this account was looked today, for 30 days time period. The seller is unable to withdraw any money from it, within this period.`
>   `Should you need a refund for this transaction, the insured amount will be taken from the seller's purchase protection account and sent to you. The refund is sent to your bank account, or by check or money order. The way you are refunded is at your choice. You have 12 days from the above verification date to request a refund. Refund requests are processed within 3 days.`
>   `Locate the nearest eBay Gift Card location Please be very careful to buy *eBay Gift Card (as the picture from left)*`
>   `and NOT VISA or MASTERCARD / MAESTRO Prepaid cards. **NOTE: Some stores may have a policy which does not allow you to buy more than one eBay Gift Card per day. Should you encounter this issue, feel free to visit multiple stores in your area to complete the payment !Once you bought the eBay Gift Card and loaded the amount you need please reply with the photo of the receipt from the store and scratched backside of each eBay Gift Card to confirm your customs taxes payment"`
>   （**“付款已通过验证。”** 在我们联系卖家启动发货流程前，由于您是首次使用我们的服务，必须支付运输保险费。您只需使用 **eBay 礼品卡**支付 **1,000.00 美元**即可获得保险保障。在 5 天试驾期结束后，您的 1,000.00 美元将全额退还。**此为一次性付款，完成此次支付后将绝不会再向您收取该费用。** 目前该卖家在 eBay 托管的买家保护账户中存有 5,000.00 美元押金。与该卖家的交易受防欺诈与描述不符保护覆盖。为保障您的安全，该账户今日已锁定 30 天，期间卖家无法从中提取任何资金……请查找最近的 eBay 礼品卡售卖点，务必注意购买 *eBay 礼品卡（如左侧图示）*，切勿购买 VISA 或 MASTERCARD / MAESTRO 预付卡。**注意：部分门店可能有每天限购一张 eBay 礼品卡的规定，若遇到此情况，请自行前往您所在区域的多家门店完成支付！一旦您购买 eBay 礼品卡并充值所需金额，请回复门店小票照片以及每张 eBay 礼品卡刮开背面的照片，以确认您的清关税费支付。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Consumer Alert: Scammers Spoofing Car Dealership Websites](https://consumer.ftc.gov/consumer-alerts/2026/09/scammers-are-spoofing-car-dealership-websites-what-you-need-know)
  * [BBB Study: Virtual Vehicle Vendor Escrow Scam](https://www.bbb.org/article/news-releases/22962-virtual-vehicle-vendor-scam)
