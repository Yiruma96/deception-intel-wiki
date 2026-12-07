---
type: sample-analysis
title: "Windows 2026-11 AsyncRAT 海运提单草稿 DRAFT-BL-DOC.js（116 KB 伪造开源游戏引擎 godot gdscript bridge MIT 协议源码混淆实样）"
track: "高危权限诱导"
platform: "Windows"
family: "AsyncRAT-GodotBridge-JS"
sha256: "ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded"
sample_date: "2026-11-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed89b811f3ed1272/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ed89b811f3ed12729585037879f47def5354f56fd8a1c6c16b0895a6b05d3ded.zip"
parent_page: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "OpenSource-Header-Masquerade"]
coercion_mechanisms: ["shipping-draft-bill-of-lading-bl-lure"]
evasion_techniques: ["forged-godot-40-gdscript-bridge-mit-header", "synthetic-engine-accessor-function-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
