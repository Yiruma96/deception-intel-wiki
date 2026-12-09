# [sample] ACRStealer 1.35 MB 伪造微软版权运维文本拟态 PowerShell 样本（UOcHkLCn.ps1 · 合成系统注释填充与字节数组载荷 · 2d088ebd）

* **攻击类型**：其他用户行为诱骗（伪造厂商版权运维脚本与合规文本拟态加载器 / Synthetic Sysadmin Masquerade + Obfuscated PS1 Loader） · 在约 1.35 MB 的 PowerShell 脚本中伪造微软 2026 年版权声明与网络诊断工具帮助文档头，通篇穿插大量合成企业级运维注释、无副作用计算填充与占位内网遥测地址以稀释静态/机器学习文本恶意特征，并隐藏多段大型十六进制字节数组执行内存反射加载
* **活跃时间与地区**：2026-09-24 首次捕获（MalwareBazaar 归档；同期记录存在 `1.35 MB`、`1.36 MB`、`1.46 MB` 同日多态体积变种） · 面向 Windows 终端；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **伪装诊断脚本**：归档原始交付名 `2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.bin`（实际为 `1,359,548` 字节约 `1.35 MB` 明文 PowerShell 脚本；注：历史文件名标签误写为 `135MB`，实测体积为 `1.35 MB`；脚本 `.NOTES` 内部声明文件名 `UOcHkLCn.ps1`）
  * **归档家族与标签**：`ACRStealer-SyntheticSysadmin-PS1`（MalwareBazaar 归档标签：`ACRStealer, AnimateClipper, ClearFake, Clipper, Loader, ps1, webdav, ZigClipper`）
  * **内嵌 URL 指标（良性诱饵/占位文本，非实网 C2）**：微软官方文档诱饵链 `hxxps://docs[.]microsoft[.]com/powershell`、`hxxps://docs[.]microsoft[.]com/windows-server`；合成内网占位遥测地址 `hxxps://telemetry[.]northwind[.]local/v1/endpointagent`
  * **SHA-256**：`2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ACRStealer-SyntheticSysadmin-PS1_2d088ebd573a_2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ACRStealer-SyntheticSysadmin-PS1_2d088ebd573a1e56.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造微软系统中心网络诊断脚本并触发执行

* **行为序列与强迫交互**：
  1. 攻击者通过假冒系统网络诊断脚本或社工指令投递手段触发该 `1.35 MB` PowerShell 脚本（`.NOTES` 内部标注为 `UOcHkLCn.ps1`，未携带真实微软数字签名）。
  2. 脚本开篇即构建规范的 PowerShell Comment-Based Help 头部文档，冒用 `Microsoft System Center Team` 名义与 `2026` 年版权年份，并附上微软官方 PowerShell/Windows Server 文档链接以欺骗人工审核或初级检测规则。
* **真实诱骗原话 / 界面文案**：

> **【脚本头部伪造帮助文档与版权声明（提取自实样第 1–35 行注释块）】**
> * `".SYNOPSIS Network Diagnostics Utility"`（英语，伪造模块概要：“网络诊断实用工具”）
> * `".DESCRIPTION This script is part of the Windows Management Framework and provides essential system configuration and monitoring capabilities. Copyright (c) 2026 Microsoft System Center Team All rights reserved."`（英语，伪造版权与功能描述：“本脚本为 Windows 管理框架组件，提供核心系统配置与监控能力。版权所有 (c) 2026 Microsoft System Center Team。”）

#### 阶段 2：海量合成企业运维文本拟态稀释检测特征

* **行为序列与强迫交互**：
  1. 全脚本共 `1,908` 行，其中包含 `530` 行独立 `#` 注释（涵盖 `145` 类逼真的企业级运维短语，如组策略差异核对、Power BI 刷新追踪、OneDrive 已知文件夹迁移、服务台工单号等）。
  2. 代码中还混入 `Get-Service` 常见系统服务枚举、`[Math]::Abs(855) | Out-Null` 空计算、空循环变量赋值及指向 `telemetry[.]northwind[.]local` 的虚构客户端配置文件逻辑，使同日多态产线生成体积各异（1.35 MB / 1.36 MB / 1.46 MB）却均呈“高合规企业脚本”外貌的变体。
* **真实诱骗原话 / 界面文案**：原文未披露面向用户的附加图形提示文案（脚本内部不含密码输入框，仅含面向静态分析器的运维拟态注释文本）。

#### 阶段 3：字节数组解包与内存反射加载窃密载荷

* **行为序列与强迫交互**：
  1. 掩护在千余行良性拟态代码之间的中段区域（第 212–218 行）集中嵌入 5 段各约 `256 KB` 的 `[Byte[]]` 十六进制字节数组（合计约 `1.28 MB`，占脚本总体积逾九成）。
  2. 运行期脚本经异或（XOR）解码与 .NET `Assembly` 反射机制将隐藏载荷注入内存执行；MalwareBazaar 情报归档将其标记为 `ACRStealer` / `Loader` / `Clipper` 相关投递链（注：纯静态明文层面未直接暴露真实外联 C2 地址，`.local` 遥测域与 `docs.microsoft.com` 均属占位噪声）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构分布与伪装头部（核验自实样 `2d088ebd...ps1`，1,359,548 字节）**：

```powershell
<#
.SYNOPSIS
    Network Diagnostics Utility

.DESCRIPTION
    This script is part of the Windows Management Framework and provides
    essential system configuration and monitoring capabilities.

    Copyright (c) 2026 Microsoft System Center Team
    All rights reserved.
...
.NOTES
    File Name      : UOcHkLCn.ps1
    Author         : Microsoft System Center Team
    Prerequisite   : PowerShell V1.0.0.0
    Copyright      : (c) 2026 Microsoft System Center Team

.LINK
    https://docs.microsoft.com/powershell
    https://docs.microsoft.com/windows-server
#>
```

* **静态对抗机制摘要**：
  * **噪声注入与伪造标识**：利用合成运维文本、`Out-Null` 死代码及无签名的微软 2026 版权声明拉低文本分类模型恶意评分，同时掩护 5 段超长 `[Byte[]]` 字节块与反射加载流程（涉及品牌伪装与脚本混淆规避两类特征）。
* **端侧防御与检测要点**：
  * 静态文本与脚本检测管线应在评分前剥离 `#` / `<# ... #>` 注释与无副作用填充语句，重点度量超大 `[Byte[]]` 十六进制数组占比与未签名脚本声明微软版权的异常矛盾。
  * 终端防护应对未经合法微软 Authenticode 签名的 PowerShell 脚本执行字节数组内存程序集加载行为实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `ACRStealer-SyntheticSysadmin-PS1_2d088ebd573a1e56.ps1` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9/](https://bazaar.abuse.ch/sample/2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9/)
  * **SHA-256**：`2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ACRStealer-SyntheticSysadmin-PS1_2d088ebd573a_2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ACRStealer-SyntheticSysadmin-PS1_2d088ebd573a1e56.ps1`
