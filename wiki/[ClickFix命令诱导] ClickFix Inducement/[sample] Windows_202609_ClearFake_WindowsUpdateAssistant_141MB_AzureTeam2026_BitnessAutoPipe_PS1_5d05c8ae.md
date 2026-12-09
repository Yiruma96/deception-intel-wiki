# [sample] Windows 2026-09 ClearFake 伪造微软 Azure 团队 Windows Update Assistant 脚本实样（5d05c8ae）

* **攻击类型**：ClickFix 命令诱导 · 伪造微软更新助手 PowerShell 内存注入加载器
* **活跃时间与地区**：首次捕获日期 `2026-09-22`（来源：MalwareBazaar 在野样本，同日另见 `System Health Monitor` 变体 `c33e34c8`）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：PowerShell 伪系统更新脚本（原始归档解出名 `.bin`，文件大小 `1,411,630` 字节 / `1,886` 行）；关联恶意家族 `ClearFake-AzureTeam2026-PS1`（MalwareBazaar 情报标签归因 `Vidar`）；头部伪造注释文档元数据（`Windows Update Assistant`、`Copyright (c) 2026 Microsoft Azure Team`、`File Name : JajLyGki.ps1`、掩护链接 `hxxps://docs[.]microsoft[.]com/powershell` 与 `hxxps://docs[.]microsoft[.]com/windows-server`）；伪造企业遥测配置标识（`Northwind\FleetManager\config.json`、`hxxps://telemetry[.]northwind[.]local/v1/fleetmanager`）；SHA-256 `5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-AzureTeam2026-PS1_5d05c8ae987c_5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-AzureTeam2026-PS1_5d05c8ae987c36c6.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClearFake 前端诱导触发伪系统更新脚本拉取

* **行为序列与强迫交互**：
  1. 按关联事件脉络，受害者首先在被黑或仿冒网站遭遇 `ClearFake` 假验证或假更新弹窗，被诱导在运行框执行命令并拉取二阶段脚本（`1.41 MB` `.ps1`）。
  2. 注：本单包实样为二阶段 PowerShell 脚本实体，内部不包含前端浏览器诱骗页面或弹窗交互话术。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：宿主位宽自动校验与无落盘标准输入重管道执行

* **行为序列与强迫交互**：
  1. 脚本启动后先执行伪造微软评论帮助块后的位宽守卫逻辑（`# --- bitness guard (auto-generated; arch=x86) ---`），比对当前宿主机 PowerShell 位数 `[IntPtr]::Size * 8` 与内嵌载荷期望架构（`32` 位）。
  2. 若当前运行在 64 位宿主下导致位数不匹配，脚本通过 `# R9-005f: pipe the body to the matching-bitness powershell` 机制定位 `SysWOW64\WindowsPowerShell\v1.0\powershell.exe`，获取自身脚本正文并经隐藏窗口进程的标准输入流（`-NoProfile -ExecutionPolicy Bypass -Command -`）直接重管道执行，避免向磁盘写入临时文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造证书校验与企业运维日志稀释掩护

* **行为序列与强迫交互**：
  1. 脚本调用 `Test-PackageCertificate` 执行一段恒定返回 `$true` 的伪校验计算，随后加载或回退至伪装的 `Northwind\FleetManager` 默认配置字典（含内网风格占位域 `telemetry[.]northwind[.]local`）。
  2. 在主逻辑间隙密集穿插无实际副作用的 `[Math]`/`[DateTime]`/`[Environment]` 表达式及 Azure Arc、Defender、Sentinel、Hyper-V 主题 `Write-Verbose` 注释和 `Get-Service` 查询，将恶意载荷稀释至 `1.41 MB`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：动态反射解析原生 API 并内存解密注入窃密载荷

* **行为序列与强迫交互**：
  1. 脚本通过 `.NET` 动态程序集反射（`DefineDynamicAssembly` / `DefinePInvokeMethod`）在内存中直接绑定 `kernel32.dll` 与 `ntdll.dll` 系统导出函数，规避传统静态 C# `Add-Type` 源码编译落地痕迹。
  2. 对内嵌的大体积原始字节数组 `[Byte[]]` 完成内存解密与注入执行后执行 `[Array]::Clear` 清理缓存，依 MalwareBazaar 标签归因投递 `Vidar` 等窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪官方微软帮助文档头与假诊断输出**：
  * 文件首部构造完整的 PowerShell Comment-Based Help（`<# .SYNOPSIS Windows Update Assistant ... Copyright (c) 2026 Microsoft Azure Team #>`），包含 `.PARAMETER Credential` 等常规管理参数占位及官方 `docs[.]microsoft[.]com` 链接；并在位宽校验失败分支内置假错误输出（`[!] Bitness mismatch: expected $__expectedBits-bit PowerShell...`）以模仿标准管理员工具。
* **跨位数自动重管道自举机制**：
  * 内置 `# R9-005f: pipe the body to the matching-bitness powershell` 架构适配逻辑，当 32 位机器码遇到 64 位 PowerShell 宿主时自动以隐藏窗口方式将自身源码经 stdin 喂入 `SysWOW64` 解释器，兼顾跨架构注入稳定性与无磁盘残留。
* **超大规模无操作稀释与动态反射隐身**：
  * 全文可打印率 `1.0`，体积达 `1,411,630` 字节，充斥大量空转循环、`Write-Verbose` 企业运维日志以及恒真校验函数 `Test-PackageCertificate`；原生 API 调用全部经 `System.Reflection.Emit` 在运行期动态定义，消除静态 API 字符串特征。
* **防御判定要点**：针对“伪微软版权声明 + >1 MB 空转运维日志稀释 + 32/64 位 PowerShell 自重定向管道（`-Command -`）+ 大体积字节数组与动态 `DefinePInvokeMethod` 内存注入”组合特征，可在静态侧识别膨胀伪装结构并在行为侧阻断 PowerShell 跨位数隐藏派生子进程及可执行内存分配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于原档案与本地实样的单包逆向分析档案；关联事件脉络参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md`）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46`）：[bazaar.abuse.ch/sample/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46/](https://bazaar.abuse.ch/sample/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46/)
  * 样本总库归档（原始加密归档）：[ClearFake-AzureTeam2026-PS1_5d05c8ae987c_5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-AzureTeam2026-PS1_5d05c8ae987c_5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip)
  * 样本总库归档（解包载荷）：[ClearFake-AzureTeam2026-PS1_5d05c8ae987c36c6.ps1](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-AzureTeam2026-PS1_5d05c8ae987c36c6.ps1)
  * 调研语料本地路径：[5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d05c8ae987c36c6/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1)
