---
title: "[sample] WebSmuggle_OLE2Base64JS_5c2a5a4f（4.58MB JS载荷内嵌Base64完整OLE2复合文档头0M8R4KGxGuE走私投放）"
category: 密码框诱导
platform: Web
family: OLE2-Base64SmuggleJS
sha256: 5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a
archive_sha256: 035ba87466b849a5f3d5fff27af2a3edaa77166dc7c803bde6ac185b2e9b5f13
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5c2a5a4f5d3f1cbd\\inner_extracted\\5c2a5a4f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip"
attack_surface: ["javascript_ole2_document_smuggling", "client_side_payload_reconstruction"]
coercion_mechanisms: ["no_verified_user_coercion"]
evasion_techniques: ["giant_inline_base64_payload", "control_flow_obfuscation", "zero_network_iocs"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/JS, 密码框诱导, OLE2-Base64SmuggleJS]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebSmuggle_OLE2Base64JS_5c2a5a4f（4.58MB JS载荷内嵌Base64完整OLE2复合文档头0M8R4KGxGuE走私投放）

> **一句话核心结论**：4.58 MB 巨型 JavaScript 走私样本，将完整 Microsoft OLE2 复合办公文档（Base64 标志头 `0M8R4KGxGuE...` 对应魔数 `D0 CF 11 E0 A1 B1 1A E1`）整体内联于 `var b=...` 字符串中，在客户端离线还原投放规避网关附件查杀。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a` |
| 威胁家族 / 平台 / 日期 | **OLE2-Base64SmuggleJS** / Web/JS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js` / `4,581,010` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 本地样本实体路径 | [5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c2a5a4f5d3f1cbd/inner_extracted/5c2a5a4f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5c2a5a4f5d3f1cbd\inner_extracted\5c2a5a4f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js`) |

## 2. 实测逆向证据与攻击手法剖析

- **OLE2 复合文档整包 Base64 走私**：文件头直接出现 `0M8R4KGxGuEAAAAAAAAAAAAAAAAAAAAAPgAEAP7/DAAG...`（标准 MS Office/MSI 复合文档头），与同池 `31ef50ba`（5.92 MB `var eqa=...`）证实批量生成化离线文档走私工具链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_js_document_smuggling`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`embedded_ole2_office_doc_smuggling`
- **对抗规避手法（`evasion_techniques`）**：`4_58mb_base64_ole2_compound_doc_in_js`, `zero_external_network_urls`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 外层为明文可解析 JavaScript，字节级确认 `var b='0M8R4KGxGuE...` 的 Base64 OLE2 文档头走私常量与尾部控制流混淆结构，静态层可基于容器魔数前缀与巨型内联 Base64 特征检出；但内嵌 OLE2 文档未解码，SG 结论仅限外层容器结构，不能声称验证了内层宏/漏洞行为。
- **落盘二进制精确校验**：`SHA-256 = 5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c2a5a4f5d3f1cbd/inner_extracted/5c2a5a4f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 4,581,010 字节的纯文本 JavaScript，实测文件头魔数 76617220623d2730 对应 `var b='0`，其后紧跟标准 Base64 OLE2 复合文档前缀 `0M8R4KGxGuE...`（OLE2 魔数 D0CF11E0A1B11AE1），证实其为整包内联 OLE2 文档的离线走私投放器。全样本 urls/certs 为空、has_pwd_input 为 false，字节层面不存在假密码弹窗、网页登录框或银行覆盖层，原「密码框诱导」归类缺乏证据支撑，应重分类为后台载荷投递子轨。文件尾部为十六进制常量算术混淆，beh_hits 片段解码呈 x86 指令字节模式，提示内层 OLE2 可能含可执行载荷，但该内层文档未完成解码验证，静态结论仅覆盖外层容器结构。静态层可基于 OLE2-Base64 走私特征检出外层容器，内层行为边界不可声称已证。

**本地磁盘实测证据锚点**：
- 文件头魔数 `76617220623d2730` 即 `var b='0`，紧随标准 Base64 OLE2 复合文档前缀 `0M8R4KGxGuE...`（OLE2 魔数 D0CF11E0A1B11AE1 的 Base64 编码），字节级证实整包 OLE2 文档以 Base64 内联走私；样本实算 SHA-256 与文件名一致，体积 4,581,010 字节。
- `unpacked_zip` 仅含 1 个同名 .js 成员；`urls: []`、`certs: []`、`has_pwd_input: false`，即无任何外部网络 IOC、无证书链、无密码输入框结构，属完全离线投放，规避网关附件查杀。
- 文件尾部为 `0x3*-0x22d+0x3d*-0x44` 等十六进制常量拼接的算术/控制流混淆；`beh_hits` 中片段按标准 Base64 解码后呈现 `0F 10 32 17 00 3E` 等 x86 指令字节模式，提示内层可能嵌入可执行载荷，但未完成解码与宏/漏洞验证。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本归入「密码框诱导」主轨，但 ground_truth 明确 `has_pwd_input: false`、`urls: []`、`certs: []`，字节层面不存在假密码弹窗、网页登录框或银行覆盖层结构，实为离线 OLE2 文档走私投放器，子轨归类错误。
- 原 MD 的 `local_sample_path` 指向 .zip 归档且与 `local_archive_path` 完全相同，与 E1 落盘修正后的实际解包内层 .js 路径不一致；表中 `sha256`（样本 5c2a5a4f…）与 `archive_sha256`（035ba874…）混排，易被误读为同一实体。
- 原 MD 将样本挂接至「伪造企业电子传真 eFax 通知」母事件，并引用同池 `31ef50ba`（5.92 MB `var eqa=...`）佐证「批量生成化工具链」，但本样本 ground_truth 中无 eFax/HTML 相关字符串与任何跨样本证据，该关联不可验证；`Script/Text`、`无签名 (id=N/A)` 等签名结论亦无 ground_truth 数据支撑。
<!-- CLAUDE_AUDIT_END -->
