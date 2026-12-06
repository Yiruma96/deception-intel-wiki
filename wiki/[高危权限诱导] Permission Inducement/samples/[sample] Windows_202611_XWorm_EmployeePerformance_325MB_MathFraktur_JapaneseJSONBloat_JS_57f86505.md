---
type: sample-analysis
title: "Windows 2026-11 XWorm 员工绩效评估 3.25 MB .js（Math-Fraktur 鹰标横幅 + 海量日语假名“日本語ヤバい最高”JSON 膨胀反分词实样）"
track: "高危权限诱导"
platform: "Windows"
family: "XWorm-MathFraktur-JPBloat-JS"
sha256: "57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb"
sample_date: "2026-11-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/57f86505e11a849d/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip"
parent_page: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "AI-Anti-Tokenizer-Bloat"]
coercion_mechanisms: ["hr-annual-employee-performance-review-lure"]
evasion_techniques: ["math-fraktur-emoji-banner-caas", "325mb-japanese-kana-slang-json-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 XWorm 员工绩效评估 3.25 MB .js（Math-Fraktur 鹰标横幅 + 海量日语假名“日本語ヤバい最高”JSON 膨胀反分词实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`XWorm-MathFraktur-JPBloat-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb` |
| **归档 SHA-256（MalwareBazaar）** | `57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb` |
| **原始样本名 / 格式 / 体积** | `2025 & 2026 employee performance list.JS` / `js` / `3,251,407` bytes |
| **捕获时间 / 家族标签** | `2026-11-30` / `XWorm` |
| **本地解压样本路径（永久留存）** | [57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/57f86505e11a849d/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.js) |
| **本地原始加密归档（永久留存）** | [57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-30 实时捕获的年终 HR 绩效鱼叉样本 **`2025 & 2026 employee performance.js`**（3.25 MB，`XWorm`）。样本精准借力年末员工绩效考核心理，在结构上将第 43/44 波发现的跨家族 **Math-Fraktur + Emoji 混淆器 CaaS（`🦅🌪️ emVVaXUnPlH - 𝕱𝖑𝖞 𝕳𝖎𝖌𝖍 𝕾𝖙𝖗𝖎𝖐𝖊 𝕱𝖆𝖘𝖙`）** 升级为**多语种混合反 AI 分词填充**：在主体内嵌高达 3+ MB 的重复日语五十音图与网络俚语 JSON 数组（`"emVVaXUnPlH":"emVVaXUnPlH日本語ヤバい最高あいうえおかきくけこ..."`），既突破常规 AV 静态扫描文件大小上限，又刻意触发端侧小模型（3B Agent）CJK 子词分词爆炸以撑爆上下文窗口！

### 实测字节级取证证据
- Math-Fraktur CaaS + 日语俚语反分词铁证：头部 `🦅🌪️ emVVaXUnPlH - 𝕱𝖑𝖞 𝕳𝖎𝖌𝖍 𝕾𝖙𝖗𝖎𝖐𝖊 𝕱𝖆𝖘𝖙`，正文铺满 3.25 MB `日本語ヤバい最高あいうえおかきくけこ...` 重复 JSON 对象。

## 3. 端到端诱骗与执行链条

年底冒充 HR 发送 `2025 & 2026 employee performance.js` 诱骗员工双击查看绩效 -> `wscript.exe` 跳过 3.25 MB 日语死 JSON 结构执行解码核心 -> 植入 `XWorm` 远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 必须在送入 3B Agent 前执行 AST 死数据裁剪与超长重复非 ASCII JSON 块熵值/重复度判定，避免上下文溢出；`HSDR` 在 `wscript.exe` 派生 PowerShell 或写自启项时实时拦截。
