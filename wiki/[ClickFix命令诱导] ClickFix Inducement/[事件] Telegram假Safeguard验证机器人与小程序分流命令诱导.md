# [事件] Telegram 假 Safeguard 验证机器人（OfficiaISafeguardRobot）与小程序分流诱导

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024.11–2026 · 全球（Telegram Windows / macOS / 移动端）
* **涉事软件与样本**：仿冒验证机器人 `OfficiaISafeguardRobot`（大写 `I` 替换小写 `l`）、`SafeguardsAuthenticationBot`、`Safeguardsauthbot`；关联分发框架 `ErrTraffic` / `ClearFake`；投递载荷 Lumma Stealer（`2bc23b53bb76e59d84b0175e8cba68695a21ed74be9327f0b6ba37edc2daaeef`）、Atomic Stealer（`42d51feea16eac568989ab73906bbfdd41641ee3752596393a875f85ecf06417`）、Infiniti Stealer（`1e63be724bf651bb17bcf181d11bacfabef6a6360dcdfda945d6389e80f2b958`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 在 X（Twitter）伪造加密 KOL 账号回复或空投公告，诱导用户点击加入封闭式 Telegram 投资/空投频道；频道内禁言全员，仅置顶一条高仿 `@Safeguard` 官方入群验证卡片。 | **【入群门禁验证诱导】**<br>按钮文案：「Tap to verify」 |
| **2. 设备指纹（UA）智能分流与故意报错** | 用户点击 `Tap to verify` 拉起 Telegram Mini-App 内置 WebView 后，前端按操作系统精准投喂：<br>• **手机端**：转向伪造 Telegram 登录/扫码授权页套取手机号、短信验证码与两步验证（2FA）密码；<br>• **Windows / macOS 桌面端**：弹出必定验证失败的假 Cloudflare / 人机验证框，制造「常规验证故障」迫使用户走手动命令验证。 | **【伪装人机验证步骤】**<br>「Verify you are human」<br>「Complete these Verification Steps」<br>「Verification ID: 4963」 |
| **3. 端内强迫交互** | WebView 静默向系统剪贴板写入混淆后的 PowerShell / `mshta` 或 macOS `curl | bash` 命令（尾部拼接验证编号注释），展示短视频动画手把手指导按 `Win+R` 或打开终端粘贴回车；macOS `ClickLock` 等变种在终端输出假 Cloudflare 认证进度条麻痹用户，并以 200ms 间隔强杀桌面进程逼迫输入本机开机密码。 | **【终端伪装通过提示麻痹用户】**<br>「CLOUDFLARE CAPTCHA ACCESS CONTROL」<br>「Verifying you are not a bot」<br>「Access granted. Verification complete. You can now go back to your browser and reload.」 |
| **4. 盗刷/收割** | 后台静默落地 Lumma、AMOS、Infiniti Stealer 或 Remcos RAT，直接掏空桌面/浏览器加密钱包、Telegram 本地 `tdata` 会话目录与全站保存密码（Scam Sniffer 统计该手法曾单季激增 2000%）。 | — |

### 汇聚信源与样本
* [SlowMist: New Scam Technique — Fake Safeguard Scam on Telegram (2025-01)](https://slowmist.medium.com/new-scam-technique-fake-safeguard-scam-on-telegram-bb4803bad521)
* [Morphisec: CAPTCHA Chaos — From X Threads to Telegram (Lumma Stealer) (2025-01)](https://www.morphisec.com/blog/captcha-chaos-lumma-stealer/)
* [Bitdefender: Criminals Exploit Telegram Captcha to Trick Victims into Installing Malware (2025-01)](https://www.bitdefender.com/en-gb/blog/hotforsecurity/criminals-exploit-telegram-captcha-to-trick-victims-into-installing-malware)
* [Bitdefender: Telegram QR Code Scam Leads to Account Takeover (2026-04)](https://www.bitdefender.com/en-us/blog/hotforsecurity/telegram-qr-code-scam-account-takeover)
* [Malwarebytes: Infiniti Stealer — New macOS Infostealer Using ClickFix (2026-03)](https://www.malwarebytes.com/blog/threat-intel/2026/03/infiniti-stealer-a-new-macos-infostealer-using-clickfix-and-python-nuitka)
* [Group-IB: ClickLock Stealer — Paste Once, Lose Everything (2026-07)](https://www.group-ib.com/blog/clicklock-stealer-macos-malware/)
