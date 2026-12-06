# [事件] 密码管理器主密码钓鱼（LastPass 假维护与死亡证明继承 / 1Password 泄露告警 / KeeLoader）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球个人与企业密码管理器用户
* **涉事软件与样本**：仿冒 `LastPass` 钓鱼集群（`backup-lastpass.com`、`lastpassrecovery.com`、`lastpasscompliance.com`，载荷 `8ae49ed3cb1e076fd12eb1f5489f1be0c9be4264731b3afd4175cf3284bc1b79`）、仿冒 `1Password` 告警域（`onepass-word.com`）、社交广告仿冒 `Bitwarden` 扩展及木马化 `KeePass` 安装包 `KeeLoader`（`UNC4696`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 选定法定节假日周末群发高紧迫感邮件或投放恶意广告：对 `LastPass` 用户分别抛出「24 小时服务器维护请立即导出备份」或极具冲击力的「家属已上传您的死亡证明申请遗产继承接管，若您尚在人世请立即撤销」；对 `1Password` 与 `Bitwarden` 用户则谎称主密码已出现在暗网泄露库急需换密。 | **【限时维护备份、假死亡证明继承与泄露恐吓】**<br>LastPass 维护：「Protect Your Passwords: Backup Your Vault (24-Hour Window)」「Scheduled Maintenance: Backup Recommended」<br>LastPass 假遗产继承：「Legacy Request Opened (URGENT IF YOU ARE NOT DECEASED)」「A death certificate was uploaded by a family member to regain access to the Lastpass account」<br>1Password 告警：「Your 1Password account has been compromised」<br>Bitwarden 广告：「Warning: Your Passwords Are at Risk!」 |
| **2. 诱导进入/下载** | 邮件末尾刻意附上一句「切勿向任何人透露主密码（包括我们）」反向博取信任，诱导点击「Create Backup Now / Secure my account now」跳入高仿门户，或通过 Punycode 同形域名（带拉丁变音符 `ķ`）下载篡改版 `KeePass` 客户端（`KeeLoader`）。 | **【反向防钓鱼声明博取信任】**<br>「Your security is our top priority. Never share your master password with anyone - including us!」 |
| **3. 端内强迫交互** | 仿冒密码库网页要求输入主密码（Master Password）及二次验证码方可“导出加密备份”或“驳回死亡证明继承申请”；`KeeLoader` 则完全保留正版 KeePass 正常功能界面，在用户日常输入主密码解锁本地 `.kdbx` 数据库瞬间从内存钩取明文全量条目；另有网页透明点击劫持（`Clickjacking`）利用年龄确认弹窗单次点击偷取密码管理器扩展自动填充的凭据与 TOTP。 | — |
| **4. 盗刷/收割** | 攻击者拿到主密码与整个密码保险箱明文后，批量洗劫受害者名下所有交易所、企业云平台、网银与邮箱账户。 | — |

### 汇聚信源与样本
* [WithSecure Labs: KeePass trojanised in advanced KeeLoader malware campaign (2025-05)](https://www.withsecure.com/en/resources-hub/w-labs/keepass-trojanised-in-advanced-malware-campaign/)
* [Malwarebytes: Clickjack attack steals password managers' secrets (2025-08)](https://www.malwarebytes.com/blog/news/2025/08/clickjack-attack-steals-password-managers-secrets)
* [Malwarebytes: Phishing scam uses fake death notices to trick LastPass users (2025-10)](https://www.malwarebytes.com/blog/news/2025/10/phishing-scam-uses-fake-death-notices-to-trick-lastpass-users)
* [Malwarebytes: Phishers target 1Password users with convincing fake Watchtower breach alert (2025-10)](https://www.malwarebytes.com/blog/news/2025/10/phishers-target-1password-users-with-convincing-fake-breach-alert)
* [Bitdefender Labs: Investigation of a Malicious Facebook Ad Campaign Targeting Bitwarden Users (2025)](https://www.bitdefender.com/en-gb/blog/labs/inside-bitdefender-labs-investigation-of-a-malicious-facebook-ad-campaign-targeting-bitwarden-users)
* [Malwarebytes: Fake LastPass 24-hour maintenance emails target users (2026-01)](https://www.malwarebytes.com/blog/news/2026/01/fake-lastpass-maintenance-emails-target-users)
* [LastPass Official Blog: Security Alert on July 2026 Lookalike Compliance Phishing Campaign (2026-07)](https://blog.lastpass.com/posts/july-2026-phishing-campaign-compliance)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] CrossPlatform_202612_NodeStealer_Woff2FontDisguise_ClaudeCredentials_Crontab_81079ba0|Cross-Platform 2026-12 AI 时代开发者窃密器 NodeStealer fa-solid-400.woff2（伪装字体直偷 .claude/.credentials.json + AWS/NPM/Git + 5 分钟 crontab 实样）]]（`81079ba0fd19` · `Cross-Platform` · 本地实样已落盘）
