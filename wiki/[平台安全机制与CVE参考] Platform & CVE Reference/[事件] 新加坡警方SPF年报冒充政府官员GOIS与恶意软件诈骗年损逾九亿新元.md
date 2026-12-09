# [事件] 新加坡警方SPF年报冒充政府官员GOIS与恶意软件诈骗年损逾九亿新元

* **攻击类型**：金融欺诈 · 冒充政府官员诈骗（GOIS）、恶意软件及非官方应用诱导、高损投资与凭证钓鱼综合电诈生态
* **活跃时间与地区**：2025 年全年（2026 年 2 月 25 日发布年度报告） · 新加坡 · 全年共录得诈骗与网络犯罪 `41,974` 起（较 2024 年 `55,810` 起下降 `24.8%`），其中诈骗案件 `37,308` 起（占比 `88.9%`，较 2024 年 `51,501` 起下降 `27.6%`）；诈骗总损失约 `9.131 亿新元`（`S$913.1M`，较 2024 年约 `S$11.124 亿`下降 `17.9%`），单案中位损失从 `S$1,389` 升至 `S$1,644`；`67.1%` 案件损失低于 `S$5,000`，`5.2%` 案件损失达 `S$100,000` 及以上；受害者自行转账（`self-effected transfers`）占比 `81.8%`；加密货币损失约 `1.822 亿新元`（占总损失 `20.0%`）；其中冒充政府官员诈骗（GOIS）`3,363` 起（同比激增 `123.6%`）、损失 `2.429 亿新元`（占总损失 `26.6%`，案均损失高达 `72,229 新元`）
* **涉事软件与样本**：伪装及滥用平台涵盖社交与通讯应用（`Facebook`、`TikTok`、`Instagram`、`WhatsApp`、`Telegram`、`Carousell`、`Shopee` 等，其中线上平台触达占比 `84.1%`，Meta 系占 `35.4%`，TikTok 案量同比增长 `37.8%`）、非官方应用商店移动应用（`mobile apps from unofficial app stores`）及官方商店内的空壳投资应用（`shell investment apps`）、高仿支付/物流钓鱼站（冒充 `Carousell`、`Lalamove`、`SG60` 消费券及演唱会票务页面）、`Singpass` / `Myinfo` 盗用账户、移动支付钱包（`Apple Pay`、`Google Pay`、`Samsung Pay`、`Grab`、`YouTrip`、`Revolut`）及加密资产通道（`Tether` `S$117.7M`、`Ethereum` `S$26.1M`、`Bitcoin` `S$23.2M`、`USD Coin` `S$12.6M`、`XRP` `S$1.3M`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多平台广谱触达与官方/金融/优惠场景伪装建信

* **行为序列与强迫交互**：
  1. 攻击者通过电话呼入、WhatsApp 语音/消息及社交平台广告与私信触达受害者；2025 年全澳/全新加坡诈骗中 `84.1%` 经线上平台发起，其中社交平台以 `Facebook`（`51.9%`）、`TikTok`（`26.0%`，同比激增 `37.8%`）、`Instagram`（`14.2%`）为主，通讯平台以 `WhatsApp`（`53.5%`）、`Telegram`（`37.9%`）为主。
  2. 在高损失的冒充政府官员诈骗（GOIS）中呈现出两条主线变体：
     * **本土银行/金融机构转本地假官员（占 GOIS 案件 `91.7%`）**：先由假冒银行或金融机构代表（如 `UnionPay`、`NTUC` 等）来电，谎称受害者名下信用卡或保单存在可疑交易；当受害者否认涉事后，通话被“转接”至另一名冒充新加坡警察部队（SPF）、移民与关卡局（ICA）或新加坡金融管理局（MAS）的假官员。
     * **本地机构转中国假官员（占 GOIS 案件 `8.3%`）**：先冒充 ICA 官员、航空公司或电信公司代表谎称受害者个人资料被盗用，在受害者否认后“转接”至冒充中国警方等境外政府官员的同伙。
  3. 在钓鱼与恶意诱导支线中，攻击者亦常利用 `Facebook`、`TikTok`、`Instagram` 投放低价交通卡、食品优惠、假冒 `SG60` 消费券或 `BLACKPINK` 演唱会门票广告，或在二手平台 `Carousell` / `Facebook Marketplace` 假扮买家发送伪造付款/物流链接；此外还有部分案件诱导用户在微信/Telegram 群聊或投资广告中接触虚假理财项目。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充银行或金融机构代表的攻击者致电受害者，声称其信用卡或保险单据名下出现了可疑交易；当受害者否认参与后，对方将其“转接”至假冒政府官员（`"cite suspicious transactions on credit cards or insurance policies. When victims deny involvement, they are transferred to fake government officials"`）。
> * 冒充 ICA、航空公司或电信代表的人员声称受害者身份信息被欺诈性盗用，随后将其转接至冒充中国警方的同伙（`"claiming their details were used fraudulently. When victims deny involvement, they are transferred to another scammer claiming to be a China government official (e.g. China Police)"`）。
> * 在二手平台与社交广告钓鱼中，假买家宣称已完成货款支付或物流下单并附带冒充 `Carousell` / `Lalamove` 的领款链接（`"claim that they have already settled the payment and/or delivery for the item"`）。

![阶段 1 实景（报告原图）：新加坡警察部队（SPF）2025 年度诈骗与网络犯罪报告官方总览信息图（总案量 37,308 起、总损失 9.131 亿新元及加密货币占比 20.0%）](../assets/report_screenshots/p3_ff/www-police-gov-sg-9bfca3e0c8_8472f8af.png)

#### 阶段 2：刑事指控威慑与虚假“案件核查/平台办理”心理施压

* **行为序列与强迫交互**：
  1. 转接后的假冒政府官员（SPF、MAS、人力部 MOM 或境外警方）对受害者提出“涉嫌洗钱”或“银行账户存在异常/涉案调查”的严厉指控，制造极高心理恐慌与孤立服从感，使年长群体尤易落入圈套（GOIS 受害者中 `65 岁及以上`占 `34.0%`，该年龄段在全险种中案均损失最高达 `S$37,053`）。
  2. 为防止受害者向外界求证，攻击者以“配合秘密调查”或“保释/资金核验”为由施加行为约束；在关联的商业邮件入侵（BEC）及部分高额骗局中，甚至伪造公司抬头、印章或组织带有数字伪造手段的 `Zoom` 视频会议并要求签署所谓保密协议（`NDA`）。
  3. 同步在技术引流侧，部分攻击者借“调查核验”、“账户解封”或“高收益投资”名义，要求受害者点击恶意链接进入高仿网站，或诱导其从非官方应用商店下载恶意移动应用，抑或从官方应用商店下载内嵌虚假行情与伪造收益面板的空壳投资 App（`shell investment apps`）。
* **真实诱骗原话 / 界面文案**：

> **【假冒政府官员及投资/钓鱼页高频诱骗关键词（英文原文直译）】**
> * `"money laundering"`（“洗钱”——假冒本地官员向受害者施压的核心罪名指控）
> * `"safety accounts"`（“安全账户”——指令受害者转移资金的指定伪装接收账户）
> * `"investigation purposes"` / `"investigation or bail purposes"`（“调查用途” / “调查或保释用途”——要求转账或交付现金财物的理由）
> * `"proof of payment"`（“付款凭证”——电商/二手诈骗中发给卖家的伪造转账截图标签）
>
> **【原文转述话术】**
> * 假冒政府官员指控受害者涉嫌洗钱或声称其银行账户存在问题、需提供敏感信息配合调查或进一步核验（`"accuse them of money laundering"` / `"claim that there were issues with victims’ bank accounts or that they require the victims’ details for purposes of investigation or further verification"`）。

#### 阶段 3：诱导自愿转账、侧载恶意 App 或交出网银/卡密/OTP 与 Singpass 凭据

* **行为序列与强迫交互**：
  1. **自行转账与混合资金路径（占全部诈骗的 `81.8%`）**：假冒官员或虚假投资导师并不直接入侵银行后台，而是指令受害者自行在网银内操作大额汇款至所谓的 `"safety accounts"`；在 2025 年出现的新变体中，攻击者还要求受害者通过 `PayNow` 将资金转至由其控制的支付服务商（如 `YouTrip`）账户，或专门注册新的加密货币交易账户、注入法币购币后转往诈骗方钱包，甚至直接索取加密账户登录凭据及助记词（`seed phrase`）。
  2. **线下钱骡交割与财物变现**：在部分 GOIS 与投资诈骗中，攻击者指令受害者提取现金、购买金条、名表或珠宝，当面交付给线下钱骡，或按指令放置在指定物理地点等待钱骡取走。
  3. **恶意软件侧载与凭据/2FA 收割**：SPF 年报指出虽 2025 年恶意软件类诈骗（`malware-enabled scams`）总损失明显下降，但官方仍明确警告攻击者在通话中诱导受害者**从非官方应用商店安装移动应用**、交出网银登录凭据或通过钓鱼网页提交银行卡号与一次性验证码（`OTP`）/数字令牌（`Digital Token`）；此外，非法收购与盗用 `Singpass` / `Myinfo` 凭据亦被用于批量违规开立金融账户（GovTech 2025 年即协助终止超 `4,600` 个利用 `Myinfo` 欺诈开立的金融账户）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过电话指令受害者转账资金、泄露网银登录详情、从非官方应用商店安装移动应用或将通话转接至所谓“警方”（对应 SPF 警示中总结的电话诈骗四类典型指令：`transfer money` / `disclose banking log-in details` / `install mobile apps from unofficial app stores` / `transfer your call to the Police`）。
> * 攻击者诱导受害者新设加密货币账户并用银行法币注资购币，随后将加密货币转入诈骗方控制的加密账户；部分案件还以“代为投资”为名索要加密账户登录凭据与助记词（`"shared their cryptocurrency account login credentials and seed phrase with scammers for the purpose of 'investing'"`）。

#### 阶段 4：钱包盗刷、虚拟资产转移与百万级全链条收割对抗

* **行为序列与强迫交互**：
  1. 在银行卡钓鱼场景（2025 年仅社交广告钓鱼就达 `2,670` 起、损失 `S$460 万`）中，攻击者获取受害者卡密及 `OTP`/数字令牌后，立即通过三种方式实施盗刷：
     * 将被盗银行卡绑定至攻击者控制的 `Apple Pay`、`Google Pay`、`Samsung Pay` 移动钱包，用于线下实体店 `NFC` 盗刷以及线上电商与加密平台消费；
     * 直接使用卡号与安全码进行线上消费；
     * 绑定至 `Grab`、`YouTrip`、`Revolut` 等支付与电子钱包进行未授权充值与消费。
  2. 在高额 GOIS 与投资骗局中，一旦受害者因无法提现、被索要不断加码的“手续费”或“税款”（`"fees"` / `"taxes"`）、或收到银行与 SPF 反诈指挥处（ASCom）发送的 `Project A.S.T.R.O.` 预警短信才意识到受骗时，巨额资金往往已通过钱骡账户或加密链上混淆转走（2025 年全年仅加密资产流失即达 `S$1.822 亿`，其中 `Tether` 约 `9,081.9 万`枚/约 `S$1.177 亿`）。
  3. 执法端侧反制统计显示，2025 年 ASCom 通过冻结超 `15,000` 个银行账户与链上追踪累计追回 `S$1.405 亿`（法币超 `S$1.177 亿`、加密货币超 `S$2,280 万`），并通过预警短信与社区干预避免潜在损失至少 `S$3.48 亿`，同时全网调查超 `7,000` 名钱骡与诈骗嫌疑人（已起诉超 `940` 人）。
* **真实诱骗原话 / 界面文案**：

> **【提现阻断加码话术关键词（英文原文直译）】**
> * `"fees"` / `"taxes"`（“手续费” / “税款”——受害者在空壳投资平台尝试提现时被要求不断追加支付的虚假名目）

![阶段 4 实景（报告原图）：SPF 2025 年报“十大重点关注诈骗类型”官方统计图（GOIS 以 3,363 起、2.429 亿新元损失及 72,229 新元案均损失居损失榜第二）](../assets/report_screenshots/p3_ff/www-police-gov-sg-9bfca3e0c8_994cbe3c.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Singapore Police Force: Scams & Cybercrime Brief 2025](https://www.police.gov.sg/media-hub/police-life/2026/02/scams-and-cybercrime-fell-by-almost-a-quarter-in-2025)
  * [SPF: Annual Scam and Cybercrime Brief 2025 (PDF)](https://www.police.gov.sg/docs/spf/SPF/Advisories/Scams/Annual-Scam-and-Cybercrime-Brief-2025.pdf)
