# [事件] 连单刷单返利 Task Scam 集群与复合式变体案（Boxer / Celadonsoft / Picked Well / 万丽会 / Whale）

* **攻击类型**：金融欺诈（连单刷单返利 / Task Scam 预付费诈骗，叠加招聘兼职、酒店/应用刷量、网络约炮、0 元加盟创业、网约车线下送现与高仿账号接管等复合变体）
* **活跃时间与地区**：2023 年 9 月–2026 年 · 全球及中国大陆（覆盖美国、英国、澳大利亚、新加坡及欧洲/亚太共 18 个以上国家或地区，中国青海、福建、浙江、江苏等地均有典型通报） · 核心定量指标：美国 FTC 统计 2023 年求职类诈骗损失超 5 亿美元（较 2022 年 2 亿美元翻倍有余）；Malwarebytes 观测 Task Scam 同比激增 400%；Netcraft 追踪“Boxer”集群单集群涉案加密货币入账超 100 万美元（含单一 ETH/USDC 地址约 94.8 万美元 USDC 与 30 万美元 ETH、BTC 地址 11.4 万美元、TRC-20 3,000 美元，及关联配置中另有 20 万+ 美元 TRC-20、6.4 万美元 BTC、24 万美元 ERC-20），Pick Well 仿冒集群发现 36 个站点覆盖 18 国（美国受攻击流量为英国 95 倍、澳大利亚 170 倍，另一招聘仿冒团伙针对美国 63,000 人）；中国警察网通报刷单诈骗约占各类电诈警情总数的三成，厦门市反诈骗中心统计兼职刷信誉类诈骗占各类诈骗总量的 19.63%；典型国内受害人单案损失从 24,643 元（Whale App，21 次转账）、26 万元（青海“约炮+刷单”网约车送现案）至 60 余万元（“万丽会”App 案）不等
* **涉事软件与样本**：
  * **国内涉诈 App 与平台变体**：“万丽会”交友/刷单 App、“Whale”电商加盟刷单 App、各类评论区二维码侧载“约炮/抢单/刷单”App（引流经微信、QQ 附近的人、短信链接、探探、陌陌、Soul、抖音及涉黄网页/视频）
  * **国际“Boxer”多品牌模板化集群**（Alibaba Cloud 旗下 Dominet 注册商，注册人伪称美国达拉斯“Boxer”；CNAME 指向 `s5d2cm8u[.]xmocloud[.]com`，解析至香港 Dimension Network & Communication Limited 名下 AS59371 三个 IP；配置 API 接口 `api[.]hongchengdiany[.]com/font/config`）：
    * 仿冒品牌与钓鱼域名：`DeltaAirlineiVIP[.]com`（Delta Air Lines，2025-06-07 注册）、`amctheatreilu[.]com`（AMC Theatres）、`all-accorli[.]com`（Accor Hotels）、`amblinil[.]com`（Amblin）、`fp40[.]com`（DJI）、`universalstudioworksite[.]com`（NBC Universal）、`epicrecorlvip[.]com`（Epic Records），配置中亦见 Disney-Pixar、Alpha、OUTLAND, INC.、NIFTYKIT, INC.、Burst Digital、Branch、In Digital Marketing Ltd.、Adamapp、leanplum、layer3、Comscore, Inc. 等版权标识
    * 涉案收款加密钱包：TRC-20 `TNuXZuENK3M4HBfE8YkLXGdx4EVNfJfx3J`、`TBn3xVCYHmX7jiuUCjioyVJWpfqNtPFBM1`；ERC-20 / USDC `0xD53529E83e12BE7677524210F9fb7E5fc6B3a425`、`0x072a61272163560F73FCda94Ce663E34C0c0A9bf`；BTC `bc1q2v00m4ws7lt3w2xqldt9ycdhmkgms4r2nfj56y`、`3BjKpKfEnUwx7Hh3sVmGUrqfcEMQ9wvVsM`、`3EEqQ6DHD28AMcsnxxZ7CBncurTQmfKDQV`
  * **国际“Celadonsoft / Softserv”集群**（Gname 注册 + Cloudflare 托管，2024 年 5 月–11 月活跃）：`celadonsoftapp[.]vip`（`/login`、`/register`、`/index`、`/vip`、`/my_info`、`/start`）、`celadonsoftapp[.]cc`、`.icu`、`.org`、`.top`，`celadonsoft[.]cc`、`.top`，`softserv[.]top`、`softserver[.]vip`
  * **国际“Picked Well”多语言地域集群**（2023 年 11 月–2024 年 11 月活跃，36 个站点覆盖 18 国，按国家前缀本地化）：`aupickedwell[.]pro`、`capickedwell[.]pro`/`.site`、`depickedwell[.]online`/`.pro`/`.site`、`espickedwell[.]biz`/`.online`/`.pro`/`.site`、`fipickedwell[.]online`/`.pro`/`.site`、`frpickedwell[.]online`/`.pro`/`.top`、`iepickedwell[.]online`/`.pro`、`inpickedwell[.]pro`、`itpickedwell[.]online`/`.pro`、`jppickedwell[.]online`/`.pro`、`nlpickedwell[.]online`/`.pro`、`nzpickedwell[.]pro`、`plpickedwell[.]online`/`.pro`、`ptpickedwell[.]online`/`.pro`、`sapickedwell[.]online`/`.pro`、`thpickedwell[.]pro`、`ukpickedwell[.]online`/`.pro`、`uspickedwell[.]pro`
  * **关联同源招聘/Booking 钓鱼载体**：仿冒 `Booking.com` 刷单站（Malwarebytes 案例中由 X 账号 `Birdie Steuber` 经 `bit.ly` 短链引流至 WhatsApp “Tina”及 Telegram “Ashley”）；仿冒新加坡政府统计局 Telegram 账号与钓鱼站 `singaporejobvacancy[.]bygo[.]win/fxoxsvs`（窃取身份证号与 Telegram 登录验证码实现账号接管）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道精准引流与“双角色分流 / 邀请码门控”

* **行为序列与强迫交互**：
  1. **国际招聘/任务诱饵路径**：诈骗分子通过 WhatsApp、Telegram、iMessage、RCS、SMS 以及 X 平台私信群发（如向 150 个 X 账号群发 Telegram 邀请，或在 LinkedIn 猎头名义下接触目标）投放高薪远程兼职广告。在 Celadonsoft 与 Booking 案例中，通常拆分为两个角色：第一角色（如“Quinn”或 X 上的“Birdie Steuber”）用“一次性消耗号码”抛饵并筛选目标；目标上钩后移交第二角色（如使用英国 Vodafone 号码冒充 Celadonsoft 的对接人，或 WhatsApp 上的“Tina”）发送详细工作说明与专属注册邀请码。
  2. **网站访问门控与伪造背书**：`celadonsoftapp[.]vip/register` 等站点强制校验专属邀请码，输入任意随机码会被直接拒绝，以此屏蔽安全分析人员自动爬虫；进入站内菜单后，还会挂出伪造的“公司注册证书（certificate of incorporation）”打消受害人疑虑。
  3. **国内复合引流路径**：
     * **0 元创业 / 兼职高薪路径**：在网络广告、短信、QQ/微信群发布“0 元加盟，网店创业”“日赚上千，操作简单”广告，如福建“Whale”App 案中军先生留下联系方式后被拉入“电商咨询接待群”“商家问题处理群”微信群，扫码下载“Whale”App；其他抢单 App 则配套“传销式拉新”，鼓吹推荐好友可得额外分红、提高佣金、抵消刷单次数与加快返款。
     * **色诱约炮复合路径**：在涉黄网页/App、探探/陌陌/Soul/抖音性感视频评论区留下 QQ 号或二维码，或通过微信/QQ“附近的人”及挑逗性短信引流。如李先生点击短信链接下载“万丽会”App，页面随即有多个“美女”打招呼并标价；青海陈先生扫描评论区二维码下载含大量淫秽视频的刷单软件，客服主动询问是否需要约炮，并要求先充值会员才能了解流程。
* **真实诱骗原话 / 界面文案**：

> **【国际任务招聘话术（X / WhatsApp / 钓鱼站点原文）】**
> * `"Hello, I am a third-party agency from the UK, specializing in providing ranking and likes services for Booking+Airbnb hotel applications. The company is now recruiting freelancers worldwide. You only need a mobile phone to easily get it done, and the time and location are flexible. The daily salary is 100-300€, and the monthly salary of formal employees is 3000-10000€. Note (this article is not suitable for students under 22 years old, and African and Indian employees cannot be hired due to remittance issues) For more details please see the WhatsaPP link: [shortened bit.ly URL]"`（直译：“你好，我是一家来自英国的第三方机构，专门为 Booking+Airbnb 酒店应用提供排名和点赞服务。公司现面向全球招募自由职业者。你只需一部手机即可轻松完成，时间和地点灵活。日薪 100-300 欧元，正式员工月薪 3000-10000 欧元。注意：本文不适用于 22 岁以下学生，因汇款问题无法雇佣非洲和印度员工。详情请见 WhatsApp 链接：……”）
> * `"Receive a set of 40 apps data tasks; Profit of 0.5% per application; Activate with a 10 USDT."`（直译：“领取一组 40 个应用数据任务；每个应用利润 0.5%；使用 10 USDT 激活。”）
> * `"Our role in this work is program optimizer"`（直译：“我们在这项工作中的角色是程序优化师。”）
>
> **【国内兼职/加盟引流话术】**
> * 「0元加盟，网店创业」
> * 「日赚上千，操作简单，时间不限」
> * 「无须垫付，一单现结」
> * 「足不出户，日入几百」 / 「轻轻松松赚钱」

#### 阶段 2：新手体验金、认证试水与小额返利正反馈

* **行为序列与强迫交互**：
  1. **模拟高额余额与傻瓜式点击**：在 Celadonsoft 案例中，注册登录后平台立即在账户模拟入账 10 USDT（或为培训账号配置超 1,000 USDT 余额）；受害人在 `/start` 页面只需不断点击“Start task”与“Submit”按钮（或假扮旅行社代理提交机票订单，如花费 35.83 美元预订飞往罗得岛的 TUI 航班即可获 0.71 USDT 佣金）。
  2. **国内初期垫资与秒到账甜头**：
     * 在“Whale”App 案中，军先生按“指导客服”要求开设虚拟网店，购买所谓“商品”上架并将付款截图发给客服，初期几笔在 App 内提现均成功到账，由此建立高度信任。
     * 在“万丽会”案中，李先生选择“美女”及 98 元套餐转账后，客服要求先刷 4 单任务才可联系对方并提现，诱导其先后充值 198 元、512 元；在青海陈先生案中，客服声称需依次完成“车费认证、酒店认证、保密认证”三次认证，三次认证后平台均顺利给予可观返利；“约炮群”内更有“色托”冒充顾客分享约炮与赚钱心得制造从众效应。
  3. **VIP 分级质押诱导**：在“Boxer”与 Celadonsoft 平台，要正式接单赚佣金必须先通过加密货币充值激活 VIP 等级，最低门槛 10–100 USDT，最高 VIP 档位要求充值高达 10,000 至 50,000 USDT。
* **真实诱骗原话 / 界面文案**：

> **【任务重置与充值诱导原文】**
> * `"I forgot to tell you, it takes 100usdt to complete a new round of 40/40 orders to reset 40 new orders. Because 100usdt is to optimize the hotel 100usd reservation fee. Once you complete the 40/40 order task you can withdraw all funds. This is to help the hotel increase the number of real bookings and exposure to earn commission income. The commission income per order is 0.5 per cent. 100usdt will probably get 40-60usdt after completing the 40/40 order task."`（直译：“我忘了告诉你，完成新一轮 40/40 订单并重置 40 个新订单需要 100 USDT。因为这 100 USDT 是用于优化酒店 100 美元的预订费用。一旦你完成 40/40 订单任务，就可以提取全部资金。这是为了帮助酒店增加真实预订量和曝光度以赚取佣金收入。每单佣金为 0.5%，完成 40/40 订单任务后 100 USDT 大约能赚取 40-60 USDT。”）
> * `"Please contact customer service to recharge and refresh the task"`（直译：“请联系客服充值并刷新任务。”）
>
> **【原文转述话术】**
> * 青海“约炮+刷单”案中，平台客服询问陈先生是否需要约炮，要求其先充值会员才可了解流程，随后称需完成“车费认证、酒店认证、保密认证”三次认证才可解锁资格并获返利；“Whale”App 案中，客服称只要按要求购买“商品”上架并发截图即可获得报酬。

#### 阶段 3：末段“幸运连单”负余额锁死与“操作失误/风控”连环卡单

* **行为序列与强迫交互**：
  1. **游戏化末段卡单与负余额陷阱**：一套标准任务通常设定为 40 单（40/40），当受害人推进至第 38/40 步等临近提现节点时，系统或弹窗触发所谓的“4% 幸运大单 / 合并任务（4% lucky order / merge task）”，订单金额远超当前账户余额，导致界面显示“Pending Amount”为负数并锁死本金与佣金，系统随即弹出提示要求充值补齐余额才能继续完成第 40 单并提现。
  2. **国内“连单/补单/卡单”规则突变**：一旦受害人投入大额资金（如“万丽会”案充值至 3,888 元，“Whale”案连续多日购货上架，青海案完成第三次保密认证后），原本“做一单返一单”规则被突然打破。客服以“票数输入错误”“银行卡号输错”“信誉分不足”“系统风控”“卡单”“操作失误需要连做三单才能解冻账号”“任务失败给商家、队友造成损失”等借口拒绝提现，要求必须“完成更多订单”“充值同等金额激活账户”或缴纳“违约金、保证金”。
  3. **信用分硬性提现锁**：由“Boxer”集群后端配置可见，系统参数直接预设提现信用分门槛 `"creditWithdraw": "90"`，即便受害人完成全部订单，后台亦可随时修改数据或扣减信用分阻止提现，甚至诱导受害人办理网贷继续垫资。
* **真实诱骗原话 / 界面文案**：

> **【卡单拒付、归咎失误与连环补单话术】**
> * 「卡单」 / 「账号冻结」 / 「系统故障」
> * 「操作失误需要连做三单才能解冻账号」
> * 「任务失败给商家、队友造成损失」
>
> **【原文转述话术】**
> * 青海案中，对方在第三次保密认证后以“票数输入错误、银行卡号输错、信誉分不足、系统风控”为由要求陈先生继续刷单才可提现；“万丽会”案中，对方称核实发现李先生此前操作有误，若想提现 10,888 元须先补做三单；“Whale”App 案中，客服告知军先生“需要完成更多的订单才可提现”。

#### 阶段 4：资金收割、网约车线下送现与关站失联

* **行为序列与强迫交互**：
  1. **加密货币多链直收**：国际团伙在前端配置中内置 TRC-20（USDT）、ERC-20（ETH/USDC）、BTC 等多个充值通道及固定兑换汇率，Victim 充值后资金直接进入团伙控制钱包归集（如 `0xD53529E8...` 单钱包即汇入约 94.8 万美元 USDC 与 30 万美元 ETH）。
  2. **规避银行风控的线下“网约车送现”收割**：在青海陈先生案等近期国内变种中，当受害人账户被拦截或大额转账受限时，诈骗分子以“现金通道解除风控”“账号流水异常”“提现超过最大限制”为由，指令受害人从银行提取大额现金并打包，通过网约车运送至指定地点由“车手”取走（陈先生累计损失高达 26 万元；“万丽会”案李先生陆续转账 60 余万元至没钱才醒悟；“Whale”案军先生 21 次转账合计 24,643 元）。
  3. **账号接管衍生变种（Singapore Gov 仿冒案）**：部分同类招聘钓鱼集群不直接索要资金，而是通过虚假政府统计局 Telegram 群组引流至 `singaporejobvacancy[.]bygo[.]win/fxoxsvs`，在提交简历环节收集受害人身份证号与手机号，并骗取受害人收到的 Telegram 登录验证码，完成账号接管后继续向受害人联系人或群组群发诈骗消息或实施勒索。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 青海案中，诈骗分子最后以“进行现金通道解除风控、账号流水异常、提现超过最大限制”为由，让陈先生多次将现金打包通过网约车送达至指定地点。

---

### 真实样本静态逆向与代码对抗特征

* **“Boxer”集群前端动态配置接口逆向（`api[.]hongchengdiany[.]com/font/config`）**：
  * `DeltaAirlineiVIP[.]com` 等多品牌站点共用同一后端模板接口，通过 JSON 动态下发品牌 Logo、版权归属、新手体验金（`registerMoney`）、任务佣金比例（`oneCommission`–`fiveCommission`）、提现最低信用分限制（`creditWithdraw: "90"`）以及五条加密货币充值地址与汇率：

```json
{
  "msg": "操作成功",
  "code": 200,
  "data": {
    "registerMoney": "10",
    "conveyTime": "00:00:00,23:59:00",
    "depositTime": "00:00:00,23:59:59",
    "rechargeTime": "10:00:00,23:00:00",
    "conveyPrice": "25,65",
    "conveyLoadingTime": "0",
    "copyright": "© 2025 Delta Air Lines, Inc.",
    "conveyStatus": "0",
    "dateArea": "America/New_York",
    "oneCommission": "0.2",
    "twoCommission": "0",
    "threeCommission": "0",
    "fourCommission": "0.0001",
    "fiveCommission": "0.0001",
    "loginLogo": "/profile/upload/2025/05/23/Delta_logo.svg_20250523004508A028.png",
    "topLogo": "/profile/upload/2025/05/23/Delta_logo.svg_20250523004511A029.png",
    "loginWindow": "0",
    "loginWindowStatus": "1",
    "currencyUnit": "USDT",
    "creditWithdraw": "90",
    "rechargeOneAddress": "TNuXZuENK3M4HBfE8YkLXGdx4EVNfJfx3J",
    "rechargeOneStatus": "0",
    "rechargeTwoAddress": "0xD53529E83e12BE7677524210F9fb7E5fc6B3a425",
    "rechargeTwoStatus": "0",
    "rechargeThreeAddress": "bc1q2v00m4ws7lt3w2xqldt9ycdhmkgms4r2nfj56y",
    "rechargeThreeStatus": "0",
    "rechargeFourAddress": "0xD53529E83e12BE7677524210F9fb7E5fc6B3a425",
    "rechargeFourStatus": "0",
    "rechargeFiveAddress": "3BjKpKfEnUwx7Hh3sVmGUrqfcEMQ9wvVsM",
    "rechargeFiveStatus": "1",
    "rechargeOneExchangeRate": "1",
    "rechargeTwoExchangeRate": "2481",
    "rechargeThreeExchangeRate": "103991",
    "rechargeFourExchangeRate": "1",
    "rechargeFiveExchangeRate": "58078",
    "rechargeOneName": "TRC20",
    "rechargeTwoName": "ERC20",
    "rechargeThreeName": "BTC",
    "rechargeFourName": "USDC",
    "rechargeFiveName": "BTC"
  }
}
```

* **多品牌模板复用与基础设施指纹特征**：
  * **同源套壳残留**：在 `celadonsoftapp[.]vip` 站点页面源码与截图中残留另一目标品牌“softserv”字样，证实团伙采用“一套前端资产+多域名多品牌换皮”机制；“Boxer”集群通过替换 `/font/config` 中 `copyright` 字段（如 `"© Accor2024"`、`"© 1986-2025 Disney-Pixar"`、`"© 2025 Universal Studios"` 等 15+ 份配置）实现快速批量克隆。
  * **反分析邀请码鉴权墙**：Celadonsoft 集群在 `/login` 与 `/register` 页面部署邀请码校验逻辑，拒绝未获人工对接的任意注册请求，规避自动化安全扫描器探测站内任务与充值逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Netcraft: Boxing Clever $1M Task Scam Cluster (2025-08-26)](https://www.netcraft.com/blog/boxing-clever-the-million-dollar-task-scam-cluster)
  * [Netcraft: Recruitment Task Scam Apps (2025-05-06)](https://www.netcraft.com/blog/diving-into-the-talent-pool-threat-actors-target-job-seekers-with-complex-recruitment-scams)
  * [Malwarebytes: Inside a Task Scam App (2025-03)](https://www.malwarebytes.com/blog/news/2025/03/i-spoke-to-a-task-scammer-heres-how-it-went)
  * [澎湃新闻/西海公安：警惕约炮+刷单复合式诈骗 (2024-11-18)](https://www.thepaper.cn/newsDetail_forward_29386070)
  * [凤凰网/中国消费者报：Whale App 0元加盟刷单骗局 (2024-06-26)](https://news.ifeng.com/c/8ajHZgtChKr)
  * [中国警察网：刷单 App U泉案例](https://special.cpd.com.cn/2023/qmfz/yjjm/923/t_1104790.html)
