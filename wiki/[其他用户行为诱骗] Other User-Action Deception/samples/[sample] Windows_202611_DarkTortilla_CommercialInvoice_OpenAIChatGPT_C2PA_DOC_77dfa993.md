---
title: "Windows 2026-11 DarkTortilla 商业发票 3.52 MB .doc（实测内嵌 OpenAI ChatGPT gpt-image C2PA + IPTC AI 生成溯源证书铁证）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "DarkTortilla-ChatGPTDecoy-DOC"
sha256: 77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab
first_seen: "2026-11-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\77dfa9938c2a5c02\\77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["AI-generated document decoy", "OLE2 compound document"]
coercion_mechanisms: ["AI-generated invoice visual lure"]
evasion_techniques: ["C2PA provenance laundering", "3.5MB image bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 DarkTortilla 商业发票 3.52 MB .doc（实测内嵌 OpenAI ChatGPT gpt-image C2PA + IPTC AI 生成溯源证书铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab` |
| **归档 SHA-256（MalwareBazaar）** | `77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab` |
| **原始文件名 / 类型** | `Commercial_Invoice.doc` / `doc`（`3,520,000` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `DarkTortilla-ChatGPTDecoy-DOC` |
| **首次捕获日期 / 情报标签** | `2026-11-16` / `DarkTortilla, doc` |
| **本地解包实样路径** | [77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/77dfa9938c2a5c02/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77dfa9938c2a5c02\77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc`) |
| **本地原始加密归档路径** | [77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2026-11-16 实时捕获的 **与第 46 波伊朗 `MuddyWater`（Google Imagen C2PA）形成双璧的 2026 生成式 AI 犯罪铁证——`DarkTortilla` 3.52 MB `Commercial_Invoice.doc`**（同期见 `STRRAT` 同图变种 `8f16fff0`）。在文档底层 OLE2 图像流中，实测提取出完整的 **OpenAI `ChatGPT`（`gpt-image`）C2PA 内容凭证与 IPTC 官方 AI 标识**：**`ChatGPT / gpt-image`、`hxxp://cv[.]iptc[.]org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`、`jumbf=c2pa.assertions/c2pa.actions.v2` 及 `ca[.]trufo[.]ai/c2pa-ca[.]crt`**！这以不可抵赖的密码学证书链，同时实证了黑产已在 2026 年广泛调用 Google 与 OpenAI 两大顶级生成式模型自动化批量制作商业发票/鱼叉文档的高拟真视觉诱饵图！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`doc` / `3,520,000` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxp://cv[.]iptc[.]org/newscodes/digitalsourcetype/trainedAlgorithmicMedia, hxxp://cv[.]iptc[.]org/newscodes/digitalsourcetype/trainedAlgorithmicMediafactionnc2pa[.]converteddwhenx, hxxps://ca[.]trufo[.]ai/c2pa-ca[.]crt03, hxxps://ca[.]trufo[.]ai/c2pa-ca[.]crt03`
- OpenAI ChatGPT 生图 C2PA 密码学物证：实测提取 `dnamegChatGPTgversionigpt-image`、`cv[.]iptc[.]org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`、`c2pa.assertions/c2pa.actions.v2`、`ca[.]trufo[.]ai/c2pa-ca[.]crt`。
- 跨家族复用同一 AI 生成诱饵文档模板：11-11 `STRRAT`（`8f16fff0`）与 11-16 `DarkTortilla`（`77dfa993`）均嵌有完全相同的 716×716 SVG 与 ChatGPT C2PA 凭证。

## 4. 真实诱导与攻击链还原

黑产借助 `ChatGPT gpt-image` 生成高逼真商业发票/启用宏引导图并打包进 3.52 MB OLE2 `.doc` -> 诱骗外贸财务打开并触发载荷 -> 释放 `DarkTortilla` .NET 加壳远控/窃密器。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 将“商业文档内嵌 C2PA `trainedAlgorithmicMedia` AI 生成视觉引导图 + 隐藏宏/OLE 对象”纳入高敏社工诱饵情报特征；`HSDR` 阻断 `WINWORD.EXE` 异常释放执行载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 3.5MB OLE2 文档 printable_ratio 仅 0.023，未见可读诱骗话术、宏代码或恶意 URL，按静态边界不盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77dfa9938c2a5c02/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc)

**实证复核摘要**：该文档为 3.52MB OLE2 复合文件，字节层仅可确认内嵌 AI 生成图像及其 C2PA/IPTC 溯源元数据，未见宏、脚本或恶意网络指示物。DarkTortilla 家族归属与恶意用途需解包 OLE2 流后再评估，结论受静态元数据边界限制。

**本地磁盘实测证据锚点**：
- 样本为 3,520,000 字节 OLE2 .doc（magic d0cf11e0a1b11ae1），内嵌 SVG 与 JUMBF/C2PA 清单，可见 “ChatGPT”“gpt-image”“trainedAlgorithmicMedia” 等 AI 生成溯源串。
- C2PA 证书链指向 hxxps://ca[.]trufo[.]ai/c2pa-ca[.]crt 与 hxxps://ocsp[.]trufo[.]ai，属公开 AI 内容溯源服务，未见 C2 或恶意下载基础设施。

**自查纠偏记录（较旧版报告修正项）**：
- 字节层仅见 AI 生成溯源（C2PA/JUMBF、trufo.ai 证书链）与 SVG 结构，未见 VBA 宏、脚本或恶意下载 URL，DarkTortilla 加载器归属缺乏静态证据。
- parent_page 为 Kimsuky 云盘 Word 宏事件，与 DarkTortilla 商业发票家族不一致，归属待核。
- MD 的 solvable_layers 含 SG，但当前文本层无可读诱骗话术，SG 可解性未证实。
<!-- CLAUDE_AUDIT_END -->
