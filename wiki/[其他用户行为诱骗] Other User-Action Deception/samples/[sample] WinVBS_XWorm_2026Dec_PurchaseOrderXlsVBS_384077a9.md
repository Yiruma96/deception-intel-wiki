---
title: "[sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9（2026-12-05 XWorm外贸采购单双扩展名Purchase order and company details_0303_xls.vbs：混淆VBScript与提权加载远控）"
category: 高危权限诱导
platform: Windows
family: XWorm
sha256: 384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d
archive_sha256: 3f8c85ffec232ed6331e934c6af07003150c160fc0af0089c9212c179a639a8a
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\384077a90363065c\\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_wscript_vbs_dropper", "script_host_execution"]
coercion_mechanisms: ["filename_based_document_lure"]
evasion_techniques: ["script_level_obfuscation", "encoded_payload_blob", "size_padding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9（2026-12-05 XWorm外贸采购单双扩展名Purchase order and company details_0303_xls.vbs：混淆VBScript与提权加载远控）

> **一句话画像**：**2026-12-05** 最新捕获的 `XWorm` 商贸钓鱼 VBScript 实样 `Purchase order and company details_0303_xls.vbs`（218.9 KB）：在超长英文采购单文件名末尾嵌入 `_xls` 混淆视觉预期，正文以大规模脚本混淆包裹 `WScript` / `CreateObject` 与提权执行链，诱导外贸财务双击运行后落地 `XWorm` 远控窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/VBS` / `XWorm` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Purchase order and company details_0303_xls.vbs` / `2026-12-05` / `218,947` 字节 |
| 文件形态 / 静态特征标记 | `vbs` / `script_obfuscation, uac_elevation, doc_or_finance_lure` |
| 本地解包实体路径 | [384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/384077a90363065c/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\384077a90363065c\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs`) |
| 本地加密归档包（密码 `infected`） | [384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip`) |
| 挂载主事件档案 | [[[事件] XWorm伪装字体Lua加载器与TA584多语种商务钓鱼远控链]] |

## 2. 实际攻击手法与静态逆向实证

- **商贸附件视觉伪装 + 体积膨胀混淆**：利用 48 字符超长文件名将真实 `.vbs` 扩展名推至视觉边缘并用 `_xls` 暗示电子表格，218 KB 混淆文本掺杂大量编码块规避简单字符串查杀。
- **WSH COM 对象链 + 提权诱导**：静态命中 `wscript`、`CreateObject` 与提权相关逻辑，双击即脱离正常电子表格查看流程转入系统脚本引擎。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_vbs_dropper, windows_uac_privilege_escalation`
  - 诱导/胁迫机制：`b2b_purchase_order_company_details_xls_lure`
  - 规避与对抗特征：`fake_xls_suffix_in_vbs_filename, 218kb_obfuscated_vbscript_padding`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出含 `_xls`/`_pdf`/`_doc` 伪后缀且体积超常规的强混淆 `.vbs` 附件，结合 COM 对象创建特征拦截。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 从邮件/下载临时目录启动后发起的 UAC 提权或二阶段 `XWorm` 载荷拉取。
  - **3B-Agent**：对照“采购单/公司详情”办公文档语境与实际脚本解释器执行行为，立即预警拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本文本为明文 VBScript（magic 为 'Dim Curr'），并非加密、加壳或无法读取内容的不透明二进制；静态层可直接读取其混淆结构与尾部编码块，因此保留 SG 静态层，但仅限脚本表层特征。
- **落盘二进制精确校验**：`SHA-256 = 384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/384077a90363065c/384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs)

**实证复核摘要**：该样本是 218,947 字节的明文 VBScript，以 WScript 脚本形态承载约 200KB 级随机化标识符混淆与尾部落的编码数据块，属于典型的静默脚本投递器（dropper/loader）：它不包含假密码弹窗、网页登录框或覆盖层，因此并非 UI 诱骗。必须诚实界定静态边界：混淆载荷未被解出，ground_truth 未提取到任何 URL 或外联地址，原文 MD 中的 XWorm 家族归属与 UAC 提权链均无法由本地字节证实，只能保留“高度混淆的 VBScript 投递脚本”这一可验证结论，其余 IOC 与行为描述应降级为待动态确认。

**本地磁盘实测证据锚点**：
- 实样 SHA-256（384077a9…）与文件名中的哈希值一致，体积为 218,947 字节，magic 为 'Dim Curr'，确认是明文 VBScript 文本，不是二进制可执行体。
- 文本头部由随机化标识符与填充常量构成（如 CurrentTarget2082、ActiveStore6048、InnerContext8245），尾部为可打印字符伪装的编码数据块，呈现典型的脚本级混淆与填充特征。
- ground_truth 中 urls 为空、has_pwd_input 为 false，在静态可见范围内未提取到任何 URL，也没有密码输入逻辑。

**自查纠偏记录（较旧版报告修正项）**：
- 原文 MD 宣称的“UAC 提权执行链”与“落地 XWorm 远控窃密”无法在 ground_truth 中验证：urls 为空数组，没有任何外联地址、第二阶段载荷或家族签名证据。
- 家族标签 XWorm 只能视为来源池标注，不能当作本地字节已证实的结论；尾部编码块未解出，实际投放载荷类型（RAT 或窃密）目前尚未确认。
- 原文 MD 所称的 `_xls.vbs` 双扩展名诱导在磁盘实体上已被哈希名覆盖（file_name 即 sha256），因此无法从本地字节复核该双扩展名。
<!-- CLAUDE_AUDIT_END -->
