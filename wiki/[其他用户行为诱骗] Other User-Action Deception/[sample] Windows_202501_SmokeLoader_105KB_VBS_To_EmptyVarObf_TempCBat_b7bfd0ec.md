# [sample] Windows 2025-01 SmokeLoader 空变量割裂混淆 VBS 转批处理加载样本（Loader.vbs · b7bfd0ec）

* **攻击类型**：其他用户行为诱骗（WSH 脚本跨引擎投递与空环境变量割裂混淆加载 · Execution / Defense Evasion）
* **活跃时间与地区**：2025-01-30（MalwareBazaar 归档首次捕获） · 具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `Loader.vbs`（`105,631` 字节，323 行纯文本 VBScript，文件头魔数 `0x0d0a2020`） · 情报归属家族 `SmokeLoader`（MalwareBazaar 标签：`156-253-250-62, Smoke Loader, SmokeLoader, vbs`） · 运行时生成临时批处理文件 `%TEMP%\c.bat` · 远端二阶段脚本地址（已去活）：`hxxps://0x0[.]st/8X5T[.]ps1` · 样本 SHA-256：`b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38`（原始加密归档 ZIP SHA-256：`b1ad89849a6b96ff4e4dd091a798409bb52ec436d4271cca601f4f7421d1bfe9`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SmokeLoader-VBS2BAT_b7bfd0ecc11d_b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SmokeLoader-VBS2BAT_b7bfd0ecc11d4b3a.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通用加载脚本 `Loader.vbs` 投递与诱导运行

* **行为序列与强迫交互**：
  1. 样本以 `Loader.vbs`（`105,631` 字节）形式投递至 Windows 终端，当用户双击打开时由系统默认脚本宿主 `wscript.exe` 解释执行。
  2. 外层脚本为纯可读 VBScript，不直接包含外联 URL 或独立登录界面，降低静态网关初筛识别度。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或消息诱骗话术（脚本正文无 UI 界面或密码输入框）。

#### 阶段 2：动态写出空变量割裂混淆批处理 `%TEMP%\c.bat`

* **行为序列与强迫交互**：
  1. VBS 初始化 `Scripting.FileSystemObject` 获取系统临时目录（`GetSpecialFolder(2)` 即 `%TEMP%`），并在其中动态创建 `c.bat`。
  2. 写入批处理时在关键字的相邻字符间高频插入未定义空环境变量（如 `%jmw%`、`%adi%`、`%mkq%`），将命令与参数拆散，同时构造延迟展开变量别名（如将 `!gnozh!` 拼装为 `set`）对抗静态特征匹配。
  3. 写出完成后立即关闭文件句柄，并通过 `WScript.Shell` 调用 `Run` 同步启动 `%TEMP%\c.bat`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：最小化跨引擎重启与隐藏 PowerShell 拉取远端脚本

* **行为序列与强迫交互**：
  1. `c.bat` 首部借助防护变量 `Xoal` 检测并以最小化窗口（`cmd /min`）重新拉起自身，削弱前台命令行窗口的视觉暴露。
  2. 随后在隐藏窗口模式下调用 PowerShell（`-noprofile -windowStyle Hidden -ep bypass`），动态解码内嵌 Base64 片段以从 `hxxps://0x0[.]st/8X5T[.]ps1` 拉取并执行二阶段脚本，并在脚本后段利用数百个延迟展开分段变量进一步拼装 SysWOW64 PowerShell 调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：投递 `SmokeLoader` 与下游窃密载荷（基于原档案情报关联）

* **行为序列与强迫交互**：
  1. 据 MalwareBazaar 情报归属（`SmokeLoader`），后续阶段完成反分析检测后加载 `SmokeLoader` 主体并分发下游凭据窃密载荷。
  2. 静态分析边界说明：外联地址 `8X5T[.]ps1` 托管于外部匿名文件站点，未内置在本地 `.vbs` 中；后段由海量分段变量拼接的批处理实体未完整展开执行，实样不含自定义密码输入弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **VBS 转高密度空变量割裂批处理结构锚点（提取自本地实样 `b7bfd0ec...vbs`）**：
  * 脚本利用跨引擎桥接与空环境变量插值割裂所有明文命令与 Base64 关键字（以下仅展示脱敏结构锚点）：
```text
Carrier Spec    : Loader.vbs (105,631 bytes, 323 lines, Magic 0x0d0a2020)
Dropper Bridge  : Scripting.FileSystemObject -> CreateTextFile(tempPath & "\c.bat", True)
Char Splitting  : %jmw%@%jmw%e%jmw%c%jmw%h%jmw%o%jmw% %jmw%o%jmw%f%jmw%f%jmw%  (@echo off)
Delayed Alias   : set "sappr=s" / set "xwwcl=t" / set "gnozh=!sappr!e!xwwcl!"  (构造 set)
Stage-2 Stager  : Hidden PowerShell 解码拉取 hxxps://0x0[.]st/8X5T[.]ps1 (已去活)
Execution Call  : WScript.Shell -> exec.Run tempPath & "\c.bat", 1, True
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过“VBS 写盘 `.bat` + 未定义空环境变量单字符插值 + 延迟展开指令别名重映射 + 隐藏窗口 PowerShell 外联”形成多层解码隔离，规避静态关键字规则。
  * **防御缓解措施**：限制终端 `.vbs`/`.bat` 文件双击直接由 `wscript.exe`/`cmd.exe` 执行的默认关联；在检测侧监控 `wscript.exe` 向 `%TEMP%` 写入批处理并派生 `cmd.exe` 与隐藏参数 PowerShell 的跨进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38`）：[https://bazaar.abuse.ch/sample/b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38/](https://bazaar.abuse.ch/sample/b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38/)
  * 样本与归档校验：解包实样 SHA-256 `b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38`（`105,631` 字节）；原始加密归档 ZIP SHA-256 `b1ad89849a6b96ff4e4dd091a798409bb52ec436d4271cca601f4f7421d1bfe9`（`68,533` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SmokeLoader-VBS2BAT_b7bfd0ecc11d_b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SmokeLoader-VBS2BAT_b7bfd0ecc11d4b3a.vbs`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b7bfd0ecc11d4b3a\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.vbs`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b7bfd0ecc11d4b3aa7b6130b46bcb7b72cba8917e17c5bbd57cb15ad668c7b38.zip`
