# [APT] UAC-0184借即时通讯软件投递伪装军务公文归档诱导乌克兰军政人员点击快捷方式植入后门案

* **攻击类型**：即时通讯软件（Viber / Signal / Telegram）与鱼叉邮件混合投毒（利用伪装办公文档图标的 Windows LNK 快捷方式搭配掩护文档诱导执行，经内存加载器植入 Remcos RAT）
* **活跃时间与地区**：2024 年 1 月初首次由 CERT-UA 披露（CERT-UA#8719），2025 年持续高强度活跃（2026 年 1 月 5 日 The Hacker News 引述 360 威胁情报中心报告披露 Viber 新变体） · 乌克兰（军事与政府部门） · 定量指标：本地权威全文未披露具体感染数量
* **涉事软件与样本**：投递平台：Viber、Signal、Telegram 即时通讯软件及战争主题钓鱼邮件；诱饵载体：恶意 ZIP 归档、伪装成官方 Microsoft Word/Excel 文档的 Windows 快捷方式（`.lnk`）、掩护诱饵文档及二阶段远程压缩包 `smoothieks.zip`；恶意家族：Hijack Loader（内存加载器）、Remcos RAT（注入合法进程 `chime.exe`）；威胁组织：UAC-0184（又名 Hive0156，亲俄威胁组织）；所读全文未披露具体 SHA-256 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：即时通讯软件定向投递恶意归档（接触与引流）

* **行为序列与强迫交互**：
  1. UAC-0184 利用 Viber（以及早期活动中的 Signal、Telegram 与战争主题钓鱼邮件）向乌克兰军政人员定向发送恶意 ZIP 压缩包，借助即时通讯会话的信任关系实施初始接触。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装办公文档图标的 LNK 诱导点击（诱导解压与交互）

* **行为序列与强迫交互**：
  1. 受害者下载并解压恶意 ZIP 归档后，压缩包内包含多个伪装为官方 Microsoft Word 和 Excel 文档图标的 Windows 快捷方式（`.lnk`）文件，诱使接收者误以为是正常办公公文并双击打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：展示掩护诱饵文档并静默拉取二阶段载荷（障眼交互与下载）

* **行为序列与强迫交互**：
  1. 双击 `.lnk` 文件后，系统向前台展示一份掩护用诱饵文档以降低受害者戒心；与此同时，恶意快捷方式在后台通过 PowerShell 脚本从远程服务器拉取第二阶段压缩归档（`smoothieks.zip`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内存重构加载、安全软件规避与远控窃密（驻留与收割）

* **行为序列与强迫交互**：
  1. 攻击链通过多阶段流程在内存中重构并部署 Hijack Loader，利用 DLL 侧加载（DLL side-loading）与模块踩踏（module stomping）技术规避安全检测。
  2. 加载器通过计算程序 CRC32 哈希识别环境中安装的 Kaspersky、Avast、BitDefender、AVG、Emsisoft、Webroot 与 Microsoft 等安全产品，并创建计划任务实现持久化。
  3. 最终将 Remcos RAT 隐蔽注入至 `chime.exe` 进程运行，使攻击者可通过图形化控制面板对目标主机执行远控管理、载荷投递、活动监控与数据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加载与反检测架构**：采用双阶段压缩包分离机制（前端 `.lnk` 展示掩护文档 + 后台拉取 `smoothieks.zip`），核心加载器 Hijack Loader 全程在内存中重构，综合运用 DLL 侧加载、模块踩踏与签名规避技术，并通过 CRC32 哈希校验规避主流终端安全软件。
* **进程注入与持久化**：通过计划任务维持驻留，并将最终远控载荷 Remcos RAT 注入 `chime.exe` 进程执行以隐匿恶意行为特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CERT-UA#8719: Цільові кібератаки UAC-0184 із застосуванням месенджера Signal/Viber - CERT-UA](https://cert.gov.ua/article/6276988)
  * [Russia-Aligned Hackers Abuse Viber to Target Ukrainian Military and Government - The Hacker News](https://thehackernews.com/2026/01/russia-aligned-hackers-abuse-viber-to.html)
