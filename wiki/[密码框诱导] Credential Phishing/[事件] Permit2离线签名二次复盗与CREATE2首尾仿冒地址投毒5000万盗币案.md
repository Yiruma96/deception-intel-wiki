# [事件] Permit2 离线签名二次复盗与 CREATE2 首尾仿冒地址投毒 5,000 万美元盗币案

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球以太坊与 EVM 链上大户及日常持币用户
* **涉事软件与样本**：`Permit` / `Permit2` 离线签名 Drainer（2025 年占百万级大案损失 38%，单笔最高 `$650` 万）、`CREATE2` 虚荣地址投毒机器人（真实地址 `0xd967fbfd...ebbd16f9` vs 仿冒地址 `0xd967a1c9...92bd16f9`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **Permit2 支线**：通过高仿 DeFi 前端或社媒劫持链接诱导连接钱包，Drainer 后台自动扫描地址内高价值 ERC-20 与质押代币。<br>**地址投毒支线**：全天候监听链上大额或测试转账，毫秒级使用 `CREATE2` 算力生成与受害者常用收款地址**前 3–4 位与后 4–6 位完全一致**的仿冒地址。 | — |
| **2. 诱导进入/下载** | 投毒机器人紧跟在受害者测试转账后立即向其发送 0 值、尘埃转账或 Unicode 伪造代币记录，将仿冒地址植入受害者钱包的「最近交易历史」顶部。 | — |
| **3. 端内强迫交互** | **Permit2 盲签与复盗**：钓鱼页弹出无需消耗 Gas 费的 EIP-712 离线签名框，诱导用户误以为是“登录验证”点击签名；更隐蔽的是，由于 `Permit2` 采用“外部全局授权 + 内部二级授权”双层架构，受害者事后即使撤销了外部代币授权，只要未来在 Uniswap 重新授权 `Permit2`，残留的内部恶意授权仍会瞬间触发**二次复盗**。<br>**缩略地址盲复**：绝大多数钱包 UI 仅展示地址首尾字符（中间折叠为 `...`），受害者在测试转账 12 分钟后直接从交易记录复制仿冒地址发起大额转账。 | — |
| **4. 盗刷/收割** | 2025 年 9 月 `Permit` 离线签名制造单笔 `$650` 万美元大案；2025 年 12 月 19 日地址投毒案受害者在测试转账仅 12 分钟后误将 **49,999,950 USDT**（约 5,000 万美元）直接打入仿冒地址（2024 年同类案亦曾造成 `$6,800` 万 WBTC 误转）。 | — |

### 汇聚信源与样本
* [Chainalysis: Anatomy of an Address Poisoning Scam — $68M WBTC Case (2024-10-23)](https://www.chainalysis.com/blog/address-poisoning-scam/)
* [Scam Sniffer: Introducing Uniswap Permit2 Authorization Management & Secondary Theft Risks](https://drops.scamsniffer.io/introducing-uniswap-permit2-authorization-management/)
* [Scam Sniffer: 2025 Crypto Phishing Annual Report — $8.72M Permit/Permit2 Mega-Thefts (2026-01-03)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
* [Scam Sniffer Live Alert: $50,059 USDT Ethereum Address Poisoning Match (2026-10-28)](https://www.scamsniffer.io/alert/eth/0x61f968d97b91046f0ee488f6e0d6216c978175bfdc5a75b1f5a5995f62093264)
* [ForkLog (citing SlowMist/Lookonchain): Victim Loses 49,999,950 USDT to Address Poisoning 12 Minutes After Test Transfer (2026-11-27)](https://forklog.com/en/what-is-address-poisoning-and-why-do-victims-send-funds-to-scammers/)
