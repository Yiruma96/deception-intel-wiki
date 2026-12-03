# [事件] RatOn、NFSkate 与 WindRelay 多阶段通话控屏加贴卡双通道盗刷

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 东欧（捷克/斯洛伐克）、俄语区及中亚（Android）
* **涉事软件与样本**：RatOn + NFSkate（SHA-256：`bf82609c55304c468996244d3ecc16348d9bea0891482ca724ffefcfaded8b66`、`bba15ecc8404698530761a122d3f03310b5e775f2e1552b645135fefd27e625c`；C2：`tiktok18[.]world`、`marvelcore[.]top`）、SpyNote + WindRelay 组合、Wonderland / MidnightDat / RoundRift（Telegram 双扩展名裂变）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **成人诱饵线（RatOn）**：通过仿冒成人短视频域名（如 `TikTok18+`）诱导下载一阶段投放器；<br>• **实时客服通话线（WindRelay）**：冒充银行安全专员发起长达十余分钟的紧急风控电话；<br>• **熟人 Telegram 裂变线（Mamont / Wonderland）**：盗用熟人 Telegram 会话群发伪装视频/法院传票的双扩展名 APK（如 `video.mp4.apk`）。 | **【熟人好奇诱饵 / 伪装系统更新】**<br>俄语熟人裂变原话：「Это ты на видео?」（视频里是你吗？）、「Смотри, там ты на фото!」（快看照片里有你！） |
| **2. 诱导进入/下载** | 外层无敏感权限壳启动后展示应用更新提示，通过 WebView JS 接口或原生解密释放二阶段远控木马（RatOn / 定制版以受害人姓名命名的 SpyNote）。 | **【伪装更新阻断】**<br>「install the update to use the app」 |
| **3. 端内强迫交互** | • **强制生物识别降级输 PIN**：RatOn 诱导开启无障碍与设备管理器权限后，主动执行 `expire_password` / `disable_keyguard` 令指纹/面容失效，逼迫受害人手动输入明文锁屏 PIN；<br>• **静默接力安装 NFC 木马**：攻击者借助已获无障碍权限的 RatOn / SpyNote，在后台静默下载并自动点击确认安装第三阶段 NFC 中继木马（NFSkate / WindRelay），无需触发系统屏幕共享告警。 | — |
| **4. 盗刷/收割** | 实现**单次攻击多通道同步收割**：① 无障碍 ATS 在网银内自动申请贷款并转账；② 自动打开 MetaMask / Trust / Phantom 钱包导航至设置页提取助记词；③ 通话中指令受害者将银行卡贴在手机背面输 PIN，经 WindRelay / NFSkate 在线下 POS/ATM 同步套现。 | — |

### 汇聚信源与样本
* [ThreatFabric: The Rise of RatOn — From NFC Heists to Remote Control and ATS (2025-09-09)](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
* [Group-IB: Gone with the WindRelay — SpyNote RAT + WindRelay NFC Combo Fraud (2026-08-12)](https://www.group-ib.com/blog/windrelay-nfc-spynote-rat-combo-fraud/)
* [Group-IB: Evolution of Android SMS Stealers in Uzbekistan — Wonderland / MidnightDat / RoundRift (2025-12-19)](https://www.group-ib.com/blog/mobile-malware-uzbekistan/)
* [Anti-Malware.ru（援引俄内务部 УБК МВД）：Mamont 短信与社交裂变原话通报 (2025-08-01)](https://www.anti-malware.ru/news/2025-08-01-121598/46863)
