# [事件] 假冒Ledger Live上架应用商店弹窗诱骗输入24词助记词盗币

* **攻击类型**：金融欺诈 / 假冒硬件钱包桌面伴侣应用上架官方应用商店窃取助记词盗币
* **活跃时间与地区**：2023 年 10 月 19 日（微软商店版本上架）至 2023 年 11 月 8 日曝光下架，及后续波及 macOS App Store 的同类变体 · 全球硬件钱包用户 · 微软应用商店事件累计被盗约 76.8 万美元（初始披露 16.8+ BTC，约合 58.8 万美元，数小时后升至 76.8 万美元），其中 Reddit 一名受害者自述损失毕生积蓄（1.85 万美元比特币及约 8,000 美元山寨币）；Mac App Store 事件在数日内造成 50 名受害者约 950 万美元加密资产被盗（包括 3 名受害者损失七位数美元及音乐人 G. Love 损失 5.9 BTC），赃款经由逾 150 个与混币服务关联的 KuCoin 充值地址清洗
* **涉事软件与样本**：伪装应用名称 `Ledger Live`（篡改 Ledger Live 开源代码后提交至 Microsoft Store 与 Apple Mac App Store；Apple App Store 发行商名称为 `Leva Heal Limited`）；波及多链资产（Bitcoin、Ethereum、Tron、Solana、Ripple）；洗钱通道涉及逾 150 个 KuCoin 充值地址及混币服务

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：代码篡改与官方应用商店上架伪装

* **行为序列与强迫交互**：
  1. **Microsoft Store 案例（2023 年 10 月–11 月）**：攻击者获取开源的官方 Ledger Live 软件代码并对其进行恶意修改（amended），随后自 2023 年 10 月 19 日起将该恶意版本提交并成功通过审核，上架至微软官方应用商店（Microsoft Store）。
  2. **Mac App Store 案例**：攻击者使用发行商名称 `Leva Heal Limited` 将假冒 Ledger Live 应用上架至苹果 macOS App Store，并通过每隔数天发布一次“重大更新”的方式操纵应用版本历史记录，使其页面呈现长期维护、正规迭代的假象。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者利用官方应用商店作为分发背书，并在 Mac App Store 通过高频伪造版本更新记录（每隔数日发布主要版本更新）营造应用正规可信的表象。

#### 阶段 2：用户搜索信任与本地下载安装

* **行为序列与强迫交互**：
  1. 硬件钱包用户基于对微软官方应用商店或苹果 Mac App Store 审核机制的信任，在商店内直接搜索并下载安装该假冒 Ledger Live 桌面客户端（而 Ledger 官方 Mac 应用仅在官网提供，并未上架 App Store）。
  2. 例如一名 Reddit 受害者在下载安装微软商店版本时未能识别异常红旗（如差评、可疑描述、公司名及缺乏官方支持页面等）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：应用内弹窗诱骗输入助记词（Seed Phrase）

* **行为序列与强迫交互**：
  1. 受害者启动假冒的 Ledger Live 桌面应用后，恶意客户端呈现与官方界面高度相似的交互流程，诱导用户在应用内直接输入钱包的恢复助记词（seed phrases）。
  2. 用户误以为是在官方伴侣软件中完成钱包恢复或连接配置，遂在客户端界面交出助记词。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒 Ledger Live 客户端通过应用内交互界面诱导用户输入其钱包助记词（tricked users into entering their seed phrases），使攻击者得以接管其数字钱包。

#### 阶段 4：获取完全控制权、跨链盗币与混币清洗

* **行为序列与强迫交互**：
  1. 一旦受害者输入助记词，攻击者即刻获得对应加密钱包的完全控制权，迅速跨链转移钱包内全部资产。
  2. 在 2023 年 11 月微软商店事件中，区块链侦探 ZachXBT 最初披露已有超 16.8 BTC（约 58.8 万美元）被盗，数小时后确认失窃总额已升至 76.8 万美元，随后微软将该应用下架；Reddit 受害者损失 1.85 万美元比特币及约 8,000 美元山寨币。
  3. 在 Mac App Store `Leva Heal Limited` 事件中，攻击者在数日内从 50 名受害者处窃取横跨 Bitcoin、Ethereum、Tron、Solana 与 Ripple 等多条公链的约 950 万美元资产，并通过逾 150 个关联混币服务的 KuCoin 充值地址进行资金清洗；后续苹果下架该应用，KuCoin 亦冻结了相关涉案账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender: Rogue Developer Steals $768,000 in Crypto with Fake Ledger Live App](https://www.bitdefender.com/en-au/blog/hotforsecurity/rogue-developer-steals-768-000-in-crypto-with-fake-ledger-live-app)
  * [SC Media: Fake Ledger app on Mac app store scams users out of $9.5 million](https://www.scworld.com/brief/fake-ledger-app-on-mac-app-store-scams-users-out-of-9-5-million)
