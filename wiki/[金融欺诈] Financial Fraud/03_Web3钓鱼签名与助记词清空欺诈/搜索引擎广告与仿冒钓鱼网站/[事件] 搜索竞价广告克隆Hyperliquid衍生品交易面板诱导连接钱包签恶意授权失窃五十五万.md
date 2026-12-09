# [事件] 搜索竞价广告克隆Hyperliquid衍生品交易面板诱导连接钱包签恶意授权失窃五十五万

* **攻击类型**：金融欺诈 · 搜索引擎竞价广告投毒（Fake Google Search Ads）+ 仿冒去中心化交易平台钓鱼（Phishing Site）+ 恶意链上交易授权窃资（Wallet Drainer）
* **活跃时间与地区**：2026-08（报道发布于 2026-08-14 / 2026-08-15 WIB） · 全球加密货币交易用户 · 单名 Hyperliquid 受害用户失窃约 55 万美元 USDC（信源链接标注精确金额为 550,019 USDC），相关恶意 Google 广告活动随后被暂停
* **涉事软件与样本**：仿冒平台：Hyperliquid 仿冒钓鱼网站；引流渠道：冒用 Hyperliquid 相关关键词投放的虚假 Google Search 广告；涉案资产与链上流向：USDC（约 550,000 美元 / 550,019 USDC），被盗资金被转移至多个与攻击者关联的区块链地址（multiple blockchain addresses）；原始报道未披露具体钓鱼域名、受害钱包扩展名或恶意合约哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索竞价广告投毒与引流

* **行为序列与强迫交互**：
  1. 攻击者围绕去中心化交易平台 Hyperliquid 相关检索词购买 Google Search 广告（Google Search ads），将恶意推广链接置于搜索结果前列。
  2. 受害用户在搜索访问 Hyperliquid 平台时误点该虚假广告，被直接导流至攻击者搭建的仿冒网站。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：仿冒官网界面诱导接入

* **行为序列与强迫交互**：
  1. 钓鱼网站在页面视觉与交互形态上高度仿冒 Hyperliquid 官方平台（a fake website mimicking the platform），使受害者误以为处于正常交易前端。
  2. 钓鱼页按正常平台交互流程引导受害者接入钱包并准备执行后续交易操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：钓鱼前端触发恶意交易授权

* **行为序列与强迫交互**：
  1. 受害者在钓鱼网站交互过程中，被诱导在钱包端批准并签署恶意的链上交易授权请求（tricked into authorizing transactions on the fake site）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：资产划空与多地址分流转移

* **行为序列与强迫交互**：
  1. 受害者完成恶意授权签署后，账户内约 55 万美元 USDC（信源 URL 披露为 550,019 USDC）被盗走。
  2. 被盗资金随即被转移至多个与攻击者关联的区块链地址（multiple blockchain addresses）以分散追踪。
  3. 事后 Google 暂停了涉事恶意广告活动（suspended the malicious ad campaign）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pluang Security News: Fake Google Ads Steal $550K from Hyperliquid User](https://pluang.com/en/news-feed/pengguna-hyperliquid-kehilangan-550019-usdc-akibat-iklan-google-palsu)
