# [事件] 比特币Ordinals铭文假铸造网页利用PSBT可读性盲区诱导盲签零价转走资产

* **攻击类型**：金融欺诈 · 比特币 Ordinals 与 BRC-20 生态欺诈风险、中心化索引器双花攻击与 PSBT 链下交易安全风险
* **活跃时间与地区**：2023 年 3 月（BRC-20 标准提出）– 2023 年 12 月（CertiK 报告披露多起安全事件） · 全球比特币 Ordinals 与 BRC-20 用户 · 2023 年 4 月 24 日 UniSat 遭遇双花攻击损失超 `100 万美元`；2023 年 12 月 7 日 Binance 因 BRC-20 Pinning 攻击暂停 `ORDI` 提现 `3 小时`；比特币全网未确认交易峰值一度超过 `27 万` 笔，Arbitrum One 于 12 月 15 日因铭文流量激增发生约 `78 分钟` 宕机
* **涉事软件与样本**：涉及标准与协议包括 Ordinal Theory、BRC-20（由 `@domodata` 于 2023 年 3 月提出）、SegWit、Taproot（Schnorr 签名与 MAST/Tapscript）、BIP 174 部分签名比特币交易（PSBT）及衍生协议 Atomicals ARC-20、Runes、Taproot Assets；典型钱包与二级市场为 `UniSat` 钱包（UniSat Wallet）与 `UniSat Marketplace`、代表代币 `ordi`；原文未披露具体钓鱼域名、恶意合约哈希或独立前端样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

**信源边界说明**：当前关联的权威原文为 CertiK 发布的《Ordinals and the BRC-20 Standard: Overview and Risk Analysis》，正文系统梳理了 Ordinals/BRC-20 底层技术（SegWit/Taproot）、BIP 174 PSBT 二级市场交易流程，以及 BRC-20 生态内的低门槛发币欺诈风险（Scam Risks）、中心化索引器抢跑与双花攻击、协议层 Pinning 攻击；**原文未披露仿冒铭文铸造前端网页或钱包 PSBT 零价盲签弹窗的具体逐字文案**。

#### 阶段 1：生态背景与低门槛代币发行接触（Ordinals 铭刻机制与 BRC-20 虚假项目泛滥）

* **行为序列与强迫交互**：
  1. BRC-20 标准借助比特币 `SegWit`（将数字签名作为见证数据 witness data 移至交易末尾，将最大区块权重扩展至 `4 vMB`）与 `Taproot`（引入 Schnorr 签名与 MAST/Tapscript，支持将更多数据写入交易见证段），基于 Ordinal Theory 对最小单位聪（satoshi）按挖矿顺序编号，并通过 Taproot script-path spend scripts 的「信封（envelope）」结构将 JSON 文本、图像等原始数据直接铭刻（Inscribe）在链上。
  2. 由于创建 BRC-20 代币无需挖矿，门槛极低——仅需使用 Ordinal 钱包在交易中附加定义代币名称（ticker）、最大供应量、单次铸造上限（mint limit）及精度（decimal precision）的 JSON 文件完成部署（Deploy）与铸造（Mint），再通过转移铭文移动对应 UTXO 即可流通。
  3. 极低的发币门槛导致大量低质量代币与诈骗项目（Scams）涌入市场，普通用户极难区分合法项目与欺诈性项目；同时若铭文服务商（Inscription service）在向用户分发前先为自己抢先铸造代币，还会引发不公平分发风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：非隔离见证（non-SegWit）与隔离见证（SegWit）区块交易及见证签名结构对比图](../../../assets/report_screenshots/p3_ff/www-certik-com-d0fff49254_0f86687c.png)

![阶段 1 实景（报告原图）：传统比特币 ECDSA 签名与 Taproot Schnorr 签名结构对比图](../../../assets/report_screenshots/p3_ff/www-certik-com-d0fff49254_161e5c59.png)

#### 阶段 2：钱包接入与中心化索引依赖（Off-chain Indexer 与托管信任面）

* **行为序列与强迫交互**：
  1. 与以太坊 ERC-20 将余额存储在链上不同，BRC-20 代币依赖中心化链下索引器（Centralized indexer）解析 JSON 铭文并在链下数据库中记录用户余额，用户需借助 `UniSat` 等专用钱包或中心化交易所（CEX）进行 UTXO 追踪与交易管理。
  2. 对链下索引器与托管方的高度依赖引入了索引逻辑缺陷与双花风险：2023 年 4 月 24 日，`UniSat` 即因索引器相关漏洞遭遇双花攻击（Double-spending attack），造成超过 `100 万美元` 的资金损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二级市场 PSBT 链下签名交互（BIP 174 多步签名流转机制）

* **行为序列与强迫交互**：
  1. 在 `UniSat Marketplace` 等 BRC-20 二级交易市场中，铭文资产交换普遍采用 BIP 174 定义的**部分签名比特币交易（PSBT）**标准。
  2. PSBT 交换标准流程包含六个角色与阶段：创建者（Creator）发起未签名交易 → 更新者（Updater）为每笔输入补充必要信息 → 签名者（Signer）使用私钥（含硬件钱包等离线签名设备）对链下 PSBT 进行签名 → 合并者（Combiner）合并部分签名的 PSBT → 终结者（Finalizer）确保签名完整 → 广播者（Broadcaster）将完整签名交易广播至比特币网络。
  3. 卖家预先在链下签署一份 PSBT 订单并由市场托管，允许任意买家通过支付指定数额的 BTC 补全交易并触发上链成交；CertiK 报告指出 PSBT 标准虽然支撑了去中心化撮合与硬件钱包离线签名，但在跨钱包兼容性、功能完善度与易用性方面仍有待持续改进。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：协议层阻断与资产风险暴露（Pinning 攻击与拥堵冲击）

* **行为序列与强迫交互**：
  1. 在协议层攻击案例中，2023 年 12 月 7 日爆发针对 BRC-20 的 **Pinning 攻击（BRC-20 Pinning Attack）**：攻击者向交易所发起一笔包含其全部账户余额的转移铭文交易，阻碍交易所正常处理交易，直接导致币安（Binance）被迫暂停 `ORDI` 提现长达 `3 小时`。
  2. 此外，铭文交易体积远大于常规转账，导致比特币链上未确认交易一度积压超过 `270,000` 笔、手续费飙升；相关铭文热潮甚至波及以太坊二层网络 Arbitrum One，于 12 月 15 日引发持续约 `78 分钟` 的网络拥堵宕机（期间每个区块仅能处理两笔交易）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CertiK: Ordinals and the BRC-20 Standard: Overview and Risk Analysis](https://www.certik.com/blog/ordinals-and-the-brc-20-standard-overview-and-risk-analysis)
