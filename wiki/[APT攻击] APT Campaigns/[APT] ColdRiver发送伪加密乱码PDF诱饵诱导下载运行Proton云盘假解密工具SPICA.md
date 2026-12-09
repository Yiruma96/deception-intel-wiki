# [APT] ColdRiver发送伪加密乱码PDF诱饵诱导下载运行Proton云盘假解密工具SPICA

* **攻击类型**：国家级鱼叉社会工程与定制后门投递（联动凭证钓鱼与 MFA 绕过框架 EvilGinx） · 仿冒同行专家建立信任、故意投递乱码无害 PDF 诱发受害者主动求助、借云盘“解密工具”诱骗执行恶意程序
* **活跃时间与地区**：2019年–2024年1月（NCSC 追溯其鱼叉钓鱼活动始于 2019 年，2022 年扩展至国防工业与美国能源部设施；Google TAG 确认“加密 PDF”诱饵与 SPICA 后门至少自 2022年11月起使用，2023年8–9月活跃投递 `Proton-decrypter.exe`，2024年1月18日公开披露） · 英国、美国、乌克兰、北约（NATO）成员国及俄罗斯周边国家（涵盖非政府组织、智库、学术界、国防军工、政府机构、政界及前情报/军方官员）
* **涉事软件与样本**：
  * **威胁组织**：COLDRIVER（又名 Star Blizzard、SEABORGIUM、UNC4057、Callisto Group、TAG-53、BlueCharlie；多国联合评估其隶属俄罗斯联邦安全局 FSB 第 18 中心）
  * **投递账号与托管平台**：仿冒目标熟人或领域专家的 Outlook、Gmail、Yahoo、Proton Mail 个人邮箱及虚假职业社交账号；仿冒合法机构域名；借助 OneDrive、Google Drive 等云存储托管文件或 EvilGinx 钓鱼页面
  * **恶意家族与 C2**：定制 Rust 后门 `SPICA`（样本名 `Proton-decrypter.exe`）；WebSocket C2 地址 `https[://]45.133.216[.]15:3000/ws`；计划任务持久化名称 `CalendarChecker`
  * **核心样本 SHA-256**：
    * 伪加密 PDF 诱饵变体：`0f6b9d2ada67cebc8c0f03786c442c61c05cef5b92641ec4c1bdd8f5baeb2ee1`（2022年11月）、`A949ec428116489f5e77cefc67fea475017e0f50d2289e17c3eb053072adcf24`（2023年6月）、`C97acea1a6ef59d58a498f1e1f0e0648d6979c4325de3ee726038df1fc2e831d`（2023年8月，亦随 ZIP 作为合法掩护诱饵）、`Ac270310b5410e7430fe7e36a079525cd8724b002b38e13a6ee6e09b326f4847`（2023年11月）
    * 云盘托管 ZIP 压缩包：`84523ddad722e205e2d52eedfb682026928b63f919a7bf1ce6f1ad4180d0f507`
    * SPICA 后门可执行体（`Proton-decrypter.exe`）：`37c52481711631a5c73a6341bd8bea302ad57f02199db7624b580058547fb5a9`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源情报侦察、仿冒账号建联与“破冰”沟通（Reconnaissance & Rapport Building）

* **行为序列与强迫交互**：
  1. 攻击者通过社交媒体与职业社交平台开展开源情报收集，梳理目标的学术研究兴趣、近期活动以及现实中的同行与社交联系人。
  2. 注册与受害者熟人或领域知名专家同名的 Outlook、Gmail、Yahoo、Proton Mail 等消费级网页邮箱及虚假社交资料，并优先向目标的**个人邮箱**（而非受企业安全网关防护的工作邮箱）发起联系，以规避企业边界拦截。
  3. 攻击者往往先围绕双方共同关注的话题或会议活动邀请开展一段时间的良性邮件往来，逐步建立信任关系后再进入投饵环节。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（冒充学者/熟人建立互动）】**
> * 冒充目标研究领域的知名专家或现实联系人，围绕受众关注的议题（如所谓的会议或活动邀请、拟发表的新评论文章或文稿）主动搭讪并开展多轮良性沟通，待建立信任后再提出请对方审阅文稿并反馈意见的请求。

#### 阶段 2：投递无害“乱码加密 PDF”制造阅读障碍（Benign Lure Delivery）

* **行为序列与强迫交互**：
  1. 信任建立后，攻击者向受害者发送一个本身**不含任何恶意漏洞或载荷**的良性 PDF 文件作为待审稿件。由于该 PDF 本身无害，可顺利绕过所有邮件附件扫描与杀毒引擎拦截。
  2. 受害者双击打开该 PDF 后，文档页面正文呈现出完全不可读的密文/乱码样式，促使受害者产生“文档被加密或编码异常”的认知，并主动回信向“发件专家”询问如何打开阅读。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（审稿请求诱饵）】**
> * 向目标发送所谓即将发表的新时评（op-ed）或研究文章 PDF，声称希望征求目标的审阅意见与反馈；当目标打开文件时，文档仅显示貌似经过加密处理的乱码文本。

#### 阶段 3：顺势下发云盘“专用解密工具”诱导手动运行（Decrypter Lure & Execution）

* **行为序列与强迫交互**：
  1. 收到受害者“无法阅读该加密文档”的反馈后，攻击者控制的仿冒账号顺势回复一封包含云盘下载链接的邮件（托管于云存储站点，如包含 ZIP 归档的共享链接，内含 `Proton-decrypter.exe` 及配合增加可信度的诱饵 PDF）。
  2. 受害者下载解压并手动双击运行所谓“解密工具” `Proton-decrypter.exe`；程序启动后会在前台自动解码并打开一份内置的正常 PDF 掩护文档以打消受害者疑虑，同时在后台悄然执行恶意植入流程。
  *(注：在同步开展的凭证钓鱼支线中，攻击者亦通过邮件或 OneDrive / Google Drive 共享文档内的链接将目标引流至 EvilGinx 反向代理钓鱼页，窃取账号密码与会话 Cookie 以绕过双因素认证。)*
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（引导下载解密工具）】**
> * 针对受害者无法阅读乱码文档的回复，发件人提供托管在云存储平台上的“解密工具（decryption utility）”链接，引导受害者下载并运行该程序以解密查看原稿。

#### 阶段 4：计划任务持久化与 WebSocket 全量窃密（Persistence & Exfiltration）

* **行为序列与强迫交互**：
  1. **持久化驻留**：`Proton-decrypter.exe` 在后台运行一段经过混淆的 PowerShell 命令，在受害者 Windows 主机上创建名为 `CalendarChecker` 的计划任务以维持长期访问权限。
  2. **双通道数据收割**：SPICA 后门连接硬编码 WebSocket C2（`45.133.216[.]15:3000/ws`）接收 JSON 指令，执行任意 Shell 命令、窃取 Chrome/Firefox/Opera/Edge 四大浏览器 Cookie、遍历文件系统目录并将本地文档打包归档外传，同时内置了面向 Telegram 的专用指令模块。
  3. **横向扩线（凭证钓鱼支线配合）**：对于经 EvilGinx 攻陷的邮箱账户，攻击者直接登录 Exchange / Office 365 / Google Workspace 拉取历史邮件与附件、配置隐藏邮件转发规则以长期监控往来通信，并利用失陷账户的通讯录向下一批联系人发起二次钓鱼。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **SPICA（`Proton-decrypter.exe`）二进制结构与功能模块**：
  * 采用 Rust 语言编写，这是 Google TAG 首次确认归因于 COLDRIVER 的自研定制恶意软件（此前 2015–2016 年仅观测其使用 Hacking Team 泄露的 Scout 木马）。
  * 根据 Google TAG 披露的 YARA 规则（`SPICA__Strings`）与逆向结构，程序内包含清晰的模块化源代码路径标识：`agent\src\main.rs`、`agent\src\archive.rs`、`agent\src\utils.rs`、`agent\src\command\shell.rs`（任意命令执行）、`agent\src\command\dox.rs`（文档枚举打包外传）、`agent\src\command\telegram.rs`（Telegram 相关指令）及 `agent\src\command\cookie\browser\mod.rs`（跨浏览器 Cookie 窃取）。
* **社工免杀与掩护机制**：
  * **载荷分阶段解耦**：首封邮件投递完全无害的乱码 PDF（绕过静态附件检测与零信任沙箱），仅在受害者因阅读障碍主动建立二轮交互后才投送托管于公有云的可执行载荷。
  * **掩护文档同步释放**：SPICA 运行瞬间即释放并打开内嵌的合法诱饵 PDF（如与云盘 ZIP 关联的 `C97acea1a6ef59d58a498f1e1f0e0648d6979c4325de3ee726038df1fc2e831d`），使受害者误以为“解密工具”已正常运行并成功打开了文稿。
  * **通信与持久化特征**：通过 JSON over WebSocket 与 `https[://]45.133.216[.]15:3000/ws` 保持长连接通信，并以混淆 PowerShell 脚本注册计划任务 `CalendarChecker` 实现开机/周期自启；整体战术横跨信息收集（Initial Access / Credential Access）与持久化数据窃取（Collection）等阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google TAG: COLDRIVER Expands Targeting with SPICA Decrypter Malware](https://blog.google/threat-analysis-group/google-tag-coldriver-russian-phishing-malware)
  * [UK NCSC: Star Blizzard Spear-Phishing Campaigns Advisory](https://www.ncsc.gov.uk/news/star-blizzard-continues-spear-phishing-campaigns)
