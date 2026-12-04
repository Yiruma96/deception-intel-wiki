# [事件] Signal 与 WhatsApp 假安全客服机器人与 sgnl:// 深链关联设备劫持（UNC5792 与 Star Blizzard）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球政企高管、科研智库、记者与防务人员移动端加密通讯账户
* **涉事软件与样本**：`UNC5792`（俄地下论坛 `Defisher` 面板、篡改版群邀请页 `e078778b62796bab2d7ab2b04d6b01bf`）、`UNC4221`（仿冒 `Kropyva` 页面与 `PINPOINT` 定位脚本）、`Star Blizzard`（`UNC4057` / `COLD RELIC`，`civilstructgeo.org`）、假客服账号 `Signal Security Support ChatBot` 及 `tg://login?token=` 深链二维码

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | **假官方机器人线**：在应用内将头像与昵称伪装成 `Signal Security Support ChatBot` 或 `Telegram security team`，私信警告设备存在可疑活动导致数据泄露或同步丢失风险。<br>**损坏二维码二次投递线（`Star Blizzard`）**：首封邮件故意嵌入扫不出的损坏二维码逼迫目标主动回信，确认真人后再发包裹在微软 Safe Links 内的 `t.ly` 短链。 | **【应用内假安全机器人泄露告警与反向防骗话术】**<br>「Dear User, this is Signal Security Support ChatBot. We have noticed suspicious activity on your device, which could have led to data leak.」<br>「DON'T TELL ANYONE THE CODE, NOT EVEN SIGNAL EMPLOYEES.」<br>「Action Required: Data Recovery Needed. Your Signal Account data (messages and media) is at risk of permanent loss due to a sync issue.」 |
| **2. 诱导进入/下载** | **`sgnl://` 与 `tg://` 协议深链调包（`UNC5792`）**：克隆正版 `signal.group` 入群邀请网页，将前端 `doRedirect()` 跳转目标从加群链接偷换为设备绑定深链 `sgnl://linkdevice?uuid=<攻击者UUID>&pub_key=<攻击者公钥>`（Telegram 侧则将 `tg://login?token=...` 编码进二维码）。 | **【伪装入群与系统登录按钮】**<br>「Авторизуватись у Signal」（登录 Signal） |
| **3. 端内强迫交互** | 受害者在手机端点击“加入群组”或扫码后，无需输密码即直接唤起客户端原生「关联新设备」确认弹窗；2026 年 6 月新变种更由假客服一步步诱导受害者进入 `Settings → Backups → View Recovery Key` 交出云端备份恢复密钥。 | — |
| **4. 盗刷/收割** | 攻击者桌面端实时镜像接收目标此后全部端到端加密消息与附件；一旦拿到备份恢复密钥，即便受害者注销重装也无法摆脱历史与后续云备份泄密。 | — |

### 汇聚信源与样本
* [The Citizen Lab: Rivers of Phish — Sophisticated Phishing Targeting Encrypted Messengers (2024-08-14)](https://citizenlab.ca/research/sophisticated-phishing-targets-russias-perceived-enemies-around-the-globe/)
* [Microsoft Security Blog: New Star Blizzard Spear-Phishing Campaign Targets WhatsApp Accounts via QR Linking (2025-01-16)](https://www.microsoft.com/en-us/security/blog/2025/01/16/new-star-blizzard-spear-phishing-campaign-targets-whatsapp-accounts/)
* [Google Threat Intelligence Group: Signals of Trouble — UNC5792 & UNC4221 Targeting Signal Messenger via sgnl:// Deep Links (2025-02-19)](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)
* [Palo Alto Networks Unit 42: Phishing on the Edge of Web & Mobile Using App-Auth Deep-Link QR Codes (2026-02-13)](https://unit42.paloaltonetworks.com/qr-codes-as-attack-vector/)
* [AIVD Netherlands: Cyber Campaign Targeting Signal & WhatsApp via Fake Support ChatBots (2026-03-09)](https://english.aivd.nl/latest/news/2026/03/09/russia-targets-signal-and-whatsapp-accounts-in-cyber-campaign)
* [FBI / CISA Public Service Announcement I-062626-PSA: Targeting Signal Backup Recovery Keys & PINs (2026-06-26)](https://www.ic3.gov/PSA/2026/PSA260626)
