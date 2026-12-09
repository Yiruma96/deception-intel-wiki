# [事件] Scattered Spider仿冒Okta登录页结合语音社工劫持MFA

* **攻击类型**：密码框诱导 / 语音社工协同实时会话编排钓鱼（Vishing + 实时 MFA 劫持与推送轰炸）
* **活跃时间与地区**：2022 年末至 2026 年 1 月（CISA AA23-320A 于 2023-11-16 首次发布并于 2025-07-29 更新；Okta Threat Intelligence 于 2025-04 与 2026-01 发布专项通报） · 北美、英国及全球 · 美/加/澳/英七国机构联合通报其针对商业设施、电信、BPO、零售与关键基础设施的入侵与勒索活动；Okta 观测到此类按需定制、与电话话术实时同步的钓鱼套件在针对于 Google、Microsoft、Okta 及多家加密货币平台的语音社工攻击中呈持续放量态势
* **涉事软件与样本**：威胁组织 `Scattered Spider`（又名 `UNC3944`、`Scatter Swine`、`Oktapus`、`Octo Tempest`、`Storm-0875`、`Muddled Libra`）；仿冒目标涵盖 `Okta`、`Microsoft Entra / Microsoft 365`、`Google` 及加密货币交易平台；典型企业仿冒域名模式包括 `targetsname-sso[.]com`、`targetsname-servicedesk[.]com`、`targetsname-okta[.]com`、`targetsname-cms[.]com`、`targetsname-helpdesk[.]com`、`oktalogin-targetcompany[.]com`；实时同步钓鱼套件通过 Telegram 频道中继凭据，C2 面板支持实时切换 `Microsoft - Email`、`Microsoft - Incorrect Email`、`Microsoft - Password`、`Microsoft - Incorrect Password`、`Microsoft - Loading`、`Microsoft - Submit Phone OTP`、`Microsoft - Submit Authenticator`、`Microsoft - Approve Authenticator`、`Microsoft - Set Passkey`、`Microsoft - Done`、`Close Page/Oauth Popup` 等页面流；入侵后滥用的合法 RMM/隧道工具包括 `Fleetdeck.io`、`Level.io`、`Mimikatz`（S0002）、`Ngrok`（S0508）、`Pulseway`、`ScreenConnect`、`Splashtop`、`Tactical.RMM`、`Tailscale`、`TeamViewer`、`Teleport.sh`、`AnyDesk`；投递的恶意软件与勒索家族包括 `AveMaria`（`WarZone`，S0670）、`Raccoon Stealer`（S1148）、`VIDAR Stealer`、`RattyRAT`、`DragonForce Ransomware`；数据外泄与勒索通信通道包括 `MEGA[.]NZ`、美国数据中心（如 Amazon S3）、`TOR`、`Tox` 及加密通讯应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侦察画像、仿冒域名部署与冒充 IT 帮助台致电切入

* **行为序列与强迫交互**：
  1. **目标侦察与凭据预处理**：攻击者在公开商业情报网站、社交媒体及历史泄露库中检索目标企业员工的姓名、岗位职责、常用应用（尤其是 SSO 与加密平台）、PII 信息及企业 IT 支持热线号码；部分场景下直接从 Russia Market 等黑市购买员工或外包人员凭据，或先攻陷拥有目标企业网络访问权限的第三方服务商。
  2. **部署企业专属仿冒门户**：上线针对性注册的高仿真钓鱼域名（如将目标公司名与 `-sso`、`-servicedesk`、`-okta`、`-cms`、`-helpdesk` 拼接的组合域名），并将伪造页面预置为可由后台随时切换的多阶段认证流。
  3. **双线语音社工切入**：攻击者伪造公司内部或 IT 服务台来电号码致电目标员工，以“IT 支持”或“安全要求/工单处理”为借口诱导员工在浏览器访问指定钓鱼站点；同时 CISA 亦披露其会反向冒充员工致电企业或外包 IT 帮助台，通过多轮通话套取密码重置核验流程并诱导客服重置密码或迁移 MFA，或直接欺骗移动运营商实施 SIM 卡劫持（SIM Swap）以接管受害者手机号码与短信验证码。
* **真实诱骗原话 / 界面文案**：

> **【Okta 报告图 1：冒充技术支持电话诱导访问原话】**
> * `"Please sign-in to the following URL"`（“请登录以下网址”）
>
> **【原文转述话术（Okta & CISA 报告）】**
> * 攻击者在电话中冒充公司 IT 或技术支持人员，以“IT 支持或安全合规定期操作（IT support or security requirement）”为由指示目标在浏览器打开其提供的仿冒登录门户网址；在针对 IT 帮助台的来电中，则冒充公司员工提供经开源情报与社工收集的个人身份信息，要求协助重置账户密码并将 MFA 令牌迁移至攻击者控制的设备。

![阶段 1 实景（报告原图）：Okta 威胁情报绘制的 Scattered Spider 语音社工与实时会话编排钓鱼攻击完整时序图](../../assets/report_screenshots/p2_cred/www-okta-com-6280222307_004010d5.png)

#### 阶段 2：钓鱼页采集基础凭据并实时中继至真实认证门户

* **行为序列与强迫交互**：
  1. 受害者在电话引导下打开仿冒登录页，按照提示输入企业邮箱/用户名与密码（若误填或被测试，攻击者后台面板甚至具备 `Incorrect Email` / `Incorrect Password` 状态页面供其动态重引导）。
  2. 钓鱼套件前端脚本捕获用户输入的账号与密码后，自动实时中继发送至攻击者控制的 Telegram 频道。
  3. 攻击者在电话保持通话的同时，立即将该账密填入目标企业真实的 Okta、Microsoft Entra 或其他身份服务登录页，实时观测真实服务器返回的 MFA 挑战类型（推送通知、数字匹配、SMS/语音 OTP 或身份验证器验证码）。
* **真实诱骗原话 / 界面文案**：

> **【Okta 报告图 2：钓鱼套件后台对应的账号密码采集页面状态】**
> * 页面流选项包含 `"Microsoft - Email"`、`"Microsoft - Incorrect Email"`、`"Microsoft - Password"`、`"Microsoft - Incorrect Password"`、`"Microsoft - Loading"`，用于在受害者输入错误或等待攻击者后台试探真实登录门户期间维持拟真加载状态。

#### 阶段 3：后台面板实时同步操控页面流，语音诱骗通过 MFA 挑战

* **行为序列与强迫交互**：
  1. **客户端页面实时编排（Real-Time Session Orchestration）**：攻击者根据真实认证门户反馈的 MFA 要求，在钓鱼套件 C2 面板的 `Redirect` 下拉菜单中即时选定对应模块并点击 `Redirect`，远程强制受害者浏览器跳转至与之完全同步的伪造 MFA 页面（如提示已发送推送通知、要求提交 OTP 或输入验证器动态码）。
  2. **语音脚本与页面视觉双重施压**：面对正常情况下本会令用户警觉的“非本人发起的 MFA 推送”，电话中的攻击者提前告知受害者“即将收到推送通知，请点击接受”，并同步令网页显示推送已发出的确认界面，赋予该请求极强合理性；即使目标启用了带数字匹配（Number Challenge / Number Matching）的 MFA 推送，攻击者亦可直接在通话中口述要求受害者选择或输入特定数字，从而绕过此类非抗钓鱼 MFA 机制。
  3. **MFA 疲劳轰炸与 RMM 诱导（CISA 补充变体）**：除实时会话同步外，Scattered Spider 亦会连续发送大量 MFA 推送请求制造“MFA 疲劳（Push Bombing）”迫使员工点击“Accept”，或直接诱骗员工口述一次性验证码（OTP），或以远程排障为名引导员工下载运行 AnyDesk、ScreenConnect、TeamViewer 等商业远程协助工具。
  4. **伪造收尾脱身**：当受害者批准 MFA 挑战、攻击者从真实门户获取有效会话令牌（Session Token）后，攻击者在 C2 面板选中 `Close Ticket` / `Microsoft - Done`，将受害者浏览器切换至工单完成提示页，消除其疑虑并结束通话。
* **真实诱骗原话 / 界面文案**：

> **【Okta 报告图 1：语音指示批准 MFA 与页面工单关闭原话】**
> * `"I'm now sending you a push notification. Please accept it"`（“我现在正在向您发送一条推送通知，请点击接受。”）
> * `"You may now close this ticket."`（“您现在可以关闭此工单了。”）
>
> **【Okta 报告图 2：钓鱼套件 C2 面板 MFA 与收尾控制项原文】**
> * `"Accept user (default page)"`、`"Microsoft - Submit Phone OTP"`、`"Microsoft - Submit Authenticator"`、`"Microsoft - Approve Authenticator"`、`"Microsoft - Set Passkey"`、`"Microsoft - Done"`、`"Redirect to External URL"`、`"Close Page/Oauth Popup"`

![阶段 3 实景（报告原图）：Okta 威胁情报披露的语音社工钓鱼套件 C2 控制面板，攻击者可在通话中实时切换受害者浏览器的认证与 MFA 页面](../../assets/report_screenshots/p2_cred/www-okta-com-6280222307_f375d818.png)

#### 阶段 4：会话接管、持久化驻留与数据外泄/勒索

* **行为序列与强迫交互**：
  1. **身份持久化与提权**：攻击者利用窃得的会话令牌接管企业 SSO 账户后，立即注册攻击者自有 MFA 令牌、创建新账户（并搭配伪造社交媒体账号为其背书）；历史行动中亦曾向受害企业 SSO 租户添加联邦身份提供商并开启自动账户关联，从而在密码修改后仍能持续登录。
  2. **工具部署与横向搜集**：通过员工或已控主机部署商业 RMM 工具（AnyDesk、ScreenConnect、Splashtop、Pulseway、Fleetdeck.io、Level.io、Tactical.RMM 等）及 Ngrok/Tailscale/Teleport.sh 隧道，并投递 Raccoon Stealer、VIDAR Stealer、AveMaria（WarZone）或 RattyRAT；随后枚举 Active Directory，搜刮 SharePoint、凭据存放文档、代码仓库、代码签名证书、VMware vCenter、VPN 配置指南及 AWS Systems Manager Inventory，甚至利用现有或新建 EC2 实例及自装 ETL 工具归集数据。
  3. **反侦察与最终收割**：检索企业 Slack、Microsoft Teams 与 Exchange Online 邮件，甚至直接潜入安全团队的应急响应电话会议以侦察排查动向；针对 Snowflake 等云数仓执行数千次密集查询批量导出数据，并通过代理网络和轮换主机名隐匿行踪；最终将窃取数据上传至 MEGA[.]NZ 或美国境内云存储（如 Amazon S3）实施数据勒索，近年更在部分案件中部署 DragonForce 勒索软件加密 VMware ESXi 服务器，通过 TOR、Tox、电子邮件或加密通讯工具索要赎金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing kits adapt to the script of callers - Okta Threat Intelligence](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers)
  * [Scattered Spider - CISA Advisory AA23-320A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
