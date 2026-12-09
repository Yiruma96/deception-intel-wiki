# [事件] EIP-7702 恶意授权委托与寄生合法 MetaMask Delegator 批量盗币（Inferno Drainer & Sweeper）

* **攻击类型**：密码框诱导 / 加密钱包账户委托与授权签名钓鱼（Discord 过期邀请劫持与假 `Collab.Land` 验证、短命假代币合约、`EIP-7702` 持久委托授权、`Permit/Permit2` 盲签及热钱包签名基础设施劫持）
* **活跃时间与地区**：2022 年 11 月–2026 年 10 月 · 全球 30 余条 EVM 兼容链（以太坊、BSC、Arbitrum、Optimism、Polygon、Base、Avalanche 等）与交易所热钱包生态 · `Inferno Drainer` 2022–2023 年盗币超 **8,000 万美元**（关联 **16,000+** 钓鱼域名、仿冒 **100+** 加密品牌），截至 2024 年 5 月自宣累计窃取超 **2.5 亿美元**；2024 年 9 月–2025 年 3 月再增 **30,000+** 受害钱包与 **1,190** 个关联代理地址、损失超 **900 万美元**（单笔最大盗走 1,078 亿枚 PEPE，案发时估值超 **120 万美元**）；2025 年 5 月以太坊 Pectra 升级上线 `EIP-7702` 后，arXiv 实证研究测得全网超 **15 万次**委托授权与执行事件、涉及 **2.6 万个**地址，早期委托高度集中于 `CrimeMulticall`、`Porwarder`、`CrimeEnjoyor` 等黑产清扫家族（占 **97%+**），2025 年 5 月 `Inferno` 寄生合法 `MetaMask Delegator` 单笔盗走 **146,551 美元**，8 月两起 `EIP-7702 batch` 大案再卷走 **254 万美元**；2026 年 10 月 29 日朝鲜 `TraderTraitor` 利用单笔 Type-4 交易打包 **50 个** `EIP-7702` 授权扫空币安 `Binance 14` 热钱包约 **25 亿美元**（跨链总案值约 **63 亿–63.6 亿美元**，其中约 **30 亿美元**被冻结）
* **涉事软件与样本**：
  * **恶意家族与分账平台**：`Inferno Drainer`（Telegram `@Mr_inferno_Drainer` ID `5600090206`、`@Inferno_Drainer_AdBot` ID `5655532486`；管理面板 `inferno-drainer[.]com`、`dfgdfgqg[.]com`）、`CrimeMulticall`、`Porwarder`、`CrimeEnjoyor`、朝鲜 `TraderTraitor` 自动化 Sweeper 合约
  * **高仿诱饵与重定向/落地钓鱼域名**：假 Discord `Collab.Land` 重定向网关 `roles-collab[.]com`、`org.redirect-302[.]com`；轮换落地域名 `collab.land-wl[.]com`、`collab-layer0-land[.]com`、`collab-xlm-land[.]com`、`collab-dao-land[.]com`、`collab-mpc-land[.]com`、`collab-dash-land[.]com`、`collab-lands[.]com`、`collab-gn-land[.]com`、`collab-sol-land[.]com`、`collab.land-verifys[.]com`、`collab-asset-land[.]com`、`collabland-eth[.]com`、`collab.fork-land[.]com`；假 `$TRUMP` 空投站 `airdop-trump[.]com`；早期白名单钓鱼站 `shardeum-whitelist[.]com`、`zkcync[.]xyz` 等 **16,000+** 域名
  * **链上配置合约与核心收割/委托地址**：
    * **寄生合法委托合约**：`MetaMask: EIP-7702 Delegator`（`0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`）
    * **Inferno 链上配置合约（BSC）**：`RemotePatchConfig`（`0x158862Ec60B7934f1333e53AC1e148811A2E3BeB`）、加密 C2 存储合约（`0xd24aeC3254652B0ab565E41A945b491e98Bb5FFC`、`0x72cD63650700E5395f4aB238cecD18497A33a83e`、`0xe9d5f645f79fa60fca82b4e1d35832e43370feb0`）与 `Multicall3`（`0xca11bde05977b3631167028862be2a173976ca11`）
    * **Inferno 资金归集与短命合约（Ethereum）**：`StorageContract`（`0x0000E23aBdC862a1911d77904e77Fdb378D00000`）、`Receiver`（`0x000037bB05B2CeF17c6469f4BcDb198826Ce0000`）、`factoryContract`（`0xed0e416e0fEEA5b484ba5c95d375545AC2b60572`）、多签/批处理合约 `0x0B7A19c3d261dcEeb6ed3b2023B07b6cc4E60543`、Fake Token 样本（如 `0x000061cf8922f785d356f046b10b11431be60000`、`0x00002687313C403c002143b6c9A521c39EEf0000` 等 **500+** 同字节码短命合约）及管理地址 `0x0000db5c8B030ae20308ac975898E09741e70000`
    * **Binance 14 EIP-7702 攻击链地址**：操作员地址 `0x7C8601d4645b93cea45F71e118A729332e6B5CA0`、未开源 Sweeper 合约 `0x63e842B054Bd624a465454D533C33F573e9c6fAe`、受害热钱包 `Binance 14`（`0x28C6c06298d514Db089934071355E5743bf21d60`）、归集地址 `0x5227f603C1eE34CE3C06eFe6477003BDfCCB2f8c`
  * **C2 与脚本样本（SHA-256，来自 Group-IB & Check Point）**：`sharp-dev-40d.ivx9ctza.workers[.]dev`、`quick-net-6bd.cz53l1or.workers[.]dev`、`mwpt9h-gc0d1q-shutter-88a0609b.koyeb[.]app`、`njc21n-vi8z47-jaatcom822-eb36cf51.koyeb[.]app`、`dfuykhndfkhjdfnkdfhbdfkjhdbhkf[.]com` 等；`flies.zip`（`d72c65832b78eac498973efbc617486ea981cb6a2efe477e2887ac4142a50c1e`）、`files.zip`（`c000fe851a6c81056e617d3132bcdc741b8a9a715f59b3d0f304816ffc8f397c`）、`coinbase-wallet-sdk.js`（`883afe469b8706938f681b78750974b5daa373befe51f91eba6e9cb0a18d8238`）、`seaport.js`（`7e9952bf40a202b4d047ea5157e5c67930667d29749dcecfd20df0fc1a40f276` / `f7052689181410efcf4c857c8a0eeb8bf911ff9958a88884063edf5d43578437`）、`wallet-connect.js`（`88930dc583b10fe369e8f3ec632c819d54c6cc6a812087eba17b9b7db6a86cba`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（过期 Discord 自定义邀请抢注、假 `Collab.Land` 与空投诱饵）

* **行为序列与强迫交互**：
  1. **过期 Discord Level 3 邀请链接劫持（2025 年 1 月 Check Point 披露）**：当加密项目方 Discord 服务器停止续费 Level 3 Boost 后，其品牌自定义邀请链接（如 `discord.gg/myproject`）释放回公共池；攻击者自动化抢注该链接绑定至恶意服务器，导致访问项目方官网或历史公告旧链接的用户直接进入高仿服务器，仅见大量锁定频道和唯一可访问的 `"verify-here"` 频道。
  2. **高仿空投与热点代币钓鱼引流**：`Inferno Drainer` 代理商通过劫持官方 X（Twitter）账号及群发社媒推文散布假空投（如 2025 年 1 月 `$TRUMP` 代币上线后立即搭设 `airdop-trump[.]com` 定向引流日本 X 用户），或伪造“项目遭黑客攻击补偿”、“冻结资产重新开放领取”等页面。
* **真实诱骗原话 / 界面文案**：

> **【空投补偿与高仿 Discord 验证按钮文案】**
> * `"Exclusive airdrop"` / `"First ever company airdrop"` / `"Last company airdrop"` / `"The biggest airdrop"`（独家空投 / 公司首次空投 / 最后一次空投 / 最大规模空投）
> * `"Let's go"`（我们开始吧——假 `Collab.Land` 机器人验证按钮，缺少官方 `"Verified App"` 蓝标认证）
>
> **【原文转述话术】**
> * 假冒资产恢复与安全补偿钓鱼页宣称“某公司此前曾遭黑客攻击”或“公司资产曾被冻结但现已恢复可用”，以此敦促持币用户立即连接钱包领取赔付或恢复资金。

---

#### 阶段 2：诱导进入与 OAuth2 短时效动态重定向

* **行为序列与强迫交互**：
  1. **Discord OAuth2 鉴权与 5 分钟短效 JWT 跳转**：受害者在假 `"verify-here"` 频道点击假 `Collab.Land` 机器人的 `"Let's go"` 按钮后，Discord 触发 OAuth2 授权并附带一次性 `code` 与 `state` 跳转至 `roles-collab[.]com/oauth/callback`；该中转服务器立即换取受害者真实的 Discord 用户名、头像 ID 与服务器信息，生成仅 **5 分钟**有效的 JWT 重定向 URL（302 跳转至 `collab.land-wl[.]com/collab?token={JWT}...`），超过 5 分钟或无有效令牌直接返回 404，使安全爬虫无法直接打开落地页。
  2. **高仿界面与倒打一耙式域名背书**：落地钓鱼页实时渲染受害者真实的 Discord 用户名、头像及社区图标（与正版 `connect.collab.land` 几乎一致），并在页面顶部刻意展示一条“安全提醒”横幅要求用户核对当前的钓鱼域名本身。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼页顶部伪装安全提示横幅】**
> * `"Always verify the address is [phishing website URL]."`（请务必核实当前网址为 [钓鱼网站 URL]。）

---

#### 阶段 3：端内强迫交互与 `EIP-7702` / 合法 `MetaMask Delegator` 委托签名

* **行为序列与强迫交互**：
  1. **无感门槛筛选与伪装函数诱导**：受害者扫码或连接钱包后，前端脚本与多跳加密 C2（或通过 BSC `RemotePatchConfig` / `Multicall3` / 客户侧 `secureproxy.php` 解析的 Cloudflare Workers 节点）通信；若钱包余额低于 **$100**（`connect_too_low`）则静默放弃或诱导连接主钱包，达标后则按资产价值从高到低依次弹出签名请求；对于原生代币转账，目标合约往往指向存活不足 **24 小时**的短命假 ERC-20 合约（Ethereum 上已有 **500+** 同字节码实例），并将调用函数选择器伪装为 `Verify()`（`0x143087ee`）或 `Claim()`（`0x3158952e`）以绕过钱包黑名单告警。
  2. **`EIP-7702` 持久委托签名与寄生合法 `MetaMask Delegator` 绕过拦截**：2025 年 5 月以太坊 Pectra 升级引入 `EIP-7702` 后，攻击者诱导受害者签署免 Gas 的 `EIP-7702` 授权元组，将 EOA 账户代码指针永久改写为 `0xef0100 || address`（若 `chain_id=0` 甚至可跨独立 EVM 网络重放）；针对严格拦截未知第三方委托地址的钱包防钓鱼引擎，`Inferno Drainer` 进一步演化出**不委托给恶意合约、而是直接寄生受害者此前已授权的合法 `MetaMask: EIP-7702 Delegator`（`0x63c0c19a282a1B52b07dD5a65b58948A07DAE32B`）合约**，再借助 `7702` 批量调用特性在单笔交易内执行多代币授权与划转。
  3. **热钱包签名机劫持与 `Nonce` 窗口扫射（2026 年 10 月 Binance 事件）**：针对机构热钱包，`TraderTraitor` 先通过 3 笔 Tornado Cash 提款资金预热地址，于 2026 年 10 月 29 日 15:59 UTC 部署未开源 Sweeper 合约（`0x63e842B054Bd624a465454D533C33F573e9c6fAe`）；随后在 20:20:59 UTC 趁 `Binance 14` 热钱包持续处理用户提现之际，向其发送一笔包含 **50 个**预签 `EIP-7702` 授权的 Type-4 交易（覆盖 Nonce `18,914,775` 至 `18,914,824`），尽管 49 个失效，但仅需 **1 个**命中即完成了热钱包的持久代码接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除 `"Verify"` / `"Claim"` 函数命名及 `connect_but_seed_prompt`（助记词弹窗触发日志）外的其余交互文案。

---

#### 阶段 4：窃密、盗刷与持续收割（单笔多资产清扫、预计算未部署合约与二次复扫）

* **行为序列与强迫交互**：
  1. **单笔批量清扫与佣金自动分账**：受害者一旦签署 `Approve`、`Permit2` 或 `EIP-7702` 授权，攻击者通过 `multicall` 合约（`0x0B7A19c3d261dcEeb6ed3b2023B07b6cc4E60543`）或 Sweeper 在单笔交易内并发划转全部 ERC-20 代币与 ETH，并自动按 **15%–20%**（建站全包模式下 **30%**）向 `Inferno` 核心团队与客户地址实时分账；此外，`Inferno` 还利用 Ethereum 确定性地址生成机制（`factoryContract` `0xed0e416e0fEEA5b484ba5c95d375545AC2b60572`）将资金转入**尚未在链上部署的预计算合约地址**，待签名落链后再部署合约并瞬间分账销毁，彻底使黑名单事后拉黑失效；仅 2025 年 5 月寄生效用 `MetaMask Delegator` 单笔即盗走 **$146,551**，8 月两起 `EIP-7702 batch` 大案合计盗走 **254 万美元**。
  2. **交易所热钱包级联扫空与“持久控制”二次收割（Binance 14 案）**：2026 年 10 月 29 日 20:24:23 UTC（委托生效仅 3 分 24 秒后），攻击者调用 `Binance 14` 上的 `sweep` 函数，单笔转空 **167,464 ETH**、**16.15 亿 USDT** 及约 **60 种**其他代币（总值约 **25 亿美元**，账户仅留 1 ETH）至全新归集地址 `0x5227f603C1eE34CE3C06eFe6477003BDfCCB2f8c`；24 秒后及随后 12 分钟内，另外 **10 个**横跨 Ethereum、Optimism（`Binance 55` 转走 **4,420 万 OP**）、Arbitrum（4 个热钱包转走 **7,460 万 ARB** 与 **8,426 ETH**）与 Avalanche（4 个热钱包转走 **181 万 AVAX** 与 **841 万 USDT**）的热钱包密钥也依次签发常规转账向同一地址汇款；20:41:23 UTC 攻击者利用仍处于委托状态的 `Binance 14`（同时系 Circle 智能账户 `Binance Hot Wallet 34` 所有者）转走 **7.8 亿 + 4,300 万 USDC**；21:44 UTC 甚至**无需任何新签名**即对随后新充入 `Binance 14` 的 **2 亿 USDT** 及 13 种代币完成二次扫空，全案跨链合计约 **63 亿美元**（90 分钟内流入 `Permit2`、`LI.FI`、`Uniswap`、`Aave` 等协议，发行方与安全理事会随后冻结约 **30 亿美元**）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **客户端 JS 多层混淆与反调试对抗（Check Point 逆向结果）**：
   * 单个主脚本体积达 **5–10 MB**，以随机 UUID 命名（如 `66bc4b94-a47f-4157-9a3b-9a4205f44360.js`）并每隔数天轮换；早期通过禁用右键和快捷键隐藏源码（Group-IB），新版采用 6 层递进混淆：基于函数索引拆分字符串（如拼装 `"len"+"gth"`）、多功能算术/拼接函数 `XeB8Fcz('debu', 'gger', ...)`、动态属性计算 `_0x50afbe['cal'+'l']`、算术表达式编码数组下标，以及通过 `Function.constructor` 动态注入 `debugger` 语句在打开开发者工具时强制死锁页面。
2. **链上加密配置寻址与客户侧代理隐藏（Check Point 逆向结果）**：
   * **BSC 链上配置合约链**：前端通过正常 JSON-RPC `eth_call` 查询 BSC 合约 `RemotePatchConfig`（`0x158862Ec60B7934f1333e53AC1e148811A2E3BeB`）获取开关与协议配置（WebSocket/WebRTC/HTTP），并从 `0xd24aeC3254652B0ab565E41A945b491e98Bb5FFC` 读取多层 AES 加密的 C2；另一变体借助合法 `Multicall3.aggregate3`（`0xca11bde05977b3631167028862be2a173976ca11`）向存储合约 `0x72cD63650700E5395f4aB238cecD18497A33a83e` 批量发送伪随机选择器，返回经 **Base64 + ROT13** 编码的 Cloudflare Workers C2（如 `quick-net-6bd.cz53l1or.workers[.]dev`），并内嵌 `rotatingURL_koy`（`*.koyeb[.]app`）作为降级备用通道。
   * **客户端与服务端四层加密通信**：客户端日志（`site_loaded`、`modal_open`、`request_connect`、`connect`、`connect_too_low`、`connect_but_seed_prompt`、`switch_chain_prompt`、`verify_sign_prompt`）经由结合时间戳、随机值、JS 日期格式键（`year-month-weekday`）、硬编码密钥 `"inferno"` 及逐字节 `^ 3` 异或的 4 层 CryptoJS AES 封装后传输；2025 年 3 月起更要求代理商部署 `secureproxy.php` 服务端中转脚本，由服务端从合约 `0xe9d5f645f79fa60fca82b4e1d35832e43370feb0` 动态解析并转发至真实 C2，使浏览器端完全不暴露后端地址。
3. **短命假代币合约 `fallback()` 偷梁换柱机制（Check Point 反编译逻辑）**：
   * 假代币合约对外实现标准 ERC-20 只读与转账接口（`totalSupply`、`balanceOf`、`approve`、`transferFrom`），但将核心窃密逻辑藏于 `fallback() external payable` 中：当用户被诱导调用未定义选择器 `Verify()`（`0x143087ee`）或 `Claim()`（`0x3158952e`）并附带原生币时，合约读取 `StorageContract.getOwners()` 校验 `msg.sender`；非攻击者地址触发后，直接将全部 `msg.value` 转发至 `StorageContract.nativeCryptoReceiver()` 返回的 `Receiver` 归集地址；攻击者自身调用则通过 `delegatecall` 触发 `0x0B7A19c3d261dcEeb6ed3b2023B07b6cc4E60543` 的 `multicall` 完成代币洗劫与分账。
4. **`EIP-7702` 持久委托底层特性与扩展面（arXiv:2512.12174 & Blockaid 剖析）**：
   * 一经签署包含目标合约地址的 `EIP-7702` 授权元组并被 Type-4 交易打包上链，EOA 代码字段即被写入 `0xef0100 || address` 并持久保留；不仅支持结合 ERC-4337 `EntryPoint` 流水线实现**无需受害者再次参与的远程重复激活**，而且当 `chain_id=0` 时允许跨独立网络重放；除非原 EOA 再次签发指向零地址的清除授权，否则即便轮换密钥或新转入资金（如 `Binance 14` 一小时后新入账的 **2 亿 USDT**）仍可被委托代码直接支配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Group-IB: Inferno Drainer Scam Deep Dive (2024-01-16)](https://www.group-ib.com/blog/inferno-drainer)
  * [Check Point Research: Inferno Drainer Reloaded — Fake Collab.Land & $9M+ Stolen (2025-05-07)](https://research.checkpoint.com/2025/inferno-drainer-reloaded-deep-dive-into-the-return-of-the-most-sophisticated-crypto-drainer)
  * [arXiv:2512.12174 — EIP-7702 Phishing Attack Empirical Analysis (2025-12-13)](https://arxiv.org/abs/2512.12174)
  * [Scam Sniffer: 2025 Crypto Phishing Report — EIP-7702 Batch & Permit2 Losses (2026-01-03)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
  * [SlowMist (慢雾): 2025 区块链安全与反洗钱年度报告 — Inferno 滥用合法 MetaMask EIP-7702 Delegator 剖析 (2026)](https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(CN).pdf)
  * [Blockaid & TRM Labs: Binance $6.36B Hack & EIP-7702 Sweeper Delegation Analysis (2026-10-29)](https://blockaid.io/blog/binance-55b-hack-using-advanced-ai-models-blockaid-detects-the-biggest-theft-in-crypto-history)
