---
type: sample-analysis
title: "Windows 2026-12 RemcosRAT 商业报价单 Quote.87992.vbs（152 KB 韩文+办公符号+古老脚本 13 字符 Unicode 周期分隔符流加密实样）"
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-UnicodeDelim-VBS"
sha256: 2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905
sample_date: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2ebfbf4d03ce7165/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript-dropper", "rat-delivery"]
coercion_mechanisms: ["b2b-quotation-vbs-lure"]
evasion_techniques: ["utf16le-encoded-script", "unicode-13char-delimiter-stream"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 ui_pwd_hits 为空、has_pwd_input=false，且 binary_string_count=0 无任何明文 UI 串，不含 SG 层
- **落盘二进制精确校验**：`SHA-256 = 2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2ebfbf4d03ce7165/2ebfbf4d03ce7165c1a4849b5db44e97ca03c22c1d968b10aaeb5067bf467905.vbs)

**实证复核摘要**：该样本为 UTF-16LE 编码的 152KB VBS 脚本，字节层无任何可提取明文串、URL 或 UI 密码输入特征，MD 所述的 13 字符 Unicode 周期分隔符流加密与 WSH 载荷重建无法在本地静态验证；建议从「高危权限诱导」改归 RAT 投递器子轨，并在 opaque 静态边界下仅保留 HSDR/3B-Agent 层检测假设。

**本地磁盘实测证据锚点**：
- magic_hex 为 `fffe0d000a000d00...`，即 UTF-16LE BOM + 连续 `\r\n`，确认为 UTF-16LE 编码的 VBS 脚本；实测 binary_string_count=0、interesting_strings=[]
- 实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，SHA-256 `2ebfbf4d...467905` 与 MD 记录一致且大小 152574 字节

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 solvable_layers 含 SG，但 ground_truth 中 ui_pwd_hits/has_pwd_input 均为空且无明文 UI 串，SG 层实为不可解
- MD 归类为「高危权限诱导」，但实测未见任何提权/权限请求证据，行为特征更符合脚本投递器
- printable_ratio=0.343 与 binary_string_count=0 系 UTF-16LE 编码（magic 以 fffe 开头）导致 ASCII 串提取失效，非真正不可读二进制
<!-- CLAUDE_AUDIT_END -->
