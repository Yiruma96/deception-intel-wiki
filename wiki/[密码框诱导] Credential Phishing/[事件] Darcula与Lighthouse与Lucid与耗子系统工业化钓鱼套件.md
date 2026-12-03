# [事件] Darcula、Lighthouse、Lucid 与耗子系统（Haozi）工业化钓鱼套件

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 120+ 国家与地区（iOS iMessage / Android RCS / 移动浏览器）
* **涉事软件与样本**：Darcula（底层 Node.js 套件 `Magic Cat` / `darcula-suite v3`）、Lighthouse、Lucid（XinXin 团伙）、Smishing Triad、耗子系统（Haozi，`test-24[.]top`）、CoGUI / CoAceV / CoFish_Ws

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 黑产借助 Android/iOS 猫池设备农场，通过苹果 **iMessage** 与谷歌 **RCS** 端到端加密通道（绕过传统运营商短信防火墙）群发邮政包裹地址不详滞留、高速公路 ETC 欠费（FasTrak / E-ZPass）或税单催缴通知；在 iOS 端专门附带话术诱导受害人先回复如 `Y` 等任意字符以激活苹果短信超链接。 | **【物流滞留 / 高速欠费违约恐吓】**<br>谎称包裹因地址缺失暂停派送或存在未缴高速通行费，逾期将产生高额滞纳金或吊销驾照，要求回复激活链接立即处理。 |
| **2. 动态反测绘伪装（Cloaking）** | 受害人点击链接后，网关严格校验目标国家住宅 IP 与移动端 User-Agent；安全爬虫或桌面端访问将被静默重定向至无害假鞋服网店（如 Lighthouse / Lucid 共用的 `"LOAFING OUT LOUD"` 模板），仅真实手机用户会进入由 Puppeteer + 生成式 AI 1:1 克隆的官方缴费页。 | — |
| **3. 端内强迫交互** | 钓鱼页先以小额补缴运费/通行费为名，强迫填写姓名、详细住址、信用卡号、有效期与 CVV；提交后页面进入持续转圈等待态，后台 `Magic Cat` 操作员现场将该卡发起绑定至黑产控制的 **Apple Pay / Google Pay** 设备，并实时向受害人网页推送动态 OTP 短信验证码 / 银行 PIN 输入框。 | **【小额补费诱导绑卡与实时 OTP 索取】**<br>以前端「正在验证银行卡交易」加载动画锁住用户，实时弹出动态短信验证码输入框诱骗完成数字钱包授权。 |
| **4. 盗刷/收割** | 一旦受害人输入 OTP 完成 Apple Pay / Google Pay 绑定，黑产团伙立即将该手机（单机常预绑 4–6 张受害人数字钱包卡）用于线下奢侈品/金店 NFC 挥卡消费，或在地下频道直接按卡面额度打包转售预绑卡盗刷机。 | — |

### 汇聚信源与样本
* [Netcraft: Out of the Shadows — 'darcula' iMessage & RCS Smishing (2024-03-27)](https://www.netcraft.com/blog/darcula-smishing-attacks-target-usps-and-global-postal-services)
* [Netcraft: darcula-suite 3.0 Enables DIY Phishing of Any Brand (2025-02-20)](https://www.netcraft.com/blog/darcula-v3-phishing-kits-targeting-any-brand)
* [mnemonic: Exposing Darcula & Magic Cat Backend (2025-05-04)](https://www.mnemonic.io/resources/blog/exposing-darcula-a-rare-look-behind-the-scenes-of-a-global-phishing-as-a-service-operation/)
* [Netcraft: Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands (2025-09-17)](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
* [Silent Push: Smishing Triad Targets 121+ Countries & Pre-Loaded Digital Wallet Burner Phones (2025-04-10)](https://www.silentpush.com/blog/smishing-triad/)
* [Netcraft: Haozi's Plug-and-Play PhaaS ($280K+ USDT) (2025-05-29)](https://www.netcraft.com/blog/haozi-s-plug-and-play-phishing-as-a-service-has-facilitated-280-000-of-criminal-transactions)
* [Proofpoint: Disruption Targets CoGUI, CoAceV, CoFish_Ws & YAM Store (2026-10-14)](https://www.proofpoint.com/jp/blog/threat-protection/disruption-targets-major-chinese-phishing-kits-japanese-focus)
