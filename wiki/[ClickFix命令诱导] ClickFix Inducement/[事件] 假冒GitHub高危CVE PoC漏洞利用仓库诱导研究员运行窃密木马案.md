# [事件] 假冒GitHub高危CVE PoC漏洞利用仓库诱导研究员运行窃密木马案

* **攻击类型**：假冒开源技术仓库与 AI 生成文档社工投毒（伪装高危漏洞 PoC 利用工具及热门系统/加密/游戏工具，诱导下载预编译可执行文件或 LuaJIT 侧载压缩包植入 Smart Loader 与 Lumma Stealer）
* **活跃时间与地区**：2024 年 10 月起早期变体出现并持续演进至 2025 年 3 月 Trend Micro 与 Hive Pro 披露（Water Kurita 活跃周期） · 全球范围针对安全研究员、开发工程师、渗透人员及搜寻破解/免费工具的终端用户
* **涉事软件与样本**：
  * **滥用平台与仿冒主题**：GitHub 代码托管平台（结合 X/Twitter 社交引流）、`CVE-2024-49113`（LDAPNightmare）漏洞 PoC、破解版/免费正规软件、加密货币实用代币工具、游戏辅助工具
  * **威胁追踪代号与恶意家族**：`Water Kurita`（Lumma Stealer MaaS 关联集群）、`Smart Loader`、`Lumma Stealer`（早期同类链条曾投递 `CypherIT Loader/Crypter` 与 `Redline`）
  * **诱饵与载荷文件名**：`poc.exe`（LDAPNightmare 假 PoC 载荷）、`Release.zip` / `Software.zip`、压缩包内 4 组件（`lua51.dll`、`luajit.exe`、`userdata.txt`、`Launcher.bat`）、二阶段组件（`lmd.txt` → `search.exe`、`l.txt` → `debug.lua`、多段 `.xls` 伪装文件及合并生成的 `Research.com`）
  * **C2 与外传通道**：远程 FTP 服务器（假 `poc.exe` 变体）、`pasteflawwed[.]world`（Lumma Stealer C2）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：蹭热点高危漏洞与生成式 AI 批量伪造专业 GitHub 仓库

* **行为序列与强迫交互**：
  1. **高危 CVE PoC 伪装路径（Hive Pro 披露）**：威胁分子紧跟热点高危漏洞 `CVE-2024-49113`（又名 `LDAPNightmare`），在 GitHub 上架设假冒漏洞利用（PoC）仓库，专门瞄准急于复现或验证该漏洞的安全研究员与运维工程师；部分攻击者还在 X（原 Twitter）上冒充恶意软件研究人员散布此类恶意开源工具链接。
  2. **AI 批量包装仓库路径（Trend Micro 披露）**：在更广泛的战役中，攻击者利用生成式 AI 批量生成排版工整、看似专业正规的 `README` 说明与项目文档（典型特征为大量表情符号、略显生硬的 AI 句式、内嵌超链接的 Logo 与高度结构化段落）。
  3. 此类仓库往往仅有 `README` 文件而无真实源码，页面中的所有下载按钮或超链接均被刻意指向仓库 **Releases** 页面中托管的恶意压缩包（较 2024 年 10 月依赖外部伪造下载站指向 GitHub `user/file-attachments` 的旧手法更加隐蔽）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒漏洞仓库宣称提供针对 `CVE-2024-49113`（LDAPNightmare）的可用 PoC 漏洞利用程序（`poc.exe`）；AI 生成的 `README` 仓库则承诺提供免费或非官方解锁功能的破解工具、游戏辅助或加密工具，诱导访客点击页面超链接跳转 Releases 下载 `Release.zip` 或 `Software.zip`。

#### 阶段 2：诱导下载并本地执行预编译载荷或批处理侧载套件

* **行为序列与强迫交互**：
  1. 受害者基于对 GitHub 开源平台的信任，在 Releases 页面下载并运行所谓的复现程序 `poc.exe`，或解压下载的 `Release.zip` / `Software.zip`。
  2. 压缩包解压后包含 4 个文件：`lua51.dll`（Lua JIT 编译器）、`luajit.exe`（合法的 Lua 运行时可执行文件）、`userdata.txt`（经过混淆的恶意 Lua 脚本）以及 `Launcher.bat`。
  3. 受害者双击运行 `Launcher.bat` 后，批处理脚本利用合法的 `luajit.exe` 加载 `lua51.dll` 并传入 `userdata.txt` 作为参数执行，使安全工具在初筛阶段误以为仅是合法的脚本运行时启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Smart Loader 载荷膨胀、Excel 分片重组与环境探测

* **行为序列与强迫交互**：
  1. `userdata.txt` 中的混淆脚本执行后部署 **Smart Loader**，首先收集基础系统信息并通过计划任务建立持久化驻留。
  2. 随后 Smart Loader 从 GitHub 远端下载经过编码的文本文件 `lmd.txt` 与 `l.txt`，在本地重命名为 `search.exe` 与 `debug.lua`；同时利用文件体积膨胀机制将载荷扩展至约 1 GB 以规避沙箱上传与部分杀毒扫描。
  3. `search.exe` 在 `%TEMP%` 目录释放多个以 `.xls` 为扩展名的伪装数据文件（包含 `Entertaining.xls`、`Divide.xls`、`Providence.xls`、`Shakespeare.xls`、`Adolescent.xls`、`Divided.xls`、`Unnecessary.xls`、`Karma.xls`），将其顺序拼接还原为批处理与可执行文件 `Research.com`（AutoIt 解释器），并在运行前枚举宿主机是否运行特定安全软件进程（如 Avast、AVG、Bitdefender、ESET、Sophos 等服务进程）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Lumma Stealer 落地窃密与凭证外传

* **行为序列与强迫交互**：
  1. `poc.exe` 分支在本地运行信息收集脚本，将敏感系统数据打包外传至攻击者控制的远程 FTP 服务器。
  2. `Smart Loader` 分支通过 `Research.com` 启动隐藏在伪装 Excel 数据中的加密 AutoIt 脚本并释放 **Lumma Stealer**，同时启动带远程调试端口参数的 Microsoft Edge 浏览器以辅助提取本地浏览器会话与凭证，最终将采集到的加密货币钱包、双因素认证（2FA）浏览器扩展、登录凭据、财务数据及个人身份信息外传至 C2 服务器 `pasteflawwed[.]world`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **白利用运行时侧载链（`luajit.exe` + `lua51.dll`）**：攻击包内仅 `userdata.txt` 为恶意组件，其余运行时二进制与动态库均为合法程序；通过 `Launcher.bat` 传参驱动合法解释器执行外部文本文件中的恶意 Lua 逻辑，有效降低静态二进制查杀率。
* **Prometheus Obfuscator 与 FFI 混淆**：恶意 Lua 脚本采用 `Prometheus Obfuscator` 进行控制流与字符串混淆，并调用 Lua `ffi`（外部函数接口）直接交互系统底层 API，阻碍静态逆向解析。
* **多阶段伪装编码与体积膨胀**：通过将恶意二进制伪装为 GitHub 托管的纯文本 `.txt` 文件（`lmd.txt`、`l.txt`）及多片 `.xls` 文件延迟拼接还原，并在加载阶段主动将文件体积填充至约 1 GB，以此绕过常规体积阈值与扩展名策略限制。
* **基础设施演进特征**：对比 2024 年 10 月依赖外部仿冒下载站挂载 GitHub `user/file-attachments` 的投放形式，2025 年初团伙全面迁移至“AI 生成独立 GitHub 仓库 + 原生 Releases 分发”模式，实现零外部落地页的端到端平台内闭环诱导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake LDAPNightmare Exploit on GitHub Spreads Infostealer Malware - Hive Pro](https://hivepro.com/threat-advisory/fake-ldapnightmare-exploit-on-github-spreads-infostealer-malware)
  * [AI-Assisted Fake GitHub Repositories Campaign - Trend Micro (2025)](https://www.trendmicro.com/ja_jp/research/25/c/ai-assisted-fake-github-repositories.html)
