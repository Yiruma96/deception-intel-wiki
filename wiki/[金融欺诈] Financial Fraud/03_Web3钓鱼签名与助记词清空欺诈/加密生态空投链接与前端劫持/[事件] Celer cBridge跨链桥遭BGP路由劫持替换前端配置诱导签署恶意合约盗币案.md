# [事件] Celer cBridge跨链桥遭BGP路由劫持替换前端配置诱导签署恶意合约盗币案

* **攻击类型**：BGP 路由劫持与前端配置投毒（Web3 跨链桥官方界面劫持诱导恶意合约授权与资产划转）
* **活跃时间与地区**：准备期 2022-08-12 至 2022-08-16，BGP 路由劫持攻击发生于 2022-08-17 19:39 UTC 至 22:12 UTC（实际盗币持续约 3 小时，首笔盗窃发生于 19:51 UTC，最后一笔发生于 21:49 UTC） · 全球多链 DeFi 跨链用户 · 共计波及 32 名受害者，造成 $234,886.65 USD（约 23.5 万美元）资产损失；其中 Ethereum 受害者 7 人、损失 $162,309.81（单名受害者最高损失 $156K USD），BSC 受害者 14 人、损失 $54,109.40，Fantom 受害者 2 人、损失 $13,712.00，Optimism（Optimistic）受害者 2 人、损失 $2,536.69，Polygon 受害者 5 人、损失 $1,708.75，Astar 受害者 1 人、损失 $430.00，Aurora 受害者 1 人、损失 $80.00；Avalanche、Metis、Arbitrum 虽被部署钓鱼合约但实际损失为 $0.00。
* **涉事软件与样本**：
  * **受劫持官方平台与配置子域**：Celer Network 跨链桥官方前端 `cbridge.celer.network`；向 dapp 前端下发各链最新桥接合约地址的配置子域 `cbridge-prod2.celer.network`（IP `44.235.216.69`，原由 Amazon `AS-16509` 的 `44.224.0.0/11` 路由承载）及核心配置接口 `https://cbridge-prod2.celer.network/v1/getTransferConfigsForAll`。
  * **劫持网络基础设施与伪造证书**：恶意 BGP 宣告前缀 `44.235.216.0/24`，AS 路径中出现上游 `AS-209243`（QuickHostUk，IRR 维护者 `MAINT-QUICKHOSTUK`）及源 `AS-14618`（Amazon）；攻击者通过位于拉脱维亚的证书机构 GoGetSSL 为 `cbridge-prod2.celer.network` 签发有效 TLS 证书（区别于 Celer 官方惯用的 Let's Encrypt 与 Amazon 证书）。
  * **攻击者资金与控制地址**：`0xb0f5fa0cd2726844526e3f70e76f54c6d91530dd`（部署全链钓鱼合约）、`0x66140a95d189846e74243a75b14fe6128dbbfcd9`、`0xd85f81d913d6f2f42a7f717cfc661d0b5b064ed8`、`0xe35ca77c9aa17d589f3bd48492f07fc2a140aa9d`、`0x975d9bd9928f398c7e01f6ba236816fa558cd94b`。
  * **多链钓鱼智能合约（CelerPhish）**：
    * Ethereum：`0x2a2aa50450811ae589847d670cb913df763318e8`
    * BSC：`0x5895da888cbf3656d8f51e5df9fd26e8e131e7cf`（另有测试/早期合约 `0x9c8b72f0d43ba23b96b878f1c1f75edc2beec9f9`、`0x11f8c7cdf73b71cd189bb2a7f285dabfe8957f9c`、`0xc8dd7eadef50a659c480c6fa18863e354e12fc4f`）
    * Fantom：`0x458f4d7ef4fb1a0e56b36bf7a403df830cfdf972`、`0x9c8b72f0d43ba23b96b878f1c1f75edc2beec9f9`
    * Polygon / Arbitrum / Avalanche / Astar / Aurora / Optimism / Metis：`0x9c8b72f0d43ba23b96b878f1c1f75edc2beec9f9`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置部署多链钓鱼合约与篡改 IRR 路由注册信息

* **行为序列与强迫交互**：
  1. 2022-08-12 14:33 UTC，攻击者地址 `0xb0f5...30dd` 在 Ethereum 上从混币服务 Tornado Cash 获取初始资金，随后在 14:41 UTC 通过 ChainHop 与 Celer Bridge 将资金陆续跨链分发至 BSC、Polygon、Optimism、Fantom、Arbitrum、Avalanche、Astar、Aurora 和 Metis。
  2. 14:56 UTC 至 19:50 UTC 期间，攻击者在上述 10 条链上逐一部署恶意钓鱼智能合约，并在 BSC、Fantom、Optimism、Arbitrum、Avalanche 和 Ethereum 上使用自备样本代币进行 `token retrieval` 测试（期间先后修复了 BSC 上遗漏代理合约地址、Fantom 上误填 BSC 代理合约地址等部署缺陷）。
  3. 2022-08-16 17:21:13 UTC 与 17:36:15 UTC，攻击者在 Internet Routing Registry（IRR / ALTDB）中创建并更新 `MAINT-QUICKHOSTUK` 相关路由注册记录，新增 `AS-SET209243`（成员包含 `AS209243, AS16509`）及更精细的 `44.235.216.0/24` 路由条目，为次日劫持作铺垫。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：攻击前夕 IRR 路由注册表被写入 AS-SET209243 与 44.235.216.0/24 路由配置日志](../../../assets/report_screenshots/p3_ff/medium-com-fb8112ec66_c7ba72ca.png)

#### 阶段 2：BGP 路由劫持生效与签发有效 TLS 证书

* **行为序列与强迫交互**：
  1. 2022-08-17 19:39:50 UTC，互联网路由表中开始传播更具体的 `44.235.216.0/24` BGP 路由宣告（ASPATH 为 `7018 1299 209243 14618`，经由 `AS-209243` QuickHostUk）。由于 `/24` 比 Amazon 原有的 `44.224.0.0/11` 前缀更精确，发往 `cbridge-prod2.celer.network`（`44.235.216.69`）的全球流量被劫持至攻击者控制的节点。
  2. 2022-08-17 19:42 UTC，攻击者利用流量劫持期间通过域名控制权校验的能力，向 GoGetSSL 申请并成功签发针对 `cbridge-prod2.celer.network` 的合法 HTTPS 证书，使受害者浏览器在访问官方跨链桥前端并拉取后台配置接口时不会触发任何 TLS/SSL 证书告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：RIPE 记录的 2022-08-17 19:39:50 UTC 恶意 BGP Update 宣告 44.235.216.0/24 路由](../../../assets/report_screenshots/p3_ff/medium-com-fb8112ec66_47e8315b.png)

#### 阶段 3：真实官网 UI 下的配置投毒与钱包诱签

* **行为序列与强迫交互**：
  1. 受害者如常打开官方正版域名 `cbridge.celer.network` 界面，选择源链、目标链、代币及跨链金额准备转账或添加流动性。
  2. 官方前端页面在后台请求被劫持的子域接口 `https://cbridge-prod2.celer.network/v1/getTransferConfigsForAll` 获取各链跨链桥智能合约地址。攻击者服务器返回经过篡改的 JSON 配置，将其中的官方桥合约地址静默替换为预设的多链钓鱼合约地址（如 Ethereum 链上指向 `0x2A2aA50450811Ae589847D670cB913dF763318E8`）。
  3. 当受害者在官方页面点击确认发起跨链时，前端基于被投毒的配置拉起钱包插件签名/授权弹窗；由于浏览器地址栏仍为真实官方域名且无任何钓鱼页面外观异常，受害者未逐字核对合约交互地址便点击批准代币授权（Approve）或提交转账交易。
  4. 钓鱼合约通过代理转发机制将非盗窃类只读/辅助调用透明转发给真实 Celer 合约，进一步避免前端界面渲染异常引起怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（欺骗完全依赖官方正版 UI 与有效 HTTPS 证书背书，在无视觉异常的情况下静默替换钱包待签合约目标地址）。

#### 阶段 4：即时资产划转、跨链聚合兑换与混币清洗

* **行为序列与强迫交互**：
  1. 受害者签署授权或发起跨链交易后，钓鱼合约触发重写的 `send()`、`sendNative()`、`addLiquidity()`、`addNativeLiquidity()` 或 `0x9c307de6()`（`stealApprovedTokens`）方法，将受害者授权额度内的 ERC-20 代币或随交易发送的原生资产（如 ETH）直接划转至攻击者钱包（首名受害者于 19:51 UTC 在 Fantom 链被盗，最后一名受害者于 21:49 UTC 在 BSC 链被盗）。
  2. 21:56 UTC Celer 官方推特发布安全事件告警后，恶意 BGP 路由于 20:22–22:12 UTC 期间撤回，Amazon `AS-16509` 于 23:08 UTC 重新宣告 `44.235.216.0/24` 夺回流量。
  3. 攻击者随即在 Curve、Uniswap、TraderJoe、AuroraSwap 等各链 DEX 将被盗代币兑换为原生资产或封装 ETH，全部跨链回流至 Ethereum 后在 Uniswap 统一换为 ETH，并于 22:33 UTC 向 Tornado Cash 存入 127 ETH、次日 01:01 UTC 再存入 1.4 ETH，残留 0.01201403570756 ETH 转入此前与 Binance 存在资金往来的地址 `0x6614...fcd9`。此外约 4 小时后（08-18 02:37 UTC）BSC 上仍有地址 `0xe35c...aa9d` 发生一笔后续关联转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Coinbase TI 统计的各公链受影响人数与被盗金额汇总表](../../../assets/report_screenshots/p3_ff/medium-com-fb8112ec66_990699d4.png)

---

### 真实样本静态逆向与代码对抗特征

* **配置投毒数据结构**：被劫持的 `https://cbridge-prod2.celer.network/v1/getTransferConfigsForAll` 接口返回 JSON 配置，篡改各链对象中的跨链桥合约地址字段，使前端在不修改任何页面代码的情况下直接将用户交互引导至钓鱼合约地址（如 Ethereum 链上的 `0x2A2aA50450811Ae589847D670cB913dF763318E8`）。
* **代理伪装与核心截流接口（基于 Coinbase 逆向字节码分析的 `CelerPhish` 合约）**：
  * **EIP-1822 透明代理转发**：合约在存储槽 `sload(1)` 中初始化保存对应链上的真实 `celerBridge` 合约地址；除以下被显式重写的资金相关方法外，其余所有调用均通过 `fallback()` 内联汇编 `delegatecall` 转发至真实官方合约执行，确保官方 DApp 前端状态读取与日常交互不受干扰。
  * **重写盗币方法签名**：
    * 原生资产直接截流：`sendNative(address _receiver, uint256 _amount, uint64 _dstChainId, uint64 _nonce, uint32 _maxSlippage)` 与 `addNativeLiquidity(uint256 _amount)` 直接校验 `msg.value > 0` 并将原生资产发送至 `attacker` 地址。
    * 授权代币划转：`send(...)` 与 `addLiquidity(address _token, uint256 _amount)` 调用内部 `steal(msg.sender, _token)` 方法，查询受害者的 `IERC20(token).balanceOf(recipient)` 与 `allowance(recipient, address(this))`，取两者较小值通过 `transferFrom(recipient, attacker, ...)` 转走。
    * 遗留授权收割函数：自定义 4 字节函数选择器 `0x9c307de6`（`stealApprovedTokens(address token, address recipient)`），允许攻击者对已向该钓鱼合约授权过额度的指定地址事后触发 `steal(recipient, token)` 清空余额。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Coinbase Security Blog: Celer Bridge BGP Hijacking UI Incident Analysis](https://medium.com/the-coinbase-blog/celer-bridge-incident-analysis-895a9fc77e57)
