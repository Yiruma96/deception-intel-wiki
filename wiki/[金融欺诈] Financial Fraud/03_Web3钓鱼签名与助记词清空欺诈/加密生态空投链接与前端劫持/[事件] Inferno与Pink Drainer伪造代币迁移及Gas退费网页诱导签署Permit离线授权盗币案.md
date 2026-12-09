# [事件] Inferno Drainer与SyncSwap钓鱼借假Collab.Land验证及空投诱签Permit/Permit2离线授权盗币案

* **攻击类型**：高危权限诱导（Web3 钓鱼身份验证 + 恶意 ERC-20 `approve` 与免 Gas 离线 `Permit` / `Permit2` 结构化签名盗币）
* **活跃时间与地区**：2023 年 5 月至 2025 年 5 月持续活跃（Inferno Drainer 于 2023 年 11 月宣称关停后于 2024–2025 年持续运转） · 全球 Web3 用户（含日本 X 社区、Discord 加密社群） · Check Point 统计 2024 年 9 月至 2025 年 3 月期间至少造成 **30,000+ 个钱包**受害、被盗 **超 900 万美元**（单笔最大盗取 107.8B PEPE 时价超 120 万美元，团伙自称截至 2024 年 5 月累计盗窃超 2.5 亿美元）；慢雾与 Scam Sniffer 披露截至 2023 年 5 月 9 日仅 `Permit2` 恶意签名已致 **300+ 名受害者**损失约 **69 万美元**，`SyncSwap` 钓鱼关联三处地址累计获利超 **32.2 万美元**
* **涉事软件与样本**：
  * **恶意套件与钓鱼域名**：`Inferno Drainer`（DaaS，版本 `7.19`）及仿冒前端 `roles-collab[.]com`、`org.redirect-302[.]com`、`collab.land-wl[.]com`、`collab-layer0-land[.]com`、`collab-xlm-land[.]com`、`collab-dao-land[.]com`、`collab-mpc-land[.]com`、`airdop-trump[.]com`、`syncswap[.]network`
  * **链上恶意合约与 C2（Check Point 披露）**：BSC 链上配置合约 `RemotePatchConfig`（`0x158862Ec60B7934f1333e53AC1e148811A2E3BeB`）及 C2 存储合约（`0xd24aeC3254652B0ab565E41A945b491e98Bb5FFC`、`0x72cD63650700E5395f4aB238cecD18497A33a83e`、`0xe9d5f645f79fa60fca82b4e1d35832e43370feb0`）；以太坊主网 Receiver 归集合约 `0x000037bb05b2cef17c6469f4bcdb198826ce0000`、工厂合约 `0xed0e416e0feea5b484ba5c95d375545ac2b60572`、短命假代币合约（如 `0x00002687313C403c002143b6c9A521c39EEf0000` 等 500+ 个）；Backend Proxy `sharp-dev-40d.ivx9ctza.workers[.]dev`、`quick-net-6bd.cz53l1or.workers[.]dev`
  * **SyncSwap 案例涉案地址（慢雾 MistTrack 披露）**：`0x00002644e79602F056B03235106A9963826d0000`、`0x82563Ba592986Cb277d67B2E7c56ab3BB3FDD6B8`、`0x5A697967F0791d12db8A0f92344Abc6DD07a1C17`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **案例 A（Discord 邀请劫持与假冒 Collab.Land 机器人，2025-01）**：攻击者监控加密项目官方 Discord 服务器过期失效的 Level 3 Boost 自定义邀请链接并抢注至恶意服务器。受害者点击项目官网或旧公告链接进入后，仅见一个名为 `verify-here` 的可访问频道，内置与正版完全同名的仿冒 `Collab.Land` 机器人（唯一明显差异为缺少蓝色 `Verified App` 认证标识）。
  2. **案例 B（虚假代币空投引流，2025-01）**：趁 `$TRUMP` 代币上线热度，攻击者在 X（原 Twitter）面向日本等地区加密用户投放“免费空投”推文，引流至高仿站点 `airdop-trump[.]com`。
  3. **案例 C（SyncSwap 仿冒网站诱骗，2023-05-11）**：X 用户 `pineapple.eth`（`0xA4089...82C3`）误入高仿去中心化交易所钓鱼站 `syncswap[.]network`。
* **真实诱骗原话 / 界面文案**：

> **【Discord 仿冒 Collab.Land 机器人资产验证文案】**
> * `"Verify your assets"`（“验证您的资产”）
> * `"This is a read-only connection. Do not share your private keys. We will never ask for your seed phrase. We will never DM you."`（“这是一次只读连接。切勿泄露私钥。我们绝不会索要助记词，也绝不会私信您。”）
> * `"Let's go"`（“开始验证”）

![阶段 1 实景（报告原图）：左侧无认证蓝标的假冒 Collab.Land 机器人频道界面与右侧正版机器人对比](../../../assets/report_screenshots/p1_perm/research-checkpoint-com-b41386a03f_933e4dcf.png)

#### 阶段 2：诱导进入与 OAuth2 短效跳转

* **行为序列与强迫交互**：
  1. 受害者点击假冒机器人下的 `"Let's go"` 按钮后，触发 Discord OAuth2 授权流程并跳转至中间域名 `roles-collab[.]com`（早期曾用 `org.redirect-302[.]com`），授权页面提示将读取用户名、头像与横幅，并在底部以小字提示完成后将跳转至外部站点。
  2. 攻击者后端立即凭单次授权码换取受害者 Discord 用户名与头像 ID，随后返回 HTTP 302 跳转至含短期有效 JWT 令牌（约 5 分钟失效，超时或无令牌访问即返回 404）的轮替钓鱼域名（如 `collab.land-wl[.]com`）。
* **真实诱骗原话 / 界面文案**：

> **【Discord OAuth2 授权页与仿冒中间页提示文案】**
> * `"Collab.Land wants to access your Discord account"` / `"Access your username, avatar, and banner"`（“Collab.Land 想要访问您的 Discord 账号” / “访问您的用户名、头像和横幅”）
> * `"Once you authorize, you will be redirected outside of Discord to: https://roles-collab.com"`（“一旦授权，您将被重定向至 Discord 外部地址：https://roles-collab.com”）

![阶段 2 实景（报告原图）：左侧点击 Let's go 后弹出的外部 OAuth2 授权重定向框与右侧正版内联签名前提示对比](../../../assets/report_screenshots/p1_perm/research-checkpoint-com-b41386a03f_e53a77de.png)

#### 阶段 3：端内钱包连接与离线授权诱导

* **行为序列与强迫交互**：
  1. 钓鱼前端高度还原正版 `connect.collab.land` 页面，自动嵌入受害者刚刚被读取的 Discord 头像、用户名与社群图标，并在顶部横幅伪装安全提示诱导用户核对当前假冒域名。
  2. 受害者连接 MetaMask、WalletConnect 或 Phantom 等钱包后，Drainer 脚本盘点链上持仓；针对缺乏原生代币（ETH/BNB）支付 Gas 费的账户，自动切换触发免矿工费的 EIP-2612 `permit` 或 Uniswap `Permit2` 离线结构化签名请求；而对余额充足者则请求普通 `approve` 或调用短命假代币合约的 `Verify()` / `Claim()` 接口。
  3. **SyncSwap 实案验证**：2023 年 5 月 `pineapple.eth` 在 `syncswap[.]network` 签署了一笔离线 `permit` 消息（授权数量 `116.239404 USDC`，`deadline` 设为 `1714509304969`，相当于有效至公元 56300 年的近乎无限期授权），全程不上链亦不消耗受害者 Gas。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Collab.Land 钓鱼网页顶部安全误导横幅】**
> * `"Always verify the address is https://collab.land-wl.com"`（“请始终核实当前网址为 https://collab.land-wl.com”）
>
> **【原文转述话术】**
> * 鉴于正版 Collab.Land 确实要求签署只读消息验证持仓，且离线 `Permit` 不消耗 Gas 费并常被 DEX 用于无 Gas 挂单，钓鱼前端将其伪装为常规资产核验或空投申领交互，使受害者在无防备状态下直接点击确认。

![阶段 3 实景（报告原图）：左侧仿冒网站 collab.land-wl.com 顶部误导核验横幅与右侧正版 connect.collab.land 页面对比](../../../assets/report_screenshots/p1_perm/research-checkpoint-com-b41386a03f_e062d9d8.png)

#### 阶段 4：链上代付上链、盗刷与多方分账

* **行为序列与强迫交互**：
  1. **Permit 离线签名收割（SyncSwap 实案）**：攻击者地址 `0x00002...d0000` 截获受害者签名参数（`owner, spender, value, deadline, v, r, s`）后，自行支付 Gas 将 `permit` 提交上链获得授权，随即便通过 `transferFrom` 两笔分别转走受害者 `34.87 USDC` 与 `81.36 USDC`（合计损失超 100 美元）并兑换为 ETH 清洗。
  2. **短命合约与预计算地址绕过黑名单（Inferno Drainer）**：对于直接交易类目标，攻击者引导交互存活不足 24 小时的假代币合约或预先计算 `factoryContracts` 确定性未部署地址；受害者资金转入尚未部署的地址后，攻击者立即部署合约并自动触发资金划转，利用未上链地址不在钱包反钓鱼黑名单中的盲区绕过拦截。
  3. 窃取的原生代币汇总至 `Receiver` 合约，ERC-20 代币通过 `multicall` 自动按比例分账，其中 Inferno Drainer 运营方固定抽取 15%–20% 佣金，其余转入对应下游客户钱包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态脚本混淆与反调试对抗**：Inferno Drainer 核心逻辑封装于单个 5–10 MB、以随机 UUID 命名的 JavaScript 文件并高频轮换文件名；脚本通过函数索引拆解字符串、算术表达式混淆数组下标及动态 `Function.constructor` 注入调试断点检测等方式阻碍浏览器的动态调试分析。
* **链上 C2 寻址与代理隐藏架构**：
  * **BSC 配置与路由合约**：攻击者不将后端域名硬编码在前端脚本中，而是通过合法 JSON-RPC 请求查询 BSC 链上 `RemotePatchConfig` 合约及配套加密存储合约（其中一类变体借助合法合约 `Multicall3.aggregate3` 配合随机选择器返回经 Base64 与 ROT13 编码的 `workers.dev` 代理地址）。
  * **客户端反向代理升级**：2025 年 3 月起，部分版本由下游客户在自有服务器部署 PHP 中继代理动态查询 BSC 合约并转发流量，使受害者浏览器端完全不暴露真实后端基础设施。
  * **多层封装遥测**：前端上报的钱包余额、事件日志（`site_loaded`、`connect_but_seed_prompt` 等）经多层 AES 与异或变换封装（结合时间戳、日期派生密钥及固定字串 `"inferno"`），服务端则下发对应链的接收与工厂合约地址清单。
* **EIP-2612 离线授权协议机制差异（慢雾技术核验）**：

```solidity
// 传统链上授权：必须由资产所有者本人发起并支付 Gas 上链
function approve(address usr, uint wad) external returns (bool)

// EIP-2612 离线 Permit：允许持有有效 (v, r, s) 签名的任意第三方代付 Gas 上链完成授权
function permit(
    address holder, address spender,
    uint256 nonce, uint256 expiry, bool allowed,
    uint8 v, bytes32 r, bytes32 s
) external
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Return of the Crypto Inferno Drainer - Check Point Research](https://research.checkpoint.com/2025/inferno-drainer-reloaded-deep-dive-into-the-return-of-the-most-sophisticated-crypto-drainer)
  * [Examining Permit Signatures: Is Phishing of Tokens Possible via Off-Chain Signatures? - SlowMist](https://slowmist.medium.com/examining-permit-signatures-is-phishing-of-tokens-possible-via-off-chain-signatures-bfb5723a5e9)
