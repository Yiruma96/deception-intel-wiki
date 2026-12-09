# [sample] APT 2026-10 俄 GRU APT28 宏文档 design.docm（伪 SYSTEM 计划任务与浏览器表单外传机制关联实样）

* **攻击类型**：APT 国家级鱼叉文档攻击（恶意 Office 启用宏诱导 · OOXML 容器隐藏宏载荷）
* **活跃时间与地区**：2026-10-20（首次捕获，`live_malwarebazaar`） · Windows 平台（面向政军、外交及工程目标） · 原旧档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：载体为 Microsoft Word 启用宏文档 `design.docm`（`42,001` 字节，OOXML/ZIP 容器含 24 个条目）；归因组织与恶意家族 `APT28-GRU-MacroFormExfil`（情报标签：`APT28, docm, dropper, Hookedge`；挂载父页 `[[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]]`）；SHA-256 `a3b44405112e6364447e5d96630edfabcf81e5ad37d690c3ebc73770d62aeabd`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT28-GRU-MacroFormExfil_a3b44405112e_a3b44405112e6364447e5d96630edfabcf81e5ad37d690c3ebc73770d62aeabd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT28-GRU-MacroFormExfil_a3b44405112e6364.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：向目标投递武器化 Word 宏文档并诱导启用宏内容

* **行为序列与强迫交互**：
  1. 攻击者向目标投递名为 `design.docm` 的 Word 启用宏文档（`42,001` 字节）。
  2. 受害者在 Windows 端打开 `.docm` 文档时，需经由 Office 安全提示栏触发「启用宏内容」交互，方可激活内嵌于文档容器中的 VBA 宏工程。
  3. 静态边界说明：外层自动字节核验未解包出具体诱导正文与宏源码明文，因此文档内部呈现给受害者的具体正文话术无法在当前静态边界内确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：VBA 宏载荷解包与隐藏命令执行（原情报逆向记载）

* **行为序列与强迫交互**：
  1. 依据原档案对 `word/vbaProject.bin` 的逆向记载，宏激活后利用环境变量分段拼接命令行指令（规避明文命令关键字静态检测），读取并执行目标用户下载目录中的预设文件（`Downloads\*.a56`）并输出脚本至用户目录。
  2. 同时注册伪装作者标签为 `<Author>SYSTEM</Author>` 的 Windows 计划任务 XML 以实现持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借壳默认浏览器自动提交 HTML 表单外传（原情报逆向记载与静态边界）

* **行为序列与强迫交互**：
  1. 原档案逆向记载表明，该宏链会将收集的主机及凭据数据写入本地构造的 HTML 表单文件（页面加载即自动执行 `document.forms[0].submit()`），并调起系统默认浏览器向远端发起 HTTPS POST 提交，借正常浏览器流量规避 `WINWORD.EXE` 或 `cmd.exe` 直接外联触发的异常告警。
  2. 实证复核边界说明：对落盘文件的外层二进制静态检查仅直接确认其为 24 条目的标准 OOXML/ZIP 启用宏文档（`urls=[]`、`dex_count=0`），上述计划任务 XML 与 HTML 自动提交表单字符串均位于压缩封装的宏流内，尚未在本地静态元数据提取阶段直接检出明文 URL 或宏代码串，需进一步解包 `vbaProject.bin` 或动态分析核实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器实测结构**：文件大小为 `42,001` 字节，文件头魔数 `0x504b0304`（标准 OOXML/ZIP 容器，内部包含 `24` 个 ZIP 条目，含 `word/vbaProject.bin` 宏工程）；外层未直接暴露明文 URL。
* **原档案记载的宏内隐蔽机制（待解包 `vbaProject.bin` 进一步逐字节核验）**：
  * 分段环境变量拼接：利用 `%t1%%t2%`、`%c1%%c2%`、`%d1%%d2%` 等变量拼接隐藏对 `%userprofile%\Downloads\*.a56` 的操作，逃避静态命令行特征匹配。
  * 计划任务伪装：构造声明 `xmlns="hxxp://schemas[.]microsoft[.]com/windows/2004/02/mit/task"` 且 `<RegistrationInfo><Author>SYSTEM</Author>` 的任务定义 XML。
  * 浏览器表单代理外传：生成含 `onload='document.forms[0].submit()'` 的本地 HTML `<form>` 页面并交由系统默认浏览器提交，将 Office 进程的异常外联转移为正常浏览器 HTTPS 表单请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，挂载关联事件页：`[[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`a3b44405112e6364447e5d96630edfabcf81e5ad37d690c3ebc73770d62aeabd`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT28-GRU-MacroFormExfil_a3b44405112e_a3b44405112e6364447e5d96630edfabcf81e5ad37d690c3ebc73770d62aeabd.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT28-GRU-MacroFormExfil_a3b44405112e6364.docm`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/a3b44405112e6364/a3b44405112e6364447e5d96630edfabcf81e5ad37d690c3ebc73770d62aeabd.docm`
