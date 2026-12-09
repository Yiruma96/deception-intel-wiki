# [sample] Windows 2026-12 HijackLoader（script.ps1 延时休眠与无窗 ProcessStartInfo 加载器实样 · 714dfa73）

* **攻击类型**：其他用户行为诱骗 · PowerShell 自解包下载、延时沙箱规避与计划任务执行（Execution / Persistence / Defense Evasion）
* **活跃时间与地区**：2026-12-06 首次捕获（MalwareBazaar 归档，标签 `HIjackLoader, Loader, ps1, SnappyClient`） · 面向 Windows 桌面终端；具体受害地区、感染数量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **载体脚本与体积**：原始交付文件名 `script.ps1`（明文 ASCII PowerShell，体积 `2,149` 字节，文件头魔数 `0x24663d22` 即 `$f="`；无数字签名）
  * **归档家族与标签**：`HijackLoader-PS1`（MalwareBazaar 标签：`HIjackLoader, Loader, ps1, SnappyClient`；注：原历史索引曾误挂至无关 APT 事件页，实样与该事件无直接关联）
  * **网络与落盘指标（已去活）**：二阶段压缩包地址 `hxxps://seitinloelinsa[.]com/setup[.]zip`；临时脚本 `%TEMP%\<Ticks>.ps1`、临时压缩包 `%TEMP%\<Ticks>.zip`；释放目录 `%USERPROFILE%\uwavfrvqus\`、载荷可执行名 `Grape.exe`、计划任务名 `taskkxqiui`
  * **SHA-256**：`714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402`（本地加密归档 ZIP SHA-256：`a3b0616ddfa6cf22a50e913c1de590d21d499038f9a617ee9fa591e384314f6a`，体积 `1,641` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HijackLoader-PS1_714dfa736549_714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HijackLoader-PS1_714dfa736549c813.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本投递落地与临时二阶段解码

* **行为序列与强迫交互**：
  1. 攻击者经社工投递通道促使终端触发执行 `2,149` 字节的 `script.ps1`（原档案提示可能来自钓鱼投递或脚本诱导，但实样字节内部不含面向用户的网页点击文案、对话框或密码输入 UI）。
  2. 外层脚本将内嵌 Base64 文本解码写入 `%TEMP%\$([DateTime]::Now.Ticks).ps1`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（实样内部仅含无交互静默执行逻辑）。

#### 阶段 2：`ProcessStartInfo` 无窗派生与 20 秒休眠对抗

* **行为序列与强迫交互**：
  1. 外层脚本实例化 `.NET Diagnostics.ProcessStartInfo`，将 `UseShellExecute` 设为 `$false`、将 `CreateNoWindow` 设为 `$true`，并以 `-nop -w hidden -ep bypass -f` 参数无闪烁拉起隐藏子 `powershell.exe` 进程。
  2. 进入二阶段脚本后，先关闭进度提示并强制启用 `Tls12` 安全协议，随后执行 `Start-Sleep -Seconds 20` 延时休眠，以绕过短超时动态沙箱的行为观测窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉取 `setup.zip` 解压执行与计划任务驻留

* **行为序列与强迫交互**：
  1. 延时结束后，脚本通过 `Net.WebClient.DownloadFile` 从 `hxxps://seitinloelinsa[.]com/setup[.]zip` 拉取压缩包至 `%TEMP%\<Ticks>.zip`，清空并重建 `%USERPROFILE%\uwavfrvqus\` 目录后调用 `ZipFile::ExtractToDirectory` 解压并删除原 `.zip`。
  2. 脚本定位目录内的 `Grape.exe`，尝试注册并立即启动交互式登录类型的计划任务 `taskkxqiui`（启用电池运行选项）；若 5 秒后未检测到 `Grape` 进程或注册异常，则回退调用 `Start-Process` 直接运行 `Grape.exe`。
  3. 静态分析边界说明：下游 `setup.zip` 与 `Grape.exe` 未随本单包归档，其作为 `HijackLoader`（IDAT Loader）模块加载及后续远控/窃密能力系依据 MalwareBazaar 情报归属。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自解包结构与关键对抗锚点（提取自本地实样 `714dfa73...ps1`，非可执行摘要）**：

```text
Outer Script  : Base64 解码写入 %TEMP%\<Ticks>.ps1 -> ProcessStartInfo(UseShellExecute=$false, CreateNoWindow=$true)
Launch Flags  : powershell.exe -nop -w hidden -ep bypass -f <temp.ps1>
Inner Guard   : SecurityProtocol = Tls12 -> Start-Sleep -Seconds 20
Remote Fetch  : hxxps://seitinloelinsa[.]com/setup[.]zip -> ExtractToDirectory(%USERPROFILE%\uwavfrvqus\)
Task / Launch : ScheduledTask "taskkxqiui" (Interactive, AllowStartIfOnBatteries) -> %USERPROFILE%\uwavfrvqus\Grape.exe
```

* **对抗架构与防御缓解**：
  * **架构原理（Execution / Persistence / Defense Evasion）**：通过外层 `ProcessStartInfo` 隐藏控制台窗口消除视觉异常，结合内层 20 秒休眠规避短周期沙箱，并利用交互式计划任务实现载荷激活与容错回退启动。
  * **防御缓解措施**：限制终端未签名 `.ps1` 的直接执行；重点监测 `powershell.exe` 通过 `ProcessStartInfo(CreateNoWindow=$true)` 派生隐藏子解释器、伴随 `Start-Sleep` 后向用户目录解压可执行程序并注册非常规计划任务的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `HijackLoader-PS1_714dfa736549c813.ps1` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402/](https://bazaar.abuse.ch/sample/714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402/)
  * **完整 SHA-256**：`714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402`（`2,149` 字节；加密归档 ZIP SHA-256：`a3b0616ddfa6cf22a50e913c1de590d21d499038f9a617ee9fa591e384314f6a`，体积 `1,641` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/HijackLoader-PS1_714dfa736549_714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/HijackLoader-PS1_714dfa736549c813.ps1`
