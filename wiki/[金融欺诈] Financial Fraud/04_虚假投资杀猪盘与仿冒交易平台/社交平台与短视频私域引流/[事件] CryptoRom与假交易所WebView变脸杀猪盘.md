# [事件] CryptoRom与假交易所WebView变脸杀猪盘

* **攻击类型**：金融欺诈（CryptoRom 浪漫交友型虚假投资理财 / 杀猪盘 + 官方应用商店马甲包 WebView 远程变脸 + 篡改版 MetaTrader 4 + 杀猪盘即服务 PBaaS 生态）
* **活跃时间与地区**：2020 年起持续演化，核心多波次实证跨度 2023-02 至 2026-04（Sophos 2023-02/2023-08 披露过审马甲包与 LLM 话术；福建警方 2023-12 通报；Group-IB 2024-05 至 2024-10 追踪 `UniShadowTrade`；Infoblox 2025-01 联邦起诉案至 2026-01 披露 `UWORK`；湖南警方 2026-04 通报） · 全球多地（北美、欧洲含瑞士与英国、亚太、中东与非洲、东南亚电诈园区及中国境内） · 披露定量损失与规模：`MBM_BitScan` 单名受害者损失约 $4,000 USD；柬埔寨 TradingView 仿冒团伙关联钱包 1 个月内收款约 $500,000 USD；`UWORK` CRM 平台被美国加州中区检方起诉的案件（*United States of America v. Zeyue Jia*, Case No. 2:25-mj-00355）涉案诈骗金额超 $13,000,000 USD（$13M，按基础套件约 $2,500 估算 ROI 约 70,000%），`uworkcrm[.]com` 关联数百个杀猪盘站点；福建「华沙数字资产」案受害人郑女士被骗 28 万余元人民币；湖南「高盛交易所」案受害人于某被骗 60 万元人民币。
* **涉事软件与样本**：
  * **Apple App Store / Google Play 过审变脸马甲包（Sophos 2023）**：
    * `Ace Pro`（应用 ID `com.QRCheck.APP` · App Store ID `1642848412` · IPA 哈希 `c336394b1600fc713ce65017ebf69d59e352c8d9`（原文注为 `c336394b1600fc713ce65017ebf69d59e352c8d9how`）· 商店伪装为斯洛伐克语描述的 QR 扫码工具、隐私政策署名 `"Cynthia St-Pierre"` 称 `"QR Check app"` · 远端请求 `rest[.]apizza[.]net` 后跳转 `acedealex[.]xyz/wap`）
    * `MBM_BitScan`（同时上架 App Store 与 Google Play，Android 版采用不同开发者与名称 · 请求 AWS C2 返回 `flyerbit8[.]com` 仿冒日本 bitFlyer）
    * `AIGPA X G-M`（伪装为 `"warm tips"` 应用）、`BerryX`（伪装阅读类应用，复用早前被封域名）、`BoneGlobal` / `Bone Global`（伪装 `"health helper"`）、`Momclub`、`Metaverse Ranch`、`CMUS`（同一开发者账号发布，商店简介套用同一模板）
  * **篡改版 MetaTrader 4 与假银行/TradingView 载体（Sophos Fool's Gold 2023）**：
    * 仿冒日本金融机构的虚假银行站点（`mebukifx[.]com` 及托管于香港 Shenzhen Balian Network Technology Co. 的 5 个同源换牌站点）、篡改版 `MetaTrader 4`（Windows `.EXE`、Android `.APK` 及通过企业 MDM 描述文件连接中国境内服务器安装的 iOS 版本，保留俄方开发者合法签名但篡改后端服务器配置指向诈骗经纪商）、仿冒 TradingView 的 Android APK 与 iOS WebClip。
  * **`UniShadowTrade` 跨平台家族（Group-IB 2024）**：
    * 基于 `UniApp`（Vue.js）构建，Android 包名包括 `com.finans.trader`、`com.finans.insights`、`com.ubsarov.ubsarovfx`（关联 UOBE FX / Ubsarov FX6）；iOS 端在 App Store 伪装为代数公式与 3D 体积计算器，下架后改走钓鱼站分发 `.plist` 与企业开发者配置侧载。
    * C2 与业务域名：`api.fxbrokers[.]cc`、`gold-blockhain[.]cc`、`a.gold-blockchain[.]cc/app/home/getH5`、`www.upstoxcalculator[.]com`、`www.yupstocks[.]com/h5/#/login`、配置托管载体 `TermsFeed`。
    * 文件 SHA-1 哈希：`e74392a807f0ad180c6a80aafd198b7ef4ad0581`、`0e2f85f1c7705e795ed9c2491ce628fac411fcfc`、`0179e333287fe6d87a76f4b4d90602f54e833379`、`cfae03202181664723a2133fda7e74079b0e5f0e`、`34f93e7e4d74852c647978e3195a1de79eaba3ff`、`8b2fdbc0050b9840c404a49373d802586acc82ea`。
    * 应用内可动态伪装的仿冒金融品牌清单（部分）：`FINANS INSIGHTS`、`AUR PRO`、`GOFX`、`SBITRADEFX`、`Hota Coinbase`、`Hota Crypto`、`ZurichFX Limited`、`Sky Exchange`、`COMEX MARKET`、`Ctrl FX` 等。
  * **PBaaS 灰产供应链与国内高发假交易 App（Infoblox 2026 & 公安机关通报）**：
    * 上游供应方 `Penguin Account Store`（天盟 / 海外联盟 / 企鹅号商，售卖社工库、人设套图、Tinder/WhatsApp 成品号 `$0.10` 起、SCRM AI、匿名 SIM 卡、及关联博创担保的 `BCD Pay` P2P 洗钱通道）；CRM 与建站套件 `UWORK`（`uworkcrm[.]com`，支撑 `lion-forex[.]com` / Lion Brokers 等虚假交易站及暗语解锁假新闻 App）；国内涉案载体 `多小聊` App、`华沙数字资产` App、`高盛交易所` App。
  * **高危权限与系统机制滥用**：iOS 企业级移动设备管理（MDM / `.mobileprovision` 配置描述文件，可赋予开发者地理定位、远程擦除及流量拦截权限）、Apple TestFlight 测试分发、iOS WebClip 主屏幕快捷方式、相册读取权限（用于 KYC 身份证件/护照与银行卡上传）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工库画像、社交平台引流与 AI 辅助长期养熟

* **行为序列与强迫交互**：
  1. **海外浪漫交友引流（Sophos 2023-02 / 2023-08）**：作案团伙通过 `Penguin Account Store` 等上游购买盗取的 Tinder/WhatsApp 成品号与“人设套图”（包含豪车、美食、沙滩与年轻女性生活照），分别在 Facebook Dating（瑞士受害者案）、Tinder（$4,000 受害者案）或语言交换应用 Tandem（2023-08 案）主动搭讪目标，并将对话转移至 WhatsApp、Telegram 或 LINE。瑞士案中，假账号甚至在 Facebook 主页持续转发 BBC News（如女王葬礼）与瑞士当地打卡动态强化真实感，随后以“叔叔在金融分析机构工作”为由切入加密交易。2023-08 案中，底层话务员（Keyboarder）直接调用 ChatGPT 等大语言模型润色回复，因误复制系统免责文本而暴露 AI 痕跡。
  2. **假黄金盘精准试探（Sophos Fool's Gold 2023-02）**：香港团伙先以 Twitter 账号 `"Alice"`（随后改名为 `"Chen Zimo"`）私信搭讪，在得知目标为安全研究员后先反问是否为警察，随即迅速转移至 Telegram（使用英国 VoIP 虚拟号），声称由曾在高盛任职的虚构“叔叔 Martin Richard”（使用美国 Peerless Network VoIP 号）传授伦敦现货黄金短线内幕，并引导搜索通过 SEO 与虚假外汇评测刷榜排在正牌日本银行官网之前的钓鱼网站。
  3. **国内投资群洗脑引流（福建/湖南警方 2023-12 / 2026-04）**：
     * **福建郑女士案**：郑女士在微博看到炒股推荐广告后私信对方，被推荐下载小众聊天软件 `多小聊` App 进入股票交流群；群内“老师”频繁授课，客服以“取消庄股参与资格”强制群友听课，“老师”与“水军”私聊洗脑称股市行情不好、申购数字货币才能赚大钱。
     * **湖南于某案**：于某在交友网站结识好友并添加 QQ 被拉入“投资交流群”，群内“管理员”每日发布盈利截图与“群友”赚钱经历营造狂热氛围。
* **真实诱骗原话 / 界面文案**：

> **【AI 辅助聊天误贴穿帮原话（Sophos 2023-08 WhatsApp 截图）】**
> * `"Thank you very much for your kind words! As a language model of 'me' I don't have feelings or emotions like humans do."`（非常感谢你的美言！作为一个“我”的语言模型，我没有像人类一样的感情或情绪。）
>
> **【Twitter 私信试探与反问（Sophos Fool's Gold）】**
> * `"Hallo"`（你好）
> * `"So you're a cop?"`（所以你是警察吗？）
>
> **【国内涉诈交流群核心话术（福建/湖南警方通报）】**
> * 「低风险，高收益」「专家指导，稳赚不赔」「赚大钱，实现一夜暴富」
> * 客服强迫参会话术：以「取消庄股参与资格」强制群友参加“老师”授课“学习”
> * 湖南高盛交易所推销话术：宣称平台拥有「特殊资源」，回报率远超普通理财产品且「稳赚不赔」

![阶段 1 实景（报告原图）：CryptoRom 诈骗团伙向目标发送的“女性富裕生活”人设套图合集](../../../assets/report_screenshots/p3_ff/www-sophos-com-5fa44456f9_5f1acb42.png)

#### 阶段 2：商店过审热切换、暗语解锁与企业证书/TestFlight 侧载

* **行为序列与强迫交互**：
  1. **官方应用商店马甲包热切换（Sophos 2023 / Group-IB 2024）**：团伙向 Apple App Store 与 Google Play 提交表面无害的工具应用以规避审核——例如 `Ace Pro` 伪装为 QR 扫码、`MBM_BitScan` 伪装为行情追踪、`AIGPA X G-M` 伪装为温馨提示、`BerryX` 伪装为阅读应用、`BoneGlobal` 伪装为健康助手、`SB-INT`（`UniShadowTrade`）iOS 版伪装为代数公式与 3D 体积计算器、Android 版伪装为财经新闻资讯。应用在过审后通过远端接口（`rest[.]apizza[.]net`、AWS JSON、`TermsFeed` 页面末尾 `##` 配置串）或越过预设时间锁（`2024-07-22 00:00:00`）后，直接将全屏 WebView 切换为虚假交易所或股票交易终端。
  2. **暗语密码解锁与 WebClip（Infoblox 2026）**：部分 `UWORK` 分发的新闻马甲包在商店内仅显示正常新闻列表，受害者必须在应用搜索框中输入诈骗人员指定的特定暗语密码后，界面才会解锁进入隐藏的虚假交易面板；另有一类变体直接诱导用户将欺诈网页固定到手机主屏幕充当“原生应用”。
  3. **借口制裁与企业签名/MDM 强迫侧载（Sophos Fool's Gold / Group-IB 2024）**：当涉诈应用从官方商店下架或需安装篡改版 `MetaTrader 4` 时，团伙向受害者发送钓鱼下载页。对于 iOS 用户，下载触发 `.plist` / `.mobileprovision` 安装弹窗后无法直接打开，诈骗人员发送带红圈标注的步骤截图手把手指导用户前往系统设置“手动信任企业级开发者描述文件”或接入中国境内 MDM 服务器，并谎称无法从 App Store 下载是受“美国制裁”所致；随后指导用户在修改过的 MetaTrader 4 中手动搜索并接入仿冒金融机构名称的恶意后端服务器。
* **真实诱骗原话 / 界面文案**：

> **【解释为何绕过官方商店侧载原话（Sophos Fool's Gold）】**
> * `"US sanctions"`（美国制裁）
>
> **【商店伪装页面隐私政策与简介原话（Sophos Ace Pro）】**
> * `"Cynthia St-Pierre built the QR Check app as a Free app. This SERVICE is provided by Cynthia St-Pierre at no cost and is intended for use as-is."`（Cynthia St-Pierre 将 QR Check 构建为一款免费应用，按原样免费提供服务。）

#### 阶段 3：强制邀请码 KYC、划转入金与小额出金养猪

* **行为序列与强迫交互**：
  1. **强制邀请码与敏感证件采集**：`UniShadowTrade`、`UWORK` 及假银行站 `mebukifx[.]com` 均要求受害者凭专属“邀请码”注册，随后以合规名义要求上传身份证或护照正反面照片、银行卡号及职业信息等高敏 KYC 资料（实质为二次盗用身份信息）。
  2. **引导合法平台买币入金与小额放行**：诈骗人员指导受害者先在 Binance 等正规交易所法币购入 USDT，再划转至假平台指定钱包（或在 `UWORK` 体系下由“一级代理”跟进；一旦单笔充值超过设定阈值，系统自动报警并将资金划走至一级代理无权访问的管理员总账户）。初期提供 `$100,000` 模拟盘演练并给出“内幕行情况”指令，待实盘投入小额本金后通过后台操控 K 线显示快速盈利，并**故意放行首笔小额提现**以彻底打消疑虑，诱使受害者不断追加大额资金（如福建郑女士在“华沙数字资产”App 账户显示盈利超 600 万元，湖南于某在“高盛交易所”累计转入 60 万元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体客服对话逐字原话（主要通过内置实时行情图、交易教学截图与后台虚构的账面盈利数据实施诱导）。

#### 阶段 4：提现锁死、强索外部税费与连环恐吓追缴

* **行为序列与强迫交互**：
  1. **账户锁死与拒绝内扣税费**：当受害者申请大额提现时，系统将账户置为临时锁定状态，内置客服拒绝从账面巨额“余额”中直接扣除费用，强制要求受害者从外部自有钱包额外充值账户余额 **20%**（`20% fee` / `20 percent tax`）或 **15%**（福建“华沙数字资产”案）的所谓“税费/解冻金”以解锁出金；诈骗人设还会假意承诺“自己帮忙代垫一半税费”，催促受害者自筹另一半。
  2. **缴税后连环套娃恐吓**：在 Sophos 2023-08 追踪的进阶案例中，受害者咬牙缴清 20% 税费后仍无法提现，平台与诈骗人员随即改口称其账户存在“不安全操作（`insecure behavior`）”或遭黑客入侵、资金已被卡在区块中（`stuck in the block`），要求再缴纳 **20% 保证金（`20 percent deposit`）** 完成身份与通道校验，直至榨干受害者全部积蓄及借贷能力。
  3. **踢群拉黑彻底失联**：在湖南“高盛交易所”案中，于某转入 60 万元发现无法提现后联系管理员，对方先以“操作失误”“需补缴税费”推诿拖延，随后直接将受害人踢出群聊并拉黑全部联系方式。
* **真实诱骗原话 / 界面文案**：

> **【假交易所客服强索 20% 税费解锁原话（Sophos 2023-02 Figure 3）】**
> * `"Hello, dear [redacted] user, your ID card information has been verified. You also need your own account wallet to deposit USDT with 20% of the account balance (deposit [redacted] USDT). The system will be suitable for all your account information. After the completion, the manual customer service will handle the temporary account lock release for you"`（您好，尊敬的用户，您的身份证信息已通过核验。您还需要使用自己的账户钱包充值账户余额 20% 的 USDT。系统将适配您的全部账户信息，完成后人工客服将为您解除账户临时锁定。）
>
> **【缴税后二次恐吓加码索要 20% 保证金原话（Sophos 2023-08）】**
> * 指控账户存在 `"insecure behavior"`（不安全行为），谎称资金已被黑客攻击并 `"stuck in the block"`（卡在区块中），要求再充值 `"20 percent deposit"`（20% 保证金）以验证身份。
>
> **【原文转述话术（国内案件提现锁死借口）】**
> * 福建「华沙数字资产」客服称提现需要交纳「15%税收」，否则账户会被冻结；湖南「高盛交易所」管理员以「操作失误」「需补缴税费」等理由拒绝出金并踢群拉黑。

![阶段 4 实景（报告原图）：CryptoRom 假交易所客服窗要求充值账户余额 20% USDT 解锁提现原界面](../../../assets/report_screenshots/p3_ff/www-sophos-com-5fa44456f9_bea36ed7.png)

---

### 真实样本静态逆向与代码对抗特征

* **过审后远程配置热切换（CryptoRom & `UniShadowTrade`）**：
  * `Ace Pro`（`com.QRCheck.APP`）在包内打包大量合法 QR 校验库与 iOS 标准代码以通过审核，运行时请求 `rest[.]apizza[.]net` 下发跳转指向 `acedealex[.]xyz/wap` 的全屏 WebView；`MBM_BitScan` Android 端通过 `getUrl` 方法向 AWS 实例请求 JSON 数据，动态下发仿冒 bitFlyer 的 `flyerbit8[.]com` 入口。
  * `UniShadowTrade` 基于 `UniApp`（Vue.js）单码跨端开发：iOS 版会先检测设备型号与当前系统时间，若早于 **`2024-07-22 00:00:00`** 则仅展示数学公式与 3D 图形计算器假界面；过时间锁后解析托管页（如 TermsFeed）HTML 末尾以 `##` 包裹的逗号分隔字典并存入本地存储——其中索引 `0` 控制在应用内 WebView（`1`）或系统浏览器（`2`）打开、`1` 为欺诈 H5 地址、`2–5` 控制状态栏深浅样式、状态栏重叠与刘海屏安全区忽略以实现全屏原生伪装、`6` 配置 `line[.]me` / `t[.]me` 导流客服。WebView 内通信走 WebSocket，浏览器访问则走 HTTPS。
* **合法应用元数据篡改（`Fool's Gold` 篡改版 MetaTrader 4）**：攻击者未重编译破坏主程序官方签名（保留俄方公司有效证书），而是修改客户端内嵌的连接配置文件与经纪商服务器列表，使受害者默认连接至由诈骗团伙控制的香港服务器并接收实时操控的行情流。
* **PBaaS 商业化管控与反制机制（`UWORK`）**：后台面板支持数十种语言模板与地理围栏（IP Geofencing，屏蔽高风险监管国家访问）；设置自动化大额充值阈值路由（超阈值资金自动从一级代理可见账户转移至管理员隔离钱包，防止底层话务员私吞）；官方商店马甲包通过“新闻搜索框输入特定密码”作为触发条件解锁真实诈骗盘。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sophos: Fraudulent CryptoRom Trading Apps (2023-02)](https://www.sophos.com/en-us/blog/fraudulent-cryptorom-trading-apps-sneak-into-apple-and-google-app-stores)
  * [Sophos: Sha zhu pan scam uses AI chat tool (2023-08)](https://www.sophos.com/en-us/blog/sha-zhu-pan-scam-uses-ai-chat-to-target-iphone-and-android-users)
  * [Sophos: Fool's Gold Fake Gold Market Scam](https://www.sophos.com/en-us/blog/fools-gold-dissecting-a-fake-gold-market-pig-butchering-scam)
  * [Group-IB: Unmasking Pig Butchering Apps SB-INT](https://www.group-ib.com/blog/pig-butchering)
  * [Infoblox: Scaling the Fraud Economy UWORK](https://www.infoblox.com/blog/threat-intelligence/scaling-the-fraud-economy-pig-butchering-as-a-service)
  * [福建省公安厅：假冒华沙数字资产App剖析](https://gat.fujian.gov.cn/ztzl/fjjffpzxrx/spjq/202312/t20231220_6362145.htm)
  * [湖南省公安厅：警惕虚假投资理财诈骗（高盛交易所）](https://gat.hunan.gov.cn/gat/ztzl2/qfqz/202604/t20260416_33956050.html)
