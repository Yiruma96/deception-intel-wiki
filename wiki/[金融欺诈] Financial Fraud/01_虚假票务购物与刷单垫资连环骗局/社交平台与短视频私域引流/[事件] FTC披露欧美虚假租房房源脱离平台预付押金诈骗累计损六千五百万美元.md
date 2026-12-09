# [事件] FTC披露欧美虚假租房房源脱离平台预付押金诈骗累计损六千五百万美元

* **攻击类型**：金融欺诈 · 虚假租房房源预付费用、付费信用查验订阅陷阱与身份信息窃密诈骗（Rental Listing Scams / Advance-Fee & Identity Theft Fraud）
* **活跃时间与地区**：2020 年 1 月–2025 年 6 月（FTC 于 2025 年 12 月发布 Data Spotlight；FTC Consumer Advice 原文发布于 2022 年 8 月并更新至 2026 年 6 月） · 美国/欧美为主 · 定量指标：
  * 2020 年 1 月至 2025 年 6 月，FTC Consumer Sentinel Network 累计接获近 **65,000** 起租房诈骗举报，累计报告损失约 **6,500 万美元（$65 million）**，单案报告损失**中位数为 1,000 美元**；
  * 截至 2025 年 6 月的 12 个月内，约**半数（about half）**受害者报告诈骗始于 **Facebook** 虚假房源广告（尤以高校学生在校园周边寻找转租和住房的 Facebook 群组为高频高发区），另有 **16%** 始于 **Craigslist** 虚假房源；
  * **18–29 岁**年轻群体报告因租房诈骗蒙受金钱损失的概率是其他成年人的 **3 倍**；2024 年 7 月至 2025 年 6 月报告资金损失的年龄占比分别为：**18–29 岁 46%**、30–39 岁 23%、40–49 岁 13%、50–59 岁 9%、60–69 岁 6%、70–79 岁 2%、80 岁及以上不足 1%。
* **涉事软件与样本**：引流与广告平台为 **Facebook**（含校园租房/转租群组）、**Craigslist** 等在线分类与租房网站，以及被盗用房源原本使用的自助看房密码盒（lockbox / self-tour）服务；附属变现载体为诱导以 1 美元试用名义注册并持续扣费的信用评分/信用监控会员网站（诈骗者赚取 `"affiliate"` 推广佣金）；支付通道包括电汇（wire transfer，明确点名 **Western Union**、**MoneyGram**）、礼品卡（gift cards）与加密货币（cryptocurrency）；本案为 FTC 执法数据与消费者警示报告，无公开恶意软件包名、特定钓鱼域名或样本哈希披露。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗用真房源或虚构低价房源在社交平台引流

* **行为序列与强迫交互**：
  1. 施害方主要采取两种方式铺设虚假房源诱饵：
     * **劫持篡改真实房源**：从正规在线租房平台复制真实房屋的照片、文字描述或虚拟看房视频（甚至直接搬运实际上处于“出售（for sale）”而非“出租”状态的房屋广告），将原中介或房东的联系方式替换为诈骗者自己的电话/邮箱，再跨站重新发布至 Facebook（约占半数）或 Craigslist（占 16%）等平台。
     * **凭空捏造不存在的房源**：从零拼凑精美的房屋照片，标注“可养宠物（Accepts pets）”、“近工作地点/校园”以及远低于当地市场价的诱人租金，在学生找房与转租群组中精准吸引 18–29 岁年轻租客主动联系。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 盗用真实待租或待售房源的图文与虚拟看房信息并篡改联系方式，或虚构带有极低租金与优越配套条件（如可养宠物、价格低廉、通勤便利）的虚假租房广告以吸引租客联系。

#### 阶段 2：拒不露面带看、制造紧迫感并伪造“自助看房”假象

* **行为序列与强迫交互**：
  1. 当求租者要求实地看房时，假房东一律拒绝当面会面——通常编造自己身在国外（out of the country）或无法到场的借口，同时向租客施加时间压力，催促其迅速拍板以免错过低价好房。
  2. 针对部分原本由真房东启用自助看房（self-guided tour）服务的被盗房源，施害方甚至会向租客发送门外钥匙密码盒（lockbox）的开锁密码（或告知获取密码的方法），让租客独自进入房间参观以误以为房东真实可信（部分受害者仅因真房东在屋内张贴了防骗告示才侥幸识破）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在租客提出看房请求时声称自己“身处国外”（out of the country）或给出其他无法当面带看的借口，随即催促租客尽快做出租房决定（rush you into making a quick decision）。
> * 针对盗用的自助看房房源，向租客发送钥匙密码盒开锁密码或获取密码的操作指引，诱导其相信自己正在体验房东提供的“自助看房”（self-guided tour）。

#### 阶段 3：看房前索要“占房费”、1 美元信用查验订阅陷阱与身份窃密

* **行为序列与强迫交互**：
  1. 在租客尚未实地核验房东身份与产权前，施害方往往通过三条并行路径收割资金或敏感身份信息：
     * **预付费用施压**：声称必须先支付申请费（application fee）、保证金（security deposit）、首月租金（first month's rent）或度假屋费用，才能为租客“锁定/保留（hold）”该房源。
     * **信用查验付费订阅陷阱**：要求租客通过其发送的特定链接注册信用报告网站（通常宣传仅需 `$1`）并回传信用评分截图以自证信用资质；租客往往未察觉该操作会将其绑定至按月持续扣费的付费信用监控会员服务，而施害方借此作为 `"affiliate"` 赚取推广返佣。
     * **敏感身份资料窃密**：要求租客填写租房申请表并提交社会保障号（Social Security number）、驾照照片（picture of driver's license）、工资单（paystubs）等核心身份凭据，用于后续实施身份盗窃（identity theft）。
* **真实诱骗原话 / 界面文案**：

> **【核心诱骗原词】**
> * `"hold"`（“保留/锁定”——施压要求在未看房前先缴申请费或押金以“锁住”房源名额）
> * `"affiliate"`（“联盟推广”——通过 `$1` 信用查验网站拉新付费会员，诈骗者按每笔注册赚取推广返佣）
>
> **【原文转述话术】**
> * 施压称租客必须在亲眼看房前预付申请费、押金或首月房租才能“锁定”该房产（pay an application fee, security deposit, or first month's rent to "hold" the property）。
> * 声称租客需要发送信用评分截图以证明自己具备良好信用资质（need to show you're creditworthy by sending screenshots of your credit scores），并发送所谓仅需 1 美元的信用查询链接。
> * 要求租客填写包含社会保障号、驾照照片、工资单及其他个人敏感详情的租房申请表（complete an application with information like your Social Security number, a picture of your driver's license, paystubs, and other personal details）。

#### 阶段 4：指定不可逆渠道收款后失联

* **行为序列与强迫交互**：
  1. 在收取“占房费”或押金环节，假房东强硬指定付款方式，坚称只能通过 Western Union 或 MoneyGram 电汇（wire transfer）、礼品卡（gift cards）或加密货币（cryptocurrency）完成支付。
  2. 一旦资金经不可逆渠道转出，或租客的 SSN 与证件照片提交完毕，施害方立即切断联系消失无踪，受害者不仅蒙受经济损失（单案中位数 1,000 美元）和身份盗窃风险，而且面临无房可住的困境。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 坚称租客“只能”通过 Western Union 或 MoneyGram 电汇、礼品卡或加密货币支付申请费、押金、首月租金或度假屋预订款，才能确保获得该房源（tell you can only secure the property with a wire transfer through Western Union or MoneyGram, gift cards, or cryptocurrency）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FTC Data Spotlight: Rental Scams Hit Home With $65M Reported Losses](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2025/12/rental-scams-hit-home-65-million-reported-losses)
  * [FTC Consumer Advice: Rental Listing Scams](https://consumer.ftc.gov/articles/rental-listing-scams)
* [Rental Scams: How to Recognize and Avoid Rental Fraud - Zillow](https://www.zillow.com/learn/how-to-spot-rental-scams)
