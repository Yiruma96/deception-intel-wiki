# [事件] macOS首账户默认管理员设计放大假系统密码框提权爆炸半径及39亿条窃密口令日志实证与标准账户隔离机制案

* **攻击类型**：高危权限诱导 · 搜索赞助广告投毒与默认管理员权限放大效应（伪装 Mac 窃密木马结合默认首账户管理员配置扩大失陷破坏面）
* **活跃时间与地区**：2024 年 12 月至 2025 年 2 月（基于 2024 年度全球网络犯罪统计报告与 Intego 长期观测） · 全球 macOS 及跨平台终端；2024 年全年至少 430 万台计算机感染窃密木马，研究机构观测到多达 39 亿条密码源自窃密木马日志（Infostealer logs），窃密木马已成为 Intego 在野观测最常见的 Mac 恶意软件形态
* **涉事软件与样本**：通过 Google 及其他搜索引擎置顶“赞助广告（Sponsored results）”引导至仿冒官网分发的伪装正规 Mac 应用木马，以及曾混入苹果官方 App Store 的仿冒 LastPass 假密码管理器（Intego 指出可能被用作窃密木马）；受影响的 macOS 系统权限边界涉及首账户默认管理员（Administrator）配置及 `Users & Groups`、`Security & Privacy`、`Sharing`、`Startup Disk` 等敏感设置面板

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索引擎赞助广告投毒与官方应用商店伪装引流

* **行为序列与强迫交互**：
  1. 威胁行为体在 Google（及其他主流搜索引擎）批量购买展示于真实自然搜索结果之上的“赞助（Sponsored）”广告位，将其伪装为受害者正在检索的常用正规软件推广链接。
  2. 除搜索引擎外，伪装应用甚至一度突破审核混入苹果官方 App Store（例如假冒 LastPass 的密码管理器）。受害者基于对搜索置顶广告或应用商店渠道的默认信任点击进入仿冒站点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高仿页面诱导下载并运行伪装 Mac 窃密木马

* **行为序列与强迫交互**：
  1. 受害者跳转至外观与官网高度相似的钓鱼站点后，在不知情的情况下下载并安装伪装为合法 Mac 应用的木马程序。
  2. 与早期仅限 Windows 的窃密生态不同，Intego 指出面向 macOS 的信息窃取木马在近两年快速激增，已成为 Mac 平台在野最常见的恶意软件类别。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：macOS 首账户默认管理员机制放大凭据诱骗与系统失陷半径

* **行为序列与强迫交互**：
  1. 在 macOS 初始开机设置中，系统创建的第一个用户账户默认即为拥有安装软件与修改核心系统设置权限的管理员（Administrator）账户；绝大多数单人 Mac 用户日常直接以该管理员账户登录操作。
  2. 一旦窃密木马在活跃管理员会话中运行或借假认证弹窗骗取日常登录口令，攻击者即可直接触达远超普通账户的文件与配置范围，并具备修改 **Users & Groups（用户与群组）**、**Security & Privacy（安全性与隐私）**、**Sharing（共享）** 及 **Startup Disk（启动磁盘）** 等关键系统面板的特权，显著放大单点受骗后的爆炸半径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：大规模口令收割汇入黑市日志与标准账户隔离缓解边界

* **行为序列与强迫交互**：
  1. 窃密木马持续搜刮本机密码与账户凭据并回传至地下日志黑市，直接推高全球窃密规模——2024 年至少 430 万台主机感染窃密木马，多达 39 亿条密码被溯源至窃密日志。
  2. Intego 强调，即使设备仅由单人使用，也应在 **System Settings → Users & Groups** 中额外创建“标准用户账户（Standard user account）”作为日常登录环境，关闭自动登录与访客账户，并配合 FileVault 全盘加密与按需输入独立管理员凭据的隔离策略，从而将恶意软件或口令诱骗得手后的影响限制在非特权会话内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [10 Mac Security & Privacy Features: Default First-Account Administrator Risks & Standard Account Isolation - Intego](https://www.intego.com/mac-security-blog/8-mac-security-and-privacy-features-to-set-up-right-away)
  * [Report: 3.9 Billion Passwords Stolen by Infostealer Malware & Google Sponsored Ad Mac Trojans - Intego](https://www.intego.com/mac-security-blog/report-3-9-billion-passwords-stolen-by-infostealer-malware)
