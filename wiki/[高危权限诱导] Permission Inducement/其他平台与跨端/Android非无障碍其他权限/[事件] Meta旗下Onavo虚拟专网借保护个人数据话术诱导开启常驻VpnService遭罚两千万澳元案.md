# [事件] Meta 旗下 Onavo 虚拟专网借保护个人数据话术诱导开启常驻 VpnService 遭罚两千万澳元案

* **攻击类型**：高危权限诱导 · 假借免费高速隐私保护 VPN 之名在应用商店误导消费者授权系统级全局 VPN 流量接管权限，隐蔽实施设备全量应用与网页使用遥测并回传母公司用于商业情报分析（法律认定误导性商业数据收集）
* **活跃时间与地区**：2013-10（Facebook 收购 `Onavo, Inc.` 与以色列 `Onavo Mobile Ltd`）；**2016-02-01 至 2019-02**（`Onavo Protect` 在澳大利亚 Google Play 与 Apple App Store 开放下载）；**2016-12 至 2019-05**（服务在澳实际向用户开放运行，直至 2019 年 5 月关停）；2020-12（ACCC 正式提起诉讼）；**2023-07-26**（澳大利亚联邦法院宣判罚款） · **澳大利亚（全球性应用上架事件）** · **2016-02 至 2017-10 期间澳大利亚用户下载安装超 270,000 次**；Meta 旗下两家子公司 **`Facebook Israel Ltd` 与 `Onavo, Inc.` 各被判罚 1,000 万澳元（合计 2,000 万澳元）** 并需分摊 ACCC 诉讼费用（对母公司 Meta Platforms, Inc. 的直接指控经和解谈判后由法院驳回）
* **涉事软件与样本**：
  * **涉事应用**：`Onavo Protect`（免费移动虚拟专网 VPN 与部分用户场景下的数据管理服务应用，同步上架 Android Google Play Store 与 iOS Apple App Store）
  * **开发者与责任主体**：`Onavo, Inc.`（美国）、`Facebook Israel Ltd`（以色列，原 `Onavo Mobile Ltd`），均为 `Meta Platforms, Inc.`（原 `Facebook Inc`）间接全资子公司
  * **涉事高危能力**：跨应用与网页加密传输 VPN 服务通道（接管移动端全量网络流量并统计记录所有第三方 App 启动与浏览活动）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（应用商店以“免费高速隐私保护 VPN”吸引隐私敏感用户下载）

* **行为序列与强迫交互**：
  1. 2013 年 10 月 Facebook 收购移动分析公司 `Onavo, Inc.` 与 `Onavo Mobile Ltd`（后者更名为 `Facebook Israel Ltd`）后，由该两家间接全资子公司负责 `Onavo Protect` 在澳大利亚 Google Play 与 Apple App Store 的开发、上架与商店页面文案宣传。
  2. 2016 年 2 月 1 日至 2019 年 2 月期间，两家公司将 `Onavo Protect` 宣传为一款免费的虚拟专网（VPN）产品（对部分用户亦称为数据管理服务），强调其运用加密及其他安全机制保障用户的应用与网页传输安全，在 2016 年 2 月至 2017 年 10 月间吸引澳大利亚用户安装超过 **270,000 次**。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 与 Apple App Store 应用商店推广文案】**
> * `"Use a free, fast and secure VPN to protect personal information"`（使用免费、快速且安全的 VPN 来保护个人信息）
> * `"Helps Keep You and Your Data Safe"`（帮助保护您和您的数据安全）

#### 阶段 2：诱导授权与知情剥离（掩盖商业情报采集真实用途）

* **行为序列与强迫交互**：
  1. 应用商店详情页与安装引导着重强调“保护用户个人数据与隐私安全”，在用户认知中确立“`Onavo Protect` 仅把用户数据用于提供 VPN 安全传输本身”的预期。
  2. `Facebook Israel` 与 `Onavo` 在提交澳大利亚联邦法院的联合陈述中承认，其商店宣传页传达了用户数据仅用于提供 Onavo Protect VPN 的印象，却**未能充分披露**所采集的用户线上活动数据还会被用于提供 VPN 之外的其他目的——包括充当母公司 Meta 的“商业情报工具（business intelligence tool）”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（据法院联合陈述还原商店宣传传达口径）】**
> * Google Play 与 Apple App Store 商店页面向用户传达：`Onavo Protect` 收集的数据仅用于提供 Onavo Protect VPN 服务以保护其个人数据安全，未提及澳大利亚用户的在线活动数据同时被用作支持 Meta 商业利益的“商业情报工具”。

#### 阶段 3：端内权限开启与全局流量接管（建立常驻 VPN 通道）

* **行为序列与强迫交互**：
  1. 自 2016 年 12 月服务在澳正式启用直至 2019 年 5 月服务终止期间，希望通过 VPN 保护个人隐私的消费者在下载安装 `Onavo Protect` 后，批准系统建立 VPN 加密连接。
  2. 借助 VPN 隧道对设备网络流量的底层接管能力，应用在用户端持续处于激活工作状态，得以观测经过设备传输的网页与第三方应用程序活动。
* **真实诱骗原话 / 界面文案**：原文未披露应用内开启 VPN 弹窗的逐字界面文案。

#### 阶段 4：全量应用与网页遥测回传及商业竞争收割

* **行为序列与强迫交互**：
  1. `Onavo` 与 `Facebook Israel` 将 `Onavo Protect` 收集的澳大利亚用户个人互联网与应用程序活动数据，经匿名化（anonymised）与聚合（aggregated）处理后共享回传给母公司 `Meta`（原 `Facebook Inc`）。
  2. 共享数据涵盖用户上网和 App 使用详尽记录——包括用户访问过的**每一个应用程序（every app they accessed）**以及在各款应用上花费的**具体使用时长（time they spent using those apps）**。
  3. Meta 将上述来自“隐私保护 VPN”用户的端侧遥测数据直接用于自身的**市场调研（market research）**与商业利益决策，最终被法院认定在《澳大利亚消费者法》下构成易于误导公众的行为并遭重罚 2,000 万澳元。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [$20m penalty for Meta companies for conduct liable to mislead consumers about use of their data](https://www.accc.gov.au/media-release/20m-penalty-for-meta-companies-for-conduct-liable-to-mislead-consumers-about-use-of-their-data)
