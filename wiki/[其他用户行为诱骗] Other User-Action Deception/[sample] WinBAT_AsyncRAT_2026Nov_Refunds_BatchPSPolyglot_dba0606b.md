# [sample] AsyncRAT 财务退款主题 Batch/PowerShell 双语法多态自复制与 AutoIt 进程注入样本（9848945839Refunds.bat · dba0606b）

* **攻击类型**：其他用户行为诱骗（Windows 批处理/PowerShell 双语法多态自复制与多级释放注入加载器） · 结合 UTF-8 BOM 与 `<# : @echo off` 构造双解释器兼容脚本，伪装 `System Update` 控制台标题，自复制至 `C:\Temp\update.ps1` 并以单字符变量拆字混淆启动隐藏 PowerShell，经双层 Base64 释放 AutoIt 解释器与加密载荷，注册 `Run` 键值并向 `iexpress.exe` 注入执行
* **活跃时间与地区**：2026-11-29 首次捕获（MalwareBazaar_Live_2026，原始关联文件名 `9848945839Refunds.bat`） · 目标国家/地区、受害规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本载体与体积**：原始关联交付名 `9848945839Refunds.bat`（实测 `2,559,882` 字节、`13` 行；加密归档 ZIP SHA-256：`05866e256b70cce33ca3a634b121721107c56b188fa43b68205d5df7cd52b631`）
  * **恶意家族与同源特征**：情报归属 `AsyncRAT`（与 2026-11-20 `DCRat-Polyglot` 样本 `ff34caae` 共用相同批处理/PowerShell 双语法头部及变量拆字混淆模板）
  * **控制台伪装与落地组件路径**：控制台窗口标题 `System Update`；自复制脚本路径 `C:\Temp\update.ps1`；内嵌 PowerShell 解码释放目录 `%APPDATA%\SetupFiles\` 下三文件 `vijewyufveonabghulluonouceyasi.exe`（`980,064` 字节 AutoIt3 解释器可执行文件）、`wwmaw`（`3,371` 字节 AutoIt3 脚本）、`Ennnn`（`94,283` 字节异或加密负载）；被注入系统宿主进程 `C:\Windows\Syswow64\iexpress.exe`；自启动注册表项 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` 键值 `kdnfjdkl`
  * **SHA-256**：`dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_dba0606bc7d4_dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_dba0606bc7d44cdd.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：财务退款主题批处理附件投递与双语法首部兼容

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始交付文件名为 `9848945839Refunds.bat`（约 `2.56 MB`），以编号化财务退款单据命名诱导用户在 Windows 桌面环境双击运行。
  2. 文件开头以 UTF-8 BOM（`ef bb bf`）紧跟 `<# :` 与 `@echo off`：当 `cmd.exe` 解析运行 `.bat` 时忽略首行注释符号报错并继续执行批处理指令；当同一文件后续被复制为 `.ps1` 并交由 PowerShell 解析时，`<# : ... #>` 恰好构成合法多行块注释从而跳过全部批处理头部指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原始归档记录该样本以财务退款主题文件名 `9848945839Refunds.bat` 诱导收件人双击打开；本地脚本不含网页登录框或权限授予提示界面。

#### 阶段 2：控制台标题伪装、自复制暂存与拆字启动隐藏 PowerShell

* **行为序列与强迫交互**：
  1. 批处理逻辑首先执行 `title System Update` 将闪现的控制台窗口标题篡改为“系统更新”以降低受害者警觉，随即检查并创建 `C:\Temp` 目录，将自身完整路径（`%~f0`）静默覆盖复制为 `C:\Temp\update.ps1`。
  2. 脚本紧接连续定义 `sEt FWFBZHXFNXZYKWRDHQCANE=e&&` 等随机变量名赋值单字符（`e`、`n`、`d`、`P`），结合插入符 `^` 与双引号拆字拼接出隐藏窗口（`-Win hiddeN`）且绕过执行策略（`-ep BypasS`）的 PowerShell 启动指令，直接执行 `C:\Temp\update.ps1` 后经 `exit /b` 结束批处理。
* **真实诱骗原话 / 界面文案**：

> **【控制台窗口标题伪装（提取自本地实样第 3 行）】**
> * `"System Update"`（英语：“系统更新”）

#### 阶段 3：双层 Base64 内存解包与 `%APPDATA%\SetupFiles` 三组件释放及持久化

* **行为序列与强迫交互**：
  1. PowerShell 跳过头部注释后读取第 12 行长达 `2,559,024` 字符的 `$rk5i` 变量，连续执行两轮 Base64 解码与 UTF-8 字符串还原，得到 `1,439,444` 字节的二阶段 PowerShell 释放器并以 `[ScriptBlock]::Create(...).Invoke()` 在内存中运行。
  2. 二阶段脚本在 `%APPDATA%\SetupFiles` 目录依次解码写入三份文件：对 `$WHAUqdd2b` 执行 Base64 解码与算术等效 `0x3D` 单字节异或还原出 `Ennnn`（`94,283` 字节）；对 `$xkKnE6Nw3vPM` 执行 Base64 解码与 `0x02` 异或还原出合法 AutoIt3 解释器可执行文件 `vijewyufveonabghulluonouceyasi.exe`（`980,064` 字节）；对 `$HGsauhFile` 执行 Base64 解码与 `0x02` 异或还原出注入控制脚本 `wwmaw`（`3,371` 字节）。
  3. 随后调用 `reg.exe add` 向当前用户自启动键 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` 写入名为 `kdnfjdkl` 的 `REG_SZ` 键值（命令行传入 `vijewyufveonabghulluonouceyasi.exe` 路径与 `wwmaw` 参数），并立即通过 `Start-Process` 触发运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：AutoIt 内存解密 `Ennnn` 并向 `iexpress.exe` 跨进程注入（含静态边界）

* **行为序列与强迫交互**：
  1. 无托盘图标运行的 AutoIt3 脚本 `wwmaw`（`#NoTrayIcon`）通过十进制 ASCII 编码函数 `_DecodeDecimal` 还原出 `kernel32.dll` 及标准进程注入 API 名称，随后读取同目录下的 `Ennnn` 文件，对全部分片字节逐字节与常量 `236`（`0xEC`）异或解密为内存执行载荷。
  2. 脚本随即以隐藏窗口方式（`@SW_HIDE`）拉起系统自带程序 `C:\Windows\Syswow64\iexpress.exe` 作为傀儡宿主进程，经跨进程内存分配、写入与远程线程创建触发最终恶意载荷驻留。
  3. 静态分析边界说明：本地静态逆向已完整还原批处理双语法头、双层 Base64 PowerShell 释放器、注册表持久化及 AutoIt 进程注入控制流；外层与中层脚本内均未见硬编码明文 C2 域名或 TryCloudflare 隧道字符串，`AsyncRAT` 家族归属与 `9848945839Refunds.bat` 原始文件名依据原样本归档及 MalwareBazaar 情报元数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-8 BOM 批处理/PowerShell 双语法多态头与拆字启动**：
  * 首行 `<# :` 与第 9 行 `#>` 包裹批处理指令实现单文件跨解释器复用，第 6–7 行通过随机名环境变量单字母拆分隐藏关键字 `cmd.exe`、`powershell.exe`、`hidden` 与 `Bypass`（以下仅展示脱敏结构框架）：
```text
<# :
@echo off
title System Update
if not exist "C:\Temp" mkdir "C:\Temp"
Copy /y "%~f0" "C:\Temp\update.ps1" 2>nul 1>nul
sEt FWFBZHXFNXZYKWRDHQCANE=e&& ... (单字符变量拼接隐藏窗口 PowerShell 执行 C:\Temp\update.ps1)
exit /b
#>
$rk5i='<2,559,024 字符双层 Base64 载荷省略>'
[ScriptBlock]::Create([Text.Encoding]::UTF8.GetString([Convert]::FromBase64String([Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($rk5i))))).Invoke()
```
* **内层 PowerShell 算术等价异或与 `Run` 键持久化结构**：
  * 对 `$WHAUqdd2b` 采用等价于 `byte ^ 0x3D` 的算术表达式 `(b + 0x3D) - 2 * (b & 0x3D)` 规避常规 `-bxor` 关键字检测，并将 `AutoIt3.exe` 与脚本路径成对写入 `HKCU` 自启动项：
```powershell
# 静态解码 $rk5i 后提取的释放与持久化结构摘要（大段 Base64 载荷已省略）
$TargetFolder = Join-Path ([Environment]::GetFolderPath('ApplicationData')) 'SetupFiles'
# 1) ($base64Bytes[$i] + 0x3D) - 2 * ($base64Bytes[$i] -band 0x3D) -> %APPDATA%\SetupFiles\Ennnn
# 2) $base64Bytes[$i] -bxor 2 -> %APPDATA%\SetupFiles\vijewyufveonabghulluonouceyasi.exe (AutoIt3 PE)
# 3) $base64Bytes[$i] -bxor 2 -> %APPDATA%\SetupFiles\wwmaw (AutoIt3 脚本)
reg.exe add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "kdnfjdkl" /t REG_SZ /d $CmdLine /f
Start-Process $File2OutputPath -ArgumentList $File3OutputPath
```
* **AutoIt3 脚本十进制 API 拼接与异或注入宿主特征**：
  * 脚本 `wwmaw` 使用空格分隔十进制字符串拼接 `kernel32.dll`、`OpenProcess`、`VirtualAllocEx`、`WriteProcessMemory`、`CreateRemoteThread`，以 `BitXOR(..., 236)` 解密 `Ennnn` 并靶向隐藏启动的 `C:\Windows\Syswow64\iexpress.exe` 完成跨进程执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘 `.bat` 实样多层静态解码分析整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `AsyncRAT` · 原档案关联文件名 `9848945839Refunds.bat`（首次捕获 `2026-11-29`）
  * **SHA-256**：`dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f`（加密归档 ZIP SHA-256：`05866e256b70cce33ca3a634b121721107c56b188fa43b68205d5df7cd52b631`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT_dba0606bc7d4_dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT_dba0606bc7d44cdd.bat`
  * **本地历史归档路径**：[dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dba0606bc7d44cdd/dba0606bc7d44cdd1cedfc73d43977c0a6bf789627a496bf1404e33e9cb9749f.bat)
