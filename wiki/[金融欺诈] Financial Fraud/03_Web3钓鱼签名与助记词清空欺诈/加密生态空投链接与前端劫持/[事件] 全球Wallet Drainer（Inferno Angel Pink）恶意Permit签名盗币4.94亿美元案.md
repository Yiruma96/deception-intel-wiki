# [事件] 全球Wallet Drainer（Inferno Angel Pink）恶意Permit签名盗币4.94亿美元案

* **攻击类型**：Web3 钱包钓鱼与恶意交易/离线签名诱导（Crypto Phishing & Wallet Drainer Scam-as-a-Service）— 劫持官方社媒与付费广告引流至克隆 DApp，伪造 Seaport/WalletConnect/Coinbase 协议交互诱导签署 `Permit`、`setOwner`、`increaseAllowance` 等恶意签名抽干链上资产并按 20/80 分账
* **活跃时间与地区**：2022 年 11 月至 2025 年（Inferno Drainer 于 2022-11-05 建群活跃至 2023-11-26 宣布关停、面板持续运行至 2024-01；Scam Sniffer 统计 2024 全年峰值与 2025 延续态势） · 全球 EVM 兼容链（以太坊 Ethereum 为主，波及 Arbitrum、Blast、Base、BNB Chain） · 原文披露全量定量指标：
  * **2024 年全网 EVM 链 Wallet Drainer 总体损失**：约 **4.94 亿美元**（同比上升 67%），波及 **332,000 个受害地址**（同比上升 3.7%）；单笔最大失窃 **5,548 万美元**（2024 年 8 月 `setOwner` 签名窃取 5,500 万美元 DAI）；发生单案超 100 万美元的大额盗窃 **30 起**（合计损失 **1.71 亿美元**）。另有已知签名钓鱼截至 2024 年累计损失达 **7.9 亿美元**；2025 年相关加密钓鱼损失同比下降 83% 至 **8,400 万美元**
  * **2024 年季度与峰值分布**：Q1 损失 **1.872 亿美元**（175,000 受害者，3 月达全年单月峰值 7,520 万美元）；Q2–Q3 合计 **2.57 亿美元**（90,000 受害者，7–9 月为大案高峰，8 月 5,548 万美元、9 月 3,251 万美元合计占全年大额失窃 52%）；Q4 降至 **5,100 万美元**（30,000 受害者）
  * **大额案件链/资产/签名分布**：Ethereum 25 起（85.3%，1.52 亿美元）、BNB Chain 1 起（788 万美元）、Blast 1 起（587 万美元）、Arbitrum 2 起（355 万美元）、Base 1 起（120 万美元）；失窃资产中质押与再质押（Staking & Restaking）占 **40.9%**、稳定币（Stablecoin）占 **33.5%**、Aave 抵押品占 **10.7%**、Pendle 收益代币占 **9.3%**、其他占 **5.6%**；恶意签名类型中 `Permit` 占 **56.7%**、`setOwner` 占 **31.9%**、`Transfer` 占 **4.5%**、`increaseAllowance` 占 **3.5%**、其他占 **3.4%**
  * **组织演进与市场份额（2024）**：Q1–Q2 由 Angel（42%）、Pink（28%）、Inferno（22%）三家主导；5 月底 Pink 宣布退出后其 28% 份额被 Inferno 吸收；Q3 Inferno 占 43%、Angel 占 25%；10 月底 Inferno 宣布退出并由 Angel 接管，Q4 格局演变为 Inferno 与 Angel 占 45%、Acedrainer 占 20%、其他新兴 Drainer 占 25%
  * **Inferno Drainer 专项战果（Group-IB 披露）**：2022-11 至 2023-11 期间累计关联 **16,000 余个独立域名**、仿冒 **超过 100 个加密货币品牌**、窃取至少 **8,000 万美元**（据 Scam Sniffer 数据），超过当时排名其后的三大 Drainer 窃取总和；其中伪装 Seaport 协议站点超 **14,000 个**、伪装 WalletConnect 站点超 **5,500 个**、伪装 Coinbase 站点超 **550 个**
* **涉事软件与样本**：
  * **恶意家族 / DaaS 平台**：`Inferno Drainer`、`Angel Drainer`、`Pink Drainer`、`Acedrainer`
  * **被伪造的 Web3 协议**：OpenSea `Seaport`、`WalletConnect`、`Coinbase`
  * **电报频道与运营账号**：频道 `Inferno Multichain Drainer`，开发者/客服账号 `@Mr_inferno_Drainer`（Telegram ID: `5600090206`），早期广告机器人 `@Inferno_Drainer_AdBot`（`id5655532486`，活跃至 2023 年 2 月中旬）
  * **后台面板域名与关联钓鱼域名**：管理面板 `inferno-drainer[.]com`（2023-12-10 到期）、备用面板 `dfgdfgqg[.]com`；示例钓鱼域名 `shardeum-whitelist[.]com`（IP：`89.117.27.137` 与 `2a02:4780:11:1084:0:212d:6d2c:10`，注册商 Tucows Inc，托管于 Hostinger）、`lensprotocol-register[.]com`、`lensprotocol-whitelist[.]com`、`base-whitelist[.]com`、`scroll-wl[.]com`、`sei-whitelist[.]com`、`zk-sync-register[.]com`、`zk-sync-whitelists[.]com`、`layer-zero-register[.]com`、`zkcync[.]xyz`
  * **托管平台与域名注册商分布**：托管以 Cloudflare、Vercel、IPFS 为主；域名注册商以 OwnRegistrar、Hostinger、NameSilo、Tucows 为主
  * **恶意 GitHub 仓库与脚本 URL**：文档仓库 `ylrxvbnck4619lpsbd0y`、`kuzdaz.github.io/script/seaport.js`、`kuzdaz.github.io/seaport/seaport.js`（urlscan.io 检出逾 500 个站点加载）、`kasrlorcian.github.io`（托管 `coinbase-wallet-sdk.js`，检出逾 350 个站点）
  * **关键恶意脚本与压缩包 SHA-256 哈希（Group-IB 核验）**：
    * `coinbase-wallet-sdk.js`：`883afe469b8706938f681b78750974b5daa373befe51f91eba6e9cb0a18d8238`
    * `flies.zip`（2023 年 8 月版）：`d72c65832b78eac498973efbc617486ea981cb6a2efe477e2887ac4142a50c1e`，内含 `coinbase.js`（`8c1ea67e021fe82120a99d3bc33c92dec4845f5af94f192e17104e14ca04ecee`）、`seaport.js`（`7e9952bf40a202b4d047ea5157e5c67930667d29749dcecfd20df0fc1a40f276`）、`old-wallet-connect.js`（`c45901852230a3d2c67eae5fdf7204ba6afb7432377ec25157d838b1663d5b96`）、`wallet-connect.js`（`88930dc583b10fe369e8f3ec632c819d54c6cc6a812087eba17b9b7db6a86cba`）
    * `files.zip`（2023 年 12 月面板新版）：`c000fe851a6c81056e617d3132bcdc741b8a9a715f59b3d0f304816ffc8f397c`，内含 `coinbase.js`（`8c1ea67e021fe82120a99d3bc33c92dec4845f5af94f192e17104e14ca04ecee`）、`seaport.js`（`f7052689181410efcf4c857c8a0eeb8bf911ff9958a88884063edf5d43578437`）、`wallet-connect-v2.js`（`56ee391037568f8f72a191635288afe7274cb7cb2439d1cdadc407be07b3925c`）、`wallet-connect-v3.js`（`3c141574427ff088849cebd2fde1bde711158020be7edb496bcf41b8c10d5231`）
    * 按租户生成的 UUID 定制脚本示例：`4d5d4a30-38d8-4e61-90b6-92c7e473cca4.js`
  * **本地样本归档**：无关联本地实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒账号劫持、付费广告投放与“空投/赔付”诱饵引流

* **行为序列与强迫交互**：
  1. 在 Scam-as-a-Service（诈骗即服务）架构下，Inferno Drainer 开发者通过 Telegram 频道与用户面板向租户提供恶意抽干脚本与按需建站服务；下游推广者（Customers）通过四类主要流量渠道分发钓鱼站点：
     - **入侵劫持（Hacking）**：攻陷项目方官方 Discord 与 X（原 Twitter）账号，或实施前端与供应链攻击替换官方链接；
     - **自然流量截留（Organic Traffic）**：接管已过期的官方 Discord 邀请链接，或大批量运营高仿 X 账号发布 NFT/代币空投贴；
     - **付费广告投流（Paid Traffic）**：在 Google Search、X 与 Telegram 购买广告位将高仿钓鱼站点置顶；
     - **定向私信（Others）**：通过电子邮件、社交媒体及即时通讯软件私信发送空投或维权赔付链接。
  2. 钓鱼落地页复刻知名加密货币门户的高清视觉素材、精准 Logo 与官方排版（仿冒超过 100 个加密品牌），围绕免费领币、NFT 铸造或“黑客赔付/解冻”制造贪利或紧急补偿心理，诱导用户点击连接钱包。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页诱导文案原话（来自 Group-IB 监测样本）】**
> * `"Exclusive airdrop"`（独家专属空投）
> * `"First ever company airdrop"`（公司首次空投）
> * `"Last company airdrop"`（公司最后一次空投）
> * `"The biggest airdrop"`（最大规模空投）
> * `"A company was hacked"`（公司曾遭黑客攻击——引导领取受损补偿金）
> * `"The company's assets were frozen and are now available again"`（公司资产此前被冻结，现已重新开放申领——引导领取恢复资金）
>
> **【原文转述话术】**
> * 以“free tokens”（免费代币）、铸造 NFT 领取奖励（`"mint NFTs and claim the rewards"`）或对持币人发放奖励（`"rewards for token holders"`）等名义诱导用户点击授权。

#### 阶段 2：扫码/钱包连接、反探测过滤与低余额“放长线”延迟探测

* **行为序列与强迫交互**：
  1. 受害者访问高仿 DApp 站点后，页面引导其使用移动钱包扫描网页展示的 **QR 二维码**（或通过 WalletConnect / Coinbase 协议插件）连接自托管钱包。
  2. 为规避安全插件黑名单与沙箱扫描，钓鱼站点前置 Cloudflare 验证或伪造 CAPTCHA 页面阻挡自动化爬虫检测，部分变种还利用 XSS 漏洞绕过钱包内置黑名单，并在页面中禁用鼠标右键与快捷键防止用户查看网页源码。
  3. 钱包连接成功后，Drainer 脚本自动静默盘点受害者链上余额最高且最易转移的资产，并执行 **最低钱包价值校验（minimum wallet values）**：若检测到当前钱包资产总额 **低于 100 美元**，脚本会暂不发起恶意交易，甚至允许流程看似无害地继续，以此欺骗习惯先用小额测试钱包试水再切换主钱包的高净值用户，待其换连大额钱包后再触发攻击。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 引导受害者通过扫描二维码或点击连接钱包按钮绑定账户，以“核验空投资格 / 领取恢复资金或奖品”为名请求 DApp 连接授权。

#### 阶段 3：伪造 Web3 协议发起 `Permit` / `setOwner` 等恶意离线签名与交易模拟欺骗

* **行为序列与强迫交互**：
  1. 确认目标钱包资产高于阈值后，页面头部加载的伪装脚本（`seaport.js`、`wallet-connect.js`、`coinbase.js`）借已建立的 DApp 会话，将恶意资产转移指令包装成“领取空投/奖品”的常规交互请求推送至钱包签名弹窗。
  2. 2024 年大额盗窃案件中，攻击者主要诱导签署以下恶意签名类型：
     - **`Permit` 离线签名（占比 56.7%）**：无需链上即时支付 Gas 即可完成代币授权；
     - **`setOwner` 签名（占比 31.9%）**：直接篡改 Proxy 代理合约所有权（2024 年 8 月一起针对 Proxy 所有权修改的 `setOwner` 钓鱼签名导致单名受害者损失 **5,500 万美元 DAI**）；
     - **`Transfer`（占比 4.5%）** 与 **`increaseAllowance`（占比 3.5%）**。
  3. 为绕过钱包端安全告警，Drainer 运用两项高阶对抗手法：一是利用钱包规范化（normalization）处理流程构造“钱包可正常解析但安全检测层会漏报”的畸形签名；二是欺骗钱包的交易模拟结果（Deceiving wallet simulation results），使钱包预览界面无法如实警示资产清零风险。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 界面提示受害者签署并确认交易即可领取空投代币、NFT 奖励或补偿资金，掩盖弹窗底层实际请求的 `Permit`、`setOwner` 或 `increaseAllowance` 资产控制权变更指令。

#### 阶段 4：链上资产瞬间抽干与 DaaS 20/80（或 30/70）自动分账

* **行为序列与强迫交互**：
  1. 受害者在钱包端逐一点击确认签名与跨链切换请求（Drainer 的每次换链与每笔交易均需受害者手动确认）后，攻击合约或操作者立即将受害者账户内高价值质押代币（Staking & Restaking）、稳定币（Stablecoin）、Aave 抵押品或 Pendle 收益代币全额转走。
  2. 赃款入账后按 DaaS 智能协议自动分账：常规模式下 **20%** 转入 Inferno Drainer 开发者地址，**80%** 归引流租户所有；若由开发者团队直接为缺乏技术能力的租户免费制作并托管钓鱼网站，团队管理方则抽成 **30%**。
  3. 租户可在后端管理面板（如 `inferno-drainer[.]com` / `dfgdfgqg[.]com`）实时查看三项运营指标：`number of connections`（钱包连接数）、`successful hits`（成功确认交易数）与 `price of the stolen assets`（窃取资产总价值）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页 `<head>` 多协议脚本注入与租户 UUID 隔离机制**：
  * 典型 Inferno Drainer 钓鱼站点的 HTML `<head>` 区块会同时嵌入伪装协议脚本与租户专属配置文件，例如 Group-IB 在某实样站点中观测到同时加载 `seaport.js`、`wallet-connect.js` 以及由面板 `storage config` 模块编译生成的 UUID 定制脚本 `4d5d4a30-38d8-4e61-90b6-92c7e473cca4.js`，使研究人员可通过 UUID 区分不同下游诈骗租户。
* **脚本分发架构演进（GitHub 托管 → `files.zip` 打包内置）**：
  * 早期版本（最早见于 2023-05-15，如 `zkcync[.]xyz`）直接外链 GitHub Pages 脚本 `kuzdaz.github.io/script/seaport.js`、`kuzdaz.github.io/seaport/seaport.js` 及 `kasrlorcian.github.io` 下的 `coinbase-wallet-sdk.js`；随后开发者改用面板生成的 `flies.zip` / `files.zip` 打包分发 `coinbase.js`、`seaport.js`、`old-wallet-connect.js`、`wallet-connect.js`（以及 12 月面板中的 `wallet-connect-v2.js`、`wallet-connect-v3.js`），直接内嵌于钓鱼站点本地头部的加载逻辑中以摆脱 GitHub 封禁依赖。
* **前端反分析与检测绕过技术栈**：
  * **源码查看封锁**：钓鱼站点普遍禁用鼠标右键菜单与浏览器开发者工具快捷键，阻止受害者及分析人员查看网页源码（需借助 `view-source:` 协议前缀方能绕过前端限制）。
  * **访问隐蔽与黑名单规避**：结合 Cloudflare 或伪造 CAPTCHA 页面拦截安全扫描爬虫；利用 XSS 漏洞绕过钱包黑名单拦截；通过构造利用钱包规范化（normalization）差异的签名格式及欺骗钱包交易模拟（simulation spoofing）结果对抗端侧交易风控检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scam Sniffer 2024: Web3 Phishing Attacks - Wallet Drainers Drain $494 Million](https://drops.scamsniffer.io/scam-sniffer-2024-web3-phishing-attacks-wallet-drainers-drain-494-million)
  * [Inferno Drainer Scam Explained - Group-IB](https://www.group-ib.com/blog/inferno-drainer)
