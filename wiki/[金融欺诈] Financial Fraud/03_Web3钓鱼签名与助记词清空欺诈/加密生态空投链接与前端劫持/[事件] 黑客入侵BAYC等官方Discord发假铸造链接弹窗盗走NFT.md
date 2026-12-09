# [事件] 黑客入侵BAYC等官方Discord发假铸造链接弹窗盗走NFT

* **攻击类型**：官方社群/社媒账号劫持（Discord 管理员账号、Instagram、Twitter 被盗） + 高仿 NFT 免费铸造钓鱼网站（Copycat Mint Phishing）诱导签署恶意 NFT 转移交易（`safeTransferFrom` 等）
* **活跃时间与地区**：全球 Web3 / NFT 社区 · **2022 年 4 月至 2022 年 6 月**（CertiK 链上追踪确认同一威胁行为者自 2022 年 5 月起共制造至少 **30 起**相互关联的钓鱼盗窃事件，累计非法获利超过 **130 万美元**）：
  * **2022-04-25**：Bored Ape Yacht Club（BAYC）官方 Instagram 账号遭入侵发布假空投链接，共被盗 **91 枚 NFT**，损失约 **260 万美元**（约 **888 ETH**）。
  * **2022-05-01**：Hypno Duckz 官方 Discord 遭入侵。
  * **2022-05-07**：Ape Dads 官方 Discord 遭入侵。
  * **2022-05-11**：Droids Capital 遭钓鱼攻击（`03:56 AM UTC` 首笔被盗 NFT 转入涉案地址 `0x4366`，`04:15 AM UTC` `@CertiKAlerts` 发布预警）。
  * **2022-05-22**：数字艺术家 Beeple 官方 Twitter 账号遭劫持并发布两个钓鱼网站，共被盗 **459,308 美元**（仅 BAYC 6 月 Discord 案与 Beeple 案两起事件即令该单一团伙获利约 **77.8 万美元**）。
  * **2022-06-04（本案核心事件）**：BAYC 官方 Discord 年度第二次遇袭（社区管理员 **Boris Vagner** 账号被入侵），共被盗 **32 枚 NFT**（含 **2 枚 MAYC、1 枚 BAYC、1 枚 BAKC、5 枚 Otherdeed** 及 **Goblintown #4260**、**Streetlab Ge... (SLG) #826** 等），总损失约 **179.9 ETH**（约合 **31.9 万美元**；其中约 **142 ETH** 经关联 EOA 存入 Tornado Cash 混币）。
  * **其他关联受害项目**：TastiesNFT、HomelessFrens 等，共确认至少 30 起链上关联的社群钓鱼案件。
* **涉事软件与样本**：
  * **被劫持官方账号与交互载体**：BAYC 官方 Discord 服务器（社区管理员 **Boris Vagner** 账号）、BAYC 官方 Instagram（4 月案）、Beeple 官方 Twitter（5 月案）、Ape Dads / Hypno Duckz / TastiesNFT / HomelessFrens / Droids Capital 等项目 Discord 公告频道、高仿 BAYC 官网前端（新增 `CLAIM FREE LAND` 标签页，移除官方社交媒体外链）。
  * **链上交互合约与首笔被盗交易（2022-06-04 案）**：
    * 钓鱼交互合约：`0x165a2ed732eb15b54b5e8c057cbce6251370d6e8`
    * 首笔被盗上链交易哈希（2022-06-04 `08:04:52 AM UTC`，Block `14902199`）：`0x0b09b48d7cdccc127f5d018a695ae61e63e2d43cf28f6fc89abbd213cda835c3`（从受害者 `0x046f2140ad9767b31a...` 转出 ERC-721 `Streetlab Ge... (SLG)` Token ID `826`）。
  * **涉案钱包地址（EOA）与归集流向**：
    * BAYC 06-04 钓鱼归集主地址（OpenSea 账号已被封禁）：`0x1079061d37f7f3fd3295e4aad02ece4a3f20de2d`（报告正文简写 `0x10790`）
    * 分发与 Tornado Cash 混币地址：`0xd869...`（09:24:47 AM UTC 存入 100 ETH）、`0x3FF5...`、`0x38ff...`（向 `0x15331...` 转移 41.9 ETH 后存入混币器）、`0x2917B...`（10:27:35 AM UTC 从 Tornado Cash 提取 99.5 ETH 并向存款人地址回转 20/20.5 ETH）
    * 资金汇集终点：`0x5bC17...`（接收来自 `0xEECd7...` 的 250 ETH，而 `0xEECd7...` 曾接收标记为 `Fake_Phishing5725` 的 `0x29D83...` 资金；另接收 `0xE5013...`、`0x13E52...` 及 `0xf472...` → `0x6073...` 资金），最终资金转入 ENS 域名 **`wealthyindividual.eth`**（向 Tornado Cash 存入 883 ETH）。
    * Beeple 案及关联钓鱼地址：`0xF305...`、`0xcad7...`（由 `0xd869` 支付初始 $120.85 Gas 费并从 `0xd896` 接收 $182.93）、`0x4e90...`、`Fake_Phishing5744`、`0x1612...`（Ape Dads 案）、`0x4366...`（Droids Capital 案）、`0xAfF3...`（HomelessFrens 案，由 `0xd869` 资助）、`0xab1b...`、`0x8c793...`（2022-04-25 BAYC Instagram 案归集地址）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：入侵官方社群管理员账号并在公告频道投放钓鱼链接

* **行为序列与强迫交互**：
  1. **劫持官方高权限账号**：攻击者通过社会工程学或凭据窃取手段控制 NFT 项目官方社交账号（在 2022 年 6 月 4 日 BAYC 案中攻陷了社区管理员 **Boris Vagner** 的 Discord 账号；在 4 月 25 日案中攻陷 BAYC 官方 Instagram；在 5 月 22 日案中攻陷 Beeple 官方 Twitter；此外亦在多个项目中利用仿冒账号或被控账号作案）。
  2. **在官方公告区发布限时“免费铸造”诱饵**：攻击者利用官方账号的绝对权威背书，在 Discord 公告频道（announcement section）或推文中向持仓成员推送所谓“免费铸造土地/空投”（`"free" mint` / `Airdrop`）钓鱼链接，催促持有者立即点击抢占稀缺名额。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CertiK 两篇报告综述）】**
> * 被盗的社区管理员或项目官方账号在 Discord 公告区发布附带「`"free" mint`」（免费铸造）或虚假空投（`fake Airdrop`）的钓鱼链接，诱导 BAYC、MAYC 与 OthersideMeta 持有者点击领取专属福利。

#### 阶段 2：跳转像素级高仿官网并制造“限时限额”紧迫感

* **行为序列与强迫交互**：
  1. **呈现与官网几乎一致的克隆页面**：社区成员信任官方公告并点击链接后，进入的是一比一高仿 BAYC 官网的钓鱼页面（与同团伙在 Beeple、HomelessFrens 等案件中仅更换模糊背景的通用模板不同，BAYC 钓鱼站经过专门定制）。
  2. **细微页面篡改与稀缺话术施压**：钓鱼网站删除了所有真实社交媒体账号外链，并在顶部导航栏专门新增了 **`CLAIM FREE LAND`** 选项卡；首页大标题打出 **`CLAIM YOUR FREE OTHERSIDE LAND`**，谎称 MAYC / BAYC / Otherside 持有者可凭会员卡免费获赠土地或扩展地块，且严格限定“仅限前 1,221 名铸造者”（`Limited to the first 1221 minters`），刻意制造抢购紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网站界面实景文案（CertiK 报告 BAYC 钓鱼站截图逐字还原）】**
> * 顶部新增导航标签：`"CLAIM FREE LAND"`（申领免费土地）
> * 首页主标题：`"CLAIM YOUR FREE OTHERSIDE LAND"`（申领您的免费 Otherside 土地）
> * 引导文案：`"MAYC / BAYC / Otherside holders are being given the chance to receive some land as part of the Yacht Club membership card which grants your member-only benefits. There is a limited amount of land available to claim so be quick."`（MAYC / BAYC / Otherside 持有者现可凭游艇俱乐部会员卡获赠专属权益土地，可申领土地数量有限，请尽快操作。）
> * 资格与限额说明：`"FAIR DISTRIBUTION — TERMS & CONDITIONS APPLY: BAYC holders will receive land per ape, Otherdeed land holders will receive a land extensions to any already owned land. Limited to the first 1221 minters."`（公平分配——适用条款与条件：BAYC 持有者将按持有猿猴数量获赠土地，Otherdeed 土地持有者可为已持有土地获得扩展地块。仅限前 1,221 名铸造者。）

![阶段 2 实景（报告原图）：BAYC 高仿钓鱼页面“CLAIM YOUR FREE OTHERSIDE LAND”与 CONNECT WALLET 按钮](../../../assets/report_screenshots/p3_ff/www-certik-com-a00487b384_995be6bf.png)

#### 阶段 3：诱导连接钱包并将恶意 NFT 转移交易伪装成“持仓验证”

* **行为序列与强迫交互**：
  1. **点击 `CONNECT WALLET` 连接钱包**：受害者在紧迫感驱使下点击页面中央醒目的黄绿色 **`CONNECT WALLET`** 按钮，将 MetaMask 等 Web3 钱包与钓鱼前端绑定。
  2. **用“验证持仓”掩盖恶意转账/授权签名**：页面底部预先放置误导性说明，告知用户点击申领后网站将请求确认一笔交易，并谎称此举只是为了“验证您是否为 MAYC / BAYC / Otherdeed 持有者”，甚至主动提及“因网络拥堵可能产生少量手续费，但这将是唯一费用”来打消用户对资产变动的疑虑。
  3. **诱导签发恶意转移交易**：随后钓鱼页面调用恶意合约（如 `0x165a2ed732eb15b54b5e8c057cbce6251370d6e8`，或 4 月 Instagram 案中诱导签署的 `'safeTransferFrom'` 交易），在钱包端弹出交易确认框，受害者未细核交互方法与资产流向即仓促点击签名。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网站交互按钮与签名欺骗提示（CertiK 报告截图逐字还原）】**
> * 主交互按钮：`"CONNECT WALLET"`（连接钱包）
> * 底部欺骗性交易说明：`"Note: Once clicking the claim button our site will ask you to accept a transaction so we can verify you are a MAYC / BAYC / Otherdeed holder, there may be a small fee due to congestion on the network but this will be the only fee."`（注：点击申领按钮后，本网站将请求您确认一笔交易以验证您的 MAYC / BAYC / Otherdeed 持有者身份；因网络拥堵可能产生少量手续费，但这将是唯一费用。）
> * 诱导签名的链上调用方法（CertiK 披露 4 月 BAYC Instagram 案手法）：`'safeTransferFrom'`

#### 阶段 4：蓝筹 NFT 瞬间转出、极速抛售与 Tornado Cash 混币洗钱

* **行为序列与强迫交互**：
  1. **NFT 密集划入钓鱼归集钱包**：受害者签名确认后，其钱包内高价值 NFT 立即被转移至钓鱼归集地址 `0x1079061d37f7f3fd3295e4aad02ece4a3f20de2d`。根据链上记录，首笔被盗 NFT 于 `2022-06-04 08:04:52 AM UTC`（Block `14902199`）在交易 `0x0b09b48d7cdccc127f5d018a695ae61e63e2d43cf28f6fc89abbd213cda835c3` 中被转出（ERC-721 `Streetlab Ge... (SLG)` Token ID `826`），全场累计被盗 **32 枚 NFT**（含 2 枚 MAYC、1 枚 BAYC、1 枚 BAKC、5 枚 Otherdeed）。
  2. **21 分钟内迅速挂单抛售变现**：`08:25:42 AM UTC` 起，攻击者开始将归集到的 NFT 迅速抛售变现，其中第一枚售出资产 `Goblintown #4260` 成交价为 **5.3 ETH**（约 **9,300 美元**），整起事件共计盗取并变现约 **179.9 ETH**（约 **31.9 万美元**）。
  3. **多跳分发与混币洗钱**：攻击者将约 **142 ETH** 分转至 `0xd869...`（于 `09:24:47 AM UTC` 将 100 ETH 存入 Tornado Cash）与 `0x38ff...`（转 41.9 ETH 至 `0x15331...` 后存入混币器）；随后 `0x2917B...` 于 `10:27:35 AM UTC` 从 Tornado Cash 提取 99.5 ETH 并将 20/20.5 ETH 回转给存款人，主力赃款汇入与多次钓鱼案关联的地址 `0x5bC17...`，最终转往 ENS 地址 `wealthyindividual.eth` 并将 883 ETH 存入 Tornado Cash。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（资产已被直接转出并在二级市场迅速抛售）。

![阶段 4 实景（报告原图）：Etherscan 链上首笔被盗 NFT（SLG #826）转入钓鱼归集地址 0x10790 交易记录](../../../assets/report_screenshots/p3_ff/www-certik-com-a00487b384_f2dfe353.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bored Ape Yacht Club Discord Hit With Phishing Attack - CertiK](https://www.certik.com/blog/bored-ape-yacht-club-discord-hit-with-phishing-attack)
  * [BAYC Discord Hack Connections - CertiK](https://www.certik.com/blog/bayc-discord-hack-connections)
