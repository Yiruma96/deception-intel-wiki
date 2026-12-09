# [APT] Scattered Spider (Octo Tempest / UNC3944) IT服务台语音重置MFA与RMM勒索

* **攻击类型**：高危权限诱导 · 社会工程学（IT 服务台语音钓鱼 Vishing、MFA 疲劳轰炸 Push Bombing、SIM 卡劫持、短信钓鱼 Smishing、中间人 AiTM 钓鱼）与合法远程监控管理工具（RMM）滥用及虚拟化层勒索（DragonForce Ransomware）
* **活跃时间与地区**：2022 年底至 2025 年 7 月（FBI 调查截至 2025 年 6 月；CISA 2023 年 11 月 16 日首版公告、2025 年 7 月 29 日重大更新；Microsoft 2025 年 7 月 16 日专报；英国 NCSC 2025 年 5 月发布预警） · 美国、英国、加拿大、澳大利亚等欧美及全球大型跨国企业、关键基础设施与商业设施部门（涵盖电信、业务流程外包 BPO、酒店与博彩业如 MGM Resorts，以及 2025 年 4–7 月密集波及的零售、餐饮服务、酒店、保险与航空业）及其外包 IT 服务台 · 攻击模式呈“单行业集中数周至数月后轮换”特征；在 Snowflake 数据云窃密中常在短时间内发起数千次查询批量导出数据（原始官方公告未披露统一总发案数或总涉案金额）
* **涉事软件与样本**：
  * **威胁组织别名**：Scattered Spider、Octo Tempest、UNC3944、Muddled Libra、0ktapus / Oktapus、Scatter Swine、Storm-0875（MITRE ATT&CK 编号：`G1015`）
  * **仿冒钓鱼与 AiTM 域名命名模式**：`targetsname-sso[.]com`、`targetsname-servicedesk[.]com`、`targetsname-okta[.]com`、`targetsname-cms[.]com`、`targetsname-helpdesk[.]com`、`oktalogin-targetcompany[.]com`
  * **滥用的合法商业 RMM 与远程桌面软件**：AnyDesk、ScreenConnect、Splashtop、TeamViewer、Pulseway、Fleetdeck.io、Level.io、Tactical.RMM
  * **滥用的合法隧道/代理与凭据工具**：Ngrok（`S0508`）、Chisel、Tailscale、Teleport.sh、Mimikatz（`S0002`）、ADExplorer、AADInternals
  * **投递的恶意软件与勒索家族**：DragonForce Ransomware（重点加密 VMware ESXi 宿主机）、AveMaria / WarZone（`S0670`）、RattyRAT（Java 远控木马）、Raccoon Stealer（`S1148`）、VIDAR Stealer
  * **外泄存储与通讯/交易通道**：MEGA[.]NZ、美国境内数据中心与 Amazon S3、Snowflake Data Cloud；地下凭据采购来源 Russia Market；勒索沟通渠道 TOR、Tox、电子邮件及加密通讯应用
  * **哈希/签名**：CISA 与 Microsoft 原文均未披露固定二进制哈希或单一证书（攻击者频繁轮换合法便携版 RMM 与动态载荷，官方建议结合 LOLRMM 社区规则检测）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标侦察、社工情报拼图与凭据获取

* **行为序列与强迫交互**：
  1. 攻击者以行业为单位选定目标，在商业 B2B 网站、社交媒体、公开资料及商业情报工具中搜集企业组织架构与员工信息，精准锁定拥有高权限（IT 运维、系统管理、云/身份权限）的在职员工或外包服务人员，收集其姓名、职务与个人身份信息（PII）。
  2. 通过地下非法市场（如 `Russia Market`）采购目标企业员工或承包商的泄露账户凭据、浏览器历史记录与会话 Cookie，或先行攻破能够访问多家下游企业网络的第三方外包服务机构。
  3. 批量注册带有目标公司名称及 `-helpdesk`、`-servicedesk`、`-sso`、`-okta`、`-cms` 等后缀的仿冒域名（如 `targetsname-helpdesk[.]com`、`oktalogin-targetcompany[.]com`），用于后续钓鱼与中间人（AiTM）凭据截获。
  4. **分层试探通话（Layered Vishing）**：攻击者（多为英语母语者）首先拨打目标企业 IT 服务台或外包服务台电话，套取并摸清该机构执行密码重置和 MFA 变更所需的具体核验流程与安全问题清单；随后再次致电目标员工或服务台，有针对性地套取通过核验所需的个人身份字段。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在多轮前置侦察通话中，伪装为内部联络或正常求助人员向企业 IT 服务台询问重置密码所需的具体核验步骤与信息要求，并致电员工及服务台套取用于密码重置的特定个人身份信息。

#### 阶段 2：语音冒充服务台重置 MFA、钓鱼套取 OTP 与 SIM 卡劫持

* **行为序列与强迫交互**：
  1. **路径 A（冒充员工致电 IT 服务台强行重置密码与 MFA，2025 年核心手法）**：攻击者直接致电企业 IT 服务台或外包 IT 客服，报出事先收集到的目标员工 PII 与社会工程学拼图信息，冒充该员工本人欺骗服务台工作人员泄露敏感账户信息、重置员工域/SSO 登录密码，并将该员工的多因素认证（MFA）令牌转移绑定至攻击者独立控制的设备上。
  2. **路径 B（冒充 IT 人员致电/短信诱导员工交出凭据与 OTP）**：攻击者反向冒充公司内部 IT 或服务台支持人员，通过电话或手机短信（Smishing）联系在职员工，诱导其点击仿冒企业域名的 AiTM 钓鱼链接输入 SSO 账密，或直接在通话/短信中诱骗员工报出手机收到的一次性动态口令（OTP）。
  3. **MFA 疲劳轰炸（Push Bombing）与 SIM 卡劫持（SIM Swap）**：当已掌握账号密码但登录受 MFA 拦截时，攻击者高频连续发送大量 MFA 认证推送请求，诱导不堪其扰或误判的员工按下推送确认框中的「Accept（接受）」按钮；或通过社工手段欺骗移动电信运营商客服，将目标员工的手机号码转移至攻击者持有的 SIM 卡上，从而直接接管电话与短信 MFA 验证通道。
  4. 成功接管 SSO 账户后，攻击者立即绑定自有 MFA 令牌；在历史入侵案件中，还曾向目标企业 SSO 租户添加自控的联邦身份提供商（Federated Identity Provider）并开启自动账户关联，使其控制任意匹配属性即可登录组织内任意高权限账户，即便原密码被修改仍可维持访问。
* **真实诱骗原话 / 界面文案**：

> **【手机端 MFA 推送疲劳诱骗交互按钮】**
> * `"Accept"`（中文直译：「接受」；据 CISA AA23-320A 披露，攻击者高频连发 MFA 推送弹窗，诱导员工点击该按钮完成异常登录放行）
>
> **【原文转述话术】**
> * 冒充目标员工致电企业或外包 IT 服务台，凭借掌握的员工 PII 说服客服人员提供敏感信息、重置账户密码并将 MFA 设备转移至攻击者控制的设备。
> * 冒充公司 IT / 服务台技术人员通过电话或短信联系员工，诱导员工共享 MFA 一次性验证码（OTP）或访问仿冒的 `*-sso[.]com` / `*-okta[.]com` 登录页。

#### 阶段 3：诱导端内运行合法商业 RMM 工具与隐蔽隧道持久化

* **行为序列与强迫交互**：
  1. **端侧强迫交互——诱导员工亲自部署商业 RMM 远程控制**：攻击者冒充公司 IT 或服务台支持人员联系受害员工，指示员工在办公终端上直接下载并运行合法商业远程监控与管理（RMM）工具（如 AnyDesk、ScreenConnect、Splashtop、TeamViewer、Pulseway、Fleetdeck.io、Level.io、Tactical.RMM 等）。由于此类工具具备合法软件签名且属正规商业软件，可绕过传统安全告警并由用户亲手授予远控与交互权限。
  2. **接入后多点 RMM 与隧道驻留**：在通过接管账户登录企业 VPN 或内部环境后，攻击者在受控主机及虚拟机中自行安装上述商业 RMM 工具，以及 Ngrok、Chisel、Tailscale、Teleport.sh 等内网穿透与加密隧道工具（用于将本地服务暴露至公网并隐藏恶意流量），同时辅助投放 AveMaria（WarZone）、RattyRAT（Java 远控）、Raccoon Stealer 或 VIDAR Stealer 持续窃取凭据与浏览器 Cookie；持续使用代理网络并轮换主机名规避溯源。
  3. **创建伪造背书身份并潜伏反侦察**：攻击者在目标环境内新建用户账户，并配合在外部创建虚假社交媒体账号作为身份背书；同步搜索受害企业的 Slack、Microsoft Teams 与 Microsoft Exchange Online 邮件，密切监控安全团队是否发现异常；甚至直接加入企业内部的安全事件处置与响应电话会议（incident remediation and response calls），窃听防守方的排查与狩猎手段并据此调整后续渗透方式。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充公司 IT 或服务台工作人员直接指示员工在终端下载并运行指定商业远程接入工具（如 AnyDesk、ScreenConnect 等），借由协助支持名义获取目标设备的持久远程控制权限。

#### 阶段 4：混合身份横向提权、云端批量窃密与 ESXi 虚拟化层勒索

* **行为序列与强迫交互**：
  1. **混合环境凭据提取与 Tier-0 权限接管**：不同于早期“从云身份向本地渗透”的路径，2025 年新活动往往在入侵初期即同时冲击本地账号与基础设施并向云端横向扩散：攻击者使用 Mimikatz（提取 LSASS 内存凭据）、ADExplorer、AADInternals、DCSync 同步及读取 NTDS.dit / AD FS DKM 密钥获取高权限域凭据，通过高危漏洞终端或 Entra Connect 同步服务器实现跨本地与云端（如 Azure Key Vault、Azure 角色赋权、Entra ID 添加可疑域或篡改域信任）的权限跃迁。
  2. **敏感资产搜寻与云端大规模外泄**：在本地全面检索 SharePoint 文档库、凭据存储文档、VPN 登录指引、源代码仓库、代码签名证书及 VMware vCenter 基础设施；激活 AWS Systems Manager Inventory 探测云内资产并横向移动至既有或自建的 EC2 实例；部署自建 ETL 工具将多源数据集中暂存；搜索目标企业的 **Snowflake** 访问权限并在极短时间内立即运行数千条查询批量导出数据；通过 SMB 或压缩归档外泄至 `MEGA[.]NZ` 与美国境内 `Amazon S3` 等云存储。
  3. **干扰安全工具并向 ESXi 宿主机投放 DragonForce 勒索软件**：在向航空、零售、餐饮、酒店及保险等行业发动的勒索行动中，攻击者先行实施针对 EDR 与安全管理配置的篡改（Tampering），随后向企业网络及 **VMware ESXi 虚拟化宿主机**投放 **DragonForce 勒索软件**，大面积加密核心业务系统与虚拟机存储文件。
  4. **多重勒索谈判与变现**：完成数据窃取与/或系统加密后，攻击者通过 TOR、Tox、电子邮件或加密通讯应用联系受害组织，以公开外泄敏感数据或拒绝提供解密密钥相威胁实施勒索变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体勒索信文本（仅指出攻击者通过 TOR、Tox、电子邮件或加密应用向受害企业发出数据外泄威胁与赎金要求）。

![阶段 4 实景（报告原图）：Microsoft 报告披露的 Octo Tempest 混合攻击横向移动至 Azure Key Vault 路径图](../../assets/report_screenshots/p1_perm/www-microsoft-com-fed24520d9_aed0d839.png)

![阶段 4 实景（报告原图）：Microsoft Defender 威胁档案中披露的 Octo Tempest 关联端侧凭据窃取与高权限配置风险面板](../../assets/report_screenshots/p1_perm/www-microsoft-com-fed24520d9_cd8925b3.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Protecting customers from Octo Tempest attacks across multiple industries - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/07/16/protecting-customers-from-octo-tempest-attacks-across-multiple-industries)
  * [CISA Advisory AA23-320A: Scattered Spider](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
