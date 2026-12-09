# [sample] HTA_TurkishRFQPolyglot_ce28f64b（土耳其 B2B 询价单主题 HTA 复合载入器：恒等算术屏外隐身、多态 `EXIt /B` 分隔与单字节异或加密 C# `CreateProcessW` 内存加载剖析）

* **攻击类型**：其他用户行为诱骗（Windows HTA 商贸询价邮件诱饵与多阶段无界面复合加载器） · 借助土耳其企业商贸询价文件名实施社工投递，触发 `mshta.exe` 后立即通过恒等算术缩窗与 Win32 API 消除窗口可见性，随后经 `fromCharCode` 动态 `eval` 驱动 PowerShell 绕过安全防护检测并读取文件尾部 `EXIt /B` 后的单字节异或加密 C# 载荷，调用 `kernel32.dll` `CreateProcessW` 注入执行二阶段恶意体
* **活跃时间与地区**：2026-12-04 首次在野捕获（MalwareBazaar 平台入库） · 面向土耳其 B2B 制造业/外贸企业邮箱用户（投递文件名包含土耳其语询价抬头与特定机械贸易公司名称） · 样本文件大小 `500,723` 字节（头部 `26,694` 字节明文 HTML/JScript + 尾部 `474,029` 字节单字节异或加密载荷）；原归档档案未披露具体受害机构数量与经济损失金额
* **涉事软件与样本**：
  * **伪装投递载体**：原始投递文件名记录为 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`（土耳其语“询价请求 — Özkardeşler 机械贸易股份公司 04-12-2026”）；文件内部 `<Title>` 为随机字符串 `HcpXyl`
  * **恶意家族与平台**：`HTA-OffscreenPolyglot` / Windows HTA（HTML/JScript + Batch `EXIt /B` 分隔 + 单字节 `0x9c` 异或加密 C#/.NET 原生注入加载器）
  * **内置过渡与内存组件**：远程加载兼容分支指定临时副本 `%TEMP%\xvbYDEomQj.hta`；尾部解密后 C# 类名为 `LZAsQPsDRjBg`，调用 `kernel32.dll`（`CreateProcessW`、`VirtualAlloc`、`WriteProcessMemory`）、`ntdll.dll` 与 `user32.dll`（`FindWindowW`、`GetWindowLong`、`SetWindowLong`、`ShowWindow`）
  * **网络与环境特征**：若 `document.location.href` 为 HTTP/HTTPS 远程打开则调用 `MSXML2.ServerXMLHTTP.6.0` 回拉自身至 `%TEMP%`；无硬编码外联钓鱼页面 UI
  * **SHA-256**：`ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-OffscreenPolyglot_ce28f64ba424_ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-OffscreenPolyglot_ce28f64ba424d653.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：土耳其 B2B 商贸询价文件社工投递与多层级窗体隐身

* **行为序列与强迫交互**：
  1. 攻击者以土耳其机械贸易公司往来询价单为名义向目标企业投递伪装文件 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`（`500,723` 字节），利用外贸人员处理日常报价附件的业务习惯诱导其双击打开。
  2. 当系统调用 `mshta.exe` 解析该文件时，`<hTa:APplICAtiOn>` 属性立即关闭边框、标题栏、滚动条及任务栏图标（`CaptIoN="nO" bOrder="nOne" ScROlL="no" showiNtaSKbar="nO"`），同时 CSS 样式设置 `html,body{display:none}`。
  3. 紧接着首段 JScript 以恒等算术表达式计算并执行 `window.resizeTo((4408-4408), (-1589+1589))`（即 `0×0`）和 `window.moveTo((-26593-5407), (-39106+7106))`（即 `(-32000, -32000)`），随后第二段 `fromCharCode` 动态 `eval` 脚本进一步调用 PowerShell 编译 Win32 P/Invoke（`user32.dll` 的 `FindWindowW` / `GetWindowLong` / `SetWindowLong` / `ShowWindow`），为当前标题为 `HcpXyl` 的 `mshta.exe` 窗口叠加 `WS_EX_TOOLWINDOW` 属性并移除 `WS_EX_APPWINDOW` 后隐藏窗体，确保桌面与任务切换栏均无任何异常窗口残留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原始投递记录显示该样本借由土耳其文商贸询价单文件名 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`（意为“询价单 — Özkardeşler 机械贸易公司 04-12-2026”）实施社工投递诱骗；本地样本文件内部通过 `display:none` 与移出屏幕隐藏自身，仅在 `<Title>` 中保留随机标识符 `"HcpXyl"`，无内置可读商业正文。

#### 阶段 2：十进制 `fromCharCode` 解码与环境变量隐蔽拉起 PowerShell

* **行为序列与强迫交互**：
  1. 页面 `<bOdy onload="tzsnRtwS()">` 触发第三段混淆脚本，利用拼接调用 `String["fromCh"+"arCode"]` 对长达 `21,550` 字节的 3 位十进制数字串按每 3 位切分还原为完整 JScript 并经 `eval()` 执行。
  2. 脚本首先检查 `document.location.href`：若从 HTTP/HTTPS 路径直接打开，则实例化 `MSXML2.ServerXMLHTTP.6.0` 将自身同步拉取落盘为 `%TEMP%\xvbYDEomQj.hta` 以便本地读取尾部载荷。
  3. 随后脚本拼接 `%SystemRoot%` 定位适配当前架构的 `powershell.exe`（依次检查 `SysWOW64` 与 `Sysnative` / `System32`），并将 PowerShell 执行脚本写入当前进程环境变量 `uruZAK`（通过 `WScript.Shell.Environment("Process")`），最终以命令行 `-NoProfile -NonInteractive -Command "[scriptblock]::Create($env:uruZAK).Invoke()"` 无窗口拉起 PowerShell，同时在 `mshta.exe` 侧调用 `window.close()` 提前退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程无用户交互界面，脚本依赖环境变量传参规避完整命令行静态审计）。

#### 阶段 3：控制台隐身、防病毒排除配置与自定位读取 `EXIt /B` 尾部载荷

* **行为序列与强迫交互**：
  1. PowerShell 通过 `[scriptblock]::Create($env:uruZAK)` 在内存中启动后，首先解码内置十进制字符数组并调用 `Add-Type` 加载 `kernel32.dll`（`GetConsoleWindow`、`FreeConsole`）与 `user32.dll`（`GetWindowLong`、`SetWindowLong`、`ShowWindow`）隐藏自身控制台窗口。
  2. 脚本在执行路径中嵌入针对 Windows Defender 的 `Set-MpPreference -ExclusionPath` 配置逻辑以尝试将载荷释放或运行路径加入排除列表，降低动态行为拦截概率。
  3. 随后 PowerShell 打开 HTA 载体文件自身，扫描并定位位于 `</hTMl>` 结束标签之后的批处理截断标记 `EXIt /B`（偏移 `26,685` 字节），读取其后紧跟的 `474,029` 字节二进制数据块（文件尾部区域因高密度高字节值在 UTF-8 文本视图下呈现大量东亚汉字与控制字符混杂形态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：单字节 `0x9c` 异或解密 C# 原生注入器并拉起 `CreateProcessW` 载荷

* **行为序列与强迫交互**：
  1. PowerShell 解析 `EXIt /B` 后数据区首部结构（前 4 字节为 `9c 4b 6c 00`），提取单字节异或密钥 `0x9c` 对尾部编码区进行按字节异或解密（`-bXOr`），在内存中还原出明文 C# 源代码及二阶段二进制负载。
  2. 解密得到的 C# 编译单元（公共类 `LZAsQPsDRjBg`）通过 P/Invoke 导入 `kernel32.dll`（`CreateProcessW`、`VirtualAlloc`、`WriteProcessMemory`）、`ntdll.dll` 与 `user32.dll`，经 PowerShell 内存编译执行后以创建挂起进程及跨进程内存写入方式在目标主机上隐蔽拉起最终二阶段恶意负载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **混写标签大小写与恒等算术屏外隐身**：
  * 头部采用 `<htmL Id="qKXbHp">`、`<hTa:APplICAtiOn ...>` 等大小写混写规避简单大小写敏感规则，并以恒等算术表达式替代直接字面量 `0, 0` 与 `-32000, -32000`：
```html
<htmL Id="qKXbHp">
<HeAD ID="baKpAr">
<Title>HcpXyl</TItLe>
<hTa:APplICAtiOn Id="gzeP" CaptIoN="nO" bOrder="nOne" ScROlL="no" showiNtaSKbar="nO" />
<SCrIpT iD="FoOuCl" LANGUAGE="JsCripT">
var yFSxsp = window.resizeTo((4408-4408), (-1589+1589));
var KOVzgn = window.moveTo((-26593-5407), (-39106+7106));</sCrIPT>
<styLE id="YtOUop">html,body{display:none}</styLE>
```
* **三位十进制 `fromCharCode` 动态 `eval` 与环境变量传参**：
  * 两段核心 JScript 均以拼接 `String["fromCha"+"rCode"]` 将三位一组的 ASCII 编码串还原执行，并通过进程环境变量 `uruZAK` 传递内存 ScriptBlock，隐藏原始 PowerShell 逻辑：
```javascript
var rRrIVyYY=String["fromCha"+"rCode"];
var otOjvqfd="118097114032099073078..."; // 4,638 字节区：调用 user32.dll FindWindowW/SetWindowLong/ShowWindow 隐藏 mshta 窗体
...
EmdQCJJb.Item("uruZAK") = "..."; // 7,111 字节解压逻辑：读取 EXIt /B 后方 XOR 载荷
HvTFdlJG.Run("\"" + FZXkNKCr + "\" -NoProfile -NonInteractive -Command \"[scriptblock]::Create($env:uruZAK).Invoke()\"", 0, false);
window.close();
```
* **尾部 `EXIt /B` 截断结构与 `0x9c` 异或解密实证**：
  * 实测在偏移 `26,676` 字节 `</hTMl>` 标签后紧跟批处理截断符 `\r\nEXIt /B\r\n`（偏移 `26,685` 字节），其后 `474,029` 字节以 `9c 4b 6c 00` 起始；用首字节 `0x9c` 对 `[4:]` 异或解密即可直接还原 C# 源码头部（类名 `LZAsQPsDRjBg`）及 `CreateProcessW`、`VirtualAlloc`、`WriteProcessMemory` 等高危 API 声明：
```csharp
// 偏移 0x6846 起经单字节 0x9c 异或解密还原的 C# 注入器头部实证：
using System;
using System.Runtime.InteropServices;
public class LZAsQPsDRjBg {
  [DllImport("kernel32.dll", SetLastError=true, CharSet=CharSet.Unicode)]
  static extern bool CreateProcessW(string app, string cmd, IntPtr pa, IntPtr ta, bool inherit, uint flags, IntPtr env, IntPtr dir, ref SI si, out PI pi);
  // 后续包含 VirtualAlloc / WriteProcessMemory / ntdll.dll / user32.dll 调用与加密二进制载荷
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘 HTA 实样字节解混淆与异或还原静态分析整理）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`（首次捕获日期 `2026-12-04`，原档记录投递文件名 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`）
  * **SHA-256**：`ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HTA-OffscreenPolyglot_ce28f64ba424_ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HTA-OffscreenPolyglot_ce28f64ba424d653.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ce28f64ba424d653\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip`（归档解压密码 `infected`）
