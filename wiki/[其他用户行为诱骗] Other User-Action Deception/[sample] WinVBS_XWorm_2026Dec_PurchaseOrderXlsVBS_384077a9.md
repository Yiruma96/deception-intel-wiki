# [sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9（2026-12-05 XWorm 采购单双扩展名伪装两级脚本加载器 `Purchase order and company details_0303_xls.vbs`）

* **攻击类型**：其他用户行为诱骗 · 商贸电子表格后缀视觉伪装、自定义密码表混淆与两级静默脚本投递（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获时间） · 面向英语外贸采购单据业务场景 · 具体感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **样本文件名与形态**：MalwareBazaar 原始交付文件名 `Purchase order and company details_0303_xls.vbs`（通过 `_xls` 后缀模仿电子表格，外层混淆明文 VBScript，体积 `218,947` 字节 / `1,733` 行）
  * **恶意家族与内部伪装**：情报归属家族 `XWorm`；外层含伪正常遥测命名函数（`ValidateRecordIntegrity`、`ParseManifest`、`VerifySignature`）及 `'gy...` 随机字符注释填充；二阶段计划任务回退项伪冒 `"Microsoft Corporation"` 与任务名 `"MicrosoftEdgeUpdateTaskMachine..."`
  * **网络与权限特征**：阶段一与静态解码出的阶段二 VBS 均无明文 C2 URL，亦无密码弹窗或 UAC 提权（计划任务配置显式设 `RunLevel = 0` 标准用户权限）
  * **SHA-256**：外层 `.vbs` 为 `384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d`（归档 ZIP SHA-256：`3f8c85ffec232ed6331e934c6af07003150c160fc0af0089c9212c179a639a8a`）；静态剥离二阶段 `.vbs`（`50,239` 字节）SHA-256 为 `1a542d3426dee386391902a97d28a489252ffc0ee1965c50c72ba70f73372b5a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_384077a90363_384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_384077a90363065c.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：超长采购单文件名 `_xls` 视觉伪装与垃圾代码填充

* **行为序列与强迫交互**：
  1. 攻击者投递文件名长达 52 字符的 `Purchase order and company details_0303_xls.vbs`，借 `_xls` 制造 Excel 采购单表象，将真实 `.vbs` 扩展名推至视觉边缘，诱导外贸或财务人员双击。
  2. 外层脚本体量 `218,947` 字节，大量充斥无意义数学函数、伪遥测变量（`CurrentTarget2082 = "emea-7457"`）及末尾高熵 `'gy...` 注释行以干扰静态特征匹配。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与对话诱导话术（本地样本内部不含用户可见弹窗或密码输入界面）。

#### 阶段 2：自定义字母表与 27 字节异或解出二阶段脚本并暂存启动

* **行为序列与强迫交互**：
  1. 脚本利用 `SharedChannel9174` 对核心 COM 标识与命令参数逐字符异或解密，还原 `Scripting.FileSystemObject`、`WScript.Shell`、`%TEMP%`、`%SystemRoot%\System32\wscript.exe` 及 `//B //nologo`。
  2. 随后将分布于 4 个函数中的 `68,352` 字符块拼接，经由自定义 64 字符替换表（`DefaultField338`）和 27 字节密钥数组（`SlowAlpha2469`）动态运算解码出 `51,263` 字节数据，跳过前 `1,024` 字节填充头得到 `50,239` 字节的二阶段 VBScript。
  3. `TempDriver5219` 将其写入 `%TEMP%\<8~12位随机小写字母>.vbs`，`FirstReader5500` 以无提示模式（`//B //nologo`）启动该临时脚本并传入原始样本完整路径，随后立即删除该临时 `.vbs`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段脚本表查还原与隐藏 PowerShell / 伪造 Edge 计划任务双路触发

* **行为序列与强迫交互**：
  1. 静态解码还原的二阶段 VBS（`1,383` 行）内置以波浪号 `~` 隔断的字符表 `tkV`，在内存重构 `\WindowsPowerShell\v1.0\powershell.exe`、`-WindowStyle Hidden -NoProfile -NonInteractive -ExecutionPolicy Bypass -File` 与 `Schedule.Service`。
  2. 脚本内部采用块加密混淆（`ChannelReceiptMonitor45`）还原出一份临时 `.ps1` 文件并写入 `%TEMP%`，首先尝试通过 `WScript.Shell.Run` 以隐藏窗口调用 `SysWOW64` 下 `powershell.exe` 执行该 `.ps1`。
  3. 若直接拉起失败，则退回连接 `Schedule.Service` COM 对象，在标准用户权限（`RunLevel = 0`，未请求 UAC 提权）下注册伪造微软 Edge 更新任务的临时隐藏计划任务（`MicrosoftEdgeUpdateTaskMachine...`）立即触发运行，并在 `2.5` 秒后清理临时 `.ps1` 与目录。
* **真实诱骗原话 / 界面文案**：

> **【计划任务回退项伪造厂商与任务标识（提取自解码二阶段 VBS 第 985、1016 行）】**
> * Author：`"Microsoft Corporation"`
> * TaskName 前缀：`"MicrosoftEdgeUpdateTaskMachine"`

#### 阶段 4：内层 PowerShell 激活与静态分析边界

* **行为序列与强迫交互**：
  1. 执行触发后由解码落盘的临时 `.ps1` 承担下一阶段载荷展开，并在短时延迟后销毁临时文件以减少磁盘留存。
  2. 静态分析边界说明：外层与二阶段 VBS 均未暴露明文 C2 IP 或域名，内层 `.ps1` 载荷尚依赖复杂状态机及校验逻辑保护，`XWorm` 家族归属基于 MalwareBazaar 样本池标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两级自定义解码与计划任务伪装骨架（脱敏静态摘要）**：
  * 以下仅展示从本地实样 `384077a9...vbs` 提取的非可运行静态结构框架：
```vbscript
' 第一级：自定义 64 字符表 + 27 字节 XOR 解出二阶段 50,239 字节 VBS 并以 //B //nologo 启动后自删
DefaultField338 = "NwCIr39au5dMcbmU" & "AOpE7WKXRGvHBoD!" & "nSeTZxQkY4sV@jgt" & "zq8hP0F6Liyf1J2l"
' SharedChannel9174 XOR 解出: Scripting.FileSystemObject / WScript.Shell / %SystemRoot%\System32\wscript.exe / " //B //nologo "
PendingChunk7470.Run CachedPrinter9351, 0, True
ActiveAccount5031.DeleteFile ActivePreview3533, True

' 第二级（静态剥离还原，SHA-256: 1a542d34...）：波浪号隔断表 tkV + 隐藏 PowerShell / Schedule.Service 双路启动
' tkV 还原: \WindowsPowerShell\v1.0\powershell.exe | -WindowStyle Hidden -NoProfile -NonInteractive -ExecutionPolicy Bypass -File | Schedule.Service
' 回退任务: Author = "Microsoft Corporation", Task = "MicrosoftEdgeUpdateTaskMachine...", RunLevel = 0 (标准用户)
```
  * **防御缓解措施**：阻止 `wscript.exe` 连续在 `%TEMP%` 释放并递归调用临时 `.vbs` / `.ps1`；监控非系统进程通过 `Schedule.Service` COM 接口注册伪造 `"Microsoft Corporation"` / `"MicrosoftEdgeUpdateTaskMachine..."` 短期自毁任务。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d/](https://bazaar.abuse.ch/sample/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d/)（来源池：`MalwareBazaar_Live_2026` · 原始交付名 `Purchase order and company details_0303_xls.vbs` · 归档 ZIP SHA-256：`3f8c85ffec232ed6331e934c6af07003150c160fc0af0089c9212c179a639a8a`）
  * **SHA-256**：`384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_384077a90363_384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_384077a90363065c.vbs`
  * **本地历史归档路径**：[384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/384077a90363065c/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs)
