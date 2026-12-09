# [事件] MFA Fatigue高频推送轰炸配合假IT社工迫使员工误点批准接管账号

* **攻击类型**：凭据暴力破解（密码喷洒）与多因素认证推送疲劳攻击（MFA Fatigue / Push Bombing），结合自助密码重置与欺诈性设备注册持久化接管企业账号
* **活跃时间与地区**：2023 年 10 月起持续活跃（FBI 调查取证网络指标覆盖 2023-10-06 至 2024-02-15，CISA/FBI/NSA 等多国机构于 2024-10-16 联合发布 AA24-290A 预警）· 波及美国、加拿大、澳大利亚等多国关键基础设施（医疗与公共卫生 HPH、政府、信息技术、工程及能源行业）· 原文未披露具体受害机构数量或经济损失金额
* **涉事软件与样本**：受影响系统包括 `Microsoft 365`、`Azure`、`Okta`、`Active Directory Federation Service (ADFS)` 及 `Citrix` 对外远程服务；代理基础设施涉及 `Private Internet Access (PIA)` VPN 出口节点（报告附录披露 2023 年 10 月至 2024 年 2 月期间数十个出口 IP）；攻击者利用开源工具 `DomainPasswordSpray.ps1`、AD Microsoft Graph API PowerShell、`mstsc.exe`、`msedge.exe`（疑似连接 `Cobalt Strike Beacon` C2）；恶意文件 SHA-1 哈希：`1F96D15B26416B2C7043EE7172357AF3AFBB002A`、`3D3CDF7CFC881678FEBCAFB26AE423FE5AA4EFEC`；攻击者注册的 MFA 终端型号：`Samsung Galaxy A71 (SM-A715F)`、`Samsung SM-G998B`、`Samsung SM-M205F`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标身份侦察与密码喷洒突破口令防线

* **行为序列与强迫交互**：
  1. 伊朗背景网络威胁行为者通过身份信息侦察收集目标组织员工及组邮箱账号，随后挂接 `Private Internet Access (PIA)` 等商用 VPN 出口节点隐藏真实来源。
  2. 攻击者导入开源脚本 `DomainPasswordSpray.ps1` 或利用既有泄露凭证，对面向公网的 `Microsoft 365`、单点登录（SSO）、`Azure` 及 `Citrix` 远程接入服务实施密码喷洒，获取有效企业账号密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高频 MFA 推送轰炸（MFA Fatigue / Push Bombing）

* **行为序列与强迫交互**：
  1. 在目标账号已启用基于移动端推送通知的 MFA 场景下，攻击者使用已验证的账号密码持续发起登录认证请求。
  2. 系统向受害员工手机端密集推送大量一次性 MFA 审批弹窗通知，利用高频打扰制造焦虑与操作疲劳，迫使受害者因误触或企图停止弹窗轰炸而点击“批准（Approve）”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（MFA 推送轰炸交互机制）】**
> * 报告指出，攻击者向合法用户手机端持续发送 MFA 认证请求弹窗，对其进行“推送轰炸（push bombing）”，直至用户在无意中误点批准或为了中止无休止的通知提示而放行请求（"bombarding users with mobile phone push notifications until the user either approves the request by accident or stops the notifications"）。

#### 阶段 3：劫持 MFA 设备注册与 ADFS 自助密码重置持久化

* **行为序列与强迫交互**：
  1. 在至少两起已确认入侵事件中，攻击者趁用户账号处于开放 MFA 注册状态，立即将己方控制的移动设备（取证记录包含三款三星手机型号）绑定为该账号的新认证器，实现绕过原持有人的长期持久化访问。
  2. 在另一起已确认事件中，攻击者利用暴露在公网的 `ADFS` 自助密码重置（SSPR）工具重设已过期账号的密码，随后在尚未启用 MFA 的 `Okta` 账号下注册己方 MFA 设备，借此以组织内任意非活跃用户身份完成认证并接管权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内网探测、横向移动与访问权限兜售

* **行为序列与强迫交互**：
  1. 立足账号后，攻击者借助系统原生工具（LOTL）与 PowerShell LDAP 查询探测域控制器、域信任关系、域管理员/企业管理员列表及服务器资产，使用 `Cmdkey /list` 及 Kerberos SPN 枚举搜集更多凭据，并在至少一起案例中尝试利用 Netlogon 提权漏洞（`CVE-2020-1472`）仿冒域控。
  2. 攻击者通过 Microsoft Word 拉起 PowerShell 并启动 `mstsc.exe` 执行 RDP 横向移动，同时通过 `msedge.exe` 建立疑似指向 Cobalt Strike Beacon 的外联通道，下载远程接入配置与组织资产清单文件；评估认为其随后在地下网络犯罪论坛将所获凭据与网络访问信息转售给第三方团伙。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高阶战术与端侧行为特征**：该系列入侵主要覆盖 **Initial Access（初始访问）**、**Credential Access（凭据获取）** 与 **Persistence（持久化）** 三大核心战术阶段，其显著特征在于不依赖复杂定制木马完成初始突破，而是通过 `Private Internet Access` VPN 匿名化接入、开源密码喷洒、推送疲劳诱导以及系统自带目录服务与远程管理工具（`Nltest`、`Net group`、`Cmdkey`、PowerShell 目录查询与 `mstsc.exe`）完成内网信息搜集与横向扩展。
* **硬件设备与文件标识特征**：FBI 在调查取证中提取到攻击者用于注册持久 MFA 凭据的三类移动终端型号（`Samsung Galaxy A71 (SM-A715F)`、`Samsung SM-G998B`、`Samsung SM-M205F`），以及两份关联恶意活动的文件 SHA-1 摘要（`1F96D15B26416B2C7043EE7172357AF3AFBB002A`、`3D3CDF7CFC881678FEBCAFB26AE423FE5AA4EFEC`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Advisory AA24-290A: Brute Force & MFA Fatigue Against Critical Infrastructure](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-290a)
