# [事件] Solana新币兑换与空投界面隐瞒永久委托及权限变更指令洗劫钱包案

* **攻击类型**：Solana 生态原生机制滥用与交易钓鱼（Token-2022 `Permanent Delegate` 永久委托扩展远程销毁 + `SolPhish` 三类特有钓鱼交易：单笔多转 `STMT`、账户权限移交 `AAT` 与系统账户伪装 `ISA`）
* **活跃时间与地区**：2024 年 1 月—2025 年 3 月（Token-2022 永久委托盗毁案发于 2024 年 8 月底—9 月初；`SolPhishHunter` 实证覆盖 2024 年全年至 2025 年初，83.62% 攻击集中于 2024 年 1–6 月，峰值 2024 年 3 月单月达 2,657 笔） · 全球 Solana 生态用户 · `SolPhishHunter` 在 169 个举报/标注钓鱼账号的 262,719 笔历史交易中检出 8,058 笔 `SolPhish` 钓鱼交易，累计造成约 110 万美元（`$1,099,815.98`，单笔均损 `$136.49`）损失，涉及 10,308 种代币；其中 `AAT` 权限转移类仅占交易数 26.51% 却造成 `$812,219.75`（73.85%）损失，最高单笔损失达 `$75,188.51`；另据 ScamSniffer 统计截至 2024 年 1 月，`Rainbow Drainer` 与 `Node Drainer` 已致 3,947 名受害者损失逾 417 万美元
* **涉事软件与样本**：
  * **涉案陷阱代币与平台**：启用 Token-2022 `Permanent Delegate` 扩展的恶意代币 `RED`（另有早期仿盘批量发币诈骗者日发约 50 个代币、单币获利 50–100 美元）；被仿冒/波及的正常交互入口与监测工具包括 `Jupiter`、`pump.fun`、`RugCheck`、`Solscan`、`GoPlus`
  * **关键恶意程序与钓鱼/洗钱账户（`SolPhishDataset`）**：
    * 典型交易哈希：`f2MA…PaiC`（STMT 单笔 5 条 `transfer` 指令盗空 `MUMU`、`IOT`、`Leia`、`ANDY` 及 SOL）、`4GVr…tYAn`（AAT 复合交易：内含 `#3.1 System Program: Assign` 与 `#4.1 Token Program: SetAuthority`）、`43MVswMUJwvjPAZqTPbKmGXaCbqshfQCPnBre9rEaEpmh3CbooYaivVw9k9cyVLSVnztVuBbQhySmQfVXA3AFDqy`（AAT 后续转移交易）
    * 高产/高损核心钓鱼账号：`BNRThTYg9x49JYNkbDUYERb3X7JV2GYcEpFLAUHX5Rep`（AAT，931 次，`$449,934.80`）、`3Bitp9awjSEGE1UumthfF6iogTuTkFhaLBHj3xvK7yQa`（AAT，647 次，`$449,636.13`）、`GaE1XtFQuW3DfNJrsAs5gATT1XeP2K5zipkmUTBqaDfr`（AAT，881 次，`$300,492.35`）、`HbtSzZgPZJabqWgXV9t7S4n6RwkmFuUDze1tQYX22oAP`（AAT/STMT，596 次，`$300,232.50`）、`Gck5PWhKL4Qn87bhFwpL19Y5gkAbFN93GXXsTzuJ1VX4`（STMT，1,639 次）、`GLqfgNJmVYBeT9TrEpvZPf7t79Jd8EFrsCti87RA3bUh`（STMT 洗钱，124 笔转往 16 个地址）、`CaNCU6LiZUKc7Su3avu5jDbdDXdKeAmv625c4M11111`（ISA，1,692 次，`$43,547.25`）、`CompuV3LmCTW7AGGnM6YBftCJkKP3ZKkK1fCAY8L7eM1`（ISA，604 次，`$10,412.65`）
    * 11 个链上钓鱼团伙（前三大团伙 19 个账号，Gang 1 8 账号损失 `$749,879.60`，Gang 2 7 账号，Gang 3 4 个 `11111` 后缀账号损失 `$466,279.20`）
  * **靓号伪造工具与高危指令**：`solana-keygen grind`、`SlerfTools`（`https://slerf.tools/zh-cn/vanity-address-generator/solana`）；`Permanent Delegate` 扩展、`transfer`、`Assign`、`SetAuthority`（`authorityType: "account owner"`）、`advanceNonce`（Durable Nonce 离线延迟执行）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道散布钓鱼诱饵与高热度新币投放

* **行为序列与强迫交互**：
  1. 在 **Token-2022 永久委托骗局**中，诈骗者于 Solana 生态批量发行启用了 `Permanent Delegate` 扩展的新币（如 2024 年 8 月底发行的 `RED` 代币，以及此前每日发射约 50 个短命盘面的代币），吸引用户在 DEX 聚合器（如 Jupiter）中买入或兑换。
  2. 在 **SolPhish 钓鱼链**中，攻击者通过 Twitter（X）、YouTube 与电子邮件等渠道大规模投放假空投（Fake Airdrop）、仿冒项目网站（Fake projects）、免费抽奖（Free lotteries）、高收益承诺（Promises of high returns）、蜜罐（Honeypot）与地址投毒（Address poisoning）链接，并将稳定币（`USDC` 332 次居首、`USDT` 69 次）及热门 Meme 币（`BONK`、`WEN`、`WIF`、`BEER`）设为重点收割目标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼者通过 X、YouTube 与邮件传播虚假空投、仿冒项目官方网站、免费抽奖与高额回报承诺等诱导话术，吸引受害者访问交互前端或参与新币兑换。

![阶段 1 实景（报告原图）：SolPhishHunter 总结的 Solana 钓鱼诈骗三阶段完整攻击流（部署诱饵 → 诱导签名或控权 → 交易获利）](../../../assets/report_screenshots/p3_ff/arxiv-org-e5cadbdeb8_aab007cc.png)

#### 阶段 2：前端交互、兑换记录假象与系统账户靓号伪装

* **行为序列与强迫交互**：
  1. **兑换成功记录麻痹受害者**：一名 Jupiter 社区成员在兑换购买 `RED` 代币后，钱包历史交易记录明确显示已成功收到该代币，但实际点开钱包余额却发现没有任何代币到账。
  2. **系统账号前缀/后缀视觉伪装（ISA）**：由于 Solana 官方系统程序与计算预算程序使用显著的 `11111` 后缀或 `Compu` 前缀（如 `11111111111111111111111111111111`、`ComputeBudget111111111111111111111111111111`），而多数端侧钱包界面在确认弹窗中仅截断显示交互地址的首尾字符，攻击者使用 `solana-keygen grind` 或 `SlerfTools` 批量生成以 `Compu` 开头或以 `11111` 结尾的靓号地址（如 `CaNCU6LiZUKc7Su3avu5jDbdDXdKeAmv625c4M11111`、`CompuV3LmCTW7AGGnM6YBftCJkKP3ZKkK1fCAY8L7eM1`），诱骗用户误以为正在与官方系统组件交互。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者在兑换 `RED` 代币后，端侧钱包历史记录界面确认显示已接收代币（wallet history confirms that you received it）；在 ISA 钓鱼场景中，钱包签名确认框仅展示截断后的伪造首尾字符（如 `Compu...` 或 `...11111`），使受害者误判交互对象为 Solana 官方系统账户。

#### 阶段 3：隐瞒永久委托属性与捆绑高危权限变更指令诱导签名

* **行为序列与强迫交互**：
  1. **隐瞒 Token-2022 永久委托属性**：`RED` 代币在铸造时开启了 Solana Token-2022 标准的 `Permanent Delegate` 扩展，该扩展赋予铸币方对所有持有该代币的关联代币账户（Token Accounts）拥有无限制委托权限，可在无需持币人二次签名的情况下直接销毁或转移任何用户钱包内的该代币；普通用户若未在兑换弹窗中核验 Jupiter 或 RugCheck 的风险警示标识，极易忽略该隐藏权限。
  2. **隐蔽捆绑多重转账或权限转移指令（STMT / AAT）**：Solana 单笔交易支持顺序封装多条独立指令（与以太坊每转移一种代币需单独签一笔不同）。钓鱼页面借此在单次钱包确认弹窗中捆绑多条 `transfer` 指令（`STMT`），或同时嵌入 `System Program: Assign` 与 `Token Program: SetAuthority`（`authorityType: "account owner"`）指令（`AAT`）。
  3. **真实链上 AAT 案例（交易 `4GVr…tYAn`）**：受害者签署后，指令 `#3` 调用未知窃密程序 `GaE1XtFQuW3DfNJrsAs5gATT1XeP2K5zipkmUTBqaDfr`，内联指令 `#3.1` 通过 `System Program: Assign` 将受害者钱包 `73SbxtS2RLxbS6XJVUP9tGCpLpkb99KdJPHb1G3fxmA7` 的 `Owner` 改为该 Drainer Program；紧接着 `#4.1` 通过 `Token Program: SetAuthority` 将代币账户 `DgBttq8jFZeNG57mF1MSmwbCjfeLtN6PZw6i7aCxmGuX` 的 `New Authority` 篡改为攻击者地址 `HbtSzZgPZJabqWgXV9t7S4n6RwkmFuUDze1tQYX22oAP`。
  4. **Durable Nonce 延迟收割变体**：研究还发现 14 笔 STMT 交易滥用了 `advanceNonce` 指令，利用 Solana Durable Nonce 机制绕过 `recent_blockhash` 约 1 分钟（150 个区块）的过期限制，在受害者签完名后不立即转走资产，而是离线留存待日后潜伏收割，降低即时警觉性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Solscan 披露的 AAT 钓鱼交易内部指令，展示 #3.1 System Program Assign 与 #4.1 Token Program SetAuthority 篡改所有权](../../../assets/report_screenshots/p3_ff/arxiv-org-e5cadbdeb8_a531960d.png)

#### 阶段 4：数秒内远程烧毁代币或单笔洗劫全部资产

* **行为序列与强迫交互**：
  1. **永久委托远程销毁收割**：在 `RED` 代币案例中，交易上链仅 **7 秒后**，诈骗者即滥用 `Permanent Delegate` 权限从受害者钱包内部远程销毁（burn）其全部刚买入的代币。据 Jupiter 核心工作组成员 Slorg、PeckShield 与 Beosin 分析，攻击者借此压低外部流通量（float）防止散户抛压、操纵代币供需甚至制造虚假流通量在关联 DeFi 协议套利（部分早期诈骗者单币仅赚 50–100 美元但日发 50 币周入数千美元）。
  2. **STMT 单笔多资产清空（交易 `f2MA…PaiC`）**：攻击者通过包含 5 条 `transfer` 指令的单笔交易，将受害者 `9KCxXiB8AN…ZeWQzebeeK` 钱包内的 `MUMU`（6,096,190.22 枚，`$60.22`）、`IOT`（40,896.00 枚，`$80`）、`Leia`（5,926.48 枚，`$19.36`）、`ANDY`（1,814.56 枚，`$55.21`）及 `SOL` 一次性全部转入 `Ansem Impersonator` 账户。
  3. **AAT 后续资产转移与团伙分赃**：在完成 `4GVr…tYAn` 夺权后，攻击者随即发起转移交易 `43MVsw…FDqy` 将受害者代币转移至多个钓鱼关联地址；研究据此揭示出 11 个分工明确的链上钓鱼团伙，包括星型放散洗钱（Gang 1，以 `3Bit…7yQa` 为核心）与树状/向心归集（Gang 3，统一归集至 `CaNC…1111`）等结构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Solscan 记录的 STMT 钓鱼交易 f2MA…PaiC 单笔洗劫受害者多种代币的余额变动明细](../../../assets/report_screenshots/p3_ff/arxiv-org-e5cadbdeb8_46944d35.png)

---

### 真实样本静态逆向与代码对抗特征

* **`SolPhishHunter` 三类 Solana 特有钓鱼形式化检测规则（arXiv 2505.04094v1 Table II）**：
  * **前置排误条件（Prerequisites）**：排除正常交易所与市场买卖行为（`tx.from ∉ Markets ∧ tx.to ∉ Markets ∧ ¬CONTAINS(tx.log, "buy" ∨ "sell" ∨ "purchase") ∧ tx.from != tx.to`；注：原文表 II 写成合法排误规则，实测中发现 Jito MEV Tip Router `RouterBmuRBkPUbgEDMtdvTZ75GBdSREZR5uGUxxxpb` 与 PYTH 空投临时托管账户 `EuioRpEkSeYhamHfbNAZ6RTpsPx72xh4ro8VBx8JLu7c` 共 5 笔正常 `Assign` 交易被误报，整体精确率达 93.96%）。
  * **STMT（单笔多转窃密）规则**：`(COUNT(TransferIns ∈ tx.inss) > 2) ∧ (COUNT({tb ∈ tx.tokenbalance | tb.balance_pre != 0 ∧ tb.balance_after == 0}) >= 2)`，即单笔交易含 3 条及以上转账指令且至少清零 2 种代币账户余额。
  * **AAT（账户权限转移）规则**：`CONTAINS(tx.inss, AssignIns) ∨ (CONTAINS(tx.inss, SetAuthorityIns) ∧ SetAuthorityIns.authorityType == "account owner")`。
  * **ISA（伪装系统账户）规则**：`CONTAINS(tx.inss, TransferIns)` 且导致某代币或 SOL 余额清零，同时收款地址满足正则 `("Compu.*" ∨ ".*1111")`（正文规则实现为后缀 `11111` 或前缀 `Compu`）。
* **Solana 演进周期与对抗特征**：实证数据显示 Solana 钓鱼演化呈现 `ISA -> STMT -> AAT` 路径——早期依赖低成本的 `11111` 靓号视觉欺骗（生命周期最长可达一年）；随着钱包提示增强，转向配合 Drainer 脚本与 `advanceNonce` 离线延迟执行的 `STMT`；最终演化为隐蔽性更强、单笔危害最惨烈的 `Assign` + `SetAuthority` 账户控制权夺取（`AAT`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scammers have found a way to burn tokens from inside Solana wallets - Cointelegraph](https://cointelegraph.com/news/new-solana-scam-burn-tokens-from-inside-sol-wallets)
  * [SolPhishHunter: Towards Detecting and Understanding Phishing on Solana - arXiv](https://arxiv.org/html/2505.04094v1)
