# [事件] 欧美假冒电力燃气公司营业高峰断电威胁勒索即付（Utility Shutoff Scam）

* **攻击类型**：金融欺诈 · 冒充公用事业（水/电/燃气）公司断供恐吓勒索及入户欺诈（Utility Impostor / Shutoff Scam & Slamming）
* **活跃时间与地区**：常年活跃，并在极端严寒或酷暑天气高发（FTC 小微企业指引与 BBB 2024-06-20 预警） · 美国与加拿大（主要针对居民家庭、小微商户与小餐馆） · 原文未披露宏观累计涉案总额，BBB Scam Tracker 实发案例披露单案被勒索金额为 **$232**、倒计时施压窗口为 **45 分钟至 1 小时内**
* **涉事软件与样本**：伪装主体为当地供电（Electric）、供气（Gas）或供水（Water）公司客服代表及账单部门（Billing Department）；触达通道包括语音来电（精准卡点餐饮午市高峰 `lunch rush`）、短信（Text）、伪造公用事业账单（Fake Utility Bill）及穿戴逼真工服的线下敲门人员；收款与变现通道包括预付卡/预付借记卡（Prepaid Card / Prepaid Debit Card）、礼品卡（Gift Card）、数字钱包应用（Digital Wallet App，如 PayPal、Venmo 等）、电汇（Wire Transfer）与信用卡信息套取；另有入户盗窃 PII/财物及未经同意切换供电服务商（“Slamming”）等变体

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：精准卡点营业高峰或极端气候来电/敲门切入

* **行为序列与强迫交互**：
  1. **商户午市高峰切入（FTC 披露）**：针对小微餐饮商户，诈骗分子专门挑选 **午餐营业高峰时段（right at lunch rush）** 致电餐馆，使接听电话的店员或经营者在忙碌、焦虑状态下无暇核实。
  2. **极端气候居民切入（BBB 披露）**：针对普通居民与家庭，诈骗活动在 **极端严寒或酷热天气事件（extreme cold or heat events）** 期间明显激增——此时受害人对暖气或空调依赖度极高，攻击者通过电话、短信或直接上门敲门自称当地水、电、燃气公司代表。
  3. **入户与折扣变体（BBB 披露）**：在部分线下变种中，身穿逼真工装的假冒“代表”直接敲门，谎称电表故障或需要入户进行“维修（repairs）”或“能源审计（energy audit）”，或以“能源费率折扣”为诱饵搭讪住户。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC / BBB）】**
> * **餐馆午市来电话术（FTC）**：来电者自称来自电力公司，在午餐高峰时段告知若不立刻付款，电力服务将马上被切断（`"They say it's the electricity company, and your service will come up immediately unless you pay right now."`）。
> * **BBB 常见恐吓模板话术**：声称水电燃气账单已经逾期，若不立即支付，服务将在 **1 小时内切断**（`"payment is overdue and the utility will shut off within the hour if the bill is not paid immediately"`）。
> * **入户欺诈说辞（BBB）**：身穿工服上门谎称电表工作异常且必须由房主自费立即更换，或提出入户开展 `"repairs"`（维修）及 `"energy audit"`（能源审计）。

#### 阶段 2：极短倒计时断供威胁与“回拨账单部门”二次诱导

* **行为序列与强迫交互**：
  1. 电话接通后，假冒客服立即抛出 **45 分钟至 1 小时内强制断电/断气/断水** 的高压倒计时威胁，并可能向受害人提供一份伪造的公用事业账单（fake utility bill）以增加压迫感。
  2. 在部分案例中，来电者并非直接收款，而是制造紧迫感后指令受害人拨打其提供的所谓 **“账单部门（billing department）”** 专线号码办理紧急续保缴费，以此规避常规官方客服的核查拦截。
  3. **实发受害案例（BBB Scam Tracker 披露）**：
     * **案例 A**：一名冒充某电力公司客服代表的来电者威胁受害人称，如果不立即前往指定网点汇出 **232 美元**，其电力将在 **1 小时内** 被切断。
     * **案例 B**：一名女子来电冒充某公用事业公司人员，威胁称受害人家中电力将在 **45 分钟内** 切断，并要求受害人回拨所谓“账单部门”电话；受害人丈夫回拨后，对方直接开口索要信用卡信息（后因丈夫察觉异常、主动致电官方真实客服核实才识别出骗局）。
* **真实诱骗原话 / 界面文案**：

> **【BBB Scam Tracker 实发案例 A 受害人引述原话】**
> * `"The caller pretended to be a [company name redacted] customer service rep, telling me my electric is being shut off within 1 hour if I don't go to [company name redacted] to send them 232 dollars immediately."`（“来电者冒充某公司客服代表，告诉我如果我不立即前往指定地点给他们汇去 232 美元，我的电力将在 1 小时内被切断。”）
>
> **【BBB Scam Tracker 实发案例 B 受害人引述话术】**
> * `"...Lady claimed to be from [company name redacted] and told us our power would be shut off in 45 minutes and we were to call the billing department. [My] husband called the number and they asked for a credit card."`（“……一名女子自称来自某公司，告诉我们家里的电将在 45 分钟内被切断，要求我们致电账单部门。我丈夫拨打该号码后，对方索要了一张信用卡。”）

#### 阶段 3：指定不可逆通道收割资金或实施入户窃取/“Slamming”劫持

* **行为序列与强迫交互**：
  1. 在“1 小时内停业/断暖/断冷”的时间高压与恐慌心理驱使下，电话端的攻击者逼迫受害人立即使用不可逆或高风险方式付款或交出金融信息，具体包括：购买 **预付卡 / 预付借记卡（prepaid card / prepaid debit card）** 或 **礼品卡（gift card）**、通过 **数字钱包应用（PayPal、Venmo 等）** 转账、发起 **电汇（wire transfer）**，或在回拨“账单部门”后直接报出 **信用卡（credit card）** 与银行账户/个人敏感信息。
  2. 在上门“故障电表/维修/能源审计”线下变体中，攻击者一旦获准进入住宅，便趁机盗窃贵重物品，或窃取摆放在明面上的个人身份信息（PII）；在“能源折扣”变体中，则骗取金钱、个人信息及公用事业账户详情，在未经住户同意的情况下擅自将其服务切换至另一家能源供应商（即非法行为 **“Slamming”**）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC / BBB）】**
> * 在极短期限（通常 1 小时以内）的高压催促下，要求受害人必须通过预付卡/预付借记卡（`"pay by prepaid card"` / `"prepaid debit card"`）、礼品卡、数字钱包应用或电汇立即完成付款，或交出个人与银行账户/信用卡信息。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Small Business Guidance: Utility Scams and Your Small Business](https://www.ftc.gov/media/79946)
  * [BBB Scam Alert: Utility impostor scam (2024-06-20)](https://www.bbb.org/article/scams/16907-bbb-tip-utility-impostor-scam)
