# [事件] UNC6040 语音社工诱导绑定篡改版 Salesforce Data Loader 与供应链 OAuth 令牌劫持

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球跨国企业客服中心与 SaaS CRM 租户
* **涉事软件与样本**：`UNC6040` / `ShinyHunters`（勒索簇 `UNC6240`、供应链簇 `UNC6395` / `Storm-3138`）、重命名为 `My Ticket Portal` 的篡改版 `Salesforce Data Loader` Connected App、在野连接页 `Login.salesforce.com/setup/connect?user_code=aKYF7V5N` / `8KCQGTVU` 及被劫持的 `Salesloft Drift` / `Gainsight` / `Klue` 集成应用

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 提前搜集跨国企业英语客服中心员工名录，伪造内部 IT 服务台主叫号码致电拥有 `API Enabled` 权限的客服代表，谎称正在排查全公司范围系统连接故障并需配合关闭自动生成的工单。 | **【伪装内部 IT 排查故障与关单借口】**<br>冒充 IT Support 声称需处理全企业连接异常并关闭自动工单（在攻击者试用租户中将恶意 Connected App 命名为「My Ticket Portal」配合话术）。 |
| **2. 诱导进入/下载** | 后台提前调用 OAuth 2.0 设备授权流（`response_type=device_code`，申请 `api` 与 `refresh_token` 高危权限域），在通话中实时指导员工在已登录的办公浏览器打开官方设备绑定页 `https://login.salesforce.com/setup/connect`（完全绕过密码与 FIDO2 通行密钥拦截）。 | **【实时语音催促输入 8 位设备连接码】**<br>诱导员工访问官方绑定入口（在野捕获真实参数如 `Login.salesforce.com/setup/connect?user_code=aKYF7V5N`、`user_code=8KCQGTVU`）填入 8 位连接码并点击批准。 |
| **3. 端内强迫交互** | 同时在自建钓鱼站点（如 `help[victim].com`）托管高仿 Okta 单点登录页，口头诱导员工在手机或电脑端输入密码与多因素验证码实现双通道收割；授权一旦点击通过，Salesforce 仅记录合法 `Remote Access 2.0` 登录，无任何木马落盘。 | — |
| **4. 盗刷/收割** | 经 Mullvad VPN 或 Tor 节点在 **10 分钟内**通过批量 REST 查询与 Python 脚本抽干全库客户表，**60 分钟内**利用工单内硬编码密钥横向切入 Okta 与 Microsoft 365（`UNC6395` 更利用窃取的 `Salesloft Drift` OAuth 令牌横向入侵上千家租户），潜伏后发信索要 72 小时比特币赎金。 | — |

### 汇聚信源与样本
* [Google Threat Intelligence Group (Mandiant): The Cost of a Call — From Voice Phishing to Data Extortion (2025-06)](https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion)
* [Google Threat Intelligence Group: Widespread Data Theft Targets Salesforce Instances via Salesloft Drift (2025-08)](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)
* [FBI Cyber Division FLASH-20250912-001: UNC6040 & UNC6395 Compromising Salesforce Instances (2025-09-12)](https://www.ic3.gov/CSA/2025/250912.pdf)
* [Salesforce Help: Permanently Retiring OAuth 2.0 Device Flow in Data Loader (2025-09)](https://help.salesforce.com/s/articleView?id=005132367&language=en_US&type=1)
* [Microsoft Security Blog: Defending SaaS-Based Applications Against ShinyHunters OAuth Abuse (2026-07-13)](https://www.microsoft.com/en-us/security/blog/2026/07/13/defending-saas-based-applications-against-shinyhunters-oauth-abuse/)
