# [事件] Monkey Drainer高仿NFT铸造前端诱导盲签清扫钱包资产

* **攻击类型**：金融欺诈 · Web3 钓鱼（Wallet Drainer / Ice Phishing 冰钓签名欺诈）与 Drainer-as-a-Service（欺诈即服务）
* **活跃时间与地区**：2022 年 11 月中下旬至 2023 年 3 月（Monkey Drainer 关停后衍生出 Venom Drainer 及 2022 年 11 月至 2023 年 11 月活跃的 Inferno Drainer） · 全球范围（涉及法国及驻俄相关团伙成员，受害者遍及全球 Web3 用户） · 原文披露定量指标：Monkey Drainer 单起假保时捷 NFT 钓鱼案件中单名受害者单笔交易即损失 **430 万美元**（另见 `takanori.eth` 被转走约 `900.01185762 stkAAVE`、`fuckall.eth` 被转走多笔 `WBTC`）；2023 年 1 月 21 日 CertiK 监测到 Monkey Drainer 关联钱包向 Tornado Cash 存入 **520 ETH**（约合 **85.9 万美元**）；继任者 Inferno Drainer 在 2022 年 11 月至 2023 年 11 月间利用超过 **16,000 个恶意域名**仿冒逾 **100 个**加密货币品牌，攻击逾 **13.7 万名**受害者并窃取逾 **8,700 万美元**；2023 年全年与 drainer 套件相关的加密钓鱼累计从约 **32 万名**用户窃取 **2.954 亿美元**（同期 Solana 生态衍生变种 CLINKSINK 在单月内从 **3,947 名**用户窃取近 **417 万美元**）。
* **涉事软件与样本**：
  * **恶意家族与工具链**：Monkey Drainer、Inferno Drainer（含 Venom Drainer、Rainbow Drainer 变种 CLINKSINK）
  * **高仿目标与钓鱼载体**：假冒保时捷官方 NFT 免费铸造网站（域名 `http://porscheluxe.com/nft/index.html`）；Inferno Drainer 仿冒 Coinbase、Seaport、WalletConnect 等逾 100 个加密品牌及 Web3 协议，其前端恶意脚本伪装命名为 `seaport.js`、`coinbase.js`、`wallet-connect.js`
  * **涉案人员与分销渠道**：Telegram 账号 `Zentoh`、`TecOnSellix`（群组 `NFT/Crypto Drainers`、`Crypto Drainers`、`NFT/Crypto Fuckers` 关联管理员/售卖者）、同伙 `Kai`、GitHub 账号 `Berrich36` 及 `0x32Moon`；Inferno Drainer 关联虚构 GitHub 用户名 `kuzdaz`、`kasrlorcian`；Discord 攻击波及 Yaypegs、Cetus、Sui Name Service、Tsunami Finance 服务器
  * **涉案钱包与链上标识**：`monkey-drainer.eth`、`federalagent.eth`、`mountedraf.eth`（曾持有 `ZachXBT-fan.eth`）、`0x6f7…26aa6`、`0xc29…2cced`、`0x4E0…13cD8`（演示视频钱包）、`0xD84…6Aaee`、`0x0000098a31…f4582`（Discord 攻击关联钱包）
  * **高危权限与接口**：诱导受害者钱包授权恶意 `Approve`（如请求授权花费 `WBTC`、提及 `dYdX` 权限）及 ice phishing（冰钓）代币/资产转移权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒引流与高信誉账号传播（2022 年 11 月中下旬）

* **行为序列与强迫交互**：
  1. 攻击者 `Zentoh` 与 `Kai` 搭建持续活跃约两周（2022 年 11 月中下旬）的高仿保时捷（Porsche）NFT 官网 `http://porscheluxe.com/nft/index.html`，背后集成通过 Telegram 群组分销的 Monkey Drainer 工具套件。
  2. 攻击者通过大量 X（原 Twitter）用户与自动化机器人账号密集推广该钓鱼网站；其中账号 `@BrieflyCrypto` 向其关注者转发分享了该高仿网站链接（后续推文被删除）。
  3. 类似推广手法亦延伸至 Discord 服务器劫持与 X 官方账号盗用（如 Yaypegs、Cetus、Sui Name Service、Tsunami Finance 的 Discord 遭攻击，以及后续 Mandiant 的 X 账号遭入侵分发 drainer 钓鱼页），利用权威/KOL 背书诱导用户点击。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者（Inferno Drainer 等同类 drainer 团伙）在 Discord 与 X 平台以“免费代币空投（airdrops）”及“保时捷首次推出免费手绘草图 NFT 公售（public free mint）”为诱饵，诱导用户点击钓鱼链接。

#### 阶段 2：高仿品牌铸造前端诱导连接钱包

* **行为序列与强迫交互**：
  1. 受害者点击社媒链接进入 `http://porscheluxe.com/nft/index.html`，页面以保时捷外饰设计总监 Peter Varga 联合 Taycan Cross Turismo 与 911 创作的“1 of 1000 限量免费手绘 NFT”为视觉与文案包装，并设置倒计时营造紧迫感（如 `17 hours, 41 minutes`）。
  2. 页面首屏提供 `Claim free NFT` 按钮，下方提供 `> Mint NFT` 与 `> What are NFTs?` 按钮，并明示要求连接 MetaMask 钱包且钱包内需持有 ETH，提示“向钱包充值可能需要一些时间”。
  3. 在 Inferno Drainer 同类攻击页中，页面还会禁用右键菜单和快捷键（阻止打开网页源代码），以防止受害者或研究人员查看页面内嵌的 `seaport.js`、`coinbase.js`、`wallet-connect.js` 等恶意脚本。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页首屏宣传与按钮文案（porscheluxe.com）】**
> * "> The most thrilling kind of digital art"（“> 最令人激动的数字艺术形式”）
> * "For the first time in history, Porsche is offering an original collection of freehand sketches in NFT form in a public free mint available from 11.11.22"（“史上首次，保时捷自 2022 年 11 月 11 日起通过公开免费铸造方式提供原创手绘草图 NFT 系列”）
> * "Claim free NFT"（“领取免费 NFT”）
>
> **【钓鱼网页倒计时与钱包条件提示（porscheluxe.com）】**
> * "Tradition & Vision / The story behind NFT 1 of 1000 / Peter Varga, Head of Exterior Design at Porsche in Weissach, combines two iconic Porsche models in this exclusive freehand sketch: the all-electric Taycan Cross Turismo and the legendary 911."（“传统与愿景 / 限量 1000 份之第 1 号 NFT 背后的故事 / 保时捷魏斯阿赫外饰设计总监 Peter Varga 在这份独家手绘草图中融合了两款标志性保时捷车型：纯电动 Taycan Cross Turismo 与传奇 911。”）
> * "Free minting phase ends approx. in 17 hours, 41 minutes"（“免费铸造阶段预计剩余 17 小时 41 分钟结束”）
> * "> Mint NFT"（“> 铸造 NFT”）
> * "Please note that minting requires metamask wallet with Ether (ETH). Depositing to your wallet may take some time. Learn more..."（“请注意，铸造需要包含以太坊（ETH）的 MetaMask 钱包。向您的钱包充值可能需要一些时间。了解更多……”）

![阶段 2 实景（报告原图）：Wayback Machine 存档的假冒保时捷 NFT 钓鱼站（porscheluxe.com/nft/index.html）首屏与免费铸造倒计时交互界面](../../../assets/report_screenshots/p3_ff/www-certik-com-82d8e97349_0bb3f288.png)

#### 阶段 3：触发钱包权限授权与冰钓（Ice Phishing）签名诱导

* **行为序列与强迫交互**：
  1. 受害者点击 `Claim free NFT` 或 `> Mint NFT` 并连接钱包后，钓鱼前端调用恶意 drainer 脚本，向受害者钱包弹出异常的代币授权请求（例如请求批准动用 `WBTC` 或涉及 `dYdX` 权限的授权弹窗），而非单纯的免费 NFT 铸造交易。
  2. 2022 年 11 月 21 日，ENS 为 `fuckall.eth`（Twitter 账号 `@Macmiler6`）的受害者曾在 `@BrieflyCrypto` 的已删推文下公开质疑该网站要求其批准 `WBTC` 授权及 `dYdX` 权限，并声称自己已点击“拒绝（Rejected）”；但链上记录显示其在当日 16:41:23 至 16:43:23 UTC 仍连续签署/触发了三笔向 `Porsche Monkey Drainer` 转出 `WBTC` 的交易（分别为 `0.02449815`、`0.02125317`、`0.002` WBTC）。
  3. 另一名大额受害者在单笔 ice phishing 交易中被诱导签署恶意授权，直接损失 430 万美元；另据链上交易记录，2022 年 11 月 26 日 `takanori.eth` 亦被该钓鱼钱包转走 `900.01185762 stkAAVE`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钱包弹窗内具体附加提示语，但受害者 `fuckall.eth`（`@Macmiler6`）在回复中证实钓鱼站点在连接后请求授权花费 `WBTC` 并在权限请求中出现 `dYdX`（见下图）。

![阶段 3 实景（报告原图）：受害者 fuckall.eth 质疑授权 WBTC 与 dYdX 权限的推文截图及 Etherscan 显示 Porsche Monkey Drainer 划走 WBTC 与 stkAAVE 的链上流水](../../../assets/report_screenshots/p3_ff/www-certik-com-82d8e97349_cad63ff8.png)

#### 阶段 4：资产清扫、跨钱包分赃与混币洗钱（2022 年 11 月 – 2023 年 1 月）

* **行为序列与强迫交互**：
  1. 受害者完成恶意授权后，Monkey Drainer 立即将窃取资产清扫至归集地址；其中单笔被盗的 430 万美元被迅速转至 `0x6f7…26aa6`，兑换为 `DAI` 后转移至 `0xc29…2cced`。
  2. 430 万美元失主通过链上交易附言（on-chain message）联系持币钱包请求归还 400 万美元；持有赃款的 `Kai` 用俄语回复装傻并拒绝归还，随后不再理会受害者。
  3. 随后另一名同伙 `Zentoh` 亦通过链上消息质问 `Kai`，曝光二人因私自转移赃款产生内讧（涉及 Telegram 协调“Megawhale deal”）；此后 Monkey Drainer 关联钱包于 2023 年 1 月 21 日将 520 ETH（约 85.9 万美元）存入混币器 Tornado Cash。
  4. Monkey Drainer 于 2023 年 3 月关停后，Drainer-as-a-Service 模式由 Venom Drainer、Inferno Drainer 承接（抽成比例达赃款的 20% 至 30%，开发者还提供钓鱼站点托管与搭建服务）。
* **真实诱骗原话 / 界面文案**：

> **【攻击者 Kai 通过链上消息对 430 万美元受害者的俄语回复（Google 机翻英文回译）】**
> * "I'm a little discouraged. Where did you get this usdc from? Who are you? And what's going on?"（“我有点摸不着头脑。你这些 USDC 是从哪来的？你是谁？到底发生了什么？”）

---

### 真实样本静态逆向与代码对抗特征

* **Web3 协议脚本名称伪装（Inferno Drainer）**：攻击者将恶意 JavaScript drainer 脚本命名为 `seaport.js`、`coinbase.js` 和 `wallet-connect.js`，在页面加载时伪装成 Seaport、Coinbase 及 WalletConnect 等合法 Web3 协议库，降低用户与安全审计人员的警觉。
* **前端源码反调试与防查看限制**：Inferno Drainer 关联钓鱼网页在客户端禁用浏览器快捷键（如开发者工具热键）与鼠标右键菜单，阻止受害者查看页面源码或拦截分析恶意交易构造逻辑。
* **多级资金归集与链上溯源关联**：Monkey Drainer（`monkey-drainer.eth`）采用 Drainer-as-a-Service 分发模式（Telegram 群组提供教学视频与套件销售，演示钱包 `0x4E0…13cD8`），赃款经多跳 EOA（`0x6f7…26aa6` → 兑换 DAI → `0xc29…2cced`）流转，并最终注入 Tornado Cash 混币清洗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exposing Wallet Drainer Scammers: Zentoh & Co. - CertiK](https://www.certik.com/blog/exposing-wallet-drainer-scammers-zentoh-and-co)
  * [Inferno Drainer Malware Steals $87M By Posing As Coinbase - TuxCare](https://tuxcare.com/blog/inferno-drainer)
