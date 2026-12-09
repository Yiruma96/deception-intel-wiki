# [事件] SetApprovalForAll全量NFT授权弹窗诱签盗走123万Uniswap头寸

* **攻击类型**：金融欺诈 · Web3 签名钓鱼与 Wallet Drainer 盗币（诱导签署 `setApprovalForAll` 全量 NFT 授权及 `Permit` / `Permit2` / `approve` / `increaseApproval` / `EIP-7702 batch` 签名）
* **活跃时间与地区**：2025 年 1 月至 12 月（其中 Uniswap V3 NFTs `setApprovalForAll` 单笔 123 万美元失窃案发生于 2025 年 7 月；报告发布于 2026 年 1 月 3 日） · 全球范围（EVM 兼容公链生态） · 2025 年 EVM 签名钓鱼可追踪总损失达 8,385 万美元，波及 106,106 名受害者（人均损失 790 美元），较 2024 年的 4.94 亿美元、332,000 名受害者分别下降 83% 与 68%；全年发生 11 起单笔 ≥ 100 万美元大案（合计损失 2,298 万美元，占全年总损失 27%），其中 2025 年 7 月 `setApprovalForAll` 盗窃 Uniswap V3 NFTs 案损失 123 万美元；最大单笔案件为 9 月 `Permit` 签名失窃 650 万美元（stETH、aEthWBTC）
* **涉事软件与样本**：
  * **涉事 Wallet Drainer 生态**：部署于恶意钓鱼网站的 Wallet Drainer 基础设施（报告指出 2023–2024 年活跃的 Inferno、MS、Pink、Angel 等 Drainer 逐步演化或退场后，2025 年持续有新型 Drainer 接替运作）
  * **高危诱签方法与签名类型**：`setApprovalForAll`（NFT 全量集合授权，2025 年 7 月大案损失 123 万美元）、`Permit` / `Uniswap Permit2`（3 起百万级大案合计 872 万美元）、`Approve` / `increaseApproval`（3 起百万级大案合计 562 万美元）、`Transfer`（2 起百万级大案合计 487 万美元）、`EIP-7702 batch`（Pectra 升级后新兴账户抽象批量恶意签名，8 月发生 2 起百万级大案合计 254 万美元）
  * **受影响的头部资产与协议**：Uniswap V3 NFTs（流动性头寸 NFT）、stETH、aEthWBTC、WBTC、aEthUSDT、cUSDCv3、aPlaUSDT0、sUSDf、USDe、RLB
  * **常见分发与辅助攻击面**：被入侵的 dApp 前端（Frontend Compromises）、被劫持的项目方 X（原 Twitter）账号、虚假验证页面、恶意 Telegram Bot 等（原文未披露具体钓鱼域名、攻击地址或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒账号劫持、前端入侵与钓鱼页面接触

* **行为序列与强迫交互**：
  1. 攻击者借助被劫持的项目方 X（原 Twitter）官方账号发布钓鱼链接，或通过被入侵的平台前端界面、虚假验证页面与恶意 Telegram Bot 等渠道，将正在参与链上交互的用户引流至部署有 Wallet Drainer 的恶意网站。
  2. 2025 年钓鱼损失高度随市场活跃度波动：第三季度（Q3）以太坊行情最强势期间，单季受害者达 39,886 人、损失达 3,104 万美元，全年 11 起百万美元以上大案中有 6 起集中发生在 7 月至 9 月（其中 8 月与 9 月合计占全年总损失的 29%）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Wallet Drainer 触发 `setApprovalForAll` 等全量授权弹窗

* **行为序列与强迫交互**：
  1. 受害者在钓鱼网站（或被注入恶意交易请求的平台前端）连接钱包并执行交互后，站点内置的 Wallet Drainer 基础设施向用户钱包发起看似常规的交易或授权签名请求（Signature Phishing）。
  2. 针对持有高价值链上头寸 NFT（如 Uniswap V3 LP NFTs）的受害者，Drainer 构造 `setApprovalForAll` 全量授权调用，诱骗受害者将整个 NFT 集合的转移控制权授予攻击者地址；在其余高额案件中，攻击者亦广泛采用 `Permit`、`Uniswap Permit2`、`approve`、`increaseApproval`、`Transfer` 以及 Ethereum Pectra 升级后出现的 `EIP-7702` 批量签名（将多笔恶意操作打包进单次签名）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原文仅在术语界定中概述 Wallet Drainer 与 Signature Phishing 通过钓鱼网站诱导用户签署 `approve`、`permit`、`setApprovalForAll` 等恶意交易，未披露具体诱骗界面文案）。

#### 阶段 3：确认签署并被瞬间转空高价 NFT 头寸与代币资产

* **行为序列与强迫交互**：
  1. 2025 年 7 月，一名受害者在钓鱼网站诱导下确认签署了针对其 Uniswap V3 NFTs 的 `setApprovalForAll` 授权交易，导致价值 123 万美元的 Uniswap V3 头寸 NFT 被立即转走。
  2. 同年度其余 10 起单笔 ≥ 100 万美元的同源签名钓鱼大案包括：
     * 2025 年 1 月：因签署 `Uniswap Permit2` 损失 100 万美元 RLB；
     * 2025 年 3 月：因签署 `Transfer` 损失 182 万美元 cUSDCv3；
     * 2025 年 4 月：因签署 `Approve` 损失 143 万美元多种资产；
     * 2025 年 5 月：因签署 `increaseApproval` 损失 313 万美元 WBTC；
     * 2025 年 7 月：因签署 `Approve` 损失 106 万美元 sUSDf 与 USDe；
     * 2025 年 8 月：因签署 `Transfer` 损失 305 万美元 aEthUSDT，以及两起利用 `EIP-7702 batch` 批量签名的案件分别损失 154 万美元与 100 万美元多种资产；
     * 2025 年 9 月：因签署 `Permit` 损失 650 万美元 stETH 与 aEthWBTC（全年最大单笔签名钓鱼案）；
     * 2025 年 11 月：因签署 `Permit` 损失 122 万美元 aPlaUSDT0。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam Sniffer 2025: SetApprovalForAll & Signature Phishing](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
