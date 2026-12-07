---
title: "[sample] WinVBS_DCRat_2026Nov_4MB_OOPCoverageValidator_c69c9c88（2026-11-19 DCRat 4.49MB面向对象伪装脚本sostener1.vbs：疑似LLM编写Class CoverageValidator测试类掩护巨量Base64远控）"
category: 高危权限诱导
platform: Windows
family: DCRat
sha256: c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1
archive_sha256: 9e4965249769f5dd1e10107641fe5a40c083fc463f35beb53d4847296c0f1e6f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c69c9c88311a058b\\c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_vbs_dropper", "powershell_base64_memory_execution", "programdata_payload_staging"]
coercion_mechanisms: ["none_observed_silent_execution"]
evasion_techniques: ["oop_class_wrapper_masquerading_as_coverage_tool", "double_base64_powershell_encoding", "large_file_padding_4_49mb"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinVBS_DCRat_2026Nov_4MB_OOPCoverageValidator_c69c9c88（2026-11-19 DCRat 4.49MB面向对象伪装脚本sostener1.vbs：疑似LLM编写Class CoverageValidator测试类掩护巨量Base64远控）

> **一句话画像**：**2026-11-19** 捕获的 **4.49 MB 面向对象伪装 `DCRat` VBScript 实样 `sostener1.vbs`**：彻底摒弃传统散乱脚本混淆，使用规范软件工程注释框与 VBScript 类封装 **`Class CoverageValidator / Private m_shell / Private m_fso / Private m_stage`** 伪装成自动化测试覆盖率校验工具，实则在类方法内封装 4 MB+ Base64 载荷并调起 `WScript.Shell` + `PowerShell` 部署 `DCRat`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/VBS` / `DCRat` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `sostener1.vbs` / `2026-11-19` / `4,493,328` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `powershell, wscript.shell, createobject, frombase64string` |
| 本地解包实体路径 | [c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c69c9c88311a058b/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c69c9c88311a058b\c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs`) |
| 本地加密归档包（密码 `infected`） | [c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.zip`) |
| 挂载主事件档案 | [[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **与 Wave 33 `KMK` `.wsf`（`buildContext`）跨家族呼应的“LLM 整洁面向对象伪装”趋势**：短短一周内分别在 `FormBook`/`VIPKeylogger` `.wsf` 与 `DCRat` `.vbs` 中实测到高度规范的工程类与注释框伪装，印证基于语义/AST API 行为链检测的迫切性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_oop_vbs_dropper, windows_powershell_memory_rat`
  - 诱导/胁迫机制：`spanish_sostener_document_or_support_vbs_lure`
  - 规避与对抗特征：`4_49mb_llm_style_oop_class_coveragevalidator_vbs, private_member_encapsulated_base64_powershell`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：跳过表面类命名（`CoverageValidator`），直接检出 4.5 MB 超大 `.vbs` 内含 `WScript.Shell` + `FromBase64String` + `PowerShell` 组合。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 派生编码 PowerShell 内存注入 `DCRat`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 磁盘实样为明文 VBScript，头尾字节可直接抽取 Class 封装、WScript.Shell/Scripting.FileSystemObject 及双层 Base64 PowerShell 执行链，SG 静态层可解；仅 4.49MB 内嵌 Base64 主体未展开，家族与 C2 归因受限。
- **落盘二进制精确校验**：`SHA-256 = c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c69c9c88311a058b/c69c9c88311a058b9f62a06450dbb15b6fef2b1ba580a936d89e7bbb19d741b1.vbs)

**实证复核摘要**：本次核查严格基于磁盘实样的头尾真实字节与哈希：该文件为 4,493,328 字节明文 VBScript，以 Class CoverageValidator 封装 WScript.Shell 与 Scripting.FileSystemObject，将内容写入 C:\ProgramData\edr_marker[.]b64/bat 后执行双层 Base64 编码的 PowerShell 载荷，构成典型的静默 RAT/窃密投递链。样本无假密码框、无网页登录框、无 UAC 或设置页诱导，也未发现任何可见 URL 或西班牙语社工诱饵，原报告将其归入『高危权限诱导』及 DCRat 家族缺乏 ground_truth 字节支撑。由于 4.49MB 中绝大部分 Base64 主体未展开解码，内部 C2 与家族归因不可静态验证，本节仅能诚实标注该分析边界。

**本地磁盘实测证据锚点**：
- 磁盘实样 4,493,328 字节，SHA-256 与样本一致（c69c9c88…d741b1），magic `27 20 3d 3d` 即注释框 `' ====`，确证为明文 VBScript 而非二进制封装。
- text_head 实测含 `Class CoverageValidator`，并 `CreateObject("WScript.Shell")`、`CreateObject("Scripting.FileSystemObject")`，两级暂存路径为 `C:\ProgramData\edr_marker[.]b64` 与 `C:\ProgramData\edr_marker[.]bat`。
- text_tail 结束于 `validator[.]ExecuteChain() Set validator = Nothing`；其前 Base64 串解码为 `[Convert]::FromBase64String` 嵌套 `[Text.Encoding]::UTF8.GetString` 并经 `[ScriptBlock]::Create(...).Invoke()` 的内存执行链。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言 DCRat 家族与 PowerShell 内存远控，但 ground_truth 明文仅可验证通用 VBS→Base64→PowerShell 执行链，未见 DCRat 专属标识、C2 域名或隧道字符串，4.49MB Base64 主体亦未展开，家族归因不可静态证实。
- 原 MD 的『西班牙 sostener 文档或支持诱饵』缺乏字节支撑：ground_truth 的 urls 为空数组、has_pwd_input 为 false，text_head/text_tail 中无任何西班牙语社工文案或诱饵文档内容。
- 原 MD 将样本归入『高危权限诱导』，但已核验的头尾字节中未见假密码框、UAC/设置页引导或用户交互提示，实际行为是静默写入 ProgramData 并执行编码 PowerShell，目录归属应改为后台投递子赛道。
<!-- CLAUDE_AUDIT_END -->
