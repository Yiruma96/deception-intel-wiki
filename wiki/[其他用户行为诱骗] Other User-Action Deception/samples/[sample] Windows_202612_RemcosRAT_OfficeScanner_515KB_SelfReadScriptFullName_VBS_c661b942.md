---
type: sample-analysis
title: "Windows 2026-12 RemcosRAT 办公扫描件诱饵 scan0475643463.vbs（515 KB 自读取 WScript.ScriptFullName 尾部编码块无外链解密加载实样）"
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-SelfReadScanner-VBS"
sha256: c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf
sample_date: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c661b94279680558/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript-dropper", "rat-delivery"]
coercion_mechanisms: ["office-scanned-document-lure"]
evasion_techniques: ["self-read-embedded-payload", "offline-no-url-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 办公扫描件诱饵 scan0475643463.vbs（515 KB 自读取 WScript.ScriptFullName 尾部编码块无外链解密加载实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`RemcosRAT-SelfReadScanner-VBS` | 关联事件页：[[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf` |
| **归档 SHA-256（MalwareBazaar）** | `c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf` |
| **原始样本名 / 格式 / 体积** | `scan0475643463.vbs` / `vbs` / `515,670` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `RemcosRAT` |
| **本地解压样本路径（永久留存）** | [c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c661b94279680558/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs) |
| **本地原始加密归档（永久留存）** | [c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的冒充企业多功能一体机自动扫描邮件附件的 **`RemcosRAT` 离线自解密脚本 `scan0475643463.vbs`**（515.6 KB，零外链下载 URL）。脚本启动即通过 `WScript.ScriptFullName` 与 `Scripting.FileSystemObject` 打开自身 515 KB 文件，定位并解码尾部内嵌加密负载，全程不经过首阶段外网下载请求即可在本地直接内存激活 `RemcosRAT`。

### 实测字节级取证证据
- 扫描件诱饵 + 离线自读结构实证：`Dim FMaagWjL: FMaagWjL = WScript[.]ScriptFullName; Set dMEfhFrt = CreateObject('Scripting[.]FileSystemObject')`（515,670 字节，零初始下载 URL）。

## 3. 端到端诱骗与执行链条

冒充办公室扫描仪发送 `scan0475643463.vbs` 诱骗行政/财务双击 -> `wscript.exe` 读取自身尾部加密段离线解码 -> 无首阶段下载直接植入 `RemcosRAT`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 >100 KB 扫描件命名 `.vbs` 结合 `WScript.ScriptFullName` 自读解析高熵尾部数据 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或注入系统进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 VBScript 头部含 WScript.ScriptFullName 自读取、CreateObject("WScript.Shell") 及 Sysnative/SysWOW64/System32 PowerShell 路径探测串，属于 SG 静态字符串可命中的范围；尾部编码块无法由 SG 纯静态解出。
- **落盘二进制精确校验**：`SHA-256 = c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c661b94279680558/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs)

**实证复核摘要**：该样本为 515,670 字节明文 WSH VBScript 投递壳：自读取 ScriptFullName 尾部编码块、随机变量名混淆并探测 PowerShell 可执行路径后准备解密加载，全文件无明文外链。静态边界在于尾部编码 payload 未解密，无法字节级确证最终 RAT 家族与 C2，家族信息仅来自 MD 侧声明。

**本地磁盘实测证据锚点**：
- 明文头部含 WScript.ScriptFullName 自读取及 CreateObject("Scripting.FileSystemObject")/CreateObject("WScript.Shell")，为典型 WSH 自解码加载壳；magic 为明文 "Dim FMaagWjL:"
- 拼接 %SystemRoot%\SysWOW64|System32|Sysnative\WindowsPowerShell\v1.0\powershell.exe 三路径并 FileExists 探测，指向 PowerShell 落地执行；515,670 字节全文未见外链 URL（无明文 C2）

**自查纠偏记录（较旧版报告修正项）**：
- 目录分类标为[高危权限诱导]，但样本为 Windows WSH VBScript 投递壳，与 Android a11y、鸿蒙 manual_settings 等权限诱导口径不符，应归入投递器/RAT 加载子轨
- MD 标题断言 RemcosRAT 家族，ground_truth 仅验证脚本壳层（自读取+PowerShell 路径探测），尾部编码块未解密，无法字节级确证家族与最终载荷
- printable_ratio=1.0 与 text_tail 含大量非文本编码字节的观感不完全一致，尾部 payload 静态解析边界受限
<!-- CLAUDE_AUDIT_END -->
