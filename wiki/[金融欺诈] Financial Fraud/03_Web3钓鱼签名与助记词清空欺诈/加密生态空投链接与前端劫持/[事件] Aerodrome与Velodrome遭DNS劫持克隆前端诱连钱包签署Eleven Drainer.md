# [事件] Aerodrome与Velodrome遭DNS劫持克隆前端诱连钱包签署Eleven Drainer

* **攻击类型**：金融欺诈 · Web3 去中心化交易所（DEX）域名 DNS 劫持、前端页面一比一克隆与恶意钱包签名窃密（Drainer）
* **活跃时间与地区**：2025 年 11 月 21 日（20:11 UTC 篡改 DNS 记录，21:31 UTC Blockaid 监测到恶意交易模式，21:32 UTC 恶意域名分类信号全网传播，22:07 UTC 出现首起用户报告，22:40 UTC 更换域名服务器启动修复；Blockaid 扫描截图记录时间为 2025 年 11 月 22 日 05:49 UTC） · 全球（Base 链 Aerodrome 与 Optimism 链 Velodrome 生态用户） · 定量指标：9 个攻击者控制地址共计窃取约 **$700K**（约 70 万美元，全部来自未能及时收到 Blockaid 网络告警的外部用户）；Blockaid 客户数据网络共计拦截并保护约 **$3.5M**（约 350 万美元）资金免遭盗刷，其中 **408 名用户**在连接钱包时收到告警、**491 名用户**在积极签署交易时收到告警
* **涉事软件与样本**：
  * **遭劫持官方主域名**：`aerodrome.finance`、`velodrome.finance`
  * **恶意载荷家族与注入脚本**：`Eleven Drainer`（前端注入脚本 `eleven.js`）
  * **报告截图披露的网络交互域名（Network Interactions）**：`el-flkfwlekfseww.click`（恶意交互域名），以及页面同时交互的节点与基础设施域名 `api.ipify.org`、`api.web3modal.org`、`lb.drpc.live`、`public-bsc.nownodes.io`、`pulse.walletconnect.org`、`rpc.walletconnect.org`、`raw.githubusercontent.com`、`fonts.googleapis.com`、`fonts.gstatic.com`
  * **攻击者链上资产归集**：9 个攻击者控制地址（原文未披露具体地址哈希）
  * **涉事交互钱包与拦截生态**：MetaMask、Coinbase Wallet、Ledger、Trezor、Rainbow、Fireblocks

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DNS 记录篡改与可信域名流量劫持

* **行为序列与强迫交互**：
  1. 2025 年 11 月 21 日 20:11 UTC，攻击者篡改了两大龙头去中心化交易所 `aerodrome.finance` 与 `velodrome.finance` 官方主域名的 `SOA`、`NS`（域名服务器）和 `A` 记录。
  2. 底层智能合约与协议核心逻辑并未遭到入侵或漏洞利用，整个攻击完全发生在用户高度信任的 DNS 解析与网页前端层。
  3. 当用户如常在浏览器地址栏输入或通过日常书签访问真实官方域名时，遭篡改的 DNS 解析直接将请求静默重定向至攻击者部署的克隆前端服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：一比一克隆 DEX 前端诱导连接钱包

* **行为序列与强迫交互**：
  1. 克隆前端完全复刻了 Aerodrome 与 Velodrome 的官网视觉布局、代币兑换面板（Sell / Buy）及 MetaDEX 品牌介绍文案，使用户无法从外观和域名栏察觉任何异常。
  2. 页面在右上角及兑换面板底部主按钮位置提供正常的钱包连接入口，诱导用户在预期执行常规流动性兑换或存款操作的语境下连接个人 Web3 钱包（如 MetaMask、Coinbase Wallet、Ledger、Trezor、Rainbow 等）。
* **真实诱骗原话 / 界面文案**：

> **【克隆 Velodrome 兑换前端界面文案（来自报告实测截图）】**
> * `"Swap, deposit, take the lead"`（兑换、存款、抢占先机）
> * `"Sell"` / `"Buy"`（卖出 / 买入）
> * `"Connect"` / `"Connect wallet"`（连接 / 连接钱包）
> * `"A durable foundation — Velodrome is the world's first MetaDEX, combining elegant design, intelligent incentives and battle-tested technology to deliver the next generation of liquidity infrastructure."`（稳固基石——Velodrome 是全球首个 MetaDEX，将优雅设计、智能激励与经受实战检验的技术相结合，打造下一代流动性基础设施。）

![阶段 2 实景（报告原图）：左图展示遭劫持的 velodrome.finance 克隆兑换前端界面及诱导点击的 Connect wallet 按钮；右图 Chrome DevTools Sources 面板显示同域下已注入恶意脚本 eleven.js 及反调试代码](../../../assets/report_screenshots/p3_ff/blockaid-io-206dc3d8bf_c96f844d.png)

#### 阶段 3：克隆前端注入 Eleven Drainer 触发恶意交易签名

* **行为序列与强迫交互**：
  1. 用户在克隆前端连接钱包（截图中可见已连接地址 `0x3E57...08CD`）并准备执行兑换（`Swap`）操作时，页面后台加载的 `Eleven Drainer` 恶意脚本（`eleven.js`）在用户无感知的情况下接管交易构造流程。
  2. 克隆页面向用户钱包推送由 `Eleven Drainer` 生成的恶意交易签名请求，伪装成正常的兑换或协议授权交互，诱导用户在钱包弹窗中确认签署。
  3. 21:31 UTC，Blockaid 通过其覆盖超 90% 主流 Web3 钱包（每月模拟验证超 5 亿笔链上交易）的客户数据网络关联检测到异常恶意交易模式；21:32 UTC 即在全网将 `aerodrome.finance` 与 `velodrome.finance` 标记为恶意并向集成钱包（MetaMask、Coinbase Wallet、Ledger、Trezor、Rainbow、Fireblocks 等）推送实时风险警告，在钱包连接阶段拦截提示 408 名用户、在签名阶段拦截提示 491 名用户。
* **真实诱骗原话 / 界面文案**：

> **【克隆前端诱导触发交易按钮文案（来自报告扫描截图）】**
> * `"Swap"`（兑换——克隆前端在钱包连接后展示常规兑换操作按钮，实则底层嵌入恶意代码）

![阶段 3 实景（报告原图）：Blockaid 安全扫描面板将 https://velodrome.finance/ 标记为 Malicious（扫描时间 Nov 22, 2025 5:49:29 AM），提示嵌入已知恶意代码并列出了包含 el-flkfwlekfseww.click 在内的 Network Interactions 交互域名](../../../assets/report_screenshots/p3_ff/blockaid-io-206dc3d8bf_58bd2294.png)

#### 阶段 4：钱包资产盗刷与跨地址资金归集

* **行为序列与强迫交互**：
  1. 处于 Blockaid 告警覆盖范围之外且未能及时收到预警的受害者，在克隆前端的“正常兑换”假象下签署了 `Eleven Drainer` 构造的恶意交易或授权请求。
  2. 资产随后被直接转移至攻击者控制的 9 个链上地址，造成约 70 万美元（`~$700K`）资金损失；直至 22:07 UTC 首起用户报告提及页面被注入恶意代码，22:40 UTC 官方开始替换受损域名服务器并推进应急修复。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DNS 与前端分离式劫持机制**：攻击未触及 Aerodrome 与 Velodrome 的链上智能合约与协议代码，而是直接修改 `aerodrome.finance` 与 `velodrome.finance` 的 `SOA`、`NS` 和 `A` 记录，将真实域名流量切换至承载 `Eleven Drainer` 的克隆前端，借由合法域名的既定信任规避传统钓鱼域名识别。
* **浏览器端注入脚本与反调试对抗（源自报告 DevTools 实测截图）**：
  * 克隆站点的 Chrome DevTools `Sources` 面板显示，在 `velodrome.finance` 域名资源下嵌入了恶意脚本 `eleven.js`，同时存在 `inline/injected` 路径下的 `webauthn-listeners.js` 及多个后台脚本 `contracts-worker-CxaPI8cy.js`、`execution-worker-bmyeyoc6.js`。
  * `eleven.js`（第 33 行附近）采用代码混淆、单字母变量及字符串解码表（如 `U[5]`、`rt[s]`、`case n(92) + U[42]:`），并在构造函数与方法体中植入 `debugger` 断点陷阱阻止安全分析人员动态调试：

```javascript
function yv() {}
debugger; class Phe {
  #e;
  #t;
  constructor(e, t) {
    debugger; Ae(this.#e = e, this.#t = t)
  }
  #r(e) {
    function t(n) {
      var s = 'F<XtsISmPrNgzk@V1,GCd{3pLUyox?Y-...'
```

* **外联网络交互特征（源自报告扫描截图 Network Interactions）**：受劫持前端在运行时向可疑域名 `el-flkfwlekfseww.click` 发起交互，并结合 `api.ipify.org` 获取访问者 IP 信息，同时调用 `api.web3modal.org`、`pulse.walletconnect.org`、`rpc.walletconnect.org`、`lb.drpc.live`、`public-bsc.nownodes.io` 及 `raw.githubusercontent.com` 等公共节点与接口完成钱包会话与链上状态读取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Blockaid: Containing the Aerodrome & Velodrome DNS Frontend Attack](https://blockaid.io/blog/how-blockaids-customer-data-network-contained-the-aerodrome-dns-attack)
