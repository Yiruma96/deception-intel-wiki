# [事件] Balancer官方前端遭DNS劫持在真实域名弹出恶意Approve窗口盗币案

* **攻击类型**：金融欺诈 · Web3 前端 DNS 劫持与 Drainer 恶意授权盗币（社工或入侵篡改官网 DNS 解析 + 注入 `Angel Drainer` 恶意 JavaScript 脚本诱导签署 `Approve` / `Permit` / `Permit2` 授权）
* **活跃时间与地区**：2023 年 9 月 19 日爆发（Balancer 团队于美东时间 19:49 首次发布预警，9 月 20 日推进 UI 全面恢复）；SlowMist 溯源显示 `Angel Drainer` 团伙链上最早活动追溯至 2023 年 4 月 14 日，相关钓鱼域名最早注册于 2023 年 1 月，同类 DNS 劫持手法亦于 2023 年 10 月 6 日–7 日复用于 Galxe 事件 · 全球多链 Web3 用户（SlowMist 情报显示攻击者疑似与俄罗斯黑客存在关联，提供英俄双语服务） · Balancer 单案初报数小时内链上流入约 USD 238,000（ZachXBT）至 USD 253,044（Arkham），MistTrack 统计最低失窃金额达 **35 万美元（USD 350,000）**，覆盖 Ethereum、Arbitrum、Optimism、Polygon、Base 及 Avalanche 六条链；截至 2023 年 10 月 13 日，ScamSniffer 统计 `Angel Drainer` 团伙累计关联逾 **3,000 个**加密钓鱼域名，MistTrack 统计其 36 个 ETH 链恶意地址累计获利约 **200 万美元**（含 **708.8495 ETH**［约 USD 1,093,520.90］及价值约 100 万美元的 **303 种 ERC-20 代币**）
* **涉事软件与样本**：
  * **受劫持官方域名与前端**：`balancer.fi`、`app.balancer.fi`
  * **恶意钓鱼即服务（DaaS）团伙**：`Angel Drainer`（以 USD 40,000 押金 + 20% 抽成模式对外提供服务，支持多链、NFT 盗取与自动克隆建站工具）
  * **披露关键链上地址与交易**：
    * 关联 107 个钓鱼站点（含 NFT、RevokeCash、Gemini、Stargate Finance 仿冒页）的地址：`0x00002644e79602F056B03235106A9963826d0000`（首次交易 2023 年 5 月 7 日）
    * 标记为 `Fake_Phishing76598`、关联 17 个钓鱼站点的地址：`0xe995269255777303Ea6800bA0351C055C0C264b8`（追溯至 2023 年 3 月 16 日）
    * Angel Drainer 地址集最早 ETH 链上交易 ID：`0x664b157727af2ea75201a5842df3b055332cb69fe70f257ab88b7c980d96da3`（2023 年 4 月 14 日）
  * **同伙典型仿冒域名**：`blur[.]app-io.com.co`、`unsiwap[.]app.se.net`（将 Uniswap 字母 `s` 与 `i` 换位混淆，ZoomEye 测绘显示同一域名基础设施下并发运行 73 个钓鱼站点）、仿冒 `Fight Out` 网站
  * **涉案洗钱与跨链通道**：MEXC（转入超 USD 25,000）、Thorchain（将价值 USD 14,500 ETH 跨链兑换为 BTC）、Binance（转入 1652.67 ETH）、eXch（389.29 ETH）、Bybit（116.57 ETH）、OKX（25.839 ETH）、Tornado Cash（21 ETH）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方域名 DNS 解析劫持与恶意前端脚本植入

* **行为序列与强迫交互**：
  1. 2023 年 9 月 19 日，攻击者（MistTrack 资金溯源指向 `Angel Drainer`）劫持去中心化交易协议 Balancer 的官方域名 DNS 解析，将用户访问 `balancer.fi` 与 `app.balancer.fi` 的流量定向至受控恶意页面。
  2. 经事后分析确认，`app.balancer.fi` 前端已被植入恶意 JavaScript 代码（SlowMist 指出该团伙的核心手法即针对域名服务商实施社会工程学攻击——例如其在 10 月 6 日 Galxe 案中冒充官方人员提交伪造文件绕过 Dynadot 安全校验，篡改 DNS 解析并跳转至欺诈站点）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：依托真实官方域名诱导连接钱包与静默资产扫描

* **行为序列与强迫交互**：
  1. 受害者直接访问日常使用的官方域名 `balancer.fi` 或 `app.balancer.fi`，因域名本身准确无误而产生高度信任并照常连接 Web3 钱包。
  2. 用户钱包一旦连接至被篡改的 `app.balancer.fi` 前端，植入的恶意 JavaScript 脚本立即自动读取并评估连接钱包在多条链上的资产余额；在同伙部署的其他钓鱼站点中，用户点击界面上的 `"Claim"` 等交互按钮时同样触发该资产余额检测流程。
* **真实诱骗原话 / 界面文案**：

> **【同系钓鱼站点界面交互按钮原话（SlowMist 实测披露）】**
> * `"Claim"`（领取 / 申领）
>
> **【原文转述话术（官方域名前端伪装）】**
> * 被劫持的 `app.balancer.fi` 页面依托真实域名外观请求受害者连接钱包，并在交互过程中向高净值钱包发起钓鱼请求。

#### 阶段 3：根据持仓动态下发恶意 `Approve` / `Permit` 授权弹窗

* **行为序列与强迫交互**：
  1. 恶意脚本依据受害者地址持有的具体代币与余额情况，精准构造并弹出钱包签名或授权确认框。
  2. 在 Balancer 前端攻击中，脚本诱导用户在钱包界面确认 `"Approve"` 授权；在 `Angel Drainer` 的通用攻击模式中，则根据目标代币资产类型组合使用 `Approve` 与 `Permit/Permit2` 签名（`Approve — Permit/Permit2 signature — transferFrom`）。
  3. 安全意识较低的受害者以为是在与正常官方 DEX 协议交互，在钱包确认弹窗中点击同意，从而授予攻击者对其地址资产的无限额支取权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（恶意授权确认诱骗）】**
> * 被攻破的 Balancer 前端向已连接钱包的用户推送恶意合约交互请求，诱导其在钱包弹窗中执行 `"Approve"` 授权，误将无限额资产动用权限授予攻击者。

#### 阶段 4：调用 `transferFrom` 跨链清扫资产与多渠道洗钱

* **行为序列与强迫交互**：
  1. 受害者一旦签署授权，攻击者立即调用 `transferFrom` 将其已授权代币划转至黑客控制地址；大部分失窃集中在事件爆发后的最初几小时内，涵盖 Ethereum、Arbitrum、Optimism、Polygon、Base 和 Avalanche 六条链（初始流入 USD 253,044，MistTrack 汇总最低达 USD 350,000）。
  2. 由于授予了无限额授权，若受害地址后续转入新的资金，攻击者脚本仍会第一时间将其转走。
  3. 盗币完成后，黑客将近 USD 100,000 代币转移至中转地址并向 MEXC 充值超 USD 25,000，同时通过跨链桥归集至以太坊并借助 Thorchain 将价值 USD 14,500 的 ETH 兑换为比特币（BTC）；同团伙地址集资金两跳内亦大量流向 Binance、eXch、Bybit、OKX 及混币器 Tornado Cash。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Angel Drainer` 自动化钓鱼链路与基础设施画像（SlowMist & ScamSniffer）**：
  * **余额感知与组合式窃取链**：攻击脚本在前端连接或点击 `"Claim"` 后并非盲目弹框，而是先对受害者多链余额进行自动化估值，随后按代币标准动态选择 `Approve — Permit/Permit2 signature — transferFrom` 组合攻击路径，最大化单次签名收益并在后续持续监控新入账资金。
  * **规模化域名与多站点复刻**：通过反查 `unsiwap[.]app.se.net`（利用形近字符 `s`/`i` 换位实施域名混淆）与 `blur[.]app-io.com.co` 的 Access Key 及 ZoomEye 测绘，发现单一域名体系下可同时部署多达 73 个并发钓鱼站；结合 `0x00002644e79602F056B03235106A9963826d0000`（关联 107 站）等归集热钱包与 20% 抽成的 DaaS 商业化运维，实现了跨公链与主流 DeFi/NFT 协议的高效收割。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SlowMist: Unveiling Angel Drainer & Balancer Frontend DNS Hijack](https://slowmist.medium.com/cracking-the-code-unveiling-the-deceptive-angel-drainer-phishing-gang-proactive-strategies-to-3ade2bbfd45c)
  * [Decrypt: Balancer Frontend Hit By DNS Attack](https://decrypt.co/197953/balancer-frontend-hit-by-dns-attack-over-250k-stolen)
