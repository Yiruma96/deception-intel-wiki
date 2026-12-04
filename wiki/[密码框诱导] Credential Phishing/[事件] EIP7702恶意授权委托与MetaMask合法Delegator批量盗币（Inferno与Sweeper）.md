# [事件] EIP-7702 恶意授权委托与寄生合法 MetaMask Delegator 批量盗币（Inferno Drainer & Sweeper）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 全球以太坊 Pectra 升级后 EVM 钱包与交易所热钱包生态
* **涉事软件与样本**：`Inferno Drainer`（寄生合法 `MetaMask: EIP-7702 Delegator` `0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`、备用 C2 `mwpt9h-gc0d1q-shutter-88a0609b.koyeb.app`）、自动化清扫合约族（`CrimeMulticall`、`Porwarder`、`CrimeEnjoyor` 占早期 7702 委托 97%+）及朝鲜 `TraderTraitor` 攻破 `Binance 14` 热钱包事件

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 借被劫持官方社媒账号、Discord 高仿 `Collab.Land` 验证机器人或空投站点引流，宣称独家空投或钱包升级激励诱导连接 EVM 钱包。 | **【高仿空投领取与假 Discord 验证按钮】**<br>空投页面：「Exclusive airdrop」「First ever company airdrop」<br>假 `Collab.Land` 按钮：「Let's go」 |
| **2. 诱导进入/下载** | 2025 年 5 月以太坊 Pectra 升级引入 `EIP-7702` 后，攻击者不再仅诱导普通代币 Approve，而是诱导受害者对紧凑的 `EIP-7702` 授权元组或批量委托交易签名（部分路线甚至**不将 EOA 委托给恶意合约，而是寄生受害者此前已授权的合法 MetaMask Delegator 合约**彻底绕过反钓鱼黑名单）。 | — |
| **3. 端内强迫交互** | 受害者误将无需 Gas 的账户委托签名当作普通登录/领空投确认点击签署；EOA 代码字段随即被写入持久委托指针 `0xef0100 || address`（若 `chain_id=0` 还可跨链重放），攻击者借助 7702 批量调用特性在**单笔交易内完成全钱包多代币批量授权与自动扫币**。 | — |
| **4. 盗刷/收割** | 2025 年 5 月 `Inferno Drainer` 单笔借合法 Delegator 盗走 `$146,551`，8 月 2 起 `EIP-7702 batch` 大案再卷走 `$254` 万；2026 年 10 月朝鲜 `TraderTraitor` 更在单笔 Type-4 交易中打包 **50 个**预签 `EIP-7702` 授权，瞬间扫走币安热钱包约 **25 亿美元**（跨链总案值 63.6 亿美元）。 | — |

### 汇聚信源与样本
* [Group-IB: Inferno Drainer Scam Deep Dive (2024-01-16)](https://www.group-ib.com/blog/inferno-drainer/)
* [Check Point Research: Inferno Drainer Reloaded — Fake Collab.Land & $9M+ Stolen (2025-05-07)](https://research.checkpoint.com/2025/inferno-drainer-reloaded-deep-dive-into-the-return-of-the-most-sophisticated-crypto-drainer/)
* [arXiv:2512.12174 — EIP-7702 Phishing Attack Empirical Analysis (2025-12-13)](https://arxiv.org/abs/2512.12174)
* [Scam Sniffer: 2025 Crypto Phishing Report — EIP-7702 Batch & Permit2 Losses (2026-01-03)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
* [SlowMist (慢雾): 2025 区块链安全与反洗钱年度报告 — Inferno 滥用合法 MetaMask EIP-7702 Delegator 剖析 (2026)](https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(CN).pdf)
* [Blockaid & TRM Labs: Binance $6.36B Hack & EIP-7702 Sweeper Delegation Analysis (2026-10-29)](https://blockaid.io/blog/binance-55b-hack-using-advanced-ai-models-blockaid-detects-the-biggest-theft-in-crypto-history)
