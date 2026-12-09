# [sample] HTA_WealthOffscreenCSharp_c19ea9b6（财务主题同源构建器 HTA 复合载入器 `wealth.hta`：屏外隐身、`ExiT /b` 分隔与单字节 `0xa2` 异或加密 C# `CreateProcessW` 载荷剖析）

* **攻击类型**：其他用户行为诱骗（Windows HTA 财务文档主题投递与多阶段无界面复合加载器） · 与 `ce28f64b` 源自同一商业化构建模板，通过财务文档文件名诱骗触发 `mshta.exe` 后立即将窗口清零并移至屏外、隐藏窗体与控制台，随后经三位十进制 `fromCharCode` 动态解码与环境变量拉起 PowerShell，自 `ExiT /b` 分隔符后提取经单字节 `0xa2` 异或加密的 C# `kernel32.dll` `CreateProcessW` / `VirtualAllocEx` / `WriteProcessMemory` 内存加载器执行二阶段载荷
* **活跃时间与地区**：2026-12-05 首次在野捕获（MalwareBazaar 平台入库，原档案记录 2026-12-02 至 12-05 连续 4 天在野捕获 5 份同构模板样本，含同期变体 `0770df32caae`） · 未限定单一国家或地区（面向 Windows 桌面端财务及企业办公用户） · 样本文件大小 `463,889` 字节（头部 `22,671` 字节明文 HTML/JScript + 尾部 `441,218` 字节单字节异或加密载荷）；原归档档案未披露具体受害人数与经济损失
* **涉事软件与样本**：
  * **伪装投递载体**：原始投递文件名记录为 `wealth.hta`；文件内部 `<TITlE>` 为随机字符串 `yTJFGJ`
  * **恶意家族与平台**：`HTA-OffscreenPolyglot` / Windows HTA（HTML/JScript + Batch `ExiT /b` 分隔 + 单字节 `0xa2` 异或加密 C#/.NET 原生进程镂空/注入加载器）
  * **内置过渡与内存组件**：远程加载兼容分支指定临时副本 `%TEMP%\KjRqwRwjEr.hta`；尾部解密后 C# 类名为 `FinjMijTfFsk`，导入 `kernel32.dll`（`CreateProcessW`、`GetThreadContext`、`VirtualAllocEx`、`WriteProcessMemory`）、`ntdll.dll` 与 `user32.dll`
  * **网络与环境特征**：若检测到 `document.location.href` 为 HTTP/HTTPS 远程打开则调用 `MSXML2.ServerXMLHTTP.6.0` 下载自身至 `%TEMP%`；无硬编码前端诱骗表单 UI
  * **SHA-256**：`c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-OffscreenPolyglot_c19ea9b64c4c_c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-OffscreenPolyglot_c19ea9b64c4c6040.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：财务文档主题文件名诱饵投递与多层屏外隐身

* **行为序列与强迫交互**：
  1. 攻击者通过邮件或文件下载渠道投递以理财/财务资产为名的 `wealth.hta`（`463,889` 字节），诱导受害者双击查看所谓财富或账务文件。
  2. `mshta.exe` 启动后，`<HTA:APplicATion>` 立即关闭边框、标题栏、滚动条及任务栏图标（`ShowIntasKbAR="nO" scrOlL="NO" BoRDER="NOnE" CapTION="NO"`），并通过 CSS `html,body{display:none}` 隐藏全部 DOM 渲染。
  3. 首段内嵌 JScript 执行恒等算术缩窗与移屏指令：`window.resizeTo((-3534+3534), (2417-2417))`（`0×0`）和 `window.moveTo((-36091+4091), (-33832+1832))`（`(-32000, -32000)`）；第二段经三位十进制解码的脚本进一步调用 PowerShell 编译 `user32.dll` 接口（`FindWindowW` / `GetWindowLong` / `SetWindowLong` / `ShowWindow`），检索标题 `yTJFGJ` 对应的 `mshta.exe` 窗口句柄并强制隐藏。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原始投递记录显示该样本采用财务主题文件名 `wealth.hta` 作为外层投递诱饵；在本地落盘样本内部，页面完全隐藏且无任何可视文本或密码输入框，仅 `<TITlE>` 设有随机占位符 `"yTJFGJ"`。

#### 阶段 2：十进制 `fromCharCode` 解码与环境变量拉起 PowerShell 引导体

* **行为序列与强迫交互**：
  1. `<BOdy OnloaD="KDCEhEoE()">` 事件触发第三段混淆脚本，利用 `String["fromC"+"harCode"]` 与 `String["fromCh"+"arCode"]` 对 `17,533` 字节三位十进制编码串逐位解码并经 `eval()` 运行。
  2. 脚本首先判断页面加载来源：若 `document.location.href` 以 `http://` 或 `https://` 开头，则使用 `MSXML2.ServerXMLHTTP.6.0` 将 HTA 自身写入 `%TEMP%\KjRqwRwjEr.hta`。
  3. 随后脚本经 `Scripting.FileSystemObject` 探测 `%SystemRoot%\SysWOW64\WindowsPowerShell\v1.0\powershell.exe` 或 `Sysnative` / `System32` 路径，将 PowerShell 启动代码写入进程环境变量 `xBzvan`，并通过 `WScript.Shell.Run` 以 `-NoProfile -NonInteractive -Command "[scriptblock]::Create($env:xBzvan).Invoke()"` 无窗口启动 PowerShell，紧接着调用 `window.close()` 关闭自身 HTA 窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（借助环境变量传参和立即自关闭机制掩盖执行轨迹）。

#### 阶段 3：控制台窗口擦除与 `ExiT /b` 尾部二进制区读取

* **行为序列与强迫交互**：
  1. 环境变量引导的 PowerShell 脚本在内存中执行后，先解码内置十进制字符数组并调用 `Add-Type` 导入 `kernel32.dll`（`GetConsoleWindow`、`FreeConsole`）与 `user32.dll`（`GetWindowLong`、`SetWindowLong`、`ShowWindow`），屏蔽并释放当前控制台窗口。
  2. 与同源变体 `ce28f64b` 相比，本样本脚本长度由 `7,111` 字节缩减为 `5,772` 字节，未包含 `Set-MpPreference` 排除指令，而是直接定位自身 HTA 文件中 `</HtmL>` 后方的 `ExiT /b` 截断标记（偏移 `22,662` 字节），读取后续 `441,218` 字节数据块准备解密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`0xa2` 单字节异或解密 C# 原生注入框架并运行二阶段负载

* **行为序列与强迫交互**：
  1. PowerShell 解析 `ExiT /b` 之后的载荷头部字节（`a2 e4 3d 00`），提取单字节异或密钥 `0xa2` 对尾部区域进行 `-BxOr` 异或解密。
  2. 解密后在内存中还原出完整 C# 注入代码（公共类 `FinjMijTfFsk`）及后续加密二进制载荷；该 C# 类声明了 `kernel32.dll` 的 `CreateProcessW`、`GetThreadContext`、`VirtualAllocEx`、`WriteProcessMemory` 以及 `ntdll.dll`、`user32.dll` API，通过经典挂起进程创建与上下文/内存写入（Process Hollowing / Remote Injection）机制在目标系统加载执行最终二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **同源构建器模板特征（与 `ce28f64b` 高度同构）**：
  * 全文件大小 `463,889` 字节，头部标签均采用随机大小写混写（`<hTMl id="EbtvUg">`、`<HTA:APplicATion ...>`），每份构建均随机替换变量名、窗体 Title（`yTJFGJ`）、环境变量名（`AwVteczc`、`yyZDSBQT`、`xBzvan`）、恒等算术参数以及单字节异或密钥：
```html
<hTMl id="EbtvUg">
<Head iD="fVByHv">
<TITlE>yTJFGJ</titLE>
<HTA:APplicATion ShowIntasKbAR="nO" Id="mGhJ" scrOlL="NO" BoRDER="NOnE" CapTION="NO" />
<scrIPt iD="PUODIQ" LangUage="jScript">
var ttKjdc = window.resizeTo((-3534+3534), (2417-2417));
var yMDEKn = window.moveTo((-36091+4091), (-33832+1832));</ScriPt>
<style id="SWCtGu">html,body{display:none}</style>
```
* **三位十进制编码混淆与进程环境变量引导**：
  * Script #1（`4,632` 字节）与 Script #2（`17,533` 字节）均利用 `String["fromC"+"harCode"]` 还原 JScript 后 `eval()`，并通过 `Environment("Process")` 写入 `xBzvan` 执行内存 `[scriptblock]::Create`：
```javascript
DURzoKqf.Item("xBzvan") = "tRy{$D=-JOIn([char[]]@(...));$W=aDd-TyPE ...}";
osEwqGQN.Run("\"" + tDkKXubt + "\" -NoProfile -NonInteractive -Command \"[scriptblock]::Create($env:xBzvan).Invoke()\"", (2291-2291), (7>11));
var cLMLLQ = window.close();
```
* **`ExiT /b` 分隔与 `0xa2` 单字节异或还原的 C# `CreateProcessW` 实证**：
  * 实测在偏移 `22,653` 字节 `</HtmL>` 标签后紧跟 `\r\nExiT /b\r\n`（偏移 `22,662` 字节），随后 `441,218` 字节以 `a2 e4 3d 00` 开头；对 `[4:]` 使用密钥 `0xa2` 逐字节异或，即可完整还原内嵌 C# 类 `FinjMijTfFsk` 及其 `CreateProcessW`、`GetThreadContext`、`VirtualAllocEx`、`WriteProcessMemory` P/Invoke 声明：
```csharp
// 偏移 0x588f 起经单字节 0xa2 异或解密还原的 C# 注入器头部实证：
using System;
using System.Runtime.InteropServices;
public class FinjMijTfFsk {
  [DllImport("kernel32.dll", SetLastError=true, CharSet=CharSet.Unicode)]
  static extern bool CreateProcessW(string app, string cmd, IntPtr pa, IntPtr ta, bool inherit, uint flags, IntPtr env, IntPtr dir, ref SI si, out PI pi);
  [DllImport("kernel32.dll", SetLastError=true)]
  static extern bool GetThreadContext(IntPtr hThread, ...);
  // 后续包含 VirtualAllocEx / WriteProcessMemory / ntdll.dll / user32.dll 调用与加密负载
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘 HTA 实样字节解混淆与 `0xa2` 异或还原静态分析整理）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`（首次捕获日期 `2026-12-05`，原档记录投递文件名 `wealth.hta`）
  * **SHA-256**：`c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-OffscreenPolyglot_c19ea9b64c4c_c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-OffscreenPolyglot_c19ea9b64c4c6040.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19ea9b64c4c6040\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip`（归档解压密码 `infected`）
