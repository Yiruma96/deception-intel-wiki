# [事件] Darcula v3、Lighthouse 与 Lucid 工业化 iMessage/RCS 钓鱼及绑定 Apple/Google Pay 贴卡盗刷

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 100+ 国家邮政、高速过路费（E-ZPass）与 316+ 金融机构持卡人
* **涉事软件与样本**：`Smishing Triad` 三大工业化钓鱼套件 `Darcula`（v2 / v3 `darcula-suite` AI 一键克隆建站）、`Lighthouse`、`Lucid`（累计超 110,000+ 恶意域名），配合多开 Android 模拟器 RCS 群发农场与 `Z-NFC` 跨境贴卡中继刷卡器

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 抛弃受运营商严格过滤的传统短信，改用 Apple `iMessage` 与 Google `RCS` 端到端加密通道群发包裹派送异常、未缴高速过路费或银行欺诈预警；为绕过 iOS 对陌生发件人链接的默认禁用机制，专门设计交互指令诱导受害者先回复字母 `Y` 再重开消息。 | **【iMessage 陌生链接激活诱导与包裹/过路费催缴】**<br>诱导激活超链接（引导收件人回复 `Y` 后退出重进使死链变蓝可点），谎称包裹地址不详需补缴运费或拖欠小额高速通行费。 |
| **2. 诱导进入/下载** | `darcula-suite 3.0` 通过无头 Chrome 自动抓取全球任意区域银行或邮政官网资产，并调用内置生成式 AI 自动生成并翻译本地语言的地址与信用卡采集表单（拦截全球安全厂商爬虫监控 IP）。 | — |
| **3. 端内强迫交互** | 受害者在克隆页面填入信用卡号、有效期、CVV2 并提交后，页面进入实时同步等待状态；攻击者后台同步在物理受控手机的 **Apple Pay 或 Google Wallet** 中发起「添加银行卡（Device Provisioning）」，触发发卡行向受害者手机下发真实的**移动钱包绑卡一次性验证码（OTP）**，诱使受害者误以为是“小额邮费扣款确认码”填入钓鱼页。 | — |
| **4. 盗刷/收割** | 攻击者瞬间完成 Apple Pay / Google Pay 移动钱包异地激活，随后或直接在线下奢侈品/金店用手机贴卡消费，或通过 `Z-NFC` 定制安卓软件将国内手机钱包的 NFC 支付信号实时中继给欧美线下车手在 POS 机隔空盗刷（2025 年下半年起更扩展至盗取券商账户实施跨境拉盘出货）。 | — |

### 汇聚信源与样本
* [Netcraft: Out of the Shadows — 'darcula' iMessage and RCS Smishing Attacks Target USPS & Global Postal Services (2024-03-27)](https://www.netcraft.com/blog/darcula-smishing-attacks-target-usps-and-global-postal-services)
* [Netcraft: The Bleeding Edge of Phishing — darcula-suite 3.0 Enables DIY Phishing of Any Brand (2025-02-20)](https://www.netcraft.com/blog/darcula-v3-phishing-kits-targeting-any-brand)
* [KrebsOnSecurity: Arrests in Tap-to-Pay Scheme Powered by Phishing & Z-NFC Relay (2025-03-21)](https://krebsonsecurity.com/tag/z-nfc/)
* [KrebsOnSecurity: China-Based SMS Phishing Triad (Darcula, Lighthouse, Lucid) Pivots to Banks & Apple/Google Pay (2025-04-10)](https://krebsonsecurity.com/2025/04/china-based-sms-phishing-triad-pivots-to-banks/)
* [Netcraft: AI-Enabled Darcula-Suite Makes Phishing Kits More Accessible, Easier to Deploy (2025-04-24)](https://www.netcraft.com/blog/ai-enabled-darcula-suite-makes-phishing-kits-more-accessible-easier-to-deploy)
* [Netcraft: Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands (2025-09-17)](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
