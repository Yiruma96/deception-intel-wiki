# [事件] 邮箱轰炸加外部 Teams 语音伪装 IT 诱导 Quick Assist 与远控接管（Storm-1811 / UNC6692 / STAC4749 / Scattered Spider）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球企业与高管终端（Windows 桌面端为主）
* **涉事软件与样本**：Windows 预装 `Quick Assist`、第三方远控（`ScreenConnect`、`AnyDesk`、`RemSupp`、`Level.io`），以及 `Storm-1811`（`71d50b74f81d27feefbc2bc0f631b0ed7fcdf88b1abbd6d104e66638993786f8`、`RuntimeBroker.exe` `6F31CF7A11189C683D8455180B4EE6A60781D2E3F3AADF3ECC86F578D480CFA9`、`a.zip` `A47718693DC12F061692212A354AFBA8CA61590D8C25511C50CFECF73534C750`）、`UNC6692`（`SNOWBELT` `7f1d71e1e079f3244a69205588d504ed830d4c473747bb1b5c520634cc5a2477`、`SNOWGLAZE` `2fa987b9ed6ec6d09c7451abd994249dfaba1c5a7da1c22b8407c461e62f7e49`）、`STAC4749`（`GoGRPC` `9136ffb749c6cec13b826cd4f25ffdcf170375889feba9fee28dd74c32578f52`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 短时间内向目标员工或高管企业邮箱集中灌入数百封新闻通讯与订阅确认邮件制造收件箱瘫痪焦虑（2026 年 3 月监测中高管占比达 77%）；紧接着通过外部 `*.onmicrosoft.com` 或 `.top` 租户发起 Microsoft Teams 1对1 聊天或语音通话，在昵称尾部刻意拼接 `(Internal)` 与盾牌符号对冲系统外部标识。 | **【伪装内部 IT 支持昵称】**<br>「IT Support 🛡\| Corporate IT Service 🛠 (Internal)」<br>「Enterprise IT & Security (Internal)」<br>「Business IT Solutions & Support (Internal)」 |
| **2. 诱导进入/下载** | 假冒企业 Helpdesk 工程师声称正在紧急排查垃圾邮件轰炸故障，诱导受害人按下 `Ctrl + Win + Q` 唤起系统内置 `Quick Assist`（若受组策略拦截则改发 `AnyDesk`、`RemSupp` 或伪装本地垃圾邮件过滤补丁压缩包）。 | **【故障修复与安全补丁诱导】**<br>「Microsoft Spam Filter Updates \| Install the local patch to protect your account from email spamming」 |
| **3. 端内强迫交互** | 语音实时催促受害人在 `Quick Assist` 中输入 6 位安全协助码，连续点击 `Allow`（允许屏幕共享）与授权远程控制（`Request Control`）；或运行伪造修复工具弹出仿真检测进度窗稳住受害人视线，后台静默植入持久化远控客户端（`ScreenConnect` / `Level.io`）及定制后门。 | **【伪造校验进度界面】**<br>「Mailbox Repair and Sync Utility v2.1.5.」<br>「Checking mailbox integrity」 |
| **4. 盗刷/收割** | 借受控会话弹出伪造登录框或跳转 `EvilProxy` 钓鱼页窃取域账户凭据与 MFA 会话，或双向冒充员工致电真实 IT 服务台重置高权限 MFA，最快 12–48 分钟内完成域控横向渗透与勒索加密。 | — |

### 汇聚信源与样本
* [Microsoft Security Blog: Threat actors misusing Quick Assist in social engineering attacks leading to ransomware (2024-05-15)](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/)
* [Rapid7: Ongoing Social Engineering Campaign Linked to Black Basta Ransomware Operators (2024-05-10)](https://www.rapid7.com/blog/post/2024/05/10/ongoing-social-engineering-campaign-linked-to-black-basta-ransomware-operators/)
* [Google Cloud / Mandiant: UNC6692 Social Engineering & Custom Malware (2026-04-23)](https://cloud.google.com/blog/topics/threat-intelligence/unc6692-social-engineering-custom-malware)
* [ReliaQuest: Are Former Black Basta Affiliates Automating Executive Targeting? (2026-04-14)](https://reliaquest.com/blog/threat-spotlight-are-former-black-basta-affiliates-automating-executive-targeting/)
* [Zscaler ThreatLabz: Helpdesk Hijackers — Teams Vishing, Quick Assist, and GoGRPC Backdoor (2026-07-27)](https://www.zscaler.com/blogs/security-research/helpdesk-hijackers-teams-vishing-quick-assist-and-gogrpc-backdoor)
* [Arctic Wolf: Threat Actors Abuse Microsoft Teams External Chat for Initial Access (2026-10-26)](https://arcticwolf.com/resources/blog/threat-actors-abuse-microsoft-teams-external-chat-for-initial-access/)
* [CISA Advisory AA23-320A: Scattered Spider (2025-07-29)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
