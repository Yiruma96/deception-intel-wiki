# [事件] Sui与Aptos生态假空投资格查询前端诱导钱包弹窗打包签名洗劫资产案

* **攻击类型**：金融欺诈 · Web3 虚假空投钓鱼前端与钱包盗币器（Wallet Drainer）恶意签名洗劫
* **活跃时间与地区**：2023–2025 年持续高发 · 全球加密货币用户 · Chainalysis 估算 2024 年全球加密货币诈骗与欺诈（含虚假空投）损失至少达 **99 亿美元（$9.9 billion）**；2023 年商业化盗币套件 **Inferno Drainer** 协助诈骗者通过空投钓鱼累计盗取超 **8,000 万美元（$80 million）**；2024–2025 年针对 **Sui**、**Hamster Kombat**（超 2.5 亿玩家）、**Wall Street Pepe ($WEPE)**、**HEX** 及 **LayerZero** 等项目的假空投活动造成数百万美元损失
* **涉事软件与样本**：
  * **恶意基础设施与工具**：`Inferno Drainer`（“盗币套件即服务 / drainer-as-a-service”，提供预置仿冒空投模板）
  * **被仿冒生态与项目**：**Sui (`SUI`)**（Layer-1 对象中心化数据模型公链，历史情报亦关联 Move 生态 Aptos 打包交易场景）、**Wall Street Pepe (`$WEPE`)**、**HEX**、**Hamster Kombat (`HMSTR`)**、**LayerZero (`ZRO`)**、**Infinite Money Glitch (`$IMG`)**（Solana 仿冒客服私信案例）
  * **已披露钓鱼域名与仿冒账号**：`wstreetpeep[.]live/index1.html`（仿冒 Wall Street Pepe）、`events-hex[.]net`（仿冒 HEX）、X 仿冒客服账号 `Infinite Money Glitch Solana Support`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒仿冒账号、水军刷评与私信引流

* **行为序列与强迫交互**：
  1. 攻击者绕过项目官方公告渠道，利用被盗或高仿的名人账号、项目方 X（原 Twitter）账号以及非官方 Telegram 群组，大规模散布“限时免费空投”“立即领取数千美元代币”等虚假公告。
  2. 为制造真实可信的假象，诈骗帖子下方常伴随大量机器人与水军账号刷屏伪造“已到账”社交背书评论，同时配合带有紧迫性倒计时或语法粗糙的高压催促措辞，迫使受害者未及核验官方渠道即点击钓鱼链接。
  3. 在 Cointelegraph 披露的 X 平台私信诱骗实拍案例中，仿冒项目客服 `"Infinite Money Glitch Solana Support"` 的账号直接私信用户，以“提升客户体验”和“领取额外 45% 空投奖励”为名，诱导对方前往验证钱包。
* **真实诱骗原话 / 界面文案**：

> **【X 平台仿冒客服私信诱骗原文（配图实拍：`Infinite Money Glitch Solana Support`）】**
> * `"Hello mate it’s great to have you at our community. Our conversation is closely monitored to improve customer experience, Have you been able to claim your purchased tokens and validate your wallet to recieve 45% bonus airdrop to reflect into your wallet ?"`（直译：“你好朋友，很高兴你加入我们的社区。我们的对话受到严密监控以改善客户体验，你是否已经成功领取购买的代币并验证钱包，以接收打入你钱包的 45% 额外空投奖励？”）
>
> **【虚假空投紧迫催促与水军背书原话（Cointelegraph 报告披露）】**
> * `"Claim Now Or Lose Out!"`（直译：“立即领取否则作废！”）
> * `"Final Chance For Free Tokens!"`（直译：“免费领取代币的最后机会！”）
> * `"Instantly claim $2,000 in free tokens!"`（直译：“立即免门槛领取价值 2,000 美元的免费代币！”）
> * `"I just got 500 $XYZ!"` / `"Totally legit!"`（直译：“我刚领到 500 枚 $XYZ！” / “完全真实有效！”——机器人账号伪造领奖评论）

![阶段 1 实景（报告原图）：X 平台仿冒项目客服账号私信诱导验证钱包领取 45% 额外空投奖励实拍](../../../assets/report_screenshots/p3_ff/tw-tradingview-com-69edf27d7c_ec5e0739.png)

#### 阶段 2：诱导访问克隆空投前端（资格查询 / 申领入口）

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼链接后进入拼写混淆的克隆网站（如 `wstreetpeep[.]live/index1.html`、`events-hex[.]net`），前端界面通常基于 `Inferno Drainer` 等商业化盗币套件生成，完整复刻目标项目的视觉设计、徽标与交互按钮。
  2. 在 **Sui (`SUI`)** 生态假空投场景中，钓鱼站点主打“空投资格查询（airdrop eligibility check）”功能，谎称仅需连接数字钱包即可免费核验账户可领取的代币份额。
  3. 仿冒站点常伪造“快照日期”、“Certik 安全审计背书”及“预售已售罄、空投领取通道现已开启”等细节以降低受害者戒备，引导点击页面主按钮触发钱包连接。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Wall Street Pepe 钓鱼页（`wstreetpeep[.]live/index1.html`）界面文案】**
> * `"EXCLUSIVE AIRDROP FOR THE #WEPE ARMY!"`（直译：“#WEPE 军团专属空投！”）
> * `"THE $WEPE PRESALE IS NOW SOLD OUT Claim is now live!"` / `"CLAIM NOW"` / `"CLAIM $WEPE"`（直译：“$WEPE 预售现已售罄，领取通道现已开启！” / “立即领取”）
>
> **【仿冒 HEX 钓鱼页（`events-hex[.]net`）界面文案】**
> * `"The HEX Airdrop has officially landed"` / `"Received a HEX reward? Get claiming now!"` / `"CONNECT TO HEX"`（直译：“HEX 空投已正式上线” / “收到 HEX 奖励了吗？立即领取！” / “连接至 HEX”）
> * `"Snapshot taken on 11/28/2023"` / `"The airdrop has been secured by Certik"`（直译：“快照已于 2023 年 11 月 28 日完成” / “本次空投已通过 Certik 安全审计”）
>
> **【原文转述话术（Sui 假空投页面）】**
> * 当用户在诈骗者发布的虚假 Sui 空投网页上查询空投资格时，页面会提示其连接数字钱包（`"When users checked airdrop eligibility on the fraudulent webpage posted by the scammers, they were prompted to link their digital wallets."`）。

![阶段 2 实景（报告原图）：仿冒 Wall Street Pepe 空投钓鱼页面（伪造域名 wstreetpeep.live/index1.html）](../../../assets/report_screenshots/p3_ff/tw-tradingview-com-69edf27d7c_c8e5ae54.png)

![阶段 2 实景（报告原图）：仿冒 HEX 空投钓鱼页面（伪造域名 events-hex.net，虚构快照与 Certik 审计背书）](../../../assets/report_screenshots/p3_ff/tw-tradingview-com-69edf27d7c_8fca50a6.png)

#### 阶段 3：钱包弹窗诱导恶意签名、代币授权与凭据套取

* **行为序列与强迫交互**：
  1. 受害者将端侧钱包连接至虚假前端并点击领取或资格核验后，钓鱼页面随即将请求重定向或注入至恶意智能合约/钱包盗币器（wallet drainer），在端侧钱包弹出交易签名或授权确认框。
  2. 攻击者主要通过以下三类端侧交互陷阱完成权限夺取：
     * **恶意合约/批量转移签名（Sui / HEX / WEPE 等案例）**：诱导用户误以为正在签署“领奖”或“资格核验”交易而点击确认，实际签署了激活盗币器（以及在 Sui 对象中心化模型下直接变更资产对象归属）的恶意合约交易。
     * **代币支出授权陷阱（Token Approval Traps）**：弹窗索取看似无害的代币额度授权（`approval`），一旦批准，攻击者后续无需用户再次交互即可随时转走代币。
     * **索要助记词或预付 Gas 费（变体手法）**：部分假空投以“验证（verify）”钱包资格为名直接索要私钥或助记词，或要求先向指定地址转入 ETH 等加密资产以支付“解锁（unlock）”代币的前置 Gas 费。
* **真实诱骗原话 / 界面文案**：

> **【钱包交互与前置费用诱骗话术（Cointelegraph 报告披露）】**
> * 前端诱导点击 `"claim airdrop"`（直译：“领取空投”）或以 `"verify"`（直译：“验证”）钱包名义索要私钥/助记词，或要求先支付前置 Gas 费以 `"unlock"`（直译：“解锁”）空投代币。

#### 阶段 4：未授权链上划转与钱包资产瞬间清空

* **行为序列与强迫交互**：
  1. 一旦受害者在钱包确认弹窗中点击批准或完成助记词输入，恶意合约及盗币器立即自动触发并发执行，通过无缝的未授权转账交易将受害者钱包内的代币与原生资产划转至诈骗者控制的接收地址。
  2. 由于区块链交易具有不可逆特性，资产被转出后无法撤回，受害者承担全部永久性资金损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方额外话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [10 signs an airdrop is a scam — and how to stay safe - Cointelegraph / TradingView](https://tw.tradingview.com/news/cointelegraph:72e6cd79e094b:0-10-signs-an-airdrop-is-a-scam-and-how-to-stay-safe)
