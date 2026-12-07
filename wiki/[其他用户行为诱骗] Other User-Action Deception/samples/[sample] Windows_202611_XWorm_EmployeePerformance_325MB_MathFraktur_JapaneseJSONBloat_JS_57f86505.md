---
type: sample-analysis
title: "Windows 2026-11 XWorm 员工绩效评估 3.25 MB .js（Math-Fraktur 鹰标横幅 + 海量日语假名“日本語ヤバい最高”JSON 膨胀反分词实样）"
track: 其他用户行为诱骗
platform: Windows
family: "XWorm-MathFraktur-JPBloat-JS"
sha256: 57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb
sample_date: "2026-11-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/57f86505e11a849d/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["WSH-JScript-Dropper", "Anti-Tokenizer-Bloat"]
coercion_mechanisms: ["HR-performance-review-lure"]
evasion_techniques: ["box-drawing-banner", "kana-json-bloat"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 样本为高膨胀的不透明 JS，未提取到任何可判定的页面或 UI 行为串，按静态边界规定禁止盲目标为 SG。
- **落盘二进制精确校验**：`SHA-256 = 57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/57f86505e11a849d/57f86505e11a849d3d83b8765955d7c96e9b05e7561117ab09ff6b0df07f07bb.js)

**实证复核摘要**：该 3.25 MB 的 WSH/JScript 样本正文被非 ASCII 装饰字符与多字节文本膨胀掩盖，可打印率仅 0.125，静态分析仅达行为边界：无 URL、无密码框、无权限请求要素。其“高危权限诱导”归属缺乏实测支撑，按投递器口径改归 rat_loader_dropper；XWorm 家族身份与 HR 诱饵内容待解混淆或沙箱复核。

**本地磁盘实测证据锚点**：
- 实测为 3,251,407 字节 .js，SHA-256 与 MD 一致；magic 头 `2f2a20e2948fe29481e29481e29481e2` 解码为 `/* ┏───` 制表符横幅，可打印率仅 0.125，17,488 条二进制串中未提取到任何 URL 或明文行为串。
- ui_pwd_hits 为空且 has_pwd_input=false，静态字节层未见密码框或权限请求痕迹；但正文不透明，无法排除隐藏的诱导 UI。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名与 evasion 标签写的是“325MB”，实测仅 3,251,407 B（约 3.25 MB），两者相差 100 倍。
- magic 头实测为 `/* ┏───`，其中 U+250F、U+2501 是制表符，与 MD 所称的 Math-Fraktur 鹰标横幅起始部分不符（Fraktur 应为 4 字节 F0 9D…）。
- ground_truth 未提取到任何 URL、interesting_strings 或 ui_pwd_hits，MD 所述 XWorm 投递与日语假名 JSON 膨胀缺乏内容层面的实测佐证。
- MD 将 3B-Agent 列为可解层，但其 evasion 明示 AI-Anti-Tokenizer-Bloat，二者自相矛盾；family 标 XWorm 而 parent_page 为 AsyncRAT 事件页，归属不一致。
<!-- CLAUDE_AUDIT_END -->
