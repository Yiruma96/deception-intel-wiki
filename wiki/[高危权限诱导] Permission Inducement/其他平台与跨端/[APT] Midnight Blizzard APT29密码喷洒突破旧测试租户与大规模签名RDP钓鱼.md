# [APT] Midnight Blizzard APT29密码喷洒突破旧测试租户与大规模签名RDP钓鱼

* **攻击类型**：云身份入侵（密码喷洒与 OAuth 越权）及钓鱼诱骗（已签名 `.rdp` 配置文件诱发远程连接与本地资源/凭据暴露）
* **活跃时间与地区**：2023年11月下旬（微软企业邮箱入侵，2024年1月披露）及 2024年10月22日起（大规模 RDP 钓鱼，2024年10月29日披露） · 波及英国、欧洲、澳大利亚、日本等数十个国家超 100 家政企、国防、高校与 NGO 机构的数千名目标
* **涉事软件与样本**：威胁组织为 Midnight Blizzard（即 APT29 / Nobelium / Cozy Bear / UNC2452 / UAC-0215，归因俄罗斯 SVR）；滥用被攻陷合法机构邮箱域（`sellar[.]co.uk`、`townoflakelure[.]com`、`totalconstruction[.]com.au`、`swpartners[.]com.au`、`cewalton[.]com`）及 Let's Encrypt 证书签名的 `.rdp` 附件（如 `AWS IAM Compliance Check.rdp`、`AWS Secure Data Exchange Compliance.rdp`、`Zero Trust Architecture Configuration.rdp` 等）；远程服务器指向批量注册的 `*.cloud` 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：密码喷洒前期突破与可信发件人冒充投递

* **行为序列与强迫交互**：
  1. 2023年11月下旬起，Midnight Blizzard 通过密码喷洒突破微软一处未启用 MFA 的遗留非生产测试租户账号，继而利用其权限访问高管、安全及法务等少数企业邮箱并窃取邮件与附件。
  2. 2024年10月22日起，攻击者转向大规模鱼叉钓鱼行动，利用此前入侵获取的合法机构邮箱域名向超 100 家目标机构的数千名人员发送定制邮件。
  3. 邮件以云安全合规、AWS 访问或零信任（Zero Trust）配置为由，冒充微软员工或关联云服务方，随信附带经 Let's Encrypt 证书签名的 `.rdp` 配置文件。
* **真实诱骗原话 / 界面文案**：

> **【恶意 RDP 附件伪装文件名】**
> * `"AWS IAM Compliance Check.rdp"` / `"AWS IAM Configuration.rdp"` / `"AWS IAM Quick Start.rdp"`（"AWS IAM 合规检查 / 配置 / 快速启动"）
> * `"AWS Secure Data Exchange - Compliance Check.rdp"` / `"AWS SDE Environment Check.rdp"`（"AWS 安全数据交换合规 / 环境检查"）
> * `"Device Configuration Verification.rdp"` / `"Device Security Requirements Check.rdp"`（"设备配置核验 / 设备安全要求检查"）
> * `"Zero Trust Architecture Configuration.rdp"` / `"ZTS Device Compatibility Test.rdp"`（"零信任架构配置 / 设备兼容性测试"）
>
> **【原文转述话术】**
> * 部分诱饵邮件冒充微软员工并提及 AWS 与零信任（Zero Trust）安全核查概念，以增强配置检查附件的可信度。

#### 阶段 2：诱导打开签名 `.rdp` 文件与系统信任弹窗交互

* **行为序列与强迫交互**：
  1. 收件人双击打开邮件中的 `.rdp` 附件，Windows 系统随即弹出 RemoteApp 启动进度窗及发布者信任确认对话框。
  2. 对话框展示伪装为云安全测试工具的程序名称，并因 `.rdp` 带有合法证书签名而提升可信观感，诱导目标点击 `"Connect"` 允许建立指向攻击者控制服务器的远程桌面会话。
* **真实诱骗原话 / 界面文案**：

> **【Windows RemoteApp 实景启动与信任弹窗文案】**
> * 启动界面：`"Starting your app"` — `"AWS Secure Storage Connection Stability Test v240..."`（"正在启动您的应用 — AWS 安全存储连接稳定性测试..."）
> * 信任提示标题：`"Do you trust the publisher of this RemoteApp program?"`（"您是否信任此 RemoteApp 程序的发布者？"）
> * 风险提示正文：`"This RemoteApp program could harm your local or remote computer. Make sure that you trust the publisher before you connect to run this program."`（"此 RemoteApp 程序可能会损害您的本地或远程计算机。在连接以运行此程序之前，请确保您信任发布者。"）

![阶段 2 实景（报告原图）：Windows RemoteApp 启动及诱骗用户点击 Connect 的信任确认弹窗](../../assets/report_screenshots/p2_cred/www-microsoft-com-e6dd9d9f87_96eaea13.png)

#### 阶段 3：双向资源重定向与登录凭据暴露

* **行为序列与强迫交互**：
  1. 用户点击连接后，恶意 `.rdp` 配置自动建立到攻击者服务器的出站 RDP 会话（目标域多呈区域云前缀形式，如 `eu-central-1-aws.*[.]cloud`），并强制将受害者本机资源双向映射至远端服务器。
  2. 被映射暴露的本地资源涵盖全部逻辑硬盘、网络共享驱动器、剪贴板内容、打印机、音频/麦克风、POS 设备、智能卡，以及 Windows Hello、通行密钥（passkeys）与安全密钥等 Web 身份验证能力，同时连接过程可能直接暴露当前登录用户的系统凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术。

#### 阶段 4：持久化植入与情报窃取

* **行为序列与强迫交互**：
  1. 借助映射到本地驱动器与网络共享的读写通道，攻击者向受陷终端的本地磁盘（尤其是自启动目录）投放恶意软件或远程访问木马（RAT），在 RDP 会话断开后维持长期控制。
  2. 结合前期凭据窃取与本地文件访问权限，持续检索并外泄高管往来邮件、机密附件及防务、外交领域敏感情报。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MSRC Blog: Midnight Blizzard Corporate Email Attack](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard)
  * [Microsoft Security Blog: Midnight Blizzard RDP Spear-Phishing](https://www.microsoft.com/en-us/security/blog/2024/10/29/midnight-blizzard-conducts-large-scale-spear-phishing-campaign-using-rdp-files)
