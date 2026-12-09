# [sample] Windows 2026-11 Koadic 牙科 X 光档案诱饵 3.55 MB 颜文字与阿拉伯连体字膨胀 BAT 样本（Rouki-OBFUSCATOR · 93f9fe69）

* **攻击类型**：其他用户行为诱骗（医疗影像文件诱饵投递与超大规模未定义环境变量膨胀混淆 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-30 首次捕获（MalwareBazaar 归档） · 面向医疗/牙科机构 Windows 终端；原始档案未披露具体受害机构数量或涉案金额
* **涉事软件与样本**：原始投递名 `Oral_Health_File_and_Radiograph.bat`（冒充患者口腔健康档案与牙科 X 光影像；`3,550,729` 字节约 `3.55 MB`，25 行极度膨胀批处理） · 家族与混淆器标识 `Koadic-KaomojiBasmala-BAT`（MalwareBazaar 归属：`Koadic`；脚本内含 `:Rouki-OBFUSCATOR` / `__author__=EscaLag` 标识） · 样本明文层无可读外部 C2 URL（后段载荷完全编码于逾 2.1 MB 的中文变量单字符切片串中） · 样本 SHA-256：`93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a`（原始归档 ZIP SHA-256：`c1aefc5702e6c67b76f437ea8d847fd446705161b5b2803fb76b8240dcf8be93`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Koadic-KaomojiBasmala-BAT_93f9fe69ebf0_93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Koadic-KaomojiBasmala-BAT_93f9fe69ebf031a6.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向医疗/牙科前台的病历与 X 光片文件名诱骗

* **行为序列与强迫交互**：
  1. 攻击者以患者口腔健康档案与牙科 X 光影像命名批处理载体 `Oral_Health_File_and_Radiograph.bat` 进行投递，利用诊所接待或医务人员的日常阅片业务习惯诱导双击打开。
  2. 脚本未携带任何图形化密码框或用户提示对话框，双击后直接进入 Windows 命令行解释器预处理流程。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或交互界面话术（诱饵伪装体现于原档案记录的投递文件名 `"Oral_Health_File_and_Radiograph.bat"`）。

#### 阶段 2：阿拉伯连体字与颜文字空环境变量混淆及自校验

* **行为序列与强迫交互**：
  1. 脚本首行插入 13 次阿拉伯语连体字 `﷽`（Basmala）及多组阿拉伯表现形式字符构成未定义环境变量，并夹杂脱字符 `^` 拆分 `chcp.com 437`（切换代码页以兼容非 ASCII 字符处理）。
  2. 随后大量灌入日本颜文字（如 `(⊙ω⊙)` 出现 83 次，以及 `ヾ(⌐■_■)ノ`、`(◕‿◕)`、`┌( ಠ_ಠ)┘`）和汉字乱码构成的未定义 `%...%` 变量；`cmd.exe` 解析时会将所有未定义变量折叠为空串，从而隐蔽执行 `@echo off & cls`。
  3. 前段脚本同时写读临时文件校验回显状态、检查防篡改计数标记并携带混淆器署名 `:Rouki-OBFUSCATOR`，阻断静态正则扫描与手工去混淆。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境字符串切片重构字典并触发后渗透远控

* **行为序列与强迫交互**：
  1. 脚本利用系统内置环境变量 `%PUBLIC%` 的逐字符偏移切片动态构造出 5 组中文命名的字符字典变量（`维维艾豆`、`德维耻埃`、`豆豆克斯`、`贝贝克耻`、`贝尔斯色`），每组层层解码下一组，避免在源码中出现明文 `set` 指令。
  2. 脚本尾部第 20–25 行包含总计逾 2.1 MB（其中第 20 行与第 25 行各超 1.05 MB）的 `%<变量名>:~<索引>,1%` 单字符拼接序列，在运行期还原命令流；据 MalwareBazaar 情报关联，该加载器最终执行开源 COM/JScript 后渗透框架 `Koadic` 驻留内存。
  3. 静态边界说明：实测字节层面可完整确认 `Rouki-OBFUSCATOR`、阿拉伯连体字/颜文字空宏混淆与 3.55 MB 中文变量字符表结构；最终解包后的 `Koadic` 执行命令与外联 C2 位于未展开的多层切片串内部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **空环境变量膨胀与分层字典切片特征（核验自本地实样 `93f9fe69...bat`，3,550,729 字节）**：

```text
Size / Lines  : 3,550,729 bytes (25 lines; L20 & L25 each > 1.05 MB)
Header L1     : (@chc^p%ﺼﮚﭫﯔﺹ^ﺼ%%ت﷽ﻁﭲ^...%.com 43^7)>nul + Kaomoji empty vars
Obfuscator ID : :Rouki-OBFUSCATOR | ;SE^T "__author__=EscaLag" | ;SE^T "__github__=github.com/rouki"
Dict Chain    : %public:~idx,1% -> 维维艾豆 -> 德维耻埃 -> 豆豆克斯 -> 贝贝克耻 -> 贝尔斯色
Tail Payload  : ~2.1 MB of chained %<CJK_var>:~offset,1% single-char expansions
```

* **对抗机制与防御缓解**：
  * **核心机理（防御规避 / 执行）**：利用 `cmd.exe` 将未定义 `%...%` 变量替换为空字符串与 `^` 脱字符折叠特性，配合非 ASCII 字符代码页切换与百万字节级环境变量偏移拼接，使基于字符可打印率或明文关键词的静态规则失效。
  * **防御缓解措施**：静态检测预处理阶段应模拟 `cmd.exe` 解析逻辑折叠未定义环境变量及 `^` 转义，并对非 ASCII 高占比超长批处理文件及 `%<var>:~n,1%` 高密度切片特征触发高危告警；终端侧应限制批处理进程派生 `mshta` / 脚本宿主发起外连。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态结构核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a`）：[https://bazaar.abuse.ch/sample/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a/](https://bazaar.abuse.ch/sample/93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a/)
  * 样本与归档校验：解包实样 SHA-256 `93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a`（`3,550,729` 字节）；原始加密归档 ZIP SHA-256 `c1aefc5702e6c67b76f437ea8d847fd446705161b5b2803fb76b8240dcf8be93`（`300,120` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Koadic-KaomojiBasmala-BAT_93f9fe69ebf0_93f9fe69ebf031a67061fc38b09450e34c14fcf6a284aa9a7bbe3e1248ac7e3a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Koadic-KaomojiBasmala-BAT_93f9fe69ebf031a6.bat`
