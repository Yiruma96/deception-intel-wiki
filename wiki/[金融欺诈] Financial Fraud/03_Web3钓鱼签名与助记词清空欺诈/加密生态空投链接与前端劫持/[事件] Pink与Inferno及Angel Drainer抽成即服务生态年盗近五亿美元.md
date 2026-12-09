# [事件] Pink与Inferno及Angel Drainer抽成即服务生态年盗近五亿美元

* **攻击类型**：金融欺诈 / Web3 钱包 Drainer 生态与恶意链上签名钓鱼（Signature Phishing，涵盖 `Permit` / `Permit2`、`setOwner`、`approve` / `increaseAllowance` / `increaseApproval`、`setApprovalForAll`、`Transfer` 及 `EIP-7702` 批量授权签名）
* **活跃时间与地区**：2023 年 — 2025 年（核心统计周期为 2024 年 1 月 — 2025 年 12 月，报告发布于 2025 年 1 月 3 日及 2026 年 1 月 3 日） · 全球 EVM 兼容多链（涉及 Ethereum、Arbitrum、Blast、Base、BNB Chain 等） · 2024 年累计被盗约 **4.94 亿美元**（同比增长 67%），波及 **332,000 个受害地址**（同比增长 3.7%），单笔最高被盗 **5,548 万美元**（8 月发生，DAI `setOwner` 代理所有权篡改事件），单笔超 100 万美元的大案达 **30 起**（合计 **1.71 亿美元**）；截至 2024 年底，已知签名钓鱼累计历史损失达 **7.90 亿美元**；2025 年被盗总额回落至 **8,385 万美元**（同比下降 83.0%），受害地址降至 **106,106 个**（同比下降 68.0%），单笔最高 **650 万美元**（9 月 `Permit` 窃取 stETH 与 aEthWBTC），≥100 万美元大案 **11 起**（合计 **2,298 万美元**，占全年 27%）；2024 年 Scam Sniffer 累计扫描超 4,000 万 URL、拦截逾 29 万个恶意域名、监控 2.5 万+钓鱼地址、标记 140 万+钓鱼推文及 58 万+冒充账号
* **涉事软件与样本**：
  * **核心 Drainer 家族**：`Pink Drainer`（2024 年 Q1–Q2 占 28% 市场份额，5 月底宣布退出后份额被 Inferno 吸收）、`Inferno Drainer`（Q1–Q2 占 22%、Q3 升至 43%、2024 年 10 月底宣称退出并由 Angel 接管，长期维持 40%–45% 份额）、`Angel Drainer`（Q1–Q2 占 42%、Q3 占 25%，Q4 接管 Inferno 后二者合计占 45%）、`Acedrainer`（2024 年 Q4 占 20%）、`MS Drainer`（2023 年主要 Drainer 之一）及其他新兴 Drainer（2024 年 Q4 合计占 25%；2025 年老牌退出后由新型 Drainer 填补空白）
  * **托管与域名注册基础设施**：常见托管商为 `Cloudflare`、`Vercel`、`IPFS`；主要域名注册商为 `OwnRegistrar`、`Hostinger`、`NameSilo`、`Tucows`
  * **高危交互与签名方法**：`Permit` / `Uniswap Permit2`、`setOwner`、`approve` / `increaseAllowance` / `increaseApproval`、`setApprovalForAll`、`Transfer`、`EIP-7702 batch`（2025 年 Pectra 升级后出现）
  * **关联波及平台与资产类型**：大额被盗资产覆盖 Staking & Restaking（2024 年占 40.9%）、Stablecoin（33.5%）、Aave Collateral（10.7%）、Pendle Yield（9.3%）等；2025 年大案涉及 `stETH`、`aEthWBTC`、`WBTC`、`aEthUSDT`、`cUSDCv3`、`Uniswap V3 NFTs`、`aPlaUSDT0`、`sUSDf`、`USDe`、`RLB` 等；引流渠道涉及 Google Search、X（Twitter）、Telegram 广告及 Discord 社群

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道引流与高信任入口劫持

* **行为序列与强迫交互**：
  1. **劫持官方与社群入口**：攻击者通过盗取项目官方 Discord 与 X（Twitter）账号、入侵平台前端界面或实施供应链投毒，直接在高信任入口发布钓鱼链接或注入恶意交易请求。
  2. **接管过期链接与投放空投诱饵**：攻击者系统性抢注或接管项目方已过期的 Discord 邀请链接，并依托 X 平台大量虚假冒充账号发布 NFT 或代币空投（Airdrop）活动帖，获取自然流量。
  3. **付费广告与私信精准触达**：在 Google Search、X（Twitter）及 Telegram 投放恶意广告购买搜索/信息流曝光，同时辅以电子邮件、社交媒体与即时通讯（IM）私信定向推送钓鱼站点。
  4. **行情周期联动放量**：攻击活跃度与加密市场行情高度正相关（例如 2024 年 Q1 比特币创历史新高期间损失达 1.872 亿美元、受害者 17.5 万个，3 月单月达 7,520 万美元；2025 年 Q3 ETH 强力反弹期间损失达 3,104 万美元、受害者 39,886 个）。
* **真实诱骗原话 / 界面文案**：原文为年度威胁统计与态势分析报告，未披露具体钓鱼站点逐字界面文案或私信原话，仅转述攻击方利用 NFT/代币空投、过期 Discord 链接接管及社交平台冒充账号作为引流诱饵。

#### 阶段 2：钓鱼站部署与端侧检测绕过

* **行为序列与强迫交互**：
  1. **基础设施批量部署**：将部署有 Wallet Drainer 恶意脚本的钓鱼页面托管于 `Cloudflare`、`Vercel` 或去中心化存储 `IPFS`，并集中通过 `OwnRegistrar`、`Hostinger`、`NameSilo`、`Tucows` 注册大批仿冒域名。
  2. **反分析与黑名单规避**：在钓鱼站点前置 `Cloudflare` 防护或伪造 CAPTCHA 人机验证页面，阻断安全爬虫与自动化检测引擎抓取真实页面载荷；部分变体还利用 XSS 漏洞尝试绕过钱包黑名单校验，或构造与合法智能合约交互的流程降低风控告警。
  3. **前端验证页欺骗**：对于转向恶意软件或凭据窃取的分支渠道，通过伪造验证页面（Fake verification pages）与恶意 Telegram Bot 诱导用户执行额外验证或授权操作。
* **真实诱骗原话 / 界面文案**：原文未披露伪造 CAPTCHA 或钓鱼落地页的具体逐字文案（仅报告其采用伪造 CAPTCHA 页面与伪造验证页面作为检测绕过和欺骗手段）。

#### 阶段 3：诱导连接钱包与恶意签名欺骗

* **行为序列与强迫交互**：
  1. **触发高危签名请求**：受害者在钓鱼网站连接加密钱包后，站点下发隐藏恶意意图的链上或链下签名请求，诱骗受害者确认授权。
  2. **主流签名手法演进（2024–2025）**：
     * **`Permit` / `Permit2` 链下授权（主导手法）**：2024 年大额失窃案中占比达 **56.7%**，2025 年大额失窃案中仍占 **38%**（3 起合计 872 万美元，包括 2025 年 9 月单笔最高的 650 万美元 stETH / aEthWBTC 盗案与 1 月 100 万美元 Uniswap Permit2 盗案）。
     * **`setOwner` 代理所有权篡改**：2024 年大额失窃案中占比 **31.9%**；典型案例发生于 2024 年 8 月，受害者签署针对代理合约（Proxy）所有权修改的 `setOwner` 钓鱼签名，单笔损失 **5,548 万美元**（含 5,500 万美元 DAI）。
     * **传统资产授权与转账签名**：包括 `approve`、`increaseAllowance`（2024 年占 3.5%）、`increaseApproval`（2025 年 5 月导致 313 万美元 WBTC 被盗）、`setApprovalForAll`（2025 年 7 月导致 123 万美元 Uniswap V3 NFT 被盗）及直接 `Transfer`（2024 年占 4.5%，2025 年占 2 起大案合计 487 万美元）。
     * **`EIP-7702` 批量签名滥用（2025 新趋势）**：以太坊 Pectra 升级引入 `EIP-7702` 后，攻击者利用账户抽象特性将多个恶意操作打包进单次签名；2025 年 8 月即出现 2 起单笔超百万美元大案（分别为 154 万美元与 100 万美元，合计 254 万美元）。
  3. **钱包解析与模拟欺骗**：攻击者利用钱包内部的交易/签名标准化（Normalization）处理差异，发起钱包可执行但安全检测层易漏报的签名请求，并通过构造特定调用路径欺骗钱包的交易模拟（Transaction Simulation）预览结果。
* **真实诱骗原话 / 界面文案**：原文未披露钱包弹窗上的具体前端诱骗提示语（仅记录底层诱导签署的方法类型为 `Permit`、`Permit2`、`setOwner`、`approve`、`increaseAllowance`、`increaseApproval`、`setApprovalForAll`、`Transfer` 与 `EIP-7702` 批量签名）。

#### 阶段 4：跨链资产快速抽干与生态接力演进

* **行为序列与强迫交互**：
  1. **瞬时资产转移收割**：一旦受害者签署上述恶意授权或所有权变更交易，Drainer 基础设施立即通过链上调用快速转走质押/再质押代币、稳定币、借贷抵押品（如 Aave 抵押物）、收益凭证（如 Pendle 收益代币）及高价值 NFT；2024 年仅 Ethereum 主网即承接了 85.3% 的大额失窃案例（25 起，合计 1.52 亿美元），BNB Chain、Blast、Arbitrum、Base 亦出现多起百万美元级被盗事件。
  2. **Drainer 生态代际更替**：2024 年 5 月底 Pink Drainer 宣布退出后，其 28% 的市场份额迅速被 Inferno Drainer 吸收；10 月底 Inferno Drainer 宣称退出并由 Angel Drainer 接管运营，二者在 Q4 仍合计占据 45% 份额，同时 Acedrainer（20%）等新套件迅速补位；至 2025 年虽可追踪的 Drainer 签名钓鱼总额下降 83%，但老牌退场后仍有新 Drainer 持续涌现。
  3. **向高危替代手法分流**：2025 年部分高价值攻击转向开发侧与供应链渗透（如 2025 年 2 月 Lazarus 入侵 Safe{Wallet} 开发者机器篡改多签签名界面，导致 Bybit 损失 14.6 亿美元；以及 npm 发布凭据钓鱼投毒、自复制蠕虫与假验证页窃密木马）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字或话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam Sniffer 2024: Wallet Drainers Drain $494 Million](https://drops.scamsniffer.io/scam-sniffer-2024-web3-phishing-attacks-wallet-drainers-drain-494-million)
  * [Scam Sniffer 2025: Crypto Phishing Losses Fall 83% to $84 Million](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
