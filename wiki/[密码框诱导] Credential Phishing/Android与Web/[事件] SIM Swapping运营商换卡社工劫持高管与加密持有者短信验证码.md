# [事件] SIM Swapping运营商换卡社工劫持高管与加密持有者短信验证码

* **攻击类型**：运营商换卡劫持（SIM Swapping）、短信钓鱼（Smishing）与电话服务台社会工程学（Help Desk Social Engineering）多因素认证绕过；后续衔接云身份持久化、数据窃密勒索及勒索软件部署
* **活跃时间与地区**：2021 年末 – 2026 年（UNC3944 于 2022 年至 2023 年初主要聚焦用于支持 SIM 换卡的凭据与系统接入，2023 年中起扩展至勒索软件与数据勒索；CISA 于 2024-12-18 发布 v1.0 指南、2025-11-24 发布 v2.0 指南） · 欧美及全球（覆盖政府/军事/政治高价值目标、加密资产持有者，以及电信、业务流程外包 BPO、酒店、零售、媒体娱乐和金融服务业） · 定量指标（原档案引用官方统计）：FBI IC3 记录美国 SIM 换卡案件 2024 年 982 起（损失 2,598 万美元）、2025 年 971 起（损失 1,737 万美元），英国 Cifas 记录 2024 年同类案件同比暴增 1,055%；此外 CISA 2025-11 指南披露针对商业电信基础设施的网络间谍活动亦造成客户通话记录被盗与特定高价值目标私人通信受侵
* **涉事软件与样本**：
  * **活跃威胁团伙与重叠代号**：`UNC3944`（活动与公开披露的 `0ktapus`、`Scatter Swine`、`Scattered Spider` 存在重叠）
  * **钓鱼套件与域名命名模板**：
    * `EIGHTBAIT`（2021 年末–2022 年中，可将捕获凭据回传至攻击者控制的 Telegram 频道并部署 AnyDesk）
    * 第 2 套与第 3 套定制钓鱼套件（2022 年 Q3 及 2023 年中启用，直接抓取复制目标企业官网认证界面）
    * 常见钓鱼域名结构：`{}-sso.[com|net]`、`sso-{}.[com|net]`、`{}sso.com.[com|net]`、`{}-help.com`、`{}-helpdesk.com`、`{}-servicedesk.com`、`{}-servicenow.[com|net]`、`servicenow-{}.com`、`{}-internal.com`、`{}-schedule.[ca|com]`
  * **窃密木马与勒索载荷**：`RECORDSTEALER`（伪装软件下载安装）、`ULTRAKNOT`（又称 `Meduza` stealer，经 PowerShell 从受害者 AWS S3 桶拉取）、`VIDAR`、`ATOMIC`、`ALPHV` 勒索软件
  * **被滥用的合法远控、隧道、侦察与外传工具**：`AnyDesk`、`ScreenConnect`、`TeamViewer`、`RustDesk`、`Splashtop`、`TightVNC`、`DWAgent`、`Fleetdeck`、`Level Remote Management`、`Parsec`、`Pulseway`、`RSAT`、`RemotePC`、`Tailscale`、`Twingate`、`N-Able`、`CitrixReceiver`、`CitrixWorkspaceApp`、`MobaXterm`、`ngrok`、`OpenSSH`、`Proxifier`、`PuTTY / Plink`、`socat`、`Wstunnel`、`RDP`、`Impacket`（`wmiexec` / `smbexec`）、`Cloudflare Tunnel client`、`Chrome Remote Desktop`、`PsExec`、`Sshimpanzee`、`HashiCorp Vault` 客户端、CyberArk API PowerShell 模块、`Trufflehog`、`GitGuardian`、`MicroBurst`、`ADExplorer`、`ADRecon`、`Pingcastle`、`gosecretsdump`、`secretsdump.py`、`Mimikatz`、`Jecretz`、`pacu`、`Rclone`、`MegaSync`、`DropBox`、`FileZilla`、`StorageExplorer`、Azure Data Factory、`WinRAR`、`7-Zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标侦察、短信钓鱼（Smishing）与高仿登录页套取初始凭据

* **行为序列与强迫交互**：
  1. **前期信息收集与外包端突破**：攻击者提前搜集企业高管、员工或加密资产持有者的手机号、用户名、员工 ID 及个人身份信息（PII）；在 Mandiant 披露的一起案件中，外包 IT 人员笔记本因误装伪软件感染 `RECORDSTEALER` 窃密木马，导致相关凭据提前暴露。
  2. **定向短信钓鱼（Smishing）与高仿 SSO 诱导**：UNC3944 向目标员工手机批量发送钓鱼短信，诱导点击包含目标企业名称与 `-sso`、`-servicenow`、`-helpdesk` 等字样的仿冒域名。受害者打开页面后进入 `EIGHTBAIT`（仿冒 Okta）或第 2/3 套基于企业真实认证页复制生成的登录界面，提交账号密码（`EIGHTBAIT` 同步将凭据外传至攻击者 Telegram 频道，并在非移动端部署 `AnyDesk`）。
  3. **通讯软件内的欺诈接管尝试（CISA 指南披露）**：在 Signal、WhatsApp 等即时通讯场景中，攻击者亦采用社会工程学伪造内部安全告警，要求输入 PIN 码或一次性验证码，或诱导受害者扫描未知群组邀请链接/二维码以关联攻击者设备。
* **真实诱骗原话 / 界面文案**：

> **【仿冒登录页界面文案（EIGHTBAIT 仿 Okta 页，Mandiant 图 2）】**
> * `"Sign In"`（“登录”）
> * `"UID"` / `"Password"`（“用户 ID” / “密码”）
> * `"Remember me"`（“记住我”）
> * `"Need help signing in?"`（“登录遇到问题？”）
> * `"Powered by Okta"`（“由 Okta 提供支持”）
>
> **【仿冒企业认证页界面文案（第 2 套钓鱼套件，Mandiant 图 3）】**
> * `"Email"` / `"Password"` / `"LOGIN"`（“邮箱” / “密码” / “登录”）
>
> **【原文转述话术（CISA v2.0 指南披露的通讯应用社工诱骗）】**
> * 威胁行为体利用社会工程学谎称受害者账号“已被入侵（account is compromised）”，或在应用内发送异常安全告警消息索要认证 PIN 码或一次性验证码（PINs or one-time codes），并发送未知来源的群组邀请链接或二维码欺骗受害者将账号关联至攻击者控制端。

![阶段 1 实景（报告原图）：Mandiant 披露的 UNC3944 完整攻击生命周期图（初始入侵含短信钓鱼、致电服务台与 SIM 换卡）](../../assets/report_screenshots/p2_cred/cloud-google-com-1ee846ab14_dd513503.png)

![阶段 1 实景（报告原图）：UNC3944 使用的 EIGHTBAIT 钓鱼套件高仿 Okta 登录页样本（UID 与 Password 输入框）](../../assets/report_screenshots/p2_cred/cloud-google-com-1ee846ab14_17011d4e.png)

![阶段 1 实景（报告原图）：UNC3944 第二代钓鱼套件复制目标企业认证页生成的仿冒登录框（Email 与 Password 字段）](../../assets/report_screenshots/p2_cred/cloud-google-com-1ee846ab14_24fd46d1.png)

#### 阶段 2：冒充身份致电服务台与运营商 SIM 换卡（SIM Swapping）劫持

* **行为序列与强迫交互**：
  1. **致电企业 IT 服务台套取重置与 MFA 绕过**：掌握员工凭据与 PII 后，UNC3944 冒充受害员工致电目标组织的 IT 服务台请求重置密码或发放多因素认证（MFA）绕过码。在客服核验用户名、工号及其他 PII 时，攻击者常要求客服重复问题并在作答前出现明显停顿，以翻阅或检索窃取到的员工资料。
  2. **运营商端 SIM 换卡社工迁移**：针对个人加密持有者、高管或依赖短信验证码的账号，攻击者利用收集到的运营商账号信息与 PII 诱骗或社工突破移动运营商客服（尤其针对未启用独立运营商账户 PIN 码及携号转网保护的账户），将受害者手机号码强行迁移绑定至攻击者控制的 SIM 卡或 eSIM。
  3. **受害者终端断网失联**：换卡一旦生效，受害者原手机立即跌落为“无服务”状态，所有语音来电与短信验证码（SMS OTP）被运营商网络直接路由至攻击者手持终端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Mandiant 披露的电话服务台社工说辞）】**
> * 攻击者冒充受害组织员工致电 IT 服务台，主动请求密码重置或获取多因素认证绕过码（password resets or multifactor bypass codes）；面对核验提问时，攻击者多次要求客服重复问题并在停顿检索笔记后报出正确的用户名、员工 ID 与个人身份信息。

#### 阶段 3：接管短信 OTP 突破 MFA 与云身份环境持久化

* **行为序列与强迫交互**：
  1. **住宅代理掩护与 SMS MFA 绕过**：攻击者通过商业住宅代理服务（commercial residential proxy services）伪造与受害者同一地区的本地 IP 地址发起登录，利用刚接管的短信 OTP 通道或重置后的 MFA 完成身份核验，突破企业 SSO、邮箱及金融/加密账户防线。
  2. **凭据库收割与 Golden SAML 持久化**：进入内网后，攻击者搜寻内部文档与聊天记录，利用官方客户端导出 `HashiCorp Vault` 凭据、安装 CyberArk API PowerShell 模块转储特权密码库，并使用 `Trufflehog`、`GitGuardian`、`MicroBurst`、`Mimikatz` 与 `secretsdump.py` 搜索 GitHub 仓库与 Azure 租户密钥；随后在受害者 Microsoft Entra ID（原 Azure AD）中添加恶意联合身份提供商（rogue federated identity providers）实施 Golden SAML 攻击，实现无需密码与 MFA 设备即可冒充任意用户持久化访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高速数据外传、ALPHV 勒索部署与直接施压收割

* **行为序列与强迫交互**：
  1. **云上跳板构建与高速窃密**：UNC3944 在受害者 Azure 等云环境中新建带公网 IP 且未安装安全监控/日志代理的未受管虚拟机；通过 Azure 串行控制台（Special Administration Console）横向移动，并篡改 Azure Data Factory 数据管道将存储 Blob、数据仓库与 SQL 数据库内容高速外传至攻击者 SFTP 服务器，全程往往仅耗时数日。
  2. **关闭端侧防护与勒索软件引爆**：在部分入侵中，攻击者将工具托管于受害者自有 AWS S3 桶，借助 Intune PowerShell 编排在全网下载脚本，关闭防火墙、禁用 Microsoft Defender ATP 并停止卷影复制服务，随后针对核心业务虚拟机部署 `ALPHV` 勒索软件。
  3. **激进勒索施压与资产转移**：对于个人及企业目标，除了瞬间通过接管的短信 OTP 重置并转走加密资产或资金外，UNC3944 还会直接向受害高管发送威胁短信/邮件、在系统内留存文本勒索信，甚至潜入受害企业的应急响应沟通频道施压逼付赎金。
* **真实诱骗原话 / 界面文案**：

> **【原文转述施压话术（Mandiant 披露）】**
> * 攻击者采取激进通信方式直接向受害方施压，包括在被入侵系统内写入文本威胁信（threatening notes）、通过手机短信和电子邮件直接联系受害企业高管，以及渗透至受害组织用于应急响应的内部沟通频道。

---

### 真实样本静态逆向与代码对抗特征

* **UNC3944 钓鱼基础设施与云端对抗手法（Mandiant 披露）**：
  * **套件演化特征**：初代 `EIGHTBAIT`（2021 年末–2022 年中）面向桌面与企业单点登录（含 Okta 仿冒界面），集成 Telegram 凭据回传接口及 `AnyDesk` 部署能力；第 2 代（2022 年 Q3）与第 3 代（2023 年中）直接抓取复制目标企业认证页面 HTML/样式，第 3 代在保持近乎一致的视觉与页面结构下对底层代码进行了改写适配。
  * **域名命名模式**：固定采用 `{}-sso.[com|net]`、`sso-{}.[com|net]`、`{}sso.com.[com|net]`、`{}-help.com`、`{}-helpdesk.com`、`{}-servicedesk.com`、`{}-servicenow.[com|net]`、`servicenow-{}.com`、`{}-internal.com` 与 `{}-schedule.[ca|com]` 结构，且部分域名直接嵌入侵入后侦察到的内部系统名称。
  * **云原生持久化与防御规避**：利用 Entra ID 恶意联合身份提供商实现 Golden SAML 绕过 MFA；利用 Intune PowerShell 下发载荷卸载/禁用 Microsoft Defender ATP；借助 Azure Data Factory 合法高带宽数据管道替代传统工具外传海量数据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA: Mobile Communications Best Practice Guidance v2.0 (PDF)](https://www.cisa.gov/sites/default/files/2025-12/guidance-mobile-communications-best-practices_508c.pdf)
  * [Google Cloud / Mandiant: UNC3944 SMS Phishing & SIM Swapping](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware)
