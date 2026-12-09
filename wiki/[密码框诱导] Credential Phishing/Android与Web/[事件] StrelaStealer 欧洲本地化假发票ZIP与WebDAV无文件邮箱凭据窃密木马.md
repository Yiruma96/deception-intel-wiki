# [事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马

* **攻击类型**：本地化鱼叉/垃圾邮件诱饵投递（Malspam / Spear-Phishing）+ 混淆 JScript 与远程 WebDAV 无文件 `rundll32.exe` 执行 + 桌面邮件客户端凭据窃密（Email Credential Stealer，定向收割 Mozilla Thunderbird 与 Microsoft Outlook 凭据）
* **活跃时间与地区**：2022 年 4 月起活跃（2022 年 11 月 8 日由 DCSO_CyTec 首次公开记录），2023 年 11 月、2024 年 1 月下旬至 2 月初爆发大规模浪潮（1 月 29 日达到峰值，Unit 42 于 2024 年 3 月 22 日披露），2024 年 10 月演化出 WebDAV 无文件执行版本（Cyble 披露） · 欧盟与美国（2024 年 10 月版本通过语言标识硬编码锁定德国、西班牙及巴斯克地区） · Unit 42 披露 2024 年初浪潮已影响欧盟与美国超过 100 家组织机构（其中高科技行业受创最重，2024 年 1 月 29 日单日美国样本量突破 500 例、欧盟超 100 例，2 月 6 日美国再度出现逾 250 例高峰）
* **涉事软件与样本**：恶意家族为 StrelaStealer（DLL 窃密木马，导出函数历经 `Strela` / `StrelaStealer` → `hello` → `Entry` 演进）；受针对软件为 Mozilla Thunderbird（`logins.json` / `login.json`、`key4.db`）与 Microsoft Outlook（注册表配置文件及 `CryptUnprotectData` 解密）；诱饵文件名与邮件特征包括主题模版 `Factura/Rechnung/invoice####`（德语实样主题 `Rechnung298158492`、附件 `falkenhahn.zip` 179 KB；WebDAV 批次 ZIP `RG_175_133572_7063403.zip`、JS `1819737872954318698.js`、远程 WebDAV DLL `96492217114973.dll`）；C2 服务器与关联恶意域名包括 `193[.]109[.]85[.]231`（Unit 42）、`94[.]159[.]113[.]48`（Cyble，交互脚本 `server.php`）、`vaultdocker[.]com`、`cloudslimit[.]com`、`dailywebstats[.]com`、`endpointexperiment[.]com`、`apitestlabs[.]com`；关联样本 SHA-256 包括：
  * Unit 42 披露（2024 年 3 月）：DLL（`0d2d0588a3a7cff3e69206be3d75401de6c69bcff30aa1db59d34ce58d5f799a`、`e6991b12e86629b38e178fef129dfda1d454391ffbb236703f8c026d6d55b9a1`）、EML（`f95c6817086dc49b6485093bfd370c5e3fc3056a5378d519fd1f5619b30f3a2e`、`aea9989e70ffa6b1d9ce50dd3af5b7a6a57b97b7401e9eb2404435a8777be054`、`b8e65479f8e790ba627d0deb29a3631d1b043160281fe362f111b0e080558680`）、ZIP（`3189efaf2330177d2817cfb69a8bfa3b846c24ec534aa3e6b66c8a28f3b18d4b`）、JS（`544887bc3f0dccb610dd7ba35b498a03ea32fca047e133a0639d5bca61cc6f45`）
  * Cyble 披露（2024 年 10 月 WebDAV 批次）：EML（`dcd7dd2aaef3e87b467ce4e4682a63d2d01da20e31fada494435ae8a921c09ae`、`75d996a0a5262bff134d7a752efd1fb6325bc2ce347b084967e06725008180f9`、`c5279ff9c215afbd5c54793c6fc36c80d2cefb0342a1471581b15e43bd4a9b08`、`be76ab2054ef174331abfef53825254ac26bfc9657dca9c3767a5e5daf7bec1e`、`4e38abd0fef9a4b3f4cbc674601bc10766d4db588cb83d3e5fb50ec573c372cd`）、StrelaStealer DLL（`04f2cd6ddf9faef579d303c5efd2fc65b9997e05c3f75ea9b0cfc474f5e9019a`、`13d96ed827887f6c31d907a5ee29441e2afd95be683e51e874cf5ad8207c1a98`、`1970d38e7fa45a46e792372a19d890541c87d1007ddedd53858b6df6728d72ff`、`dbd301f710d45acdd639cda5cd47a5453b9abb8a361ed250bfc47de70318fec6`、`13531bd403e5f8f607bf16144c38ffd94004eafa8e6a098628b915de07ba432b`、`080caffde331496a46e8cb35acd107ed113046b46310747a2dd15a62efab23b5`、`bd26724bdc8c5d9cb65d361231048725fbc31072d4c457c23531bc4333460011`、`77836c0b18bbfef70fd04ba674ea045bf109851efe76ae9bcc55c2dcd08cc3c5`、`03853c56bcfdf87d71ba4e17c4f6b55f989edb29fc1db2c82de3d50be99d7311`、`cd39bec789b79d9ea6a642ab2ddc93121f5596de21e3b13c335ceaddb83f2083`、`b9ae263904d3a5fb8471a0f8ab95fcbb224f632e6185e3a110e8d5aed9785420`）及 34 个高混淆 JS 样本（如 `08007bc4c3711990eddd7cb342d176f470298027d923589206e4c9212cc95ba3`、`12cd832efcd3e3a6938ca5d445f572731b64866afc0129219d8110030aa22242` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：欧美本地化“假发票”垃圾邮件与 ZIP/ISO 附件投递

* **行为序列与强迫交互**：
  1. **多轮大规模定向鱼叉邮件投放**：StrelaStealer 运营者自 2022 年末起持续对欧洲和美国企业发起垃圾邮件轰炸，涵盖 2023 年 11 月浪潮、2024 年 1 月下旬至 2 月初大规模活动（Unit 42 监测到 2024 年 1 月 29 日达到波峰）以及 2024 年 10 月新型 WebDAV 无文件活动，受害面波及高科技（首要目标）等八大行业逾 100 家组织。
  2. **本地化商务发票主题伪装**：钓鱼邮件根据目标地区切换语言，标题普遍遵循 `Factura/Rechnung/invoice####` 模式。例如 Unit 42 捕获的一封发送于 `2024-01-30 10:42 AM` 的德语邮件，主题为 `Rechnung298158492`，正文谎称“随信附上 PDF 格式发票”，实际却附带 179 KB 压缩包 `falkenhahn.zip`；Cyble 剖析的 2024 年 10 月德语样本同样伪装为近期产品采购发票通知，以核验或处理交易为由诱导收件人打开附件 `RG_175_133572_7063403.zip`。
* **真实诱骗原话 / 界面文案**：

> **【德语假发票钓鱼邮件原件文案（Unit 42 捕获实样）】**
> * 邮件主题：`"Rechnung298158492"`（中文直译：“发票298158492”）
> * 邮件正文：`"Sehr geehrte Damen und Herren, anbei als Anlage Ihre Rechnung im Pdf -Format. Wir freuen uns auf ein baldiges Wiedersehen"`（中文直译：“尊敬的女士们、先生们：随信附上您的 PDF 格式发票。期待与您早日再见”）
>
> **【通用本地化邮件标题命名模式】**
> * `"Factura/Rechnung/invoice####"`（西班牙语/德语/英语发票编号前缀）

![阶段 1 实景（报告原图）：Unit 42 披露的 StrelaStealer 2024 年初（1 月 15 日至 2 月 15 日）欧盟与美国攻击计数折线图，1 月 29 日美国方向突破 500 例、欧盟方向超 100 例](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--c7f5597908_b718aef9.png)

![阶段 1 实景（报告原图）：Unit 42 捕获的德语假发票钓鱼邮件截图，发件时间为 2024 年 1 月 30 日 10:42 AM，主题 Rechnung298158492，谎称附件为 PDF 发票并诱导打开 falkenhahn.zip（179 KB）](../../assets/report_screenshots/p2_cred/unit42-paloaltonetworks--c7f5597908_e3998e22.png)

#### 阶段 2：用户解压双击触发多代演进加载链与假报错弹窗掩护

* **行为序列与强迫交互**：
  1. **初代载体（2022 年末）ISO 多态镜像链**：早期西班牙语活动在邮件中直接附带 `.iso` 磁盘镜像，镜像内打包 `.lnk` 快捷方式与 HTML/DLL 多态文件（Polyglot）。受害者双击 `.lnk` 后即触发诱饵 HTML 渲染并调用 `rundll32.exe` 执行内嵌 StrelaStealer DLL（导出函数 `Strela` / `StrelaStealer`）。
  2. **二代载体（2024 年 1 月）ZIP + JScript + `certutil` 本地解码链**：受害者下载并打开 ZIP 压缩包后，释放内部 JScript 文件。双击运行后，JScript 在本地写入一个 Base64 编码文件及一个批处理文件，随后执行 `certutil -f decode` 解码生成 PE 格式 DLL，依据当前用户权限落地至 `%appdata%\temp` 或 `c:\temp`，再经由 `rundll32.exe` 调用导出函数 `hello` 加载木马。
  3. **三代载体（2024 年 10 月）WebDAV 无文件远程内存执行链**：为彻底规避磁盘落地查杀，最新批次的 ZIP 压缩包（如 `RG_175_133572_7063403.zip`）内嵌经大量字符串替换高度混淆的 `.js` 文件（如 `1819737872954318698.js`）。受害者双击后通过 Windows Script Host（`wscript`）触发内嵌的 Base64 编码 PowerShell 命令，直接从攻击者控制的远程 WebDAV 服务器拉取恶意 DLL `96492217114973.dll`，并直接由 `rundll32.exe` 调用其导出函数 `Entry` 在内存中执行，全程不向受害主机磁盘写入 DLL 文件。
  4. **隐匿窗口并弹出假报错麻痹用户**：木马运行后立即调用 Win32 API `ShowWindow`（参数 `SW_HIDE`）隐藏当前进程窗口，随后另起线程在桌面弹出一条虚假的错误消息框，让受害者误以为刚刚点开的“发票附件”损坏或打不开，从而停止追查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意程序在隐藏自身运行窗口的同时，专门创建线程向受害者弹出一条虚假的错误提示弹窗（Fake error message），以文件损坏或打开失败的表象麻痹用户。

#### 阶段 3：系统语系校验锁定德西目标并定向收割邮箱客户端凭据

* **行为序列与强迫交互**：
  1. **解密内存 PE 主体并过滤目标国家语系**：加载器 DLL 从 `.data` 节读取硬编码密钥，经 XOR 及算术运算解密出内存映射的 StrelaStealer 主体 PE 文件。随后木马调用 `GetKeyboardLayout` API 获取受害主机语言标识符，并比对三组硬编码语系代码：`0407`（德语-德国）、`0C0A`（西班牙语-西班牙）与 `042D`（巴斯克语-西班牙）；仅当系统匹配上述任一语系时才继续窃密，否则直接终止退出。
  2. **窃取 Mozilla Thunderbird 凭据数据库**：木马扫描系统中所有 Thunderbird 配置文件路径，收集存储账号、密码及服务器配置的核心文件 `logins.json`（早期样本亦见 `login.json`）与 `key4.db`。
  3. **查询注册表并调用系统 API 解密 Outlook 凭据**：针对 Microsoft Outlook，木马依次访问三处配置注册表项（`Software\Microsoft\Windows Messaging Subsystem\Profiles\9375CFF0413111d3B88A00104B2A6676`、`Software\Microsoft\Windows NT\CurrentVersion\Windows Messaging Subsystem\Profiles\Outlook\9375CFF0413111d3B88A00104B2A6676`、`SOFTWARE\Microsoft\Office\16.0\Outlook\Profiles\Outlook\9375CFF0413111d3B88A00104B2A6676\`），提取加密的 IMAP 服务器信息、用户名与密码后，直接调用 Win32 API `CryptUnprotectData` 在本机解密还原为明文。
  4. **主机信息收集与目录文件名枚举**：木马还执行 `systeminfo` 命令并将系统信息保存为 Temp 目录下的文本文件，同时借助 COM 对象遍历系统 `SpecialFolders` 路径收集各敏感目录中的文件名列表，用于后续侦察与二次渗透规划。
* **真实诱骗原话 / 界面文案**：本阶段为静默语系探测、本地凭据库提取与注册表解密操作，无面向用户的界面文案。

#### 阶段 4：硬编码密钥加密外传、回执容错漏洞与 BEC 后续攻击

* **行为序列与强迫交互**：
  1. **加密外传至 C2 `server.php`**：StrelaStealer 使用硬编码密钥 `"96be98b2-8a00-410d-87da-2482cc8b7793"` 结合自定义加密及 XOR 异或运算，将窃取的 Thunderbird/Outlook 邮箱服务器配置、账密、`systeminfo` 输出及 `SpecialFolders` 目录结构打包，通过 HTTP POST 请求发送至 C2 服务器（如 `193[.]109[.]85[.]231` 或 `94[.]159[.]113[.]48` 上的 `server.php`）。
  2. **等待 `"ANTIROK"` 确认及重发导致的明文泄露**：每次发送数据后，木马期待 C2 返回 `"ANTIROK"` 响应。若未收到 `"ANTIROK"`，木马会用同一套加密算法再次加密已加密数据并重发——由于该变换具有对称可逆性，部分情况下会导致第二次重发时真实敏感数据以完全未加密的明文形式传出。
  3. **支撑商业邮件入侵（BEC）与二次攻击**：攻击者拿到企业员工的真实邮箱与 IMAP/SMTP 凭据后，即可直接接管企业邮箱账户，在组织内外发起商业邮件欺诈（BEC）或进一步定向渗透。
* **真实诱骗原话 / 界面文案**：本阶段为后台加密通信外传与邮箱凭据后续滥用，原文未披露面向受害者的界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **三代投递与执行演化链**：
  * `2022-11`（DCSO）：`.iso` → `.lnk` + HTML/DLL 多态文件 → `rundll32.exe` 调用导出函数 `Strela` / `StrelaStealer`（含 PDB 调试路径、`strela` 特征字符串）。
  * `2024-01`（Unit 42）：`.zip` → JScript 释放 Base64 文件与批处理 → `certutil -f decode` 解码 DLL 至 `%appdata%\temp` 或 `c:\temp` → `rundll32.exe` 调用导出函数 `hello`（移除 PDB 路径，开始采用控制流混淆）。
  * `2024-10`（Cyble）：`.zip` → 字符串替换高度混淆的 `.js`（`wscript`） → Base64 PowerShell 命令直接从远程 WebDAV 以 `rundll32.exe` 加载执行 `96492217114973.dll` 的唯一导出函数 `Entry`（零磁盘 DLL 落地，并彻底移除 `strela` 特征串）。
* **控制流膨胀与反分析对抗**：
  * 2024 年新版载荷与 WebDAV DLL 在初始函数及导出函数中植入极长的算术指令块与海量条件跳转指令，不仅在 IDA Pro 图形视图中触发“代码块过大无法显示”提示、甚至导致反汇编器崩溃及默认调试器功能异常，还可使沙箱动态分析因超时而失败。
* **内存载荷解密与特征清理**：
  * DLL 在 `.data` 节中硬编码解密密钥与负载长度，运行后通过 XOR 及算术运算解密 MZ 头并映射为内存 PE 文件执行；早期显眼的 PDB 路径与 `strela` 字符串已在最新变体中被剥离。
* **目标锁定与凭据窃密实现**：
  * `ShowWindow(SW_HIDE)` 隐藏窗口并独立线程弹窗欺骗；`GetKeyboardLayout` 校验 `0407` / `0C0A` / `042D`；Thunderbird 读取 `logins.json` + `key4.db`；Outlook 读取三处 `9375CFF0413111d3B88A00104B2A6676` 注册表键值并调用 `CryptUnprotectData` 解密；以硬编码密钥 `"96be98b2-8a00-410d-87da-2482cc8b7793"` 加密 POST 至 `server.php` 并校验 `"ANTIROK"` 响应。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Large-Scale StrelaStealer Campaign in Early 2024 - Unit 42](https://unit42.paloaltonetworks.com/strelastealer-campaign)
  * [StrelaStealer Targets Europe Stealthily Via WebDAV - Cyble](https://cyble.com/blog/strela-stealer-targets-europe-stealthily-via-webdav)
