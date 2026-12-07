---
type: sample-analysis
title: "Windows 2026-12 RemcosRAT 商业报价单 Quote.87992.vbs（152 KB 韩文+办公符号+古老脚本 13 字符 Unicode 周期分隔符流加密实样）"
track: "高危权限诱导"
platform: "Windows"
family: "RemcosRAT-UnicodeDelim-VBS"
sha256: "2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905"
sample_date: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2ebfbf4d03ce7165/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip"
parent_page: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Windows-RAT-Delivery"]
coercion_mechanisms: ["b2b-commercial-quotation-vbs-lure"]
evasion_techniques: ["multi-script-unicode-13char-delimiter-stream", "wscript-vbs-payload-reconstruction"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 RemcosRAT 商业报价单 Quote.87992.vbs（152 KB 韩文+办公符号+古老脚本 13 字符 Unicode 周期分隔符流加密实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`RemcosRAT-UnicodeDelim-VBS` | 关联事件页：[[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905` |
| **归档 SHA-256（MalwareBazaar）** | `2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905` |
| **原始样本名 / 格式 / 体积** | `Quote.87992.vbs` / `vbs` / `152,574` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `RemcosRAT` |
| **本地解压样本路径（永久留存）** | [2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2ebfbf4d03ce7165/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs) |
| **本地原始加密归档（永久留存）** | [2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的 **`RemcosRAT` 商业报价单诱饵 `Quote.87992.vbs`**（152.5 KB）。脚本以生僻英文生物学术语命名变量（`zoogloea`、`minored`），并将十六进制或 Base64 恶意载荷的每一位有效字符用一串固定的 13 字符跨语系生僻 Unicode 复合分隔符（含韩文音节 `귧쑕렬흦술볌`、铃铛符号 `🕻`、泰米尔/他加禄/索拉什特拉等冷门文字 `᜼௓ꣷ`）彻底打碎，令常规十六进制/Base64 特征提取全面失灵，运行期单行 `Replace` 剔除分隔符后即还原执行 `RemcosRAT`。

### 实测字节级取证证据
- 跨语系 13 字符复合分隔符铁证：`Dim minored : minored = '1귧🕻쑕렬흦𝦽︯ᐨ㇡᜼௓ 술볌ꣷE귧🕻...4귧🕻...'`（剔除重复 Unicode 分隔块即还原连续十六进制流 `1E4...`，152,574 字节）。

## 3. 端到端诱骗与执行链条

以编号商业报价单 `Quote.87992.vbs` 诱骗外贸业务员双击 -> `wscript.exe` 批量 `Replace` 清除高频重复 Unicode 分隔块 -> 解码加载并持久化驻留 `RemcosRAT`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.vbs` 字符串内存在高重复度多语系生僻 Unicode 分隔块（剔除后暴露标准 Hex/Base64）直接 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或实施进程镂空。
