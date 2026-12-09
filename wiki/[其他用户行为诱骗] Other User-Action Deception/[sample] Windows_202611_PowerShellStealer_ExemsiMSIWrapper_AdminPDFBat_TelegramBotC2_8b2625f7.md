# [sample] Windows 2026-11 PowerShellStealer（未注册 EXEMSI 封装提权安装包与 Telegram Bot 键盘监听远控实样 · 8b2625f7）

* **攻击类型**：其他用户行为诱骗（商业 MSI 包装器伪装 PDF 安装提权 + 寄生 Telegram Bot 的 PowerShell 窃密与键盘记录 · Execution / Collection / Command and Control） · 利用未注册商业 MSI Wrapper 将伪装文档批处理 `PDF.bat` 封装为要求管理员权限的安装包，安装时经 `mshta` 无窗拉起内嵌 PowerShell，结合全局键盘钩子与 Telegram Bot 交互接口实现实时键盘记录、截图与远控
* **活跃时间与地区**：2026-11-28 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **伪装安装包与内嵌载荷**：原始样本名 `phpwXqfkj.msi`（OLE 复合文档，`282,624` 字节，magic `0xd0cf11e0a1b11ae1`，无数字签名）；MSI `ProductName` 为 `PDFFF - UNREGISTERED - Wrapped using MSI Wrapper from www.exemsi.com 14.51.36247.0`；内嵌被包装脚本 `PDF.bat`（含 Bat-To-Exe 风格混合批处理与 PowerShell 载荷）
  * **包装器与编译痕迹**：`BZ.COMPANYNAME = EXEMSI.COM`、`BZ.WRAPPED_APPID = {6FA797CF-6B76-4B6D-87EE-768F92008720}`、`ProductCode = {986353DE-5569-4753-88F2-A8010A80AE65}`、自定义动作调试路径 `C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions.pdb`
  * **恶意家族与远控通信通道**：`PowerShellStealer-TelegramBot-MSI`（归档标签：`PowerShellStealer`）；内嵌 C2 通道指向 `hxxps://api[.]telegram[.]org/bot$botToken/`（调用 `getMe`、`getUpdates`、`sendMessage`、`editMessageText`、`answerCallbackQuery`、`sendPhoto`）
  * **SHA-256**：`8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PowerShellStealer-TelegramBot-MS_8b2625f7b669_8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PowerShellStealer-TelegramBot-MS_8b2625f7b6696f51.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业 MSI 包装器伪装 PDF 载体并诱导管理员提权

* **行为序列与强迫交互**：
  1. 攻击者使用未注册试用版商业打包工具 `MSI Wrapper` 将恶意批处理脚本 `PDF.bat` 封装为无数字签名的标准安装程序 `phpwXqfkj.msi`，诱导受害者双击运行。
  2. 安装包元数据配置 `BZ.INSTALLMODE=EARLY` 与 `BZ.ELEVATE_EXECUTABLE=administrators`，在安装阶段触发提权检查并引导用户通过 UAC 确认。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包产品标识元数据（核验自实样 OLE 属性字符串）】**
> * `"PDFFF - UNREGISTERED - Wrapped using MSI Wrapper from www.exemsi.com"`（英语，未注册商业包装器生成的产品名称提示：“PDFFF - 未注册 - 使用来自 www.exemsi.com 的 MSI Wrapper 封装”）

#### 阶段 2：CustomAction 释放 `PDF.bat` 并隐藏自举 PowerShell

* **行为序列与强迫交互**：
  1. `MsiCustomActions.dll` 从内嵌 `files.cab` 释放 `PDF.bat` 并执行。
  2. `PDF.bat` 头部采用批处理/PowerShell 混合多义体结构，先经 `mshta` 隐藏窗口自我拉起，随后调用无配置文件与策略绕过参数的 PowerShell 读取自身文本并在内存求值执行。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的交互式诱骗对话（内嵌脚本仅含面向操作者的 Telegram 连通性报错提示 `"Setup Error"`）。

#### 阶段 3：全局键盘监听与 Telegram Bot 交互式控制收割

* **行为序列与强迫交互**：
  1. 载荷通过内联 C# 编译注册全局低级键盘钩子，并借助前景窗口与 UI 自动化接口持续采集用户输入按键、当前窗口标题及浏览器访问上下文。
  2. 脚本启动后台作业轮询 Telegram Bot API（`getUpdates` / `answerCallbackQuery`），向攻击者展示带内联按钮（截图、设备状态、停止控制）的控制面板，按指令回传实时按键日志与桌面截图（`sendPhoto`）；全样本不含浏览器伪造密码框界面。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **未注册商业包装器与多义体入口元数据（核验自本地实样 `8b2625f7...msi`）**：

```text
ProductName: PDFFF - UNREGISTERED - Wrapped using MSI Wrapper from www.exemsi.com 14.51.36247.0
BZ.BASENAME: PDF.bat
BZ.ELEVATE_EXECUTABLE: administrators
BZ.INSTALLMODE: EARLY
Embedded PDB: C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions.pdb
C2 Endpoint Pattern: hxxps://api[.]telegram[.]org/bot$botToken/(getMe|getUpdates|sendMessage|editMessageText|answerCallbackQuery|sendPhoto)
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Defense Evasion / Command and Control）**：借助合法商业 MSI 封装壳将高风险批处理与 PowerShell 载荷隐藏于安装柜（`files.cab`）内以绕过早期静态网关，并将远程控制通道寄生于合法 Telegram Bot API，规避传统自建 C2 域名信誉拦截。
  * **防御缓解措施**：重点排查无数字签名且 `ProductName` 含 `UNREGISTERED - Wrapped using MSI Wrapper` 的外部 `.msi` 安装包；终端与网络侧应对 `msiexec.exe` / `mshta.exe` 派生 `powershell.exe` 加载全局键盘钩子及非 Telegram 客户端高频访问 `api.telegram.org/bot*` 接口实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PowerShellStealer-TelegramBot-MS_8b2625f7b6696f51.msi` 静态字节核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87/](https://bazaar.abuse.ch/sample/8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87/)
  * **SHA-256**：`8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PowerShellStealer-TelegramBot-MS_8b2625f7b669_8b2625f7b6696f51b1c7d23e71203f9dcec488f898b89c3dbae5bc96655c8a87.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PowerShellStealer-TelegramBot-MS_8b2625f7b6696f51.msi`
