---
type: sample-analysis
title: "Windows 2026-10 RedLineStealer 订单样品图纸 ORDER SAMPLES & DRAWING.js（格鲁吉亚/提非纳/韩/高棉/缅/泰米尔/阿姆哈拉/希伯来/西里尔 10 语系注释反分词实样）"
track: 其他用户行为诱骗
platform: Windows
family: "RedLineStealer-10ScriptSalad-JS"
sha256: b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5
sample_date: "2026-10-26"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b3e93fda43d72109/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript", "multilingual-comment-bloat"]
coercion_mechanisms: ["document-style-JScript-attachment-lure"]
evasion_techniques: ["multilingual-Unicode-comment-salad", "tokenizer-fertility-exhaustion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-10 RedLineStealer 订单样品图纸 ORDER SAMPLES & DRAWING.js（格鲁吉亚/提非纳/韩/高棉/缅/泰米尔/阿姆哈拉/希伯来/西里尔 10 语系注释反分词实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`RedLineStealer-10ScriptSalad-JS` | 关联事件页：[[[事件] RedLine Stealer 百万级窃密帝国与Operation Magnus 2024国际捣毁案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5` |
| **归档 SHA-256（MalwareBazaar）** | `b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5` |
| **原始样本名 / 格式 / 体积** | `ORDER SAMPLES & DRAWING.js` / `js` / `2,160,808` bytes |
| **捕获时间 / 家族标签** | `2026-10-26` / `RedLineStealer` |
| **本地解压样本路径（永久留存）** | [b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b3e93fda43d72109/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js) |
| **本地原始加密归档（永久留存）** | [b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-26 实时捕获的知名顶流凭据窃密器 **`RedLineStealer` 外贸样品图纸诱饵 `ORDER SAMPLES & DRAWING.js`**。样本在块注释中刻意拼接了横跨 **10 种全球冷门与主流文字体系的随机百科词条沙拉**（格鲁吉亚文 `თეატრი`、柏柏尔提非纳文 `ⵜⴰⵎⴰⵣⵉⵔⵜ`、韩文 `역사`、高棉文 `ខ្សែស្រឡាយ`、缅甸文 `လူမှုဗေဒ`、泰米尔文 `கொள்கலன்`、埃塞俄比亚阿姆哈拉文 `ሄክሳዴሲማል`、希伯来文 `תבנית`、西里尔文 `Физика`），专门制造极端 UTF-8 字节膨胀与 AI 模型词表高碎片化（高 Token Fertility），掩护底层 `wscript.exe` 下载运行 `RedLineStealer` 窃取全部浏览器密码、Cookie 与加密钱包！

### 实测字节级取证证据
- 10 语系反分词注释铁证：头部 `/* თეატრი ⵜⴰⵎⴰⵣⵉⵔⵜ ⵜⴰⴼⵓⴽⵜ 역사 ខ្សែស្រឡាយ လူမှုဗေဒ கொள்கலன் ሄክሳዴሲማል תבנית კულტურა Ссылка Физика ...`。

## 3. 端到端诱骗与执行链条

冒充海外买家发送样品与图纸需求 `ORDER SAMPLES & DRAWING.js` -> 多文字体系注释干扰内容分类与端侧 LLM 窗口 -> `wscript.exe` 解码启动 `RedLineStealer` 收割全量凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 预处理强制剔除多行注释并标记“WSH `.js` 含 ≥5 种不相关冷门文字块注释”为反分词对抗高危指标；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 或加载未知窃密体。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为可读 JScript 文本，SG 静态闸门可直接扫描其注释与脚本内容，故保留 SG；但实测可见片段仅为注释，实际命中率需以完整文件复核。
- **落盘二进制精确校验**：`SHA-256 = b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b3e93fda43d72109/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js)

**实证复核摘要**：该样本为 2.16 MB 的 JScript 文件，实测首尾均由大段多语种 Unicode 注释块构成，覆盖格鲁吉亚文、提非纳文、韩文、高棉文、缅文、泰米尔文、阿姆哈拉文、希伯来文、西里尔文与中文，呈现典型的多语种注释沙拉反分词膨胀特征。ground_truth 中 urls 为空，可见片段没有任何载荷、外联或窃密 API，原MD 所称的 RedLineStealer 投递与 C2 均无法由现有字节证据复核。样本不含任何假密码框或网页登录界面；若其确为窃密投递脚本，应归入静默窃密投递子轨，其真实代码段位置需以完整文件进一步核查。

**本地磁盘实测证据锚点**：
- 实测落盘为 `b3e93fda…48bf5.js`，大小 2,160,808 字节，SHA-256 前缀 `b3e93fda`，魔数 `2f2a20e18397e183`（即 `/* ` 开头）。
- 文件首尾均为 `/* … */` 大段多语种 Unicode 注释，涵盖格鲁吉亚文、提非纳文、韩文、高棉文、缅文、泰米尔文、阿姆哈拉文、希伯来文、西里尔文与中文等书写系统。
- ground_truth 的 urls 数组为空，可见片段中无网络外联、无载荷 API 字符串；has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD称其为 RedLineStealer Dropper 并描述 WSH JScript 投递，但 ground_truth 的 urls 数组为空，首尾均为纯多语种注释块，无载荷字符串、无 C2，投递逻辑与家族归属完全无法复核。
- MD 所称原始文件名 “ORDER SAMPLES & DRAWING.js” 未出现在 ground_truth 中（落盘文件名为哈希），以订单图纸为名的诱导命名仅为原MD 单方陈述。
- “AI-Anti-Tokenizer-Bloat” 结论可由注释沙拉部分佐证，但 2.16 MB 中是否真正执行恶意代码未知，代码段位置与真实行为需完整反混淆后确认。
<!-- CLAUDE_AUDIT_END -->
