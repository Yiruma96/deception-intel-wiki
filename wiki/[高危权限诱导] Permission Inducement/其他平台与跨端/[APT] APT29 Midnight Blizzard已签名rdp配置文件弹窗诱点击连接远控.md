# [APT] APT29 Midnight Blizzard已签名rdp配置文件弹窗诱点击连接远控

* **攻击类型**：凭据与远控交互诱导 · 冒充云厂商与“零信任”合规检查投递已签名 `.rdp` 配置文件诱骗建立双向映射远控连接
* **活跃时间与地区**：2024 年 10 月 22 日起大规模开展（微软于 2024 年 10 月 29 日披露） · 波及数十个国家（重点针对英国、欧洲、澳大利亚与日本） · 向超过 100 个机构（政府、外交、国防、高校与非政府组织）的数千名用户发送鱼叉式钓鱼邮件
* **涉事软件与样本**：
  * **攻击归因与关联组织**：Midnight Blizzard（亦称 APT29、NOBELIUM、UNC2452、Cozy Bear；俄罗斯对外情报局 SVR 关联；乌克兰 CERT-UA 跟踪编号 `UAC-0215`）
  * **伪装主体与诱饵主题**：冒充 Microsoft 员工、Amazon Web Services（AWS）服务及“零信任（Zero Trust）”设备合规配置检查
  * **恶意附件格式与签名**：使用 Let's Encrypt 证书进行数字签名的 `.rdp` 远程桌面配置文件；Microsoft Defender Antivirus 检出特征 `Backdoor:Script/HustleCon.A`、Defender for Office 365 告警前缀 `Trojan_RDP*`
  * **披露的恶意 `.rdp` 附件文件名**：`AWS IAM Compliance Check.rdp`、`AWS IAM Configuration.rdp`、`AWS IAM Quick Start.rdp`、`AWS SDE Compliance Check.rdp`、`AWS SDE Environment Check.rdp`、`AWS Secure Data Exchange - Compliance Check.rdp`、`AWS Secure Data Exchange Compliance.rdp`、`Device Configuration Verification.rdp`、`Device Security Requirements Check.rdp`、`IAM Identity Center Access.rdp`、`IAM Identity Center Application Access.rdp`、`Zero Trust Architecture Configuration.rdp`、`Zero Trust Security Environment Compliance Check.rdp`、`ZTS Device Compatibility Test.rdp`（以及报告界面截图中的 `AWS Secure Storage Connection Stability Test v240...`）
  * **被滥用的发件人域名（源自先前失陷机构）**：`sellar[.]co.uk`、`townoflakelure[.]com`、`totalconstruction[.]com.au`、`swpartners[.]com.au`、`cewalton[.]com`
  * **C2 / 远端 RDP 服务器域名特征**：270 余个仿冒云区域与政府/国防机构名称的 `.cloud` 域名（如 `eu-central-1.s3-nato[.]cloud`、`eu-central-1.difesa-it[.]cloud`、`eu-central-1-aws.amazonsolutions[.]cloud`、`us-east-1-aws.ua-gov[.]cloud`、`ca-west-1.mfa-gov[.]cloud`、`eu-west-1.ukrtelecom[.]cloud` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借壳失陷域发送云服务与“零信任”主题鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者利用此前行动中失陷的合法组织邮箱域名（如 `sellar[.]co.uk`、`townoflakelure[.]com`、`totalconstruction[.]com.au`、`swpartners[.]com.au`、`cewalton[.]com`）向全球政府、外交、国防及研究机构人员大批量发送鱼叉式钓鱼邮件。
  2. 为提升可信度，邮件内容冒充微软（Microsoft）员工，或以 Amazon Web Services（AWS）身份管理、安全数据交换（SDE）及零信任架构合规校验为由，要求收件人执行配置文件验证。
  3. 邮件附件携带经过 Let's Encrypt 证书数字签名的 `.rdp` 远程桌面配置文件，借合法签名降低收件人及基础安全策略的警觉。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与附件诱饵名称】**
> * 邮件冒充微软员工并围绕 Microsoft、AWS 及“零信任（Zero Trust）”合规检测展开诱导，附件直接命名为合规与兼容性测试文件，包括 `"AWS IAM Compliance Check.rdp"`（AWS IAM 合规检查）、`"AWS Secure Data Exchange - Compliance Check.rdp"`（AWS 安全数据交换合规检查）、`"Device Configuration Verification.rdp"`（设备配置验证）、`"Zero Trust Security Environment Compliance Check.rdp"`（零信任安全环境合规检查）及 `"ZTS Device Compatibility Test.rdp"`（ZTS 设备兼容性测试）。

#### 阶段 2：诱导双击打开已签名 `.rdp` 配置文件

* **行为序列与强迫交互**：
  1. 受害者在邮件客户端或本地下载目录中双击打开附件中的 `.rdp` 配置文件。
  2. Windows 系统自动调用远程桌面连接 / RemoteApp 客户端加载该配置，首先弹出进度条加载提示框，显示正在启动伪装的 AWS 合规检测应用。
* **真实诱骗原话 / 界面文案**：

> **【Windows RemoteApp 加载弹窗文案（取自报告原图）】**
> * `"Starting your app"`（正在启动您的应用）
> * `"AWS Secure Storage Connection Stability T..."`（AWS 安全存储连接稳定性测试……）

#### 阶段 3：系统发布者信任弹窗诱导点击“连接”

* **行为序列与强迫交互**：
  1. 系统随即弹出标准 Windows RemoteApp 安全确认对话框，询问用户是否信任该 RemoteApp 程序的发布者，并列出经过伪装的路径与名称（如 `AWS Secure Storage Connection Stability Test v240...`）及攻击者控制的远端计算机域名。
  2. 该对话框默认将焦点或常规操作路径引导至“Connect（连接）”与“Cancel（取消）”选项，并附带“不再询问”复选框；受邮件中“合规检查/设备验证”紧急任务上下文影响，受害者点击“Connect”确认建立连接。
* **真实诱骗原话 / 界面文案**：

> **【Windows RemoteApp 信任确认弹窗文案（取自报告原图）】**
> * 标题栏与提示语：`"Do you trust the publisher of this RemoteApp program?"`（你信任此 RemoteApp 程序的发布者吗？）
> * 警示正文：`"This RemoteApp program could harm your local or remote computer. Make sure that you trust the publisher before you connect to run this program."`（此 RemoteApp 程序可能会危害你的本地或远程计算机。在连接运行此程序之前，请确保你信任该发布者。）
> * 属性字段：`"Type: RemoteApp program"`、`"Path: AWS Secure Storage Connection Stability Test v240..."`、`"Name: AWS Secure Storage Connection Stability Test v240..."`
> * 复选框与按钮：`"Don't ask me again for remote connections from this publisher"`（不再询问来自此发布者的远程连接）、`"Show Details"`（显示详细信息）、`"Connect"`（连接） / `"Cancel"`（取消）

![阶段 3 实景（报告原图）：Windows 系统弹出伪装为 AWS 安全存储稳定性测试的 RemoteApp 信任确认弹窗](../../assets/report_screenshots/p2_cred/www-microsoft-com-e6dd9d9f87_96eaea13.png)

#### 阶段 4：本地资源双向映射、凭证暴露与持久化驻留

* **行为序列与强迫交互**：
  1. 一旦受害者点击“Connect”，终端即向攻击者控制的远程桌面服务器（端口 3389）发起出站连接。
  2. 恶意 `.rdp` 文件中预设的高危重定向配置立即生效，将受害者本地设备资源与远端攻击服务器进行双向映射，导致以下敏感资产与能力直接暴露给远端服务器：
     * 本地所有逻辑硬盘、文件目录及已挂载的网络共享驱动器；
     * 剪贴板数据、连接的打印机、音频设备及麦克风等外设；
     * Windows 系统身份验证能力与外设，包括智能卡（Smart Cards）、Windows Hello、通行密钥（Passkeys）及安全密钥的 Web 认证；
     * POS 终端外设以及建立连接时当前登录用户的系统凭证。
  3. 攻击者借此双向通道向受害者本地磁盘或映射共享盘的自动启动（AutoStart）目录写入恶意软件或远程访问木马（RAT），即便随后断开 RDP 会话仍可维持长期控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **已签名配置文件与重定向机制**：
  * 攻击者采用 Let's Encrypt 证书对 `.rdp` 文件进行签名，使 Windows 客户端在安全提示框中能够展示已签名的发布者信息，削弱用户对未签名文件的默认戒备。
  * 恶意 `.rdp` 配置核心风险在于强制启用全量本地设备与身份验证重定向（驱动器、剪贴板、智能卡、Windows Hello/Passkey、打印机与网络共享），从而将原本用于远程办公的协议逆转为反向暴露本地数据与植入自启动载荷的通道。
* **基础设施命名对抗**：
  * 远端服务器域名采用高度模拟公有云区域与目标国家机构缩写的组合模式（如 `<cloud-region>-aws.<target-org>.cloud`），在企业网络日志与安全弹窗的 `Remote computer` 字段中具有较强的视觉迷惑性。
* **端侧防御与遥测检测要点**：
  * 结合邮件网关附件审计（监控外部入站 `.rdp` 附件）与终端出站网络行为关联（监测存在外部 `.rdp` 邮件投递后立即向公网 3389 端口发起的出站连接），同时通过防火墙规则限制向公网发起的非授权出站 RDP 会话并阻断邮件客户端直接运行高危附件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Midnight Blizzard RDP Spear-Phishing](https://www.microsoft.com/en-us/security/blog/2024/10/29/midnight-blizzard-conducts-large-scale-spear-phishing-campaign-using-rdp-files)
