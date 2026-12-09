# [事件] Venom Drainer建530钓鱼前端诱签盗2700万美元

* **攻击类型**：金融欺诈 · Web3 诈骗即服务（Scam-as-a-Service / Malware-as-a-Service）· 高仿空投/品牌钓鱼前端诱导钱包授权签名盗窃（Wallet Drainer）
* **活跃时间与地区**：2023 年 3 月 – 2023 年 5 月（Scam Sniffer 于 2023 年 4 月 3 日披露 Venom Drainer 主案，2023 年 5 月 Phishing Tackle 追踪报道关联继任/同模式平台 Inferno Drainer） · 全球 Web3 与加密货币用户 · **Venom Drainer** 累计部署约 **530 个钓鱼网站**、仿冒约 **170 个品牌**、从约 **15,000 名受害者**处盗取 **2,700 万美元**（其中前 5 名受害者合计损失 **1,400 万美元**）；关联同类 Drainer-as-a-Service 平台 **Inferno Drainer** 自 2023 年 3 月 27 日起累计上线约 **689 个钓鱼网站**、针对 **229 个知名品牌**、从 **4,888 名受害者**处窃取约 **595 万美元**（Ethereum 主网 430 万美元、Arbitrum 79 万美元、Polygon 41 万美元、BNB Chain 39 万美元，单名最大受害者损失 40 万英镑/约 40 万美元，涉案资金经分析共汇入 5 个主要归集地址、总计约 1,699 ETH 且每个地址刻意维持 300–400 ETH 余额）
* **涉事软件与样本**：`Venom Drainer`（替代此前退场的 `Monkey Drainer`）及关联服务 `Inferno Drainer`（操作者化名 `Mr Inferno`、版本 `Inferno v5.8`）；被仿冒目标涵盖 `MetaMask`、`OpenSea`、`Pepe`、`Bob`、`Collab.Land`、`LayerZero`、`zkSync`、`Sui`、`Optimism`、`Arbitrum`、`Lens`、`Sei`、`SyncSwap`、`Scroll`、`ChainGPT`、`Revoke`、`Blur`、`LooksRare`、`ZKSwap`、`Aave`、`Art Blocks` 等生态协议与钱包品牌；核心交互依赖恶意前端连接弹窗（含 4 套明暗主题及 `WalletConnectV2` 可定制弹窗）及链上权限掠夺接口（`MetaMask token approvals exploit`、5 条链批量 `permit2` 签名等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Scam-as-a-Service 规模化建站与品牌矩阵仿冒）

* **行为序列与强迫交互**：
  1. 黑产团伙以「诈骗即服务（Scam-as-a-Service）」模式运作：平台方提供全套 Wallet Drainer 恶意脚本与前端托管基础设施，向租用钓鱼服务的下游诈骗者收取 **20%** 的盗窃资产分成；针对“优质客户或具备高盈利潜力者”，服务商额外提供收费 **30%** 分成的定制品牌钓鱼网站搭建服务（`Venom Drainer` 仅向经筛选能创造高额收益的“重要客户”开放建站权限）。
  2. `Venom Drainer` 在极短时间内替代退场的 `Monkey Drainer`，围绕约 **170 个知名 Web3 品牌**批量部署了约 **530 个高仿钓鱼网站**；随后的 `Inferno Drainer` 延续同等工业化模式，将仿冒品牌规模进一步扩充至 **229 个**、上线 **689 个**虚假站点。
  3. 同步期的生态导流手段（MetaMask 2023 年 4 月安全报告同期披露）还包括在社交平台制造虚假紧急事态（如人为推高 `#UniswapHack` 与 `#UniswapExploit` 热搜话题引导受害者访问假冒 `Revoke.cash` 撤销授权页）以及购买 Google 搜索赞助广告冒充加密品牌官网，将受害者精准导入 Drainer 钓鱼前端。
* **真实诱骗原话 / 界面文案**：

> **【Drainer 服务商 Telegram 地下招揽与功能报价原话（Inferno Drainer v5.8 广告截图实录）】**
> * 分成与定制建站报价：`"Nothing for sale: We take 20%"` / `"We can also make sites for 30% ( due to high demand, we limit this service to good customers or people with a big potential )"`（“不直接售卖源码：我们抽取 20% 分成” / “我们也可代建钓鱼站点，收取 30% 分成（因需求过高，此项服务仅面向优质客户或具备高潜力的人员开放）”）
> * 钱包交互弹窗与功能卖点：`"4 different modals aviable (dark and light) + one fully customable with walletConnectV2 (first drainer to add this feature)"`（“提供 4 种不同外观的连接弹窗（深色与浅色主题）+ 1 个基于 WalletConnectV2 的完全可定制弹窗（首个上线该特性的 Drainer）”）
> * 攻击者向受害者频道渗透炫耀战果：`"Mr Inferno"` 在 Scam Sniffer Telegram 频道发布单笔窃取 **103,000 美元** 的交易截屏作为“业务能力展示”。

![阶段 1 实景（报告原图）：Scam Sniffer 披露的 Inferno Drainer 服务商 Telegram 招揽广告与多链 Drainer 模块报价清单](../../../assets/report_screenshots/p3_ff/phishingtackle-com-5640d96fd8_64387638.png)

#### 阶段 2：诱导进入高仿前端并建立钱包连接

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼链接进入高仿加密项目、NFT 市场或生态基础设施前端页面（涉及品牌包括 `MetaMask`、`OpenSea`、`LayerZero`、`Arbitrum`、`Optimism`、`zkSync`、`Sui`、`Pepe`、`Collab.Land`、`Revoke` 等）。
  2. 钓鱼前端通过贴合目标品牌视觉的明暗主题弹窗或 `WalletConnectV2` 可定制连接界面，诱导受害者连接自身浏览器扩展钱包或移动端加密钱包。
* **真实诱骗原话 / 界面文案**：原文未单独摘录具体空投/申领页面的前端按钮文本；页面主视觉围绕目标品牌官网仿冒及配套的钱包连接弹窗展开。

![阶段 2 实景（报告原图）：Scam Sniffer 统计的 Drainer-as-a-Service 重点仿冒 Web3 品牌矩阵（Inferno Drainer 目标品牌示意图）](../../../assets/report_screenshots/p3_ff/phishingtackle-com-5640d96fd8_3179bb1d.png)

#### 阶段 3：端内强迫交互与恶意签名/授权弹窗触发

* **行为序列与强迫交互**：
  1. 钱包连接建立后，钓鱼前端调用底层 Drainer 脚本扫描受害者地址跨链持仓（涵盖以太坊主网、Arbitrum、Polygon、BNB Chain 等及 DeFi 借贷协议如 Aave 未借出存款、主流 NFT 系列与 Art Blocks 藏品）。
  2. 前端向受害者钱包连续推送恶意交易请求或离线授权签名弹窗，利用 `MetaMask token approvals` 绕过机制、5 条链批量 `Permit2` 授权以及针对 4 大 NFT 平台地板价评估后的资产转移签名，诱骗受害者在未察觉真实权限边界的情况下点击确认签署。
* **真实诱骗原话 / 界面文案**：原文未披露浏览器钱包插件签名弹窗内的诱导文本（攻击依赖于高仿品牌前端发起的链上授权与 `Permit2` 批量签名请求）。

#### 阶段 4：窃密、盗刷与收割（链上资产清扫与分账归集）

* **行为序列与强迫交互**：
  1. 一旦受害者签署确认授权或交易，Drainer 后端立即执行自动划转清扫受害者钱包内的 ETH、ERC-20 代币、Aave 存款及高地板价 NFT 资产。
  2. `Venom Drainer` 共计从约 15,000 名受害者钱包中窃取 **2,700 万美元**，头部集中效应极为显著——仅前 5 名大户受害者合计被盗高达 **1,400 万美元**。
  3. 窃得资产按事前约定比例（如服务商抽成 20% 或 30%）在链上分发归集；在可追踪的 `Inferno Drainer` 归集流水中，约 **1,699 ETH** 被拆分转入 5 个主要地址且每个地址余额被刻意控制在 300–400 ETH 区间；曾有一名损失约 40 万英镑（约 40 万美元）的最大受害者主动联系攻击者，提出愿保留 50% 被盗资产作为交换请求归还余款并免予刑事追究，但未获攻击者任何回应。
* **真实诱骗原话 / 界面文案**：原文未披露收割阶段施害方对受害者的额外话术（前述最大受害者主动提出 50% 返还协商时攻击者保持沉默未予回复）。

---

### 真实样本静态逆向与代码对抗特征

* **Drainer-as-a-Service（SCaaS / MaaS）模块化前端与链上盗取组件（来自 Scam Sniffer / Phishing Tackle 披露的 Inferno v5.8 广告技术清单）**：
  * **多链批量授权掠夺（`multichain permit2`）**：支持在 5 条 EVM 链上通过单次或批量 `Permit2` 离线签名一次性授权转移多种代币。
  * **钱包安全检测绕过（`MetaMask token approvals exploit` / `Token transfer: bypass new MetaMask update`）**：针对 MetaMask 更新后的代币授权安全提示机制实施绕过（配合高仿 `WalletConnectV2` 完全可定制弹窗与 4 套明暗风格模态框伪装正常 dApp 交互）。
  * **DeFi 与 NFT 专项清扫模块**：内置 `Aave token draining`（专项清扫 Aave 协议中未处于借贷抵押状态的可用代币，服务商自称该单一模块已盗取超 90 万美元）、`Art Blocks drain module` 以及基于 4 个主流 NFT 交易平台实时地板价（floor price）的自动化 NFT 估值与优先转移机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Crypto Security Report: April 2023 - MetaMask](https://metamask.com/news/metamask-security-monthly-april-2023)
  * [Inferno Drainer Is The Alias Of A Popular Phishing Scam - Phishing Tackle](https://phishingtackle.com/blog/inferno-drainer-is-the-alias-of-a-popular-phishing-scam-that-targets-cryptocurrencies-and-nfts)
