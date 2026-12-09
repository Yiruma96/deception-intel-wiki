# [事件] 欧美AI语音克隆假冒亲属车祸与虚拟绑架篡改存活证明诈骗（FBI/FTC）

* **攻击类型**：金融欺诈（生成式 AI 语音克隆冒充亲属紧急求助 / 祖父母诈骗 + 篡改存活证明照片/视频的虚拟绑架勒索）
* **活跃时间与地区**：2023 年 3 月（FTC 首次发布 AI 语音克隆家庭紧急求助预警）至 2025 年 12 月（FBI IC3 持续录得 2025 全年涉 AI 诈骗并在 2025-12-05 发布 PSA251205 预警） · 美国及欧美多地 · FBI《2025 年互联网犯罪年度报告》共录得涉 AI（AI Related）举报 **22,364 起**、经调整损失总计 **893,346,472 美元（逾 8.93 亿美元）**；其中含疑似 AI 关联的情感/信任诈骗（Confidence/Romance Scams）626 起、损失超 **1,900 万美元**（该类目下的祖父母诈骗/“紧急求助（distress）”语音克隆诈骗在 2025 年申报损失超 **500 万美元**）
* **涉事软件与样本**：社交平台与公开网站音视频/照片素材抓取 → AI 语音克隆程序（voice-cloning program）及图像/视频篡改工具 → 电话语音来电与手机短信（text message）→ 通信软件定时销毁/阅后即焚消息功能（timed message features）→ 电汇（wire money）、加密货币（cryptocurrency，2025 年涉 AI 举报中包含加密货币标签达 7,623 起）、礼品卡卡密（gift card numbers and PINs）（原文未披露具体涉案 App 包名、钓鱼域名或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公开社媒音视频与照片采集及 AI 伪造合成

* **行为序列与强迫交互**：
  1. **人声素材抓取与语音克隆**：在家庭紧急求助/祖父母诈骗（Grandparent / "Distress" Scams）中，攻击者从目标亲友公开发布在网络上的视频或音频内容中截取一段极短的真实人声片段，输入 AI 语音克隆程序生成与受害人亲属高度一致的合成声音。
  2. **公开照片抓取与“存活证明”篡改**：在虚拟绑架勒索（Virtual Kidnapping for Ransom）变体中，攻击者从社交媒体或其他公开网站搜集目标亲属的真实照片，或盯上用户发在网上寻找失踪亲友的帖文、旅行动态，利用技术手段对照片或视频进行篡改合成，制造看似真实的“存活证明（proof-of-life）”图像或视频；但经与亲属确认照仔细比对，常存在纹身或伤疤缺失、身体比例失真（missing tattoos or scars and inaccurate body proportions）等破绽。
* **真实诱骗原话 / 界面文案**：
  原文未披露本阶段具体话术。

#### 阶段 2：高仿真来电求助或短信发难制造“至亲危急”假象

* **行为序列与强迫交互**：
  1. **场景 A（AI 语音克隆紧急求助来电）**：攻击者拨通长辈或亲友电话，在听筒中播放或实时驱动酷似其孙辈、家庭成员或密友的惊慌求救声音，谎称自己撞毁汽车（wrecked the car）并被关进监狱（landed in jail），或身陷其他突发紧急危机，只有受害人立即汇款才能脱困。
  2. **场景 B（虚拟绑架短信勒索并发送假存活证明）**：犯罪分子通常通过短信（text message）联系受害人，声称已绑架其挚爱亲属并索要赎金以换取释放，随即发送经过篡改的假“存活证明”照片或视频作为威胁佐证，并频频威胁若不立即付款将对人质施以严重暴力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（FTC 语音克隆家庭紧急求助场景）】**
> * 电话另一端传来惊慌失措、听起来酷似受害人孙辈的声音，对方声称自己摊上了大麻烦——撞毁了汽车并被关进了监狱，请求受害人赶紧寄钱相救（"There's a panicked voice on the line. It's your grandson. He says he's in deep trouble — he wrecked the car and landed in jail. But you can help by sending money."）。
>
> **【原文转述话术（FBI 虚拟绑架短信勒索场景）】**
> * 犯罪分子通过短信声称已绑架受害人的亲属并索要释放赎金，往往在话术中不断放出针对人质的严重暴力威胁，声称若不立即支付赎金将伤害其亲属（"claiming they have kidnapped their loved one and demand a ransom be paid for their release. Oftentimes, the criminal actor will express significant claims of violence towards the loved one if the ransom is not paid immediately."）。

#### 阶段 3：定时消息限窗看图与虚假紧迫感阻断核实

* **行为序列与强迫交互**：
  1. 在虚拟绑架场景中，犯罪分子有时会刻意通过带定时销毁（阅后即焚）功能的消息渠道（timed message features）发送伪造的“存活证明”照片，借此人为压缩受害人查看、放大和比对图像破绽（如纹身缺失、比例失常）的时间窗口。
  2. 无论是语音克隆求助还是虚拟绑架短信，施害方均刻意营造极端的虚假紧迫感（false sense of urgency），利用亲情恐慌与时间压迫，阻止受害人冷静思考或拨打亲属已知真实号码核实实情。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（高压紧迫感催促）】**
> * 攻击者反复渲染虚假紧迫感（"Scammers portray a false sense of urgency"），逼迫受害人必须在极短时间窗口内立即照办，不给其留出回拨确认或留存分析证据的余地。

#### 阶段 4：诱导不可逆支付通道交付赎金/保释金

* **行为序列与强迫交互**：
  1. 攻击者刻意避开可撤销或易追踪的常规交易路径，明确指定极难追回资金的支付方式，要求受害人通过银行电汇（wire money）、转出加密货币（send cryptocurrency），或前往商超购买礼品卡并将卡号与 PIN 码（card numbers and PINs）发送给对方。
  2. 一旦受害人按指令完成电汇、链上转账或报出礼品卡卡密，资金立即被犯罪团伙不可逆地划走收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（指定不可逆支付通道）】**
> * 来电者或勒索方明确指令受害人通过电汇资金、发送加密货币，或者购买礼品卡并告知对方卡号与 PIN 码的方式交付款项（"says to wire money, send cryptocurrency, or buy gift cards and give them the card numbers and PINs"）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [2025 IC3 Annual Report - FBI IC3 (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
  * [Criminals Using Altered Proof-of-Life Media in Virtual Kidnapping Scams - FBI IC3 PSA251205](https://www.ic3.gov/PSA/2025/PSA251205)
  * [Scammers use AI to enhance their family emergency schemes - FTC](https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes)
