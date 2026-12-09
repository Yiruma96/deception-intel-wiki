# [事件] MS Drainer借搜索与社媒广告导流假空投页盗走5900万美元

* **攻击类型**：搜索引擎与社交媒体恶意广告投毒（Google Ads 追踪模板域名欺骗 + 被盗已认证 X 账号推广）+ 地域定向与跳转欺骗审核绕过 + 高仿 DeFi/NFT 钓鱼站点钱包抽干（MS Drainer 源码买断制分发）
* **活跃时间与地区**：2023 年 3 月首次被发现，持续 9 个月至 2023 年 12 月（恶意活动在 5 月、6 月与 11 月达到峰值） · 全球范围（结合特定地域定向投毒以逃避审核） · MS Drainer 在 9 个月内累计从 63,210 名受害者（SC Media 亦报道为逾 60,000 名）盗走 5,900 万美元；自 3 月起累计监测到约 10,000 个使用钱包抽干程序的钓鱼站点；X 平台 60% 的钓鱼广告将用户导流至 MS Drainer 类窃密恶意软件
* **涉事软件与样本**：恶意家族：**MS Drainer**（暗网论坛直接面向所有买家一次性出售源代码，不同于同类全托管 Drainer 抽取 20% 手续费的分成模式）；导流载体：Google Search 赞助广告（滥用 Google Ads 追踪模板问题伪造官方域名）、X（原 Twitter）广告（大量源自密码与认证 Cookie 被盗的已认证账号）；仿冒 DeFi 协议品牌与诱饵主题：Zapper、Lido、Stargate、Defillama、Orbiter Finance、Radiant，以及所谓的限量版 `Ordinals Bubbles` NFT 系列

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用 Google 搜索追踪模板与被盗认证 X 账号投放恶意广告

* **行为序列与强迫交互**：
  1. 威胁行为者在暗网论坛购入直接售卖源码的 MS Drainer 后，以低成本在 Google 搜索与 X（原 Twitter）平台大范围投放加密钓鱼广告（2023 年 3 月起现身，5 月、6 月和 11 月活动最频繁）。
  2. **Google 搜索广告路径**：攻击者定向购买 `Zapper`、`Lido`、`Stargate`、`Defillama`、`Orbiter Finance`、`Radiant` 等热门 DeFi 协议关键词，同时滥用 Google Ads 的追踪模板问题（tracking template issue），使搜索广告表面呈现的网址看起来完全来自被仿冒项目的官方域名。
  3. **X 平台广告路径**：攻击者投放涵盖虚假空投或限量 NFT（如声称限量版 `Ordinals Bubbles` NFT 系列）主题的推广广告；据 MalwareHunterTeam 观察，大量此类广告直接由密码和认证 Cookie 遭信息窃密木马盗取的 X「已认证账号（verified accounts）」发出，占 X 平台钓鱼广告总量的 60% 以上。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在 Google 搜索广告中绑定 `Zapper`、`Lido`、`Stargate`、`Defillama`、`Orbiter Finance`、`Radiant` 等 DeFi 品牌关键词并伪装为官方域名 URL 吸引搜索用户点击。
> * 攻击者在 X 平台利用认证账号投放包括“所谓的限量版 Ordinals Bubbles NFT 系列”（`a supposedly limited edition non-fungible token collection from Ordinals Bubbles`）在内的诱饵主题广告。

#### 阶段 2：地域定向与「跳转欺骗」绕过广告审核并落地高仿钓鱼页

* **行为序列与强迫交互**：
  1. 为规避广告平台的安全审核机制，恶意广告结合了**特定地域定向（targeting only specific regions）**、**域名欺骗（domain spoofing）**以及**「跳转欺骗（redirect deception）」**技术：非目标区域或平台审查环境无法触发真实落地页，而真实目标用户点击广告后会被跳转重定向至搭载 MS Drainer 的高仿 DeFi 克隆站或假 NFT/空投钓鱼页（自 2023 年 3 月以来已观测到约 10,000 个使用钱包抽干程序的钓鱼网站）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿钓鱼前端诱导连接钱包并批准恶意交易

* **行为序列与强迫交互**：
  1. 受害者进入看似官方的 DeFi 协议界面或限量 NFT 活动页面后，按照页面流程连接加密钱包，并在前端交互引导下于钱包确认界面批准（approve）一笔看似正常的链上交互交易。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `A crypto drainer is a type of malware that tricks the user into approving a transaction which then automatically drains their cryptocurrency wallets.`（加密钱包抽干程序是一种恶意软件，通过欺骗用户批准交易，随后自动抽干其加密货币钱包中的资产。）

#### 阶段 4：自动划转钱包资产与规模化多团伙收割

* **行为序列与强迫交互**：
  1. 一旦受害者确认并批准交易，钓鱼页面嵌入的 MS Drainer 脚本随即自动触发资金划转，将该钱包中的加密货币资产全部抽干。
  2. 由于 MS Drainer 开发者在暗网直接向不限买家出售源代码（不采用传统抽成 20% 的托管模式），引发大批网络犯罪团伙并行投放，9 个月内累计从 63,210 名受害者（SC Media 报道为超 60,000 名）盗走高达 5,900 万美元资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Crypto Drainer Steals $59m Via Google and X Ads - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/crypto-drainer-steals-59m-google-x)
  * [Malicious ads enable crypto drainer theft of $59M - SC Media](https://www.scworld.com/brief/malicious-ads-enable-crypto-drainer-theft-of-59m)
