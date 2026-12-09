# [sample] Windows 2026-12 AgentTesla 西语付款回单 JS：生僻英语词典填充与 Unicode 分割隐藏 PowerShell 实样（8fef8bca）

* **攻击类型**：其他用户行为诱骗 · 西语财务回单 JScript 附件投递、生僻英语词典低熵混淆与 WSH 隐匿拉起 PowerShell（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`） · 面向西语财务及企业办公群体；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：原档案记录投递文件名 `Recibo de pago.js`（UTF-16LE 编码 JScript，BOM `0xfffe`，实测体积 `235,534` 字节） · 恶意家族情报标注 `AgentTesla` · 内部执行接口与对抗标识：`ActiveXObject("WScript.Shell")`、`Scripting.FileSystemObject`、`WbemScripting.SWbemLocator`、`WindowsPowerShell\v1.0\powershell.exe`（`-WindowStyle Hidden -ExecutionPolicy Bypass -Command`）、`[<+|->...]` 标记片段及 `15` 字符多文字 Unicode 分隔符（`꣦⹵ᰒ텪ි౰ꩵ੗✤儧勪ⓖ␌ﲾ𐎒`），无硬编码明文外联 URL · 样本 SHA-256：`8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d`（MD5：`a8a7ca7ed3e9160a6d6fd78af5877941`；加密归档 ZIP SHA-256：`fa63e78863deaa0759befab763e17866bda32bbcabf9582f9c51b171510443b4`，MD5：`78253fadd770dab110fb4b426b219cc4`，体积 `18,421` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_8fef8bcab79d_8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_8fef8bcab79d443c.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西班牙语财务付款回单 `.js` 附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者通过财务付款通知邮件投递命名为 `Recibo de pago.js` 的附件，利用收件人对“付款回单”核对的紧迫心理诱导双击，交由 Windows Script Host（`wscript.exe`）解析执行。
  2. 本地 `.js` 实样为命令行脚本加载器，不含任何假密码框、网页表单或面向用户的提示弹窗。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录攻击者以西班牙语付款回单命名投递脚本附件：`"Recibo de pago.js"`（西班牙语：“付款收据/回单.js”）。

#### 阶段 2：UTF-16LE 编码、生僻词典稀释与合法 WMI 打印机管理代码伪装

* **行为序列与强迫交互**：
  1. 实样以 UTF-16LE BOM（`0xfffe`）存储，总计 `955` 行非注释代码中穿插海量由生僻英语词典词汇构成的注释头（如 `endearing (archiulus) etherifications turron`）与死变量赋值（如 `var crumenal = "spellbindingly";`、`var allokinetic = "fluorindine";`），以合法英文单词拉低静态熵值。
  2. 脚本主干同时夹杂伪装成正常 Windows WMI 打印机状态查询与重命名的函数骨架（`RenamePrinter`、`WScript.Echo` 打印设备状态）及 `[<+|->...]` 分段标记串，稀释恶意逻辑占比。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（词典词汇与伪 WMI 代码仅用于静态反检测稀释）。

#### 阶段 3：清洗多文字分隔符解码十六进制载荷并静默拉起 PowerShell

* **行为序列与强迫交互**：
  1. 脚本利用 `split("꣦⹵ᰒ텪ි౰ꩵ੗✤儧勪ⓖ␌ﲾ𐎒").join("")` 清洗长字符串（变量 `gruffly`）中嵌入的罕见多文字 Unicode 噪声字符，再按每两位十六进制解析还原隐蔽脚本数据。
  2. 随后通过 `ActiveXObject("WScript.Shell")` 定位 `%TEMP%` 目录，并借助 `split(...).join("")` 拼接出 `powershell.exe -WindowStyle Hidden -ExecutionPolicy Bypass -Command ...`（附带执行后 `Remove-Item ... -Force` 清理痕迹），交由 WMI 命令行接口（`CommandLine`）静默拉起二阶段 PowerShell 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的下游窃密归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案归因，静默启动的二阶段 PowerShell 脚本最终在终端落地或内存注入 `AgentTesla`，采集浏览器、邮件客户端与 FTP/VPN 工具保存的凭据并通过外传通道回传。
  2. 静态边界说明：本 `.js` 加载器明文可见至 `WScript.Shell` 与隐藏窗口 `powershell.exe` 命令行构造阶段，未包含硬编码外联域名/IP；内嵌十六进制字符串经静态分离与多文字分隔符清洗后进入隐藏 PowerShell 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非可执行结构与混淆机制摘要（提取自 `AgentTesla_8fef8bcab79d443c.js`，`235,534` 字节）**：

```text
Encoding        : UTF-16LE (BOM ff fe)
Dictionary Noise: // endearing (archiulus) etherifications...; var crumenal = "spellbindingly";
Benign Wrapper  : 混入 WbemScripting.SWbemLocator / RenamePrinter / WScript.Echo 打印机状态伪装代码
Delimiter Strip : str.split("꣦⹵ᰒ텪ි౰ꩵ੗✤儧勪ⓖ␌ﲾ𐎒").join("") -> 两字符十六进制循环解码
Exec Chain      : ActiveXObject("WScript.Shell") -> %TEMP% + powershell.exe -WindowStyle Hidden -ExecutionPolicy Bypass
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：采用 UTF-16LE 编码规避仅支持 UTF-8/ASCII 的正则匹配，利用生僻英语词典死变量与合法 WMI 打印机管理脚本混合降低异常词频特征，并以 15 字符罕见 Unicode 串割裂十六进制数据与 `powershell.exe` 启动参数。
  * **防御缓解措施**：静态脚本预处理需支持 UTF-16LE 自动转码，统计跨语种零宽/冷门 Unicode 分隔符清洗特征并剔除无引用死变量；终端侧拦截 `wscript.exe`（或 `WmiPrvSE.exe`）派生带 `-WindowStyle Hidden -ExecutionPolicy Bypass` 参数的 `powershell.exe` 进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `.js` 实样编码与结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d/](https://bazaar.abuse.ch/sample/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d/)（来源池：`live_malwarebazaar` · 原档案记录交付名：`Recibo de pago.js`）
  * **完整 SHA-256 与校验**：解包 `.js` SHA-256 `8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d`（MD5：`a8a7ca7ed3e9160a6d6fd78af5877941`，`235,534` 字节）；原始加密归档 ZIP SHA-256 `fa63e78863deaa0759befab763e17866bda32bbcabf9582f9c51b171510443b4`（MD5：`78253fadd770dab110fb4b426b219cc4`，`18,421` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_8fef8bcab79d_8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_8fef8bcab79d443c.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8fef8bcab79d443c\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8fef8bcab79d443c\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip`
