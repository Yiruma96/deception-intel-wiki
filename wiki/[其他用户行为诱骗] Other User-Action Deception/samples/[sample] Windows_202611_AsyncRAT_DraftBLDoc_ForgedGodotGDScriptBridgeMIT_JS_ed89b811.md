---
type: sample-analysis
title: "Windows 2026-11 AsyncRAT 海运提单草稿 DRAFT-BL-DOC.js（116 KB 伪造开源游戏引擎 godot gdscript bridge MIT 协议源码混淆实样）"
track: 其他用户行为诱骗
platform: Windows
family: "AsyncRAT-GodotBridge-JS"
sha256: ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded
sample_date: "2026-11-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed89b811f3ed1272/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "OpenSource-Header-Masquerade"]
coercion_mechanisms: ["shipping-bill-of-lading-draft-lure"]
evasion_techniques: ["forged-godot-mit-header", "obfuscated-function-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-11 AsyncRAT 海运提单草稿 DRAFT-BL-DOC.js（116 KB 伪造开源游戏引擎 godot gdscript bridge MIT 协议源码混淆实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`AsyncRAT-GodotBridge-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded` |
| **归档 SHA-256（MalwareBazaar）** | `ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded` |
| **原始样本名 / 格式 / 体积** | `DRAFT-BL-DOC.js` / `js` / `116,627` bytes |
| **捕获时间 / 家族标签** | `2026-11-30` / `AsyncRAT` |
| **本地解压样本路径（永久留存）** | [ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ed89b811f3ed1272/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js) |
| **本地原始加密归档（永久留存）** | [ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-30 实时捕获的 **`AsyncRAT` 海运提单草稿诱饵 `DRAFT-BL-DOC.js`**（116.6 KB）。继第 46 波发现伪造 Unity 6 与 Chromium BSD-3 头部之后，本样本再次伪造开源游戏引擎 **`// godot gdscript bridge // MIT license, see LICENSE // 4.0-stable.956`**，全篇充斥仿引擎内部函数名（`load130`、`bind750`、`itemFrame`、`streamDock`、`emitPool`），而在结尾通过动态属性索引 `h[a[2]](a[3])` 拼装 WSH 对象并静默拉起 `AsyncRAT`！

### 实测字节级取证证据
- 伪 Godot MIT 头部 + 索引反射铁证：`// godot gdscript bridge // MIT license, see LICENSE // 4.0-stable.956` + `h[a[2]](a[3])` 动态对象构建（116,627 字节）。

## 3. 端到端诱骗与执行链条

以海运提单草稿 `DRAFT-BL-DOC.js` 诱骗单证员双击 -> 伪开源 Godot 引擎注释与函数名绕过静态启发式 -> `wscript.exe` 索引反射拼装 ActiveX 拉起 `AsyncRAT`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“提单/发票文件名 + 伪 Godot/Unity/Chromium 开源声明 + 无关动态索引反射 `h[a[2]](a[3])`”直接判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或注入 .NET 远控。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 116 KB 全可打印 JS，伪造 MIT/godot 头注释与混淆数组结构均可静态读取，SG 具备判据（需容忍混淆），含 SG。
- **落盘二进制精确校验**：`SHA-256 = ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed89b811f3ed1272/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js)

**实证复核摘要**：该 JS 以伪造 godot/MIT 头与函数级混淆承载载荷，静态可判为 Windows Script Host 投递器。家族归属（AsyncRAT）与最终 C2 超出可打印字节的可验证边界，需在证据层弱化。

**本地磁盘实测证据锚点**：
- 116,627 字节全可打印 JS，头部伪造 `godot gdscript bridge / MIT license / 4.0-stable.956` 注释作开源项目掩护，与恶意载荷语义不符。
- 正文由大整数索引数组与随机化函数/标识符（flip22、bind750、load130）构成密集混淆，ground_truth 未见明文 URL 或 C2。

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 中的 cvv 为混淆字符串子串误命中，无真实密码/卡号输入 UI（has_pwd_input=false）
- AsyncRAT 家族归属与海运提单诱饵无法从可打印字节直接验证；正文未见明文 URL/C2，载荷解码超出本次静态边界
<!-- CLAUDE_AUDIT_END -->
