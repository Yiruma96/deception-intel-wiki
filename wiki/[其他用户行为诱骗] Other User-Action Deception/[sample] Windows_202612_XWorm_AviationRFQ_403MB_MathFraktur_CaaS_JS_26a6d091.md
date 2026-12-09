# [sample] Windows 2026-12 XWorm 航空询价单 JS：数学哥特花体与动物 Emoji 商业加壳模板实样（26a6d091）

* **攻击类型**：其他用户行为诱骗 · 航空 B2B 询价单 JScript 附件投递、非 BMP 字符加壳膨胀与多阶段加载执行（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-01 首次捕获（MalwareBazaar 归档，情报标签 `js, xworm`） · 依据原样本归档记录，投递诱饵面向航空供应链企业（与同期 `RemcosRAT` 样本 `89e34df6`、`VIPKeylogger` 样本 `531d2890` 共享同一商业加壳模板）；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：原档案记录投递文件名 `QuoteRequest93827110fromLifeLineAviation.JS`（纯文本 JScript，实测体积 `4,029,783` 字节，约 `4.03 MB`；文件头魔数 `0x2f2a20e2`） · 恶意家族情报标注 `XWorm` / `XWorm-CaaS-JS` · 内嵌组件标识与目标路径：`\u264E\u264E`（`♎♎`）分隔字符、`%USERPROFILE%`、`.mui`、`lua51.dll`、`Microsoft.XMLDOM`（`bin.base64`）、`ADODB.Stream`、`Scripting.FileSystemObject`、`WScript.Shell`（无硬编码外部 URL） · 样本 SHA-256：`26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190`（MD5：`fdafd7340a6402ffe3b7fdc6f2883808`；加密归档 ZIP SHA-256：`c7e60d6e12c5eb5c424cac77d5a9768d330f397787513a8fc6233f37d2627356`，MD5：`e1a8eec4724b33631bdf49f0f21429a0`，体积 `1,886,774` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-CaaS-JS_26a6d09197d9_26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-CaaS-JS_26a6d09197d9f253.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：航空业务询价单 JScript 附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者面向航空供应链企业发送伪装为商务询价请求的脚本附件 `QuoteRequest93827110fromLifeLineAviation.JS`，诱导收件人双击打开，触发 Windows Script Host（`wscript.exe`）解析执行。
  2. 本地解包 `.js` 实样为纯脚本加载器，不含面向终端用户的假密码框或交互式弹窗；原始交付文件名源自原归档记录。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录攻击者以航空企业询价单命名投递脚本文件：`"QuoteRequest93827110fromLifeLineAviation.JS"`（英语：“来自 LifeLine Aviation 的报价请求 93827110.JS”）。

#### 阶段 2：非 BMP 字符膨胀与商业加壳模板对抗静态分析

* **行为序列与强迫交互**：
  1. 脚本文本头部与尾部密集堆叠 `/* ... */` 块注释，内嵌框线符号、动物 Emoji 与 Unicode 数学哥特花体英文标语（如 `🦅🌪️ eOvrlzh - 𝕱𝖑𝖞 𝕳𝖎𝖌𝖍 𝕾𝖙𝖗𝖎𝖐𝖊 𝕱𝖆𝖘𝖙 🌪️🦅`），总字符数达 `3,994,090` 个（剥离块注释后仍保留海量 `var $eOvrlzh=...` 干扰赋值与马耳他语/阿拉伯文填充对象）。
  2. 商业加壳器利用 4 字节 UTF-8 非 BMP 字符与冗余声明将文件膨胀至 `4.03 MB`，以绕过邮件网关扫描体积阈值与上下文窗口受限的自动化审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（花体与 Emoji 仅作为静态注释填充，不向受害者展示）。

#### 阶段 3：WSH 剥离分隔符解码释放内嵌运行环境并静默拉起

* **行为序列与强迫交互**：
  1. 实样剥离干扰后暴露基于索引表轮转（`kopp()`）与 `\u264E`（`♎`）分隔符清洗的解码流程，配合字符串反转（`reverse`）还原核心 COM 对象名、路径及超长编码块。
  2. 脚本调用 `Microsoft.XMLDOM`（`bin.base64`）与 `ADODB.Stream` 将多段大体积载荷写出至 `%USERPROFILE%` 下文件（含 `lua51.dll` 与 `.mui` 后缀路径标识），随后通过 `WScript.Shell` 的 `Run` 接口静默拉起执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：下游远控与凭据窃密归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归因，该多阶段加载链最终在宿主内存或下游载荷中激活 `XWorm`，实施远程控制及键盘/凭据窃取。
  2. 静态核验边界：外层 JScript 解码器本身不含明文 C2 URL/IP 或登录凭据采集界面，实际远控与窃密逻辑封装于被分隔符清洗与 Base64 编码隐藏的多段载荷内部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非可执行结构与混淆特征摘要（提取自 `XWorm-CaaS-JS_26a6d09197d9f253.js`，`4,029,783` 字节）**：

```text
Header Comment : /* ┏...┓ 🦅🌪️ eOvrlzh - 𝕱𝖑𝖞 𝕳𝖎𝖌𝖍 𝕾𝖙𝖗𝖎𝖐𝖊 𝕱𝖆𝖘𝖙 🌪️🦅 ... ┗...┛ */
Filler Layer   : 重复块注释 + 大量死变量赋值 ($eOvrlzh) + 马耳他语/阿拉伯文占位字典
String Table   : kopp() 字符串数组轮转还原 (0xb5adc) + \u264E (♎) 分隔符清洗 + reverse()
Drop & Exec    : Microsoft.XMLDOM(bin.base64) + ADODB.Stream -> %USERPROFILE%\... (含 lua51.dll/.mui) -> WScript.Shell.Run
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：与同期 `RemcosRAT`（`89e34df6`）、`VIPKeylogger`（`531d2890`）复用同一商业加壳器模板，通过非 BMP 数学花体注释、多语种死代码稀释可打印文本占比，并将运行时载荷置于清洗与反转后的 Base64 块中规避明文特征匹配。
  * **防御缓解措施**：静态预处理器应先剥离块注释与冗余死赋值、识别异常非 BMP 字符密度并还原字符分割重组；终端侧监控 `wscript.exe` 向 `%USERPROFILE%` 释放 `lua51.dll`、`.mui` 或未知可执行模块并静默启动子进程的异常行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `4.03 MB` 实样静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190/](https://bazaar.abuse.ch/sample/26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190/)（来源池：`live_malwarebazaar` · 标签：`js, xworm` · 原档案记录交付名：`QuoteRequest93827110fromLifeLineAviation.JS`）
  * **完整 SHA-256 与校验**：解包 `.js` SHA-256 `26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190`（MD5：`fdafd7340a6402ffe3b7fdc6f2883808`，`4,029,783` 字节）；原始加密归档 ZIP SHA-256 `c7e60d6e12c5eb5c424cac77d5a9768d330f397787513a8fc6233f37d2627356`（MD5：`e1a8eec4724b33631bdf49f0f21429a0`，`1,886,774` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-CaaS-JS_26a6d09197d9_26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-CaaS-JS_26a6d09197d9f253.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26a6d09197d9f253\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\26a6d09197d9f253\26a6d09197d9f253c56ca950b4262c4e52187443ea60ed64b82e4b025cab7190.zip`
