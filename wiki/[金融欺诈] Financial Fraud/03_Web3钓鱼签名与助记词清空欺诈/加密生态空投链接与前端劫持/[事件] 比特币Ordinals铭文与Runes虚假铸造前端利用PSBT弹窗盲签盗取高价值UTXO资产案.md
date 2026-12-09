# [事件] 比特币Ordinals铭文与Runes虚假铸造前端利用PSBT弹窗盲签盗取高价值UTXO资产案

* **攻击类型**：高危权限诱导 · Web3 虚假铸造钓鱼前端、跨链签名语义盲区（PSBT / 算子全权授权）盲签盗币
* **活跃时间与地区**：2022 年 4 月至 2026 年 9 月持续演进（BRC-20 提出于 2023 年 3 月；CertiK 披露 2023 年 4 月 UniSat 索引器双花致损超 100 万美元、2023 年 12 月 7 日 BRC-20 钉扎攻击致 Binance 暂停 ORDI 提现 3 小时；BloFin 汇总 2022 年 4–7 月四起典型 NFT 生态签名窃密案累计损失超 324 万美元，涵盖 BAYC 约 280 万美元/91 枚 NFT、Beeple 超 7.2 万美元 ETH、Premint 约 37.5 万美元 ETH/314 枚 NFT） · 全球
* **涉事软件与样本**：涉及比特币 Ordinals / BRC-20 / Runes 生态（UniSat、Xverse、Leather 等支持 BIP 174 PSBT 签名的钱包及二级市场）与跨链 NFT 市场（OpenSea、Magic Eden、Blur）；常见钓鱼基础设施包括仿冒铸造前端域名、被劫持的官方社媒账号、第三方邮件供应商泄露通道（Customer.io）及钱包盗币套件（Inferno、Angel、Pink Drainer）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高关注度资产定向触达与虚假铸造引流

* **行为序列与强迫交互**：
  1. 比特币 Ordinals/BRC-20 与 Runes 生态铸造门槛极低且持仓在链上与市场公开可见，攻击者针对高价值铭文及 NFT 持有者，通过 X（原 Twitter）提及、Discord 私信、Telegram 群组或搜索引擎广告投放高仿热门项目的钓鱼域名。
  2. 攻击者亦频繁实施官方账号接管或前端供应链入侵，包括：2022 年 4 月 25 日劫持 BAYC 官方 Instagram 发布假空投/假铸造链接；2022 年 5 月 22 日劫持艺术家 Beeple 推特账号发布虚假抽奖链接；2022 年 6 月 29 日利用 OpenSea 邮件服务商 Customer.io 泄露的用户邮箱名单发起后续钓鱼；2022 年 7 月 17 日向 Premint 平台前端注入恶意脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助被劫持官方账号或仿冒页面，以「免费铸造（Free Mint）」「官方空投（Fake Airdrop）」或「限量联名抽奖（如假冒 Louis Vuitton 抽奖）」为由，催促持币者立即连接钱包领取资格。
> * 在被入侵的可信平台（如 Premint）前端弹出虚假提示框，要求用户完成所谓「钱包验证（Wallet Verification）」。

#### 阶段 2：钱包连接与高价值 UTXO / 资产集合探测

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼链接进入虚假铸造或场外交易前端，并连接比特币 Ordinals 钱包（如 UniSat、Xverse、Leather）或跨链钱包扩展。
  2. 钓鱼前端结合链上公开数据与离线索引信息，自动识别受害者地址中承载稀缺 Ordinals 铭文、Runes 代币的高价值未花费交易输出（UTXO），或识别其持有的高价值 NFT 合约集合。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用跨链签名盲区诱导 PSBT / 全权授权盲签

* **行为序列与强迫交互**：
  1. 恶意前端构造带有隐蔽资产转移指令的签名请求：在比特币 Ordinals/Runes 交易场景下唤起 BIP 174 部分签名比特币交易（PSBT）确认弹窗，利用其离线多步签名机制及多链平台（如 Magic Eden 同时覆盖 Solana 交易、以太坊 Seaport EIP-712 离线订单与比特币 PSBT）带来的提示差异制造操作惯性误判；在以太坊 NFT 场景下，则将请求伪装为常规铸造授权，实则申请针对整个藏品合约的 `setApprovalForAll` 算子权限。
  2. 由于部分钱包弹窗界面仅呈现基础网络费或抽象结构化消息、缺乏对所涉铭文资产及真实算子权限的清晰语义提示，受害者在抢购或验证话术催促下点击确认完成盲签。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼前端将恶意的算子全权授权或资产转移签名伪装为常规的「免费铸造授权（Routine Mint Authorisation）」或平台「钱包验证」交互步骤，诱导用户直接点击确认。

#### 阶段 4：链上广播收割与资产清扫

* **行为序列与强迫交互**：
  1. 受害者完成 PSBT 签名后，攻击者补全交易并广播至比特币网络，直接转移绑定稀缺铭文或高额余额的 UTXO 资产；在 EVM 生态下，盗币套件后端在获权后的下一个区块即调用转移接口，一次性清扫受害者钱包内该合约下的全部 NFT（如 Premint 案中盗走 314 枚 NFT 变现后经 Tornado Cash 混币，Beeple 案中每次签名自动划走 1 ETH）。
  2. 鉴于链上签名不可逆且 Ordinals/BRC-20 资产缺乏原生智能合约级撤回机制，资产一经广播即难以追回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ordinals and the BRC-20 Standard: Overview and Risk Analysis - CertiK](https://www.certik.com/blog/ordinals-and-the-brc-20-standard-overview-and-risk-analysis)
  * [NFT & Ordinals PSBT Blind-Signing Wallet Security Playbook - BloFin Academy](https://blofin.com/en/academy/education/security/nft-wallet-security)
