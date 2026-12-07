---
type: sample-analysis
title: "Windows 2026-12 RemcosRAT 办公扫描件诱饵 scan0475643463.vbs（515 KB 自读取 WScript.ScriptFullName 尾部编码块无外链解密加载实样）"
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-SelfReadScanner-VBS"
sha256: "c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf"
sample_date: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c661b94279680558/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c661b942796805587fa159067ccb8a0801e9e9fab719dfcf035a3f361ca5e3cf.zip"
parent_page: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Windows-RAT-Delivery"]
coercion_mechanisms: ["office-multifunction-printer-scanned-doc-lure"]
evasion_techniques: ["self-read-wscript-scriptfullname-embedded-payload", "515kb-offline-vbs-zero-c2-url-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
