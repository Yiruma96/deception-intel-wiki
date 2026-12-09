# [sample] Windows_202611_PureRAT_PortugueseHyperSpaced_WSHCore_JS_577898ed（2026-11-10 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js：UTF-16LE 分段异或与 WMI 隐藏派生实样）

* **攻击类型**：其他用户行为诱骗 · 葡语伪分布式结构 WSH 脚本投递与分段异或动态加载（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-10 首次捕获（MalwareBazaar 归档，标签 `js, PureRAT`） · 面向巴西及葡语拉美区 Windows 桌面用户（脚本内部全套模块注释使用葡萄牙语）；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `meerda507312.js`（UTF-16LE 带 BOM 纯文本 JScript，体积 `712,626` 字节，`404` 行） · 恶意家族标注 `PureRAT` / `PureRAT-Portuguese-WSH-JS` · 内部伪装框架标识 `MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPAÇADO (WSH / CORE) Versão: 9.2.1-Hyper-Decentralized-Secure-Enterprise` · 执行引擎接口 `WbemScripting.SWbemLocator`、`Win32_ProcessStartup`、`Win32_Process` · 样本 SHA-256：`577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03`（加密归档 ZIP SHA-256：`a95973bf28c414102b85798f9df69dbb69ab1a56ac43aa3fcda7f023ef2c086f`，体积 `23,561` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT-Portuguese-WSH-JS_577898ede661_577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT-Portuguese-WSH-JS_577898ede66159f9.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：葡语钓鱼附件投递与 UTF-16LE 超间距文本混淆

* **行为序列与强迫交互**：
  1. 攻击者以钓鱼邮件或文档归档投递 `meerda507312.js`（`712,626` 字节），利用桌面用户对脚本扩展名的忽略诱导双击。
  2. 脚本采用 UTF-16LE 双字节编码（BOM `FF FE`）存储，并在代码内部夹杂大量水平空白、13 组葡语伪基础设施/噪声函数模块及 10 个分散的十六进制片段函数，绕过传统单字节关键词扫描与固定窗口特征匹配；脚本内不含任何交互式窗体或假密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露前置钓鱼邮件诱导话术（本地 `.js` 为后台脚本载荷，不含前端可见诱饵提示语）。

#### 阶段 2：分段异或重组解码与 `Function` 构造器动态求值

* **行为序列与强迫交互**：
  1. 用户双击触发 `wscript.exe` 后，外层自执行引擎 `__HyperDecentralizedExecutionEngine` 调用 `__assembleDecentralizedStream()` 按序拼接 10 组十六进制分段变量。
  2. 随后由 `__interleavedXorPipeline()` 结合固定密钥逐字节异或还原出 `170,838` 字符的二阶段脚本，通过伪完整性校验后交由 `Function` 构造器动态执行（规避直接 `eval` 字面量检测）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：WMI 隐藏启动 PowerShell 落地加载 `PureRAT`

* **行为序列与强迫交互**：
  1. 解码后的二阶段脚本使用 Unicode 填充分隔符动态清洗命令字符串，向磁盘写入临时执行体。
  2. 脚本通过 `WbemScripting.SWbemLocator` 连接本地 `root\cimv2` 命名空间，配置 `Win32_ProcessStartup` 隐藏窗口属性（`ShowWindow = 0`）并调用 `Win32_Process.Create` 隐蔽启动绕过执行策略的 PowerShell 进程执行临时载荷并自删除；依据 MalwareBazaar 归属标签，最终载荷部署 `PureRAT` 实现隐蔽桌面接管与凭据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-16LE 分散结构与非可执行脱敏摘要（提取自本地实样 `577898ed...js`，712,626 字节）**：
  * 样本头部暴露葡语定制免杀框架标识，内部将主载荷切分隐藏于 10 个片段函数并夹杂 4 个基础设施噪声模块与 9 个中间噪声模块：

```text
[File Encoding & Header]
Encoding : UTF-16LE (BOM FF FE, 356,313 chars / 404 lines)
Banner   : MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPAÇADO (WSH / CORE)
           Versão: 9.2.1-Hyper-Decentralized-Secure-Enterprise

[Obfuscation & Execution Architecture]
1. Decoy Noise  : MÓDULO DE INFRAESTRUTURA 01–04 + MÓDULO DE RUÍDO INTERMEDIÁRIO 01–09
2. Reassembly   : __assembleDecentralizedStream() 拼接 __resolveCmdBlockOne..Ten 十六进制分段
3. Stream XOR   : __interleavedXorPipeline() 异或解码 -> Function 构造器动态派发
4. Stage-2 WMI  : Unicode 分隔符清洗字符串 -> CreateTextFile 落盘 -> SWbemLocator/Win32_ProcessStartup(ShowWindow=0) 隐藏启动 PowerShell 并清理临时文件
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：结合宽字符编码、海量空白/无效逻辑块填充、分段异或与 WMI 进程脱离（将父进程转移至 `WmiPrvSE.exe`），切断传统基于 `wscript.exe` 直接子进程树的检测规则。
  * **防御缓解措施**：网关与终端安全引擎需先对脚本执行 UTF-16 归一化及空白折叠再匹配高危构造器；行为监控侧应关联拦截 `wscript.exe` 调用 WMI COM 接口创建隐藏窗口 `powershell` 的跨进程执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03/](https://bazaar.abuse.ch/sample/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03/)
  * **完整 SHA-256**：`577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03`（`712,626` 字节；加密归档 ZIP SHA-256：`a95973bf28c414102b85798f9df69dbb69ab1a56ac43aa3fcda7f023ef2c086f`，体积 `23,561` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT-Portuguese-WSH-JS_577898ede661_577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT-Portuguese-WSH-JS_577898ede66159f9.js`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\577898ede66159f9\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip`
