# [sample] Windows 2026-09 ClearFake 投递 ZigClipper 伪微软文档头与反射 P/Invoke 加载实样（48ff473b）

* **攻击类型**：ClickFix 命令诱导 · 伪造厂商文档脚本与零落盘内存注入加载器
* **活跃时间与地区**：首次捕获日期 `2026-09-23`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪造微软官方 PowerShell 帮助文档与部署工具脚本（文件注释声称 `Deployment Configuration Tool`、`Windows Management Framework`、`Copyright (c) 2026 Microsoft Corporation`，引用链接 `[https://docs.microsoft.com/powershell](https://docs.microsoft.com/powershell)`；内部配置噪声含 `ContosoFinance\EndpointAgent\config.json` 与占位遥测域 `hxxps://telemetry[.]contosofinance[.]local/v1/endpointagent`）；原始交付名 `48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.bin`（存储格式 `.ps1`，实测体积 `1,361,111` 字节 / 约 `1.36 MB`，注：旧档文件名标注 `136MB` 系量级笔误）；关联家族 `ClearFake-ZigClipper-PS1`（情报标签 `ZigClipper`）；SHA-256 `48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ZigClipper-PS1_48ff473b3f8e_48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ZigClipper-PS1_48ff473b3f8ec097.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被入侵站点加载 ClearFake 假人机校验引流

* **行为序列与强迫交互**：
  1. 受害者访问受 ClearFake 链上脚本篡改的网页后触发假验证弹窗，按指令提示调出系统运行入口执行外链引导命令。
  2. 注：本单包实样为后续投递的 PowerShell 载荷实体，前端网页诱骗界面未包含在本文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：投递超大规模伪微软帮助文档脚本实现视觉混淆

* **行为序列与强迫交互**：
  1. 入口命令拉取并运行约 `1.36 MB` 的 PowerShell 载荷；脚本开篇植入高仿微软 PowerShell 官方注释头并掺杂大量系统服务查询、运维配置与 Office Click-To-Run 伪装注释，稀释静态检测与人工审阅注意力。
* **真实诱骗原话 / 界面文案**：

> **【伪造微软 PowerShell 帮助文档注释文案】**
> * `".SYNOPSIS Deployment Configuration Tool"`（“概要：部署配置工具”）
> * `"This script is part of the Windows Management Framework and provides essential system configuration and monitoring capabilities."`（“此脚本属于 Windows Management Framework 的组成部分，提供关键系统配置与监控能力。”）
> * `"Copyright (c) 2026 Microsoft Corporation"`（“版权所有 (c) 2026 微软公司”）

#### 阶段 3：无编译内存反射解析 API 并绕过运行时防护

* **行为序列与强迫交互**：
  1. 脚本规避会触发磁盘编译落盘的传统接口，在内存中动态构建程序集与 P/Invoke 签名，通过字符串拼接还原系统模块与函数名以绕过静态特征匹配。
  2. 初始化阶段针对用户态脚本扫描与事件追踪接口实施基于异常处理与硬件调试寄存器的内存级规避，随后借助动态生成的中间语言（IL）字节码完成内嵌加密载荷的解码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽派生系统宿主进程执行与窃密收割

* **行为序列与强迫交互**：
  1. 脚本以后台无窗口模式启动 `SysWOW64` 目录下的系统白程序作为宿主容器，将解码后的载荷注入其进程空间执行，并在完成后擦除内存缓冲区痕迹。
  2. 结合 MalwareBazaar 与 ClearFake 情报归属，末端载荷指向 `ZigClipper` 剪贴板劫持家族，用于持续监控并替换受害者复制的加密货币转账地址（静态层面内嵌载荷处于加密态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪厂商注释与代码体量稀释**：
  * 全文 `1,361,111` 字节中混入大量无害运维伪装注释、`Get-Service` 查询及 `Write-Verbose` 噪声，将核心加载段包裹在海量合法风格文本中以抬高静态模型与沙箱上下文干扰。
* **纯内存反射互操作与防扫描对抗**：
  * 采用动态程序集与反射 P/Invoke 签名声明机制实现零编译器落盘的原语解析，结合异常处理与硬件调试状态清除对脚本检测及事件遥测链路进行运行时规避，并在注入后对字节数组执行清零擦除。
* **防御判定要点**：针对“超长伪造官方帮助头 + 大规模无害系统查询噪声 + 动态反射程序集结合内存保护/线程操作原语”的结构组合，应在脚本静态策略侧忽略注释权重并直接拦截非签名脚本的动态 P/Invoke 与异常绕过原语。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部事件报告（本篇为 MalwareBazaar 在野样本单包实测逆向归档；样本伪造帮助头内嵌引用链接：[https://docs.microsoft.com/powershell](https://docs.microsoft.com/powershell)）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be`）：[bazaar.abuse.ch/sample/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be/](https://bazaar.abuse.ch/sample/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be/)
  * 样本总库归档（原始加密归档）：[ClearFake-ZigClipper-PS1_48ff473b3f8e_48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ZigClipper-PS1_48ff473b3f8e_48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip)
  * 样本总库归档（解包载荷）：[ClearFake-ZigClipper-PS1_48ff473b3f8ec097.ps1](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ZigClipper-PS1_48ff473b3f8ec097.ps1)
  * 调研语料本地路径：[48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/48ff473b3f8ec097/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.ps1)
