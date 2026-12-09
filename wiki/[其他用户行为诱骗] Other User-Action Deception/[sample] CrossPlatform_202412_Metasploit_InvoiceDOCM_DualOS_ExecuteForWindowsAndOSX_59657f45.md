# [sample] Metasploit 跨平台双系统宏发票文档样本（invoice.docm · 59657f45）

* **攻击类型**：跨平台 Office 宏投递载荷 · 仿冒商业发票伪装与版本兼容诱导启用宏 + 条件编译双系统（Windows / macOS）载荷释放
* **活跃时间与地区**：2024-12-19（MalwareBazaar 首次捕获） · 涉及地区、发案数量、实际感染量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体文件 `invoice.docm`（OOXML 含宏 Word 文档，85,507 字节，含 19 个容器条目） · 恶意家族 `Metasploit`（`Metasploit-DualOS-DOCM`） · 内嵌 VBA 宏工程 `word/vbaProject.bin`（15,872 字节），包含 `AutoOpen`、`ExecuteForWindows`、`ExecuteForOSX`、`Base64Decode`（Motobit）、`WScript.Shell`、`Scripting.FileSystemObject` 及 `libc.dylib` 外部函数声明 · 未在文档外部发现明文 C2 URL · SHA-256：`59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Metasploit-DualOS-DOCM_59657f453701_59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Metasploit-DualOS-DOCM_59657f4537018aa3.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以商业发票文档伪装跨平台群发投递

* **行为序列与强迫交互**：
  1. 攻击者将武器化含宏 Word 文档命名为 `invoice.docm`（85,507 字节），借企业日常财务往来常见的“发票（Invoice）”主题投递至同时包含 Windows 与 macOS 终端的企业办公环境。
* **真实诱骗原话 / 界面文案**：原文未披露邮件投递正文话术。

#### 阶段 2：文档正文以“新版 Office 兼容提示”诱导用户点击启用宏

* **行为序列与强迫交互**：
  1. 受害者在 Microsoft Word 中打开 `invoice.docm` 后，文档正文并未显示任何实际发票明细，而是展示伪造的 Microsoft Office 版本兼容提示语。
  2. 该文案宣称文档由“更新版本的 Microsoft Office 创建”，强制要求用户点击顶部的“启用内容 / 启用宏（Enable Content / Enable Macros）”以查看正文内容。
* **真实诱骗原话 / 界面文案**：

> **【文档正文诱饵提示（提取自 `word/document.xml`）】**
> * `"Attention! This document was created by a newer version of Microsoft Office. Macros must be enabled to display the contents of the document."`（注意！本文档由更新版本的 Microsoft Office 创建。必须启用宏才能显示文档内容。）

#### 阶段 3：`AutoOpen` 自动触发并根据宿主操作系统分流执行

* **行为序列与强迫交互**：
  1. 一旦用户点击启用宏，宏入口函数 `AutoOpen` 自动执行，并依据当前宿主操作系统环境分别跳转至 Windows 分支 `ExecuteForWindows` 或 macOS 分支 `ExecuteForOSX`。
  2. 这种单文档双系统分流设计使同一份 `invoice.docm` 附件可同时覆盖企业内部异构桌面终端，无需针对 Windows 与 Mac 用户分别制作钓鱼附件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Windows / macOS 双路载荷离线解码与执行

* **行为序列与强迫交互**：
  1. 在 Windows 环境下，`ExecuteForWindows` 调用 `Base64Decode` 对内嵌载荷执行离线 Base64 解码，通过 `Scripting.FileSystemObject` 落盘为 `.exe` 可执行体，并调用 `WScript.Shell` 拉起执行 `Metasploit` 会话。
  2. 在 macOS 环境下，`ExecuteForOSX` 通过 VBA 声明调用系统动态库 `libc.dylib` 导出的 `system` 函数执行 shell / `python` 命令，完成 macOS 端二阶段载荷投递与远控接入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器结构（实样 `59657f45...docm`，85,507 字节）**：
  * 解包后共含 19 个 OOXML 条目，包括 `word/document.xml`（4,509 字节）、`docProps/thumbnail.jpeg`（23,872 字节）以及宏工程二进制流 `word/vbaProject.bin`（15,872 字节）。
  * `word/document.xml` 正文仅嵌入单段诱导启用宏的提示文本，无真实财务表格或外联图片链接。
* **双系统 VBA 分流与离线解码关键声明（实测提取自 `word/vbaProject.bin`）**：
  * 宏工程内同时保留针对 Windows 脚本宿主的 COM 对象调用与针对 macOS Office 的 `libc.dylib` C 库 `system` 调用，并内嵌 Motobit（Antonin Foller, 1999–2004）`Base64Decode` 解码器用于离线还原载荷：
```text
Entry & Branching : AutoOpen / ExecuteForWindows / ExecuteForOSX
macOS Native Call : Public Declare PtrSafe Function system Lib "libc.dylib" (ByVal command As String) As Long
macOS Shell Hints : python / sh
Windows COM Calls : Scripting.FileSystemObject / WScript.Shell / '.exe'
Offline Decoder   : Base64Decode (Motobit / Antonin Foller)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Metasploit-DualOS-DOCM_59657f453701_59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Metasploit-DualOS-DOCM_59657f4537018aa3.docm`
