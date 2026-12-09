# [事件] UNC6040语音诱导绑定Salesforce_Data_Loader与Salesloft供应链OAuth劫持

* **攻击类型**：高危权限诱导与 SaaS 供应链 OAuth 令牌劫持（语音社工诱导授权恶意 Connected App、结合第三方集成令牌窃取实现跨租户数据外传与勒索；核心涉及初始访问、持久化及数据收集与外传）。
* **活跃时间与地区**：2024 年 10 月至 2026 年 6 月（UNC6040 语音社工自 2024 年 10 月起持续活跃，2025 年 6 月波及 Google 某企业级 Salesforce 实例；UNC6395 于 2025 年 8 月 8–18 日滥用 Salesloft Drift OAuth 令牌并在 8 月 9 日波及少量关联 Google Workspace 邮箱，8 月 20 日官方吊销全部 Drift 令牌；后续于 2025 年 11 月波及 Gainsight 集成应用，2026 年 6 月 Storm-3138 入侵 Klue 平台） · 覆盖全球跨国企业英语客服中心及零售、教育、制造等行业 SaaS 租户（多起入侵后伴随 72 小时比特币勒索，个别案例中攻击者分批导出约 10% 数据或抽干整表）。
* **涉事软件与样本**：
  * **威胁活动簇**：`UNC6040`（语音社工入侵）、`UNC6240`（自称 `ShinyHunters` 实施后续勒索，发信邮箱 `shinycorp@tuta[.]com`、`shinygroup@tuta[.]com`）、`UNC6395`（Salesloft Drift 令牌窃取）、`Storm-3138`（Klue 供应链入侵）。
  * **滥用应用与集成载体**：篡改版 `Salesforce Data Loader` Connected App（曾伪装命名为 `"My Ticket Portal"`）及后续定制 Python 工具；受波及的第三方 SaaS 集成包括 `Salesloft Drift`（含 `Drift Email`）、`Gainsight` 发布应用及 `Klue`。
  * **诱导入口与典型网络标识**：官方设备授权页 `https://login.salesforce.com/setup/connect`（在野捕获带参链接如 `Login[.]salesforce[.]com/setup/connect?user_code=aKYF7V5N`、`user_code=8KCQGTVU`）、仿冒钓鱼域名模式 `https://help[victim][.]com`、基础设施多借道 Mullvad VPN 与 Tor 出口节点，自动化接口调用曾出现 `Salesforce-Multi-Org-Fetcher/1.0` 与 `Salesforce-CLI/1.0` 等 User-Agent。
  * **关键滥用权限**：Salesforce 账户 `API Enabled` 权限、Connected App 绑定权限（如 `Customize Application`、`Manage Connected Apps`）及高权限 OAuth 访问/刷新令牌。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装内部 IT 服务台的语音社工接触

* **行为序列与强迫交互**：
  1. `UNC6040` 优先锁定跨国企业英语分支机构及客服中心员工，致电拥有 Salesforce 权限的客服代表，冒充内部 IT 支持人员切入对话。
  2. 攻击者预先在 Salesforce 试用账户（后期演变为利用无关受害组织的被盗账户）注册恶意 Connected App，并将篡改版 `Data Loader` 改名为 `"My Ticket Portal"` 以贴合工单处理场景。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪装 IT 排查故障与关闭工单）】**
> * 冒充企业内部 IT 支持人员致电客服员工，声称正在排查全公司范围的系统连接故障，要求对方配合关闭自动生成的故障工单，借此诱导其完成应用授权或提供凭据。

![阶段 1 实景（报告原图）：Mandiant 绘制的 UNC6040 语音社工诱导绑定 Data Loader 并导出数据的整体攻击路径示意图](../../assets/report_screenshots/p1_perm/cloud-google-com-bcb57584b4_41e19d6b.png)

#### 阶段 2：引导访问官方设备连接页与钓鱼面板

* **行为序列与强迫交互**：
  1. 通话过程中，攻击者实时指引员工在办公电脑或手机浏览器中打开 Salesforce 官方连接配置页 `https://login.salesforce.com/setup/connect`，输入攻击者口述或发送的 8 位连接码。
  2. 部分攻击中，攻击者同步引导员工访问自建 Okta 钓鱼页面（如 `https://help[victim][.]com`），直接套取账户密码与多因素认证（MFA）验证码以辅助接管或添加应用。
* **真实诱骗原话 / 界面文案**：

> **【被滥用的官方设备连接页提示文案】**
> * `"Enter the 8-digit code from the device or app you're connecting."`（输入您正在连接的设备或应用提供的 8 位连接码。）

![阶段 2 实景（报告原图）：Salesforce 官方 Enter Code 设备连接授权界面，攻击者诱导员工在此输入 8 位连接码绑定恶意 Data Loader](../../assets/report_screenshots/p1_perm/cloud-google-com-bcb57584b4_c5297dba.png)

#### 阶段 3：批准高权限 OAuth 授权与供应链令牌横向扩散

* **行为序列与强迫交互**：
  1. **端侧授权路径（`UNC6040`）**：员工在已认证会话中提交连接码并批准改名后的恶意 Connected App，Salesforce 即签发合法 OAuth 令牌。该过程无恶意软件落盘，且绕过密码重置与常规 MFA 拦截。
  2. **供应链扩展路径（`UNC6395` / `Storm-3138`）**：攻击者自 2025 年 8 月起升级为直接攻陷第三方 SaaS 集成商（依次波及 `Salesloft Drift`、`Gainsight` 及 `Klue`），窃取下游租户存储的 OAuth 访问与刷新令牌，直接以受信任集成身份接入多家客户 Salesforce 实例（Drift 事件中还曾利用 `Drift Email` 令牌短暂访问少量关联 Google Workspace 邮箱）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（应用批准后即以后台静默 API 会话运行）。

#### 阶段 4：批量数据外传、密钥横向移动与延迟勒索

* **行为序列与强迫交互**：
  1. 借助被授权的恶意应用或窃取的第三方 OAuth 令牌，攻击者经由 Mullvad VPN 或 Tor 节点自动化批量查询并导出客户关系管理（CRM）核心对象（含客户账户、联系人、商机、用户与服务工单数据）。其中 `UNC6040` 曾先以小批次探测再快速扩大导出量，而 `UNC6395` 在导出后会删除查询任务以降低痕迹可见性。
  2. 攻击者在导出的工单与 CRM 记录中系统检索云凭证与敏感密钥（如 AWS 长期访问密钥 `AKIA`、Snowflake 令牌及各类密码），利用已获取凭据横向移动至 Okta、Microsoft 365 等关联云平台。
  3. 数据窃取数天至数月后，关联勒索簇 `UNC6240` 自称 `ShinyHunters` 通过电话或邮件联系受害企业员工，限期 72 小时支付比特币赎金，否则威胁公开窃取数据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（延迟勒索威胁）】**
> * 勒索方在邮件或电话中自称知名黑客组织 `"ShinyHunters"`，要求受害企业员工在 72 小时内支付比特币赎金以避免被窃取的 Salesforce 客户数据遭公开曝光。

---

### 真实样本静态逆向与代码对抗特征

* **基于合法信任链的“无恶意代码”权限劫持**：整条攻击链并非利用 Salesforce 平台本身漏洞，而是滥用 OAuth Connected App 授权与非人类身份（NHI）信任关系。一旦应用获批，后续访问由平台原生令牌背书，常规登录异常与终端杀软难以察觉。
* **工具演进与反追踪特征**：`UNC6040` 早期依赖改名篡改版 `Data Loader`，后期转向功能等价的定制 Python 自动化脚本，并将匿名化链路从商用 VPN 扩展至 Tor 出口节点；`UNC6395` 在批量枚举记录后主动清理查询任务日志，但底层事件监控仍保留审计轨迹。
* **平台与防御侧架构缓解**：事件推动 Salesforce 在设备连接页增设针对电话/邮件社工诱导的安全警告，并永久退役 Data Loader 中的 OAuth 2.0 设备流；企业防御重点转向最小化授予 `API Enabled` 与应用管理权限、实施 Connected App 白名单与 IP 访问约束、监控异常大批量导出与非人类身份风险评分，以及在第三方集成泄露后立即全局吊销并轮换 OAuth 令牌。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google Threat Intelligence Group (Mandiant): The Cost of a Call — From Voice Phishing to Data Extortion (2025-06)](https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion)
  * [Google Threat Intelligence Group: Widespread Data Theft Targets Salesforce Instances via Salesloft Drift (2025-08)](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)
  * [FBI Cyber Division FLASH-20250912-001: UNC6040 & UNC6395 Compromising Salesforce Instances (2025-09-12)](https://www.ic3.gov/CSA/2025/250912.pdf)
  * [Salesforce Help: Permanently Retiring OAuth 2.0 Device Flow in Data Loader (2025-09)](https://help.salesforce.com/s/articleView?id=005132367&language=en_US&type=1)
  * [Microsoft Security Blog: Defending SaaS-Based Applications Against ShinyHunters OAuth Abuse (2026-07-13)](https://www.microsoft.com/en-us/security/blog/2026/07/13/defending-saas-based-applications-against-shinyhunters-oauth-abuse)
  * [https://login.salesforce.com/setup/connect](https://login.salesforce.com/setup/connect)
