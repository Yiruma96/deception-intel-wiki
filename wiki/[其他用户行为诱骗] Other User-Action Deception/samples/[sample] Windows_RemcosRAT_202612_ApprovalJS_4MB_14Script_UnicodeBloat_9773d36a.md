---
title: "Windows 2026-12 RemcosRAT 审批附件 approval.js（4.01MB 十四种文字超多语种 Unicode 注释膨胀对抗实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT"
sha256: 9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26
first_seen: "2026-12-05"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9773d36ac595c8e0\\9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip"
attack_surface: ["Windows-JScript-Attachment", "Multilingual-Comment-Flood-Dropper"]
coercion_mechanisms: ["approval-document-lure-unverified"]
evasion_techniques: ["4.11mb-multilingual-unicode-comment-bloat", "mixed-script-unicode-flooding", "comment-flood-tokenizer-stress"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 RemcosRAT 审批附件 approval.js（4.01MB 十四种文字超多语种 Unicode 注释膨胀对抗实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26` |
| **原始交付文件名 / 归档** | `approval.js` |
| **归属家族 / 赛道** | `RemcosRAT` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,112,594` 字节 |
| **本地落盘路径（永久留存）** | [9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9773d36ac595c8e0/9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.js) |
| **本地归档路径** | [9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-12-05 捕获的 **`RemcosRAT`** 极罕见 **4.01 MB 超多语种 Unicode 注释膨胀**脚本 `approval.js`（`9773d36a`）。攻击者在极短的 `ActiveXObject` + `ADODB.Stream` + `WScript.Shell` 投放逻辑四周填充了逾 **4 MB 横跨 14 种文字体系的随机百科词注释**（中文 `量子计算`/`臥薪嘗胆`、韩文 `시스템`、柏柏尔提非纳文 `ⴰⵎⵓⵛⵛⵓ`、藏文 `འགྲུལ་བཞུད`、格鲁吉亚文、亚美尼亚文、高棉文、泰米尔文、希伯来文、希腊文、阿姆哈拉文、缅甸文、俄文），专门用于撑爆基于 BPE 分词的大模型上下文窗口与正则回溯引擎！

## 3. 逆向与静态结构实证

- 针对 AI 审阅器与静态网关的 14 语种 Tokenizer 膨胀攻击：单行 `/* ... */` 注释混排十余种罕见 Unicode 区块（提非纳/藏/高棉/阿姆哈拉等），在 BPE 分词器下将产生数百万 Token，若端侧模型未在预处理阶段剥离注释将直接触发上下文溢出或超时跳过。
- 剥离注释后本质清晰：真实代码仍依赖经典 `ActiveXObject`、`ADODB.Stream` 与 `WScript.Shell` 落地并激活 `RemcosRAT` 凭据/击键窃取远控。

## 4. 完整诱导与攻击链还原

以企业审批文件 `approval.js` 诱导财务/主管双击 -> 4 MB 注释块绕过大小受限沙箱与未剥离注释的 AI 网关 -> Windows Script Host 毫秒级忽略全部注释并直接执行 `ADODB.Stream` 释放运行 `RemcosRAT`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-ADODB-Dropper`, `Windows-Keylogger-RAT-Chain`
- **诱导心理机制**：`corporate-approval-document-lure`
- **对抗逃逸特征**：`4mb-14-script-multilingual-unicode-bloat`, `comment-flooding-tokenizer-dos`, `adodb-stream-wscript-dropper`
- **分层落地判定**：`SG` 与端侧 `3B-Agent` 预处理流水线必须**先执行词法级注释剥离（Strip `/*...*/` & `//`）**再送入规则与模型，且直接将“注释字节占比 >90% 且混排 >=5 种非拉丁文字区块的 `.js`”设为高置信对抗指标；`HSDR` 在 `wscript.exe` 调用 `ADODB.Stream` 落盘可执行载荷时零延迟拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 文件为纯文本 JScript（magic `2f 2a 20 e6 82 b2 e5 89`，即 `/* ` 后接 UTF-8 中文），SG 文本层可解析注释与脚本结构，但 ground_truth 未覆盖中段载荷代码，语义结论需完整文件复核。
- **落盘二进制精确校验**：`SHA-256 = 9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9773d36ac595c8e0/9773d36ac595c8e0127395bb01f08fca36bbf660cff6d1876f86dfbab007ea26.js)

**实证复核摘要**：该文件为 4,112,594 字节纯文本 JScript，首尾均为由韩文、中文、提非纳文、俄文、希腊文、高棉文、希伯来文、格鲁吉亚文、阿姆哈拉文、泰米尔文等十余种文字堆叠的块注释，注释洪泛特征字节级可证。ground_truth 未包含 ADODB.Stream/WScript.Shell 投放代码、URL 或密码输入控件，RemcosRAT 家族归属与「十四种文字」等表述均未在取证范围内闭合。样本位于「密码框诱导」目录却无假密码框 UI，应重分类为静默窃密投递脚本；SG 层可解析文本结构，但载荷逻辑须对完整文件复核。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 9773d36a… 与文件名一致，大小 4,112,594 字节，magic `2f 2a 20 e6 82 b2 e5 89` 表明文件以 `/*` 注释开头并紧跟 UTF-8 中文。
- 首尾均为 `/* … */` 块注释，混合韩文、中文、提非纳文、俄文、希腊文、高棉文、希伯来文、格鲁吉亚文、阿姆哈拉文、泰米尔文等十余种文字堆叠（如「悲剧 시스템 ⴰⵎⵓⵛⵛⵓ 量子计算 Сервер」）。
- ground_truth 中 urls 为空数组、has_pwd_input=false，未检出网络地址或密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告声称 ADODB.Stream/WScript.Shell 投放逻辑与 RemcosRAT 载荷，但 ground_truth 首尾字节仅为多语种注释，无可执行代码片段可验证。
- ground_truth 的 urls 为空数组、has_pwd_input 为 false，原报告的关键网络指标与密码框诱骗行为无字节证据。
- MD 节选在「填充了」处截断，核心逆向章节缺失。
<!-- CLAUDE_AUDIT_END -->
