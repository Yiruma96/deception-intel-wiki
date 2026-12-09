# [事件] 假冒Polymarket预测市场克隆网站与恶意广告诱连钱包清空资产案

* **攻击类型**：金融欺诈 / 预测市场品牌仿冒与 Web3 钱包清扫器（Wallet Drainer）恶意签名诱骗
* **活跃时间与地区**：2024 年全年 Web3 Drainer 浪潮及 2026 年 11 月 Recorded Future 披露的预测市场仿冒专项活动 · 全球范围 · 2024 年全球 Wallet Drainer 累计盗取 4.94 亿美元（较 2023 年增长 67%，受害钱包地址超 30 万个；其中单笔超 100 万美元的大案 30 起，单案最高 5,540 万美元；85.3% 损失发生在以太坊，质押资产占 40.9%、稳定币占 33.5%）
* **涉事软件与样本**：仿冒目标平台包括 `PolyMarket`、`Kalshi`；黑产服务生态为被称为 `traffers` 的欺诈引流与套件分销团伙（提供仿冒站点、管理后台、加密支付基础设施、受害者管理与推广指导）；主流 Drainer 家族包括 `Pink Drainer`（2024 年 Q2 宣布退出）、`Inferno`（2024 年 8–9 月合计造成 1.1 亿美元损失）及 `Acedrainer`（2024 年 Q4 占据约 20% 市场份额）；对抗基础设施涉及假 CAPTCHA、假 Cloudflare 验证页、IPFS 托管以及 `Permit`（EIP-2612，占比 56.7%）与 `setOwner`（占比 31.9%）高危合约签名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借热点事件投放恶意广告与社媒引流

* **行为序列与强迫交互**：
  1. `traffers` 欺诈团伙与联盟成员借助 AI 工具快速生成和适配围绕实时新闻事件、热门预测市场（如 `PolyMarket`、`Kalshi`）的钓鱼推广内容，显著降低针对新兴趋势发起钓鱼活动的时间与技术门槛。
  2. 攻击者通过购买 Google Ads 搜索广告与 X（原 Twitter）广告，并配合被盗官方或大 V 账号、自动化机器人（bots）以及虚假代币空投（fake token airdrops）宣传，将关注加密与预测市场的用户引流至仿冒站点。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者结合加密货币、投机金融与实时热点新闻讨论，借虚假空投或热门事件预测盘口制造可信度与紧迫感，通过广告与被盗社媒账号诱导用户点击进入钓鱼站点。

#### 阶段 2：高仿预测市场前端、伪造盘口与检测规避跳转

* **行为序列与强迫交互**：
  1. 访客点击引流链接后，部分 Drainer 前端会先展示伪造的 CAPTCHA 校验页或假冒 Cloudflare 验证页面，并利用 IPFS 等去中心化存储托管静态资源，以规避安全扫描与封禁。
  2. 随后进入由 `traffers` 套件搭建的高仿预测市场网站，页面高度复刻合法预测市场界面，并由攻击者后台伪造实时市场活跃度（fabricated market activity）与可控交易结果（controlled trading outcomes），让受害者产生正常参与市场博弈的错觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导连接钱包、签署离线 Permit 许可或索取充值与身份信息

* **行为序列与强迫交互**：
  1. 高仿站点诱导用户连接端侧 Web3 钱包或向攻击者控制的加密支付基础设施充值，部分欺诈流程同时收集受害者的敏感身份信息与支付信息。
  2. 当连接底层 Wallet Drainer 脚本时，前端触发钱包签名弹窗，诱骗受害者签署 EIP-2612 标准的 `Permit` 离线授权签名（占 2024 年 Drainer 盗币的 56.7%）或修改智能合约所有权/管理权限的 `setOwner` 交易（占 31.9%）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：操控交易结果、虚设提现限制与清空钱包资产

* **行为序列与强迫交互**：
  1. 对于存入资金参与仿冒预测市场交易的受害者，后台通过人为控制交易盈亏结果及设置虚假的提现限制与手续费（artificial withdrawal restrictions and fees），阻止受害者取回任何已存入资金。
  2. 对于签署了 `Permit` 或 `setOwner` 恶意交易的受害者，Drainer 脚本自动调用已获授权或接管的合约权限，重点清扫以太坊链上的质押代币（40.9%）与稳定币（33.5%）等高价值资产。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在受害者充值后，仿冒平台以虚假的市场交易结果、人为设定的提现限制与额外手续费为由阻挠提现，从而阻止受害者追回资金。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Warning: Phishing Operations Are Impersonating Prediction Markets - KnowBe4 Blog](https://blog.knowbe4.com/warning-phishing-operations-are-impersonating-prediction-markets)
  * [Cryptocurrency wallet drainers stole $494 million in 2024 - BleepingComputer](https://www.bleepingcomputer.com/news/security/cryptocurrency-wallet-drainers-stole-494-million-in-2024)
