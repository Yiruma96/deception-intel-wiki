# [事件] 苹果商店漏审山寨Rabby Wallet应用诱导iOS用户导入助记词盗取百万美元案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 仿冒官方应用商店钱包客户端窃取助记词与私钥
* **活跃时间与地区**：2023 年 10 月、2023 年 12 月及 2024 年 2 月（2024 年 2 月冒牌应用在 App Store 至少上架存活 4 天，2 月 16 日至 18 日集中暴露，Cointelegraph 于 2024 年 10 月 16 日披露链上追查报告并于 10 月 19 日更新当事人回应） · 全球（波及多国个人加密资产持有者，涉及迪拜及美国执法机构调查） · 涉案金额与波及范围：2024 年 2 月批次中，由受害者公开报告确认的至少 10 个收款地址累计盗取逾 100 万美元（其中被标记为 Rabby Drainer / RD 的地址 `0x652...0371F` 盗取约 152,257 美元，并在 2 月 15 日至 18 日集中收割多名受害者 ERC-20 代币后于 2 月 19 日兑换为 52 ETH、约合当时 151,000 美元，连同其他受害资金与额外 7 ETH 共约 173,000 美元以太坊跨链洗出）；2023 年底前序山寨 Rabby 钱包变体通过至少 2 个关联钱包盗取约 93,000 美元；私家侦探另确认 3 个未公开报案的关联钱包盗取 278,872 美元；另有 3 个通过社媒钓鱼链接等手法作案的关联钱包盗取 93,261 美元；整个与“Konpyl”链上网络关联的骗局系列估算总损失至少 160 万美元（Konpyl 地址截至 2024 年 10 月 4 日持有约 300 万美元加密资产）。个案受害者中，X 用户 `bthemouth` 损失近 14 ETH（当时约 40,000 美元），另有一名受害者向苹果提交工单申诉损失约 5,000 美元，另有受害者报告损失其投资组合的 10%。
* **涉事软件与样本**：
  * **仿冒 iOS 应用**：`Rabby Wallet & Crypto Solution`（App Store 署名开发者：`Solution Development`，伪冒 DeBank 旗下正版 `Rabby Wallet`；正版官方开发者为 Android 端 `DeBank` 与 iOS 端 `DeBank Global Pte. Ltd.`）
  * **涉案链上地址**：Rabby Drainer (RD) 地址 `0x652...0371F`；中转钱包 `0xCE6A...b2Ac5`；Rhino 跨链桥输出接收地址 `0x4E93...c71C2`（收到 173,388 美元 USDT 及 Konpyl 在 2 月至 7 月间分 6 笔转入的近 100,000 美元）；关联核心地址“Konpyl” `0x44Bd…9E480`（曾用 OpenSea 账号名 `Konpyl`，Etherscan 最新转入交易来自被标记为 `Fake_Phishing` 的地址；X 与 Telegram 账号 `@konpyl`，疑似关联 KYC 指向迪拜投资机构 Moonward Capital CEO Konstantin Pylinskiy，但其本人于 10 月 19 日否认涉案并称系遭伪造 KYC 与勒索）；历史关联地址（2020 年 Ledger 骗局）`0x0000…4e9Aba`（LS1）、`0x1111…858eB`（LS2）、Yobit 充值地址 `0x05a8…a21e6`（YB1）与 `0x7e17…873cE`（YB2）、关联地址 `0xBd7D...A2DB7`
  * **洗钱与变现通道**：去中心化交易聚合器 Uniswap 与 1inch、多链跨链桥 Rhino、中心化交易所 OKX 与 Yobit 多充值地址

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：抢占官方审核空窗期与 App Store 伪装上架

* **行为序列与强迫交互**：
  1. DeBank 官方开发的正版 Rabby Wallet iOS 客户端当时尚处于 Apple App Store 审核积压流程中，尚未正式上架。
  2. 攻击者利用官方 iOS 客户端缺失的时间窗口（早在 2023 年 10 月与 12 月即曾两次短时潜入 App Store，并于 2024 年 2 月再次提交过审），将仿冒应用上传至苹果官方应用商店。
  3. 该山寨应用在 App Store 以高度相似的标识与名称长期存续：版本记录显示其在 2024 年 2 月至少已上架 4 天，甚至在多名受害者持续向苹果举报后仍未即时下架。
* **真实诱骗原话 / 界面文案**：

> **【App Store 应用商店仿冒上架信息】**
> * 应用展示名称：`Rabby Wallet & Crypto Solution`（仿冒 DeBank 旗下 Rabby Wallet 名称与品牌形象）
> * 开发者署名：`Solution Development`

#### 阶段 2：借助官方商店信任背书诱导搜索与下载安装

* **行为序列与强迫交互**：
  1. 桌面端 Rabby 钱包用户及加密资产投资者（包括 NFT 收藏者 `bthemouth` 等）在 iPhone 上访问 Apple App Store 搜索“Rabby Wallet”，发现上述冒牌应用并直接下载安装。
  2. 多名受害者事后表示，由于对 Apple App Store 严格审核流程具有天然信任，下载时未核对开发者主体是否为 `DeBank Global Pte. Ltd.`，也未通过项目方官网跳转核验链接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用商店详情页的具体宣传文案。

#### 阶段 3：模拟钱包导入界面诱骗输入助记词

* **行为序列与强迫交互**：
  1. 受害者启动安装在 iOS 设备上的 `Rabby Wallet & Crypto Solution`，应用界面在外观与交互上仿冒 `@Rabby_io` 官方钱包的常规初始化与导入流程。
  2. 受害者在不知情的情况下，将自己原有桌面端或主用多链加密钱包的助记词（Seed Phrase）直接输入或导入该山寨应用。
  3. 助记词一经提交，伪造客户端即将密钥凭证外传至攻击者后台控制的自动化盗币脚本（`drain bot`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 据多名受害者向 Cointelegraph 与社区通报，该应用外观高度仿冒 `@Rabby_io` 官方钱包并引导用户将现有助记词导入移动端钱包以使用账户资产（原文转述，未直接引述端内表单字段原文）。

#### 阶段 4：自动化脚本清空资产与跨链混币收割

* **行为序列与强迫交互**：
  1. **即时/持续盗空账户**：受害者在伪造应用内导入助记词后约 20 至 30 分钟内打开电脑端正版 Rabby 钱包，即发现账户余额几乎归零；受害者 `bthemouth` 称攻击者在其账户内植入了自动化盗币脚本（`drain bot`），不仅转走其接近 14 ETH（约合 40,000 美元）等大部分资产，且在事发数月后该脚本仍处于激活监控状态。另有受害者损失约 5,000 美元，或损失其总投资组合的 10%。
  2. **批量收割与 DeFi 兑换**：2024 年 2 月 15 日至 18 日期间，Rabby Drainer（`0x652...0371F`）持续清空多名受害者地址内的 ERC-20 代币；2 月 19 日攻击者利用 Uniswap 和 1inch 将赃款兑换为 52 ETH（当时价值约 151,000 美元）。
  3. **跨链桥清洗与交易所分散充值**：同日上述 52 ETH 转入中转钱包 `0xCE6A...b2Ac5`，连同 `bthemouth` 被盗资金及额外 7 ETH（共计约 173,000 美元以太坊）汇入多链跨链桥 Rhino，再由接收地址 `0x4E93...c71C2` 在三笔交易中提取 173,388 美元 USDT（首笔在存入约 10 分钟后到账），随后分散转入 OKX 等中心化交易所多个充值地址。
  4. **以赃款注资反溯源**：调查人员披露，该团伙不从固定主钱包向新盗币地址打入 Gas 费，而是直接从其他受害者被盗钱包向新攻击地址注资以切断首笔入账链上关联；链上追踪显示 `0x4E93...c71C2` 在 2 月至 7 月间另分 6 笔收到“Konpyl”钱包（`0x44Bd…9E480`）转入的近 100,000 美元，从而将 2024 年 2 月、2023 年底山寨 Rabby 案及历史钓鱼/2020 年 Ledger 骗局串联为总额逾 160 万美元的长期作案网络。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字；该阶段主要表现为链上自动化资产转移与跨链清洗操作。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Rabby Wallet scam linked to Dubai crypto CEO and many more victims - Cointelegraph](https://cointelegraph.com/magazine/rabby-scammer-konpyl-crypto-ceo-mountain-victims)
  * [Apple yet to remove fake Rabby Wallet app as users report being drained - TradingView](https://tw.tradingview.com/news/cointelegraph:2620a4c57094b:0-apple-yet-to-remove-fake-rabby-wallet-app-as-users-report-being-drained)
