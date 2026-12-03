# [事件] 企业邮件与市政停车桩二维码钓鱼 Quishing（Tycoon 2FA 与 EvilTokens 设备码）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球（PC 邮件端 → 个人手机浏览器跨端逃逸；线下市政停车表/充电桩/共享单车）
* **涉事软件与样本**：`Tycoon 2FA` AiTM 钓鱼套件（`Storm-1747`）、`EvilProxy`、`EvilTokens` 动态设备码套件（`Storm-2992`）、`SquarePhish2` / `Graphish`、篡改工资卡团伙 `Storm-2755`；恶意二维码 PDF 样本（`b6130b45131035bec8d9b0304e934f2db0ee092ccaa709c3c2e8dd93770527bb`、`e2cdd7eb0ea24c22d1e3dfea557a5a47dfdcd7c6b00b05bd5d099e0c8633ac25`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 跨端视觉逃逸与物理覆贴引流** | • **企业邮件线**：将恶意链接编码进 PDF 附件或正文图片二维码（Q1 2026 激增 146%），以「薪资奖金调整 / 密码即将过期」诱导员工拿起**未装企业安全软件的个人手机扫码**，瞬间绕过办公电脑 EDR 与邮件 URL 网关；<br>• **线下市政贴纸线**：在路边停车计费表、新能源充电桩或共享单车锁具上直接粘贴假收款二维码覆盖原码。 | **【薪酬福利诱惑 / 密码过期恐吓】**<br>邮件标题：「Salary Bonus + Employer Benefits Reports 25」<br>「[organization name] OCTOBER_SALARY_AMENDED」<br>「Action Required: Password Expiration」 |
| **2. 前置人机门禁与邮箱预填增信** | 手机扫码经合法开放重定向与 Cloudflare Workers 跳转，前置 Cloudflare Turnstile 真人校验拦截安全爬虫；进入克隆的企业专属背景 Microsoft 365 登录页时**已自动预填受害员工真实邮箱**（且拒绝随便乱输的假测试密码）。 | **【伪装浏览器安全检查】**<br>「this page is running browser checks to ensure your security」 |
| **3. 端内强迫交互（AiTM 逆向代理 vs. 动态设备码）** | • **AiTM 实时中继（Tycoon 2FA）**：受害人输入密码后，实时回传微软 Authenticator 双因素数字匹配提示框诱导在手机点击批准；<br>• **动态 OAuth 设备码授权（EvilTokens / SquarePhish2）**：后端实时向微软申请 8 位动态设备码展示给受害人，诱导跳转**真实官方 `microsoft.com/devicelogin`** 粘贴该设备码完成授权，全程无需在钓鱼站输密码即可夺走会话。 | **【引导完成双因素数字匹配或设备码】**<br>「Open your Authenticator app, and enter the number shown to sign in.」<br>「complete secure authentication」 |
| **4. 工资卡暗中替换与盗刷收割** | 夺取企业 M365 会话后自动创建隐藏收件箱转发规则，`Storm-2755` 等“薪酬海盗”直接登录员工 `Workday` HR 系统或发信篡改工资直发银行卡号（Direct Deposit）截留月薪；线下停车假码则直接盗刷车主信用卡。 | — |

### 汇聚信源与样本
* [Microsoft Threat Intelligence: Unmasking EvilTokens — Getting to the Root of Device Code Phishing (2026-09-22)](https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing/)
* [Microsoft Threat Intelligence: Q1 2026 Email Threat Landscape — QR Code Phishing Up 146% (2026-04-30)](https://www.microsoft.com/en-us/security/blog/2026/04/30/email-threat-landscape-q1-2026-trends-and-insights/)
* [Microsoft DART: Investigating Storm-2755 “Payroll Pirate” Attacks (2026-04-09)](https://www.microsoft.com/en-us/security/blog/2026/04/09/investigating-storm-2755-payroll-pirate-attacks-targeting-canadian-employees/)
* [Palo Alto Unit 42: Evolution of Sophisticated Phishing Tactics — The QR Code Phenomenon (2025-04-01)](https://unit42.paloaltonetworks.com/qr-code-phishing/)
* [Sekoia TDR: Tycoon 2FA AiTM Phishing Kit In-Depth Analysis (2024-03-25)](https://www.sekoia.com/blog/tycoon-2fa-an-in-depth-analysis-of-the-latest-version-of-the-aitm-phishing-kit)
* [Proofpoint: Access Granted — Phishing with Device Code Authorization (SquarePhish2) (2025-12-18)](https://www.proofpoint.com/us/blog/threat-insight/access-granted-phishing-device-code-authorization-account-takeover)
* [U.S. FTC Consumer Alert: See a QR Code Parked Somewhere? Don't Scan It Yet! (2026-09-03)](https://consumer.ftc.gov/consumer-alerts/2026/09/see-qr-code-parked-somewhere-dont-scan-ityet)
