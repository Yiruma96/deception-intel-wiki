# [事件] TON链零额转账备注与空投NFT污染钱包历史诱连钓鱼页清空资产案

* **攻击类型**：金融欺诈 · TON 链上转账备注/空投 NFT 污染与高仿钱包空投钓鱼（TON Connect Wallet Drainer）
* **活跃时间与地区**：2026 年 6 月 – 8 月持续预警与活跃（PCrisk 于 2026 年 6 月 19 日发布专项分析，Ledger Support 于 2026 年 8 月 28 日更新安全通告） · 全球 TON 生态与加密资产持有者 · PCrisk 援引美国联邦贸易委员会（FTC）统计指出，自 2021 年初以来已有超过 **46,000 人**报告因加密货币诈骗损失逾 **10 亿美元**（约占全部诈骗报告损失金额的四分之一）
* **涉事软件与样本**：
  * **被仿冒正版钱包与平台**：`Tonkeeper`（官方域名 `tonkeeper.com`，覆盖 iOS、Android 及桌面浏览器扩展）
  * **钓鱼域名与变体**：`ton-keeper.pages[.]dev`（Tonkeeper Airdrop crypto drainer）；PCrisk 另指出同类空投盗币模板还包括 `"Arc Community Rewards"`、`"EtherFiWC26 Voting Rewards"` 与 `"Ethereum Genesis Airdrop"`
  * **TON Connect 弹窗兼容波及钱包**：`Tonkeeper`、`Wallet on Telegram`、`Gram Wallet`、`Tonhub`、`Bitget Wallet`、`Binance Wallet`、`OKX Wallet`、`Bybit Wallet`、`SafePal` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：链上转账备注（Comment）投毒与未知空投 NFT 污染钱包历史

* **行为序列与强迫交互**：
  1. 攻击者持续监听 TON 网络链上活跃地址动态，尤其**紧跟在受害者刚刚存入一笔 TON 资产之后**，立即向受害者钱包批量发送一笔小额或钓鱼入账/出账交易，并在交易备注（comment）中夹带指向仿冒空投网站的钓鱼链接，制造“官方返现或空投发放通知”的假象。
  2. 同步地，诈骗者向目标钱包空投（airdrop）包含领奖二维码或外部网址提示的未知恶意 NFT，直接污染受害者在 Tonkeeper 等钱包应用内的交易历史记录与资产展示列表。
  3. 除链上交易投毒外，部分同伙还会借助被盗或伪造的社交媒体账号、恶意广告网络、误导性弹窗或钓鱼邮件同步扩散该假空投链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Ledger Support 披露链上投毒与空投 NFT 诱饵）】**
> * 诈骗者在用户刚存入 TON 后立即发送附带虚假网站链接备注的钓鱼交易，诱导用户访问指定网址领奖（`"Scammers send phishing transactions with comments containing links to fake websites, often right after you deposit TON."`）。
> * 诈骗者向钱包发送未经请求的 NFT，以承诺发放奖励或附带二维码/操作提示的形式诱骗用户访问恶意站点（`"Scammers send unsolicited NFTs, promising rewards to lure you into malicious sites."`）。

#### 阶段 2：诱导打开高仿 Tonkeeper 空投钓鱼页面

* **行为序列与强迫交互**：
  1. 受害者在钱包交易历史记录或社媒渠道中点击交易备注链接或扫码访问，跳转至部署在 Cloudflare Pages 上的仿冒网站 `ton-keeper.pages[.]dev`。
  2. 该钓鱼网页在视觉上高度模仿官方站点 `tonkeeper.com` 的深蓝渐变色调与排版，顶部醒目展示官方样式的蓝色钻石 **Tonkeeper 徽标**，并以大号字样宣称正在举办 `"Tonkeeper Airdrop"`（官方空投活动），页面下方提示用户连接钱包即可领奖。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Tonkeeper 空投钓鱼页（`ton-keeper.pages[.]dev`）界面原文】**
> * `"Tonkeeper Airdrop"`（直译：“Tonkeeper 空投”）
> * `"Connect wallet below to claim the airdrop."`（直译：“在下方连接钱包即可领取空投。”）
> * 蓝色主按钮文案：`"Connect Wallet"`（直译：“连接钱包”）

![阶段 2 实景（报告原图）：仿冒 Tonkeeper 官方界面的钓鱼网站 ton-keeper.pages.dev，以官方空投名义诱导点击 Connect Wallet](../../../assets/report_screenshots/p3_ff/www-pcrisk-com-16f950ffe5_47d19154.png)

![阶段 2 实景（官方对照图）：正版 Tonkeeper 官方网站 tonkeeper.com 界面，对比钓鱼站点所使用的相似视觉风格与徽标](../../../assets/report_screenshots/p3_ff/www-pcrisk-com-16f950ffe5_b1fdf656.png)

#### 阶段 3：触发 TON Connect 弹窗诱导连接钱包并激活盗币器

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼页中醒目的蓝色 `"Connect Wallet"` 按钮后，页面随即调起标准的 **TON Connect** 授权连接弹窗，屏幕展示连接二维码以及一系列主流 TON 生态与多链钱包选项，包括 `Tonkeeper`、`Wallet on Telegram`、`Gram Wallet`、`Tonhub`、`Bitget Wallet`、`Binance Wallet`、`OKX Wallet`、`Bybit Wallet`、`SafePal` 等。
  2. 受害者使用手机端或浏览器扩展钱包扫码或在列表选择常用钱包完成连接与确认操作，此举瞬间激活前端潜伏的加密货币盗币器（crypto drainer）。
* **真实诱骗原话 / 界面文案**：原文未披露 TON Connect 弹窗内的额外自定义文字（呈现标准钱包列表与连接二维码）。

#### 阶段 4：盗币器静默转移 TON 与代币并造成不可逆损失

* **行为序列与强迫交互**：
  1. 钱包连接一旦建立并被盗币器接管，恶意脚本立即自动发起转账指令，**无需受害者再进行额外手动输入**，迅速将受害者钱包中的 TON 及相关资产转移至诈骗者控制的地址。
  2. 由于 TON 区块链交易一经上链即不可逆转，被盗取的加密资产通常会永久丢失且无法追回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方额外话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scams Targeting Crypto Holders - Ledger Support](https://support.ledger.com/article/scams-targeting-crypto-holders)
  * [Tonkeeper Airdrop Scam - Removal and recovery steps - PCrisk](https://www.pcrisk.com/removal-guides/35473-tonkeeper-airdrop-scam)
