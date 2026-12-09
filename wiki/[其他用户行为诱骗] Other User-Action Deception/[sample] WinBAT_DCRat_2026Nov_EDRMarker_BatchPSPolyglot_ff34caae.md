# [sample] DCRat Batch/PowerShell 多态自复制隐身投递样本（edr_marker(1).bat · ff34caae）

* **攻击类型**：Windows 脚本投递与混淆加载 · Batch/PowerShell 双语法多态自复制（Polyglot）及隐藏窗口内存动态解码
* **活跃时间与地区**：2026-11-20（MalwareBazaar 归档首次捕获时间） · 具体波及地区、受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：原始归档文件名 `edr_marker(1).bat`（2,525,895 字节，13 行） · 情报归属家族 `DCRat-Polyglot`（同源生成器骨架亦见于 2026-11-29 `AsyncRAT` 样本 `9848945839Refunds.bat` / `dba0606b`） · 控制台伪装标题 `System Update` · 落盘暂存路径 `C:\Temp\update.ps1` · 内嵌约 2.52 MB 双层 Base64 载荷（无明文 C2 URL） · 样本 SHA-256：`ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1`（归档 ZIP SHA-256：`64a35555180a96d9d348b3e52f316fb0a04c07b78b47a1744c48a08f55be770f`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DCRat-Polyglot_ff34caae4b69_ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DCRat-Polyglot_ff34caae4b69226b.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本载体伪装与批处理触发

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始投递文件名为 `edr_marker(1).bat`（约 2.53 MB），依托常规 Windows 批处理双击执行链触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外层投递话术。

#### 阶段 2：控制台标题伪装与自复制落盘暂存

* **行为序列与强迫交互**：
  1. 批处理头以 `<# :` 与 `@echo off` 构造双语法注释头，关闭命令行回显并将控制台标题改为 `System Update` 以降低用户警觉。
  2. 脚本随即检测并创建 `C:\Temp` 目录，将自身完整路径（`%~f0`）静默覆盖复制为 `C:\Temp\update.ps1`，并屏蔽标准输出与错误输出（`2>nul 1>nul`）。
* **真实诱骗原话 / 界面文案**：

> **【控制台窗口标题伪装（提取自本地样本第 3 行）】**
> * `"System Update"`（系统更新）

#### 阶段 3：单字符环境变量拆字混淆与隐藏 PowerShell 拉起

* **行为序列与强迫交互**：
  1. 批处理头通过多组随机命名环境变量的单字母赋值（如 `sEt FWFBZHXFNXZYKWRDHQCANE=e&&`）及插入符/引号拼接命令行。
  2. 拼接后的指令调用无配置文件、隐藏窗口且绕过执行策略的 PowerShell 进程执行 `C:\Temp\update.ps1`，批处理部分随即通过 `exit /b` 退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：双层 Base64 解码与内存动态加载边界

* **行为序列与强迫交互**：
  1. 当 PowerShell 解释器接管 `C:\Temp\update.ps1` 时，自动跳过开头的 `<# : ... #>` 块注释，直接读取文件尾部约 2.52 MB 的 `$rk5i` 字符串。
  2. 脚本对 `$rk5i` 连续执行两轮 Base64 解码与 UTF-8 还原，并通过内存脚本块（`[ScriptBlock]::Create(...).Invoke()`）直接运行，未出现 `iex` 字面量。
  3. 静态边界说明：本地实样外层未包含登录框、密码输入框或明文 C2 URL，内层约 2.52 MB 载荷未在静态阶段解密，`DCRat` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Batch / PowerShell 双语法多态自复制骨架（提取自本地实样 `ff34caae...bat`）**：
  * 头部采用 `<# :`（PowerShell 多行注释起始，而 `cmd.exe` 忽略该报错行后继续执行 `@echo off`），实现同一文件跨双解释器复用；尾段使用约 2.52 MB 双层 Base64 编码体（以下仅展示脱敏结构框架，非可运行载荷）：
```text
<# :
@echo off
title System Update
if not exist "C:\Temp" mkdir "C:\Temp"
Copy /y "%~f0" "C:\Temp\update.ps1" 2>nul 1>nul
sEt FWFBZHXFNXZYKWRDHQCANE=e&& ... (随机变量单字符拆字拼接隐藏窗口 PowerShell 调用)
exit /b
#>
$rk5i='<约 2.52 MB 双层 Base64 载荷省略>'
[ScriptBlock]::Create([Text.Encoding]::UTF8.GetString([Convert]::FromBase64String(...))).Invoke()
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `DCRat-Polyglot` · 原始归档名 `edr_marker(1).bat` · 首次捕获 `2026-11-20`
  * **SHA-256**：`ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1`（加密归档包 SHA-256：`64a35555180a96d9d348b3e52f316fb0a04c07b78b47a1744c48a08f55be770f`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DCRat-Polyglot_ff34caae4b69_ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DCRat-Polyglot_ff34caae4b69226b.bat`
  * **本地历史归档路径**：[ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff34caae4b69226b/ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat)
