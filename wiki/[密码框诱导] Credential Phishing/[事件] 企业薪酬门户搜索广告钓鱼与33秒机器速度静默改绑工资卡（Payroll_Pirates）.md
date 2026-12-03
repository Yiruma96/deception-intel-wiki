# [事件] 企业薪酬门户搜索广告钓鱼与 33 秒机器速度静默改绑工资卡（Payroll Pirates / Storm-2657）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 北美与跨国企业及高校员工自助薪酬系统
* **涉事软件与样本**：仿冒 `Workday`、`ADP`、`Paychex`、`Deel`、`Gusto`、`MyLowesLife` 的 AitM 钓鱼集群（`Payroll Pirates` / `Storm-2657` / `Storm-2755`，中继脚本 `Worker.js` `56755aaba6da17a9f398c3659237d365c52d7d8f0af9ea9ccde82c11d5cf063f`、`kel.js` `72864bd09c09fe95360eda8951c5ea190fbb3d3ff4424837edf55452db9b36fb`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 发薪日前夕在 Google / Bing 竞价投放薪酬平台登录词（如 `deel login`、`myloweslife`、`qusto.com`），根目录放置无害员工心理福利白页骗过广告审查，或向高校教职工群发伪装薪酬福利调整与传染病密接通知邮件。 | **【薪酬福利调整与合规通知邮件主题】**<br>「[UNIVERSITY NAME] 2025 Compensation and Benefits Update」<br>「Your compensation has been adjusted.」<br>「Revised Payroll Agreement」 |
| **2. 诱导进入/下载** | 经 `adspect.ai` 浏览器指纹斗篷过滤后，仅向真实目标员工展示 `/online` 目录下的克隆薪酬门户。 | — |
| **3. 端内强迫交互** | 克隆登录页故意灰化禁用 `Log in using Google` 与扫码登录按钮，遇到已绑定 Passkey 的员工则诱导点击 `use another method` 强制降级输入账号密码与动态口令，由后台 WebSocket 实时中继窃取会话。 | **【强制禁用快捷登录并诱导回退密码口令】**<br>禁用单点与扫码按钮，引导点击「use another method」交出可被中继的 OTP 验证码。 |
| **4. 盗刷/收割** | 攻击者先在受害者企业邮箱创建名为纯标点符号（`"...."` 或 `"''''"`）的隐藏收件箱规则自动彻底删除 `@myworkday.com` 银行卡变更告警信；随后自动化脚本在登录 `Workday` 后中位数仅 **33 秒**内完成钱骡银行卡绑定与发薪分配篡改（且即便管理员吊销 SSO 令牌，应用层独立会话仍能靠每 181 秒自动保活继续存活 83 分钟），于发薪日悄然截走工资。 | — |

### 汇聚信源与样本
* [Silent Push: Payroll Pirates — Industrial-Scale HR & Workday Phishing Network (2024-12)](https://www.silentpush.com/blog/payroll-pirates/)
* [FBI IC3 PSA250424: Cyber Criminals Target Payroll Accounts via Search Engine Ads (2025-04)](https://www.ic3.gov/PSA/2025/PSA250424)
* [Malwarebytes: Cyber criminals impersonate Deel & HR payroll platforms via Google Ads (2025-05)](https://www.malwarebytes.com/blog/threat-intel/2025/05/cyber-criminals-impersonate-payroll-hr-and-benefits-platforms-to-steal-information-and-funds)
* [Microsoft Security Blog: Investigating Storm-2657 Targeted Payroll Pirate Attacks on US Universities (2025-10-09)](https://www.microsoft.com/en-us/security/blog/2025/10/09/investigating-targeted-payroll-pirate-attacks-affecting-us-universities/)
* [Microsoft Security Blog: Investigating Storm-2755 Payroll Pirate Attacks (2026-04-09)](https://www.microsoft.com/en-us/security/blog/2026/04/09/investigating-storm-2755-payroll-pirate-attacks-targeting-canadian-employees/)
* [Reco Security Research: Inside a Machine-Speed 33-Second Workday Payroll Diversion Campaign (2026-11)](https://www.reco.ai/blog/inside-a-machine-speed-workday-payroll-diversion-campaign)
