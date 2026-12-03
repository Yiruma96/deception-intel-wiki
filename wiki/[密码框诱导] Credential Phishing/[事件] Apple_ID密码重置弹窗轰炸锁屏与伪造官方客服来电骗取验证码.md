# [事件] Apple ID 密码重置弹窗轰炸锁屏（MFA Bombing）与伪造官方客服来电骗取验证码

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 iPhone、Mac 与 Apple Watch 用户（高净值与加密资产持有者高发）
* **涉事软件与样本**：滥用官方找回入口 `iforgot.apple.com`、数据经纪商档案库 `PeopleDataLabs`、伪造 Apple 官方客服主叫 `1-800-275-2273`、冒名 FaceTime `Apple Support` 通话及高仿结单网关 `appeal-apple.com`（携带真实 `@apple.com` 工单邮件确认）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者利用泄露库获取受害者 Apple ID 邮箱与完整手机号，在 `iforgot.apple.com` 绕过速率限制连续发起 **30 至 100+ 次**密码重置请求，瞬间将受害者名下所有 iPhone、Mac 与 Apple Watch 锁死在系统级阻塞模态框中（不逐一点完无法使用手机；深夜睡眠模式下 Apple Watch 首屏甚至仅露出「Allow」，需滚动表冠才能看到拒绝键）。 | **【系统级阻塞式密码重置弹窗】**<br>「Reset Password. Use this iphone to reset your Apple ID password」（按钮仅限「Allow」与「Don't Allow」） |
| **2. 诱导进入/下载** | 趁受害者因上百次原生系统报警陷入极度恐慌之际，攻击者立即伪造 Apple 官方客服号码 `1-800-275-2273` 呼入（2025–2026 变种更提前在官网替受害者提交真实支持工单触发 `@apple.com` 官方确认邮件，或直接发起显示为「Apple Support」的 FaceTime 通话）。 | **【假客服账户遇袭恐吓与真实工单背书】**<br>「Your account is under attack. We're opening a ticket to help you. Someone will contact you shortly.」<br>「Your Apple Account was used to sign in to iCloud on a Mac mini (2024).」 |
| **3. 端内强迫交互** | 假客服在电话中准确报出受害者住址与生日博取信任，随后后台触发真实的 Apple ID 短信一次性重置验证码（OTP），诱导受害者在电话中口述该 6 位验证码“用于拦截黑客请求”或在假冒结单网关填入“关闭工单”。 | **【诱导在假冒结单页填入短信验证码】**<br>「The agent on the line has initiated a ticket closing gateway: https://appeal-apple.com」 |
| **4. 盗刷/收割** | 一旦交出短信一次性验证码，攻击者立即重置 Apple ID 密码、踢出原机主所有受信设备并开启远程抹除锁机，进而洗劫 iCloud 钥匙串与绑定的银行及加密钱包账户。 | — |

### 汇聚信源与样本
* [KrebsOnSecurity: Recent 'MFA Bombing' Attacks Targeting Apple Users (2024-03-26)](https://krebsonsecurity.com/2024/03/recent-mfa-bombing-attacks-targeting-apple-users/)
* [Malwarebytes: MFA Bombing Taken to the Next Level Against Apple Users (2024-03)](https://www.malwarebytes.com/blog/news/2024/03/mfa-bombing-taken-to-the-next-level)
* [Eric Moret Incident Write-Up: Apple Support Real Case ID & Ticket Closing Gateway Phishing (2025-11)](https://medium.com/@eric.moret/i-almost-lost-my-apple-account-to-the-most-sophisticated-phishing-attack-ive-ever-seen-cff92a470950)
* [Malwarebytes: Warning — Scammers Are Using FaceTime Impersonating Apple Support to Empty Bank Accounts (2026-07)](https://www.malwarebytes.com/blog/news/2026/07/warning-scammers-are-using-facetime-to-empty-bank-accounts)
