# [事件] 仿冒Trezor与SafePal固件安全警报网页弹窗诱骗输入助记词盗币

* **攻击类型**：金融欺诈（硬件冷钱包定向钓鱼 / 滥用官方工单系统与泄露订单数据投递 / 实体信件二维码引流 / 网页端诱骗输入助记词盗币）
* **活跃时间与地区**：2022 年 – 2026 年 11 月（Trezor 官方工单系统滥用攻击曝光于 2025 年 6 月；SafePal 订单数据泄露与后续定向邮件/实体信件钓鱼集中发生于 2026 年 8 月 – 11 月） · 全球硬件钱包用户 · 原文披露定量指标：SafePal 订单追踪插件越权漏洞累计波及两批数据——2025 年 3 月 2 日至 2026 年 4 月 11 日约 `39,798` 名客户订单信息（含姓名、邮箱、收货地址、电话及购买详情）及 2022 年 9 月 6 日至 2025 年 3 月 1 日共 `37,542` 条加密货币支付订单记录（含退款、重复及失败订单的姓名、邮箱、国家、订单号、购买产品与支付 ID）；SafePal 截至 2026 年 8 月已推动下线超过 `30` 个涉诈钓鱼网站与链接；BleepingComputer 另回顾 Trezor 2024 年 1 月第三方工单平台曾泄露约 `66,000` 名用户信息
* **涉事软件与样本**：仿冒硬件钱包品牌 `Trezor` 与 `SafePal`；Trezor 官方合法发件邮箱 `help@trezor.io`（被直接滥用作为工单回复发件人，案例工单号 `Ticket ID: 76696`）、钓鱼域名 `vault.trezor.guide`；SafePal 钓鱼手法涉及将域名中小写字母 `l` 替换为大写字母 `I` 的字符仿冒站（官方正确域名为 `www.safepal.com`，官方风险通告发件邮箱为 `security@safepal.com`、上报页面为 `https://www.safepal.com/scam-protection`）以及伪造实体邮寄信件中的二维码链接

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用官方工单机制或依托泄露订单数据精准触达

* **行为序列与强迫交互**：
  1. **Trezor 自动化客服工单滥用路径（2025 年 6 月）**：Trezor 支持站点允许任何人无需验证身份即可填写任意目标邮箱与工单标题创建工单，后台随后会自动向该邮箱发送工单受理确认信，并将**提交的工单标题原封不动写入邮件主题**。攻击者借此将钓鱼网址与紧急安全告警话术填入标题字段批量提交；受害者收件箱收到的邮件发件人为 100% 真实的官方地址 `help@trezor.io`，正文同样包含官方 Trezor 徽标、工单编号（如实拍图中的 `Ticket ID: 76696`）与官方支持提示，天然绕过发件人信誉与常规垃圾邮件过滤；
  2. **SafePal 泄露订单数据定向邮箱与实体信件投递路径（2026 年 8 月 – 11 月）**：因 SafePal 订单追踪插件存在授权校验缺陷，外部攻击者越权获取了大批客户姓名、邮箱、邮寄地址、电话与所购产品型号等订单数据（且 2026 年 8 月已有不法分子在公开网络兜售该数据集）。自 2026 年 11 月起，攻击者一方面向 2022–2025 年早期订单客户发送精准钓鱼邮件（11 月 25 日前后获报），另一方面向物理收货地址**大量邮寄带有二维码的实体钓鱼信件**（11 月 12 日官方确认），结合此前已知的假冒客服来电、短信与虚假退款通知，借助真实购买详情博取高度信任。
* **真实诱骗原话 / 界面文案**：

> **【Trezor 被滥用官方工单邮件主题原话（实景截图 `help@trezor.io` 发出）】**
> * `"Trezor Support ticket created - [URGENT]: vault.trezor.guide — Create a Trezor Vault now in order to secure assets who may potentially be at risk. - Ticket ID: 76696"`（已创建 Trezor 支持工单 - [紧急]：vault.trezor.guide — 立即创建 Trezor 安全库以保护可能处于风险中的资产。- 工单编号：76696）
>
> **【BleepingComputer 披露的 Trezor 邮件主题原话】**
> * `"[URGENT]: vault.trezor.guide - Create a Trezor Vault now in order to secure assets who may potentially be at risk."`（[紧急]：vault.trezor.guide - 立即创建 Trezor 安全库以保护可能处于风险中的资产。）
>
> **【SafePal 实体钓鱼信件与定向沟通话术（原文转述）】**
> * 邮寄实体信件普遍谎称存在「固件安全问题（firmware security issues）」或其他虚假警报，利用用户真实订单细节辅以紧迫措辞，要求收件人扫描信件内印制的二维码完成固件安全更新、退款或验证处理。

![阶段 1 实景（报告原图）：攻击者滥用 Trezor 官方工单自动回复机制从 help@trezor.io 发出的高危钓鱼主题邮件截图](../../../assets/report_screenshots/p3_ff/www-bleepingcomputer-com-fcdf233b9c_8a683161.png)

#### 阶段 2：诱导点击紧急域名或扫描实体信件二维码跳转高仿网页

* **行为序列与强迫交互**：
  1. 收到 `help@trezor.io` 发来的紧急工单提醒后，部分 Trezor 用户误以为官方发出资产高危预警，在浏览器中直接输入或访问邮件主题中标注的钓鱼域名 `vault.trezor.guide`；
  2. 收到实体信件或定向邮件的 SafePal 客户因信中准确写明了自身购买型号与收货信息，使用手机扫描信件内二维码或点击仿冒域名链接（部分钓鱼站采用小写 `l` 替换为大写 `I` 的视觉同形域欺骗用户）进入假冒 SafePal 官网界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外跳转提示文案。

#### 阶段 3：高仿安全库/固件修复网页弹窗索要 24 词助记词

* **行为序列与强迫交互**：
  1. 访问 `vault.trezor.guide` 或仿冒 SafePal 固件升级页面的受害者，在页面内看到高度仿真官方视觉设计的交互弹窗，指引用户“创建 Trezor 安全库（Trezor Vault）”或“完成紧急固件修复与钱包校验”；
  2. 网页界面进一步弹出助记词恢复表单，诱导硬件冷钱包用户在线输入由 **24 个随机单词组成的钱包助记词（Seed Phrase / Recovery Phrase）**、私钥或钱包密码。
* **真实诱骗原话 / 界面文案**：

> **【高仿网页诱导动作（原文转述）】**
> * 高仿网页以「立即创建 Trezor 安全库以保护风险资产」或「按指示执行未授权固件升级」为名，弹窗要求用户输入钱包助记词（seed phrase / recovery phrase）、私钥或钱包密码。

#### 阶段 4：跨设备异地恢复钱包与冷钱包资产清空

* **行为序列与强迫交互**：
  1. 尽管 Trezor 与 SafePal 硬件钱包在常规使用中属于离线冷钱包、任何转账均需设备物理按键确认，但 24 词助记词本质上是控制链上资产的主密钥（Master Key）；
  2. 攻击者通过钓鱼网页后台实时捕获用户提交的助记词后，直接在另一台钱包设备或软件端恢复同一钱包的完全控制权，绕开受害者手中的物理硬件设备限制，将冷钱包内加密资产全数转移盗空。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SafePal Official Blog: Unauthorized Access To A Subset Of Customer Order Information](https://www.safepal.com/en/blog/security-update)
  * [BleepingComputer: Trezor's support platform abused in crypto theft phishing attacks](https://www.bleepingcomputer.com/news/security/trezors-support-platform-abused-in-crypto-theft-phishing-attacks)
