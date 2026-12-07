---
type: sample-analysis
title: "Windows 2026-10 RedLineStealer 订单样品图纸 ORDER SAMPLES & DRAWING.js（格鲁吉亚/提非纳/韩/高棉/缅/泰米尔/阿姆哈拉/希伯来/西里尔 10 语系注释反分词实样）"
track: "密码框诱导"
platform: "Windows"
family: "RedLineStealer-10ScriptSalad-JS"
sha256: "b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5"
sample_date: "2026-10-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b3e93fda43d72109/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b3e93fda43d72109f6d17cf6aa0fa6017db1f8ee9c237ec49083385bb0248bf5.zip"
parent_page: "[事件] RedLine Stealer 百万级窃密帝国与Operation Magnus 2024国际捣毁案.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "AI-Anti-Tokenizer-Bloat", "Windows-Credential-Stealer"]
coercion_mechanisms: ["b2b-order-samples-and-engineering-drawing-lure"]
evasion_techniques: ["10-writing-system-unicode-comment-salad", "tokenizer-fertility-exhaustion-evasion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
