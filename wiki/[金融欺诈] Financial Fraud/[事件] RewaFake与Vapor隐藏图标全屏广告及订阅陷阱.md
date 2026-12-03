# [事件] RewaFake、Vapor、IconAds 隐藏图标全屏恐吓弹窗与订阅陷阱

* **攻击类型**：金融欺诈
* **活跃时间与地区**：2024–2026 · 全球及中国大陆（Android）
* **涉事软件与样本**：Android/RewaFake（1,900+ 款假冒 Zelle/PayPal/Apple Pay/Huawei Health 空壳应用，SHA-256：`8a943f50417c53fd9d8f522fdb69d76c96ca386c2416a43d20f9181350282bd1`、`601639168ac739e08fd267e86ba7eae440116e5b295fe01c00098bc2d9845405`）、Vapor（Google Play 331 款应用、6000 万下载）、IconAds（352 款应用）、Konfety（畸形 ZIP 双生 APK）、国内清理大师接力链与工信部通报「弹窗无法关闭」应用

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **恐吓广告引流**：在网页、工具或短视频内投放伪装系统级警报的恐吓广告（Scareware Ads），谎称手机感染病毒、内存耗尽或账户即将封停；<br>• **品牌空缺词截流（RewaFake）**：在应用商店大量上架本不存在 Android 官方版的品牌词空壳应用（如 Apple Pay、Zelle 变体）。 | **【中毒与内存告急恐吓】**<br>「Your phone is infected with viruses」<br>「Last warning: Your account will be suspended or restricted」<br>国内常见：「手机内存不足」「清理手机缓存」 |
| **2. 诱导进入/下载** | • **热更新卸磨杀驴（Vapor）**：先以正常工具/健康小功能上架商店过审，随后通过更新移除全部正常功能；<br>• **清理接力闭环**：国内恶意清理软件在后台高频读取设备信息人为制造发热卡顿，诱导老年人连续下载「内存优化大师 → 超强清理大师 → 智能清理大师 → 手机管家Pro」。 | — |
| **3. 端内强迫交互** | • **隐藏桌面图标阻断卸载**：Vapor、IconAds（滥用 `activity-alias`）与 Konfety 在安装后立即隐藏桌面启动器图标并伪装成系统底层服务名，使受害者在桌面找不到入口卸载；<br>• **应用外全屏弹窗与假关闭键**：脱离应用上下文高频弹出全屏插屏广告、「信息窗口乱跳转、无法关闭」（工信部第 60 批通报典型违规项）；RewaFake 则用隐藏地址栏的 Chrome Custom Tab 强跳博彩问答页。 | **【高额奖金诱惑弹窗】**<br>「Win Mega Jackpot」<br>「50,000 COINS DAILY」<br>「PLAY FOOTBALL QUIZ」 |
| **4. 盗刷/收割** | 用户误触全屏弹窗或伪造关闭键后，被导向高达 $49.99/月的隐蔽周期扣费订阅陷阱（Fleeceware，DARKFLEECE 实测 75.21% 问题订阅应用含暗模式），或弹出伪造 Facebook/YouTube/信用卡表单直接窃取卡密。 | — |

### 汇聚信源与样本
* [McAfee Labs: Android/RewaFake — Uncovering a Large-Scale Fake Apps Adware Campaign on Google Play (2026-10-07)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/malicious-apps-google-play-store-adware-campaign/)
* [HUMAN Security Satori: IconAds Conceals Source of Ad Fraud from Users (2025-07-02)](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-alert-iconads/)
* [SecurityWeek（IAS Threat Lab & Bitdefender）：300 Malicious 'Vapor' Apps Had 60 Million Downloads (2025-03-20)](https://www.securityweek.com/300-malicious-vapor-apps-hosted-on-google-play-had-60-million-downloads/)
* [Zimperium zLabs: Konfety Returns — Malformed ZIP Evasion Techniques (2025-07-15)](https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques)
* [ACM CCS '26: AdLens — Efficient Detection of Deceptive Software Ads (2026-11)](https://gunesacar.net/papers/adlens-deceptive-sw-ads-ccs-26.pdf)
* [新浪财经：弹窗乱跳转、关不掉！工信部点名 23 款 App（总第 60 批）(2026-11-23)](https://t.cj.sina.cn/articles/view/2381872931/8df87f2301901mojy)
* [人民日报海外版：央视 3·15 曝光 4 款手机清理类 App 连环诱骗剖析](http://paper.people.com.cn/rmrbhwb/html/2021-04/14/content_3043522.htm)
