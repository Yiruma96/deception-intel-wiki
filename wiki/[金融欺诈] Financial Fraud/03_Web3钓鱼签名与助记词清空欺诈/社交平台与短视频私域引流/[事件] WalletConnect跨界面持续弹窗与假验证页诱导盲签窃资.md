# [事件] WalletConnect跨界面持续弹窗与假验证页诱导盲签窃资

* **攻击类型**：Web3 钱包交互协议层弹窗劫持与授权/助记词钓鱼——涵盖移动钱包集成 WalletConnect 后的跨界面 `eth_sign` 盲签弹窗高频轰炸、高仿 WalletConnect 弹窗直接套取助记词，以及绕过 `SetApprovalForAll` 拦截的“Payzero”零元出售智能合约诱签窃密。
* **活跃时间与地区**：2022 年 8 月至 2023 年 4 月（趋势科技于 2022 年 8 月—12 月链上追踪 Payzero 诈骗；慢雾于 2023 年 1 月 30 日发现 WalletConnect 跨界面弹窗风险并提交漏洞通报，2023 年 2 月—3 月推动 MetaMask 等钱包默认禁用 `eth_sign`）· 全球 Web3 钱包与 NFT 交易用户。
  * **披露定量指标**：慢雾团队实测市面高下载量 20 款主流移动钱包；趋势科技通过链上启发式规则统计显示，仅活跃度最高的 5 个 Payzero 诈骗地址在 2022 年 8 月至 12 月间即触发**超过 3,000 起**诈骗事件，涉及**超过 5,000 枚 NFT**，被盗 NFT 总价值约 **3,000 ETH（约合 360 万美元）**；地下黑产市场中，OpenSea 仿冒钓鱼站点售价约 600 美元，助记词文本提取代码售价约 800 美元，另有 `Deepchecker` 自动化余额核验服务覆盖超过 1,000 个加密资产数据源。
* **涉事软件与样本**：
  * **涉事协议与合约接口**：WalletConnect（基于 `wss` 持久连接的交互协议）、移动钱包内置 DApp 浏览器（DApp Browser）、低级别签名接口 `eth_sign`（盲签）、`SetApprovalForAll` 授权接口、OpenSea `Seaport 1.1` 合约（链上样本交互合约 `0x00000000006c3852cbef3...`）。
  * **慢雾实测存在跨界面自动弹窗响应行为的钱包**：MetaMask（后续在插件 V10.25.0 [2023-02-10] 与移动端 v6.11 [2023-03-01] 默认禁用 `eth_sign` 并增加 DApp URI 校验）、Enjin Wallet、Trust Wallet（通过 Bugcrowd 接收漏洞报告并确认修复）、SafePal Wallet、iToken Wallet。
  * **披露钓鱼域名与链上样本**：假 WalletConnect 助记词钓鱼页 `https://sea.ca-ebt.tech`；Payzero 链上典型样本交易哈希 `0xbc1af6fcd8d6b94b5dc1d62ebb4cff7...`（区块 `1587...`，时间 `Oct-31-2022 08:47:23 PM +UTC`，买家/攻击者地址 `0x0000098a312e1244f31...` 被标记为 `Fake_Phishing7045`，受害卖家 `0x4bd8158b5b260...`，新资产接收地址 `0x56ddeaac56776...`，涉事被盗资产为 `CloneX #9300` ERC-721 NFT 及 `0.054 WETH` / `$83.40`）。
  * **样本哈希**：无已挂载本地二进制样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒私聊引流或恶意 DApp 诱导建立 WalletConnect 连接（接触与引流）

* **行为序列与强迫交互**：
  1. **恶意 DApp 会话建立路径**：受害者通过移动钱包内置的 DApp 浏览器访问钓鱼网站或恶意 DApp，并在页面提示下通过 WalletConnect 与移动钱包建立 `wss` 持久通信会话。
  2. **Payzero 交易引流路径**：攻击者伪装成收购方，在 Twitter 或 Discord 等社交平台主动私信在 OpenSea 等市场上架了高价值 NFT 的持有者，提议脱离官方交易市场、前往其指定的“第三方交易网站”完成收购。
  3. **多签助记词反向诱饵变体**：另有部分攻击者在论坛公开发布多签钱包（multisignature wallet）的助记词并“求助”，诱骗试图捡漏接管钱包的围观者向该地址转入测试资金；由于转移资金需多方密钥签名，受害人转入的测试资金会被永久锁定。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Twitter / Discord 假买家私聊）】**
> * 攻击者通过 Twitter 或 Discord 联系 NFT 卖家，提出向其购买代币并提议通过第三方网站进行交易，以规避市场平台正常校验。

![阶段 1 实景（报告原图）：Web2 账号会话认证与 Web3 密钥签名认证机制对比（揭示签名即授权的攻击面）](../../../assets/report_screenshots/p3_ff/www-trendmicro-com-69e1297dc4_0e55a8c4.png)

#### 阶段 2：切离页面后持久会话保持，或假 WalletConnect 弹窗直接套取助记词（诱导进入与潜伏）

* **行为序列与强迫交互**：
  1. **跨界面持久会话潜伏（SlowMist 披露路径）**：受害者在移动钱包中连接恶意 DApp 后，切换离开 DApp 浏览器界面，返回钱包资产页（`Wallet`）或发现页（`Discover`）。为保证用户体验并避免重复授权，多款钱包（包括 MetaMask、Enjin Wallet、Trust Wallet、SafePal Wallet、iToken Wallet）默认保留 WalletConnect 的 `wss` 持久连接不中断，且未限制来自 DApp 浏览器的弹窗作用域，使后台恶意 DApp 仍能跨界面直接向当前前台页面推送窗口。
  2. **高仿 WalletConnect 助记词钓鱼页（Trend Micro 披露路径）**：在采用地下钓鱼套件搭建的仿冒站点（如 `https://sea.ca-ebt.tech`）中，网页弹出高度仿真的 `WalletConnect` 模态框，提供 `12 words`、`15 words`、`18 words`、`21 words`、`24 words` 助记词长度切换标签与网格输入框，并在底部标注 `Bridge to Metamask`，诱骗缺乏经验的用户误以为“连接钱包”需要直接填写完整助记词。
* **真实诱骗原话 / 界面文案**：

> **【高仿 WalletConnect 钓鱼弹窗界面文案（`https://sea.ca-ebt.tech`）】**
> * `"WalletConnect"`
> * `"12 words"` / `"15 words"` / `"18 words"` / `"21 words"` / `"24 words"`
> * `"Connect Wallet"`（“连接钱包”）
> * `"Bridge to Metamask"`（“桥接至 MetaMask”）

![阶段 2 实景（报告原图）：https://sea.ca-ebt.tech 假冒 WalletConnect 弹窗诱导输入 12/15/18/21/24 词助记词](../../../assets/report_screenshots/p3_ff/www-trendmicro-com-69e1297dc4_1659773f.png)

#### 阶段 3：跨界面高频轰炸 `eth_sign` 盲签弹窗或诱签“零元出售”订单（端内强迫交互与盲签）

* **行为序列与强迫交互**：
  1. **跨界面连续 `eth_sign` 弹窗轰炸**：只要受害人未在钱包内及时手动关闭 `wss` 会话，即使已退出 DApp 浏览器，恶意站点仍会周期性且不间断地发送恶意签名请求（涵盖 `eth_sign` 盲签、授权签名以及特殊智能合约交易签名）。一旦受害人拒绝某个不安全的 `eth_sign` 请求，钓鱼站点会立刻再次推送新的恶意 `eth_sign` 弹窗，利用受害人在钱包其他界面正常操作时的突发弹窗干扰制造误触点击（此外，慢雾指出即使如 MetaMask v6.11 增加了 DApp URI 请求校验警告弹窗，该警告本身仍可能被恶意脚本无限触发，形成拒绝服务 DoS 干扰）。
  2. **Payzero 零成本所有权转移诱签**：由于早期的 `SetApprovalForAll` 授权诈骗已被 MetaMask 等钱包通过技术手段限制且用户有所防备，Payzero 骗局改在第三方钓鱼页引导卖家签署一笔“零价格（zero cost）”出售订单，欺骗受害人在不知情的情况下签下将 ERC-721 / ERC-1155 / ERC-20 代币所有权免费转移给买家或第三方指定地址的协议消息。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当用户拒绝不安全的 `eth_sign` 请求时，只要 `wss` 连接未及时关闭，钓鱼站点即在钱包各界面持续、周期性地重新生成恶意 `eth_sign` 盲签弹窗，在日常操作中干扰诱导误点确认。
> * 在 Payzero 钓鱼页中，交易界面诱导资产持有者“同意”以零对价出售名下数字资产，实为签署免费转移代币所有权的链上消息。

#### 阶段 4：盲签生效、助记词自动验资与链上资产收割（窃密与转移）

* **行为序列与强迫交互**：
  1. **盲签与零元购即时资产过户**：受害人在跨界面干扰中误点签署 `eth_sign` 盲签，或在 Payzero 钓鱼页确认签署订单后，攻击者立即调用合约完成资产转移。例如在趋势科技披露的链上样本（交易哈希 `0xbc1af6fcd8d6b94b5dc1d62ebb4cff7...`）中，标记为 `Fake_Phishing7045` 的买家地址（`0x0000098a312e1244f31...`）通过调用 Seaport 1.1 合约（`0x00000000006c3852cbef3...`），直接将受害卖家 `0x4bd8158b5b260...` 名下的 `CloneX #9300` NFT 转移至新所有者地址 `0x56ddeaac56776...`。
  2. **助记词地下自动化收割**：对于假 WalletConnect 页面骗取或通过窃密软件（如从 iCloud Notes 及文本源批量提取）搜集的助记词，黑产团伙借助 `Deepchecker` 等自动化核验服务（可针对提交的助记词实时检索并监控超过 1,000 个加密资产数据源的余额与估值），随后将钱包内资产一扫而空。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

![阶段 4 实景（报告原图）：Etherscan 链上 Payzero 盗窃交易详情（Fake_Phishing7045 通过 Seaport 1.1 转走 CloneX #9300）](../../../assets/report_screenshots/p3_ff/www-trendmicro-com-69e1297dc4_acb15a93.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: Beware of WalletConnect Phishing Risks in Web3 Wallets - SlowMist](https://slowmist.medium.com/slowmist-beware-of-walletconnect-phishing-risks-in-web3-wallets-229445fb79f1)
  * [Payzero Scams and The Evolution of Asset Theft in Web3 - Trend Micro](https://www.trendmicro.com/en/research/23/a/payzero-scams-and-the-evolution-of-asset-theft-in-web3.html)
