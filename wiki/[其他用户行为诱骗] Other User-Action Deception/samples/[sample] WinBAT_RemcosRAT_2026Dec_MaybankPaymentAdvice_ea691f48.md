---
title: "[sample] WinBAT_RemcosRAT_2026Dec_MaybankPaymentAdvice_ea691f48（2026-12-01 马来亚银行汇款通知双扩展名Maybank_PaymentAdviceCopy.pdf.bat：goto跳过伪装System Diagnostics演示注释段执行Remcos载荷）"
category: 密码框诱导
platform: Windows
family: RemcosRAT
sha256: ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe
archive_sha256: 7b1de6de598a31c69d7bdab3340e50849b0721b6d6cf881f0f67569f26a80129
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ea691f48de38a7b3\\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_batch_console_decoy", "plaintext_batch_dropper"]
coercion_mechanisms: ["fake_system_diagnostics_console"]
evasion_techniques: ["goto_skip_decoy_block", "unreachable_demo_code_padding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinBAT_RemcosRAT_2026Dec_MaybankPaymentAdvice_ea691f48（2026-12-01 马来亚银行汇款通知双扩展名Maybank_PaymentAdviceCopy.pdf.bat：goto跳过伪装System Diagnostics演示注释段执行Remcos载荷）

> **一句话画像**：**2026-12-01** 捕获的东南亚银行主题 `RemcosRAT` 实样 **`Maybank_PaymentAdviceCopy.pdf.bat`**（30.9 KB，瞄准马来西亚最大银行 Maybank 商业客户）：借 `.pdf.bat` 双扩展名冒充银行汇款回单副本，脚本开头立即用 **`goto :skipVerify`** 跳过一段精心伪造的 **`:: System Diagnostics - DEMO ONLY`** 良性死代码块以迷惑静态头部扫描器与人工速览，直接跳转执行后段 PowerShell 内存远控窃密载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/BAT` / `RemcosRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Maybank_PaymentAdviceCopy.pdf.bat` / `2026-12-01` / `30,914` 字节 |
| 文件形态 / 静态特征命中 | `bat` / `powershell, iex` |
| 本地解包实体路径 | [ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ea691f48de38a7b3/ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ea691f48de38a7b3\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat`) |
| 本地加密归档包（密码 `infected`） | [ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip`) |
| 挂载主事件档案 | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **死代码良性诱饵块（Dead-Code Decoy）规避头部特征检查**：与同波 `BANORTE.js`（假 Godot 许可头）及 `UPDATED_SALARY_202627.bat`（假 CI/CD 发布头）共同实证 2026 年末脚本恶意软件普遍在文件前部铺设良性开发/诊断注释绕过浅层前缀检测。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_batch_double_ext_finance_lure, windows_powershell_memory_rat`
  - 诱导/胁迫机制：`malaysian_maybank_payment_advice_copy_pdf_bat_lure`
  - 规避与对抗特征：`goto_skipverify_benign_diagnostics_decoy_block, double_extension_pdf_bat_spoofing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出银行付款回单双扩展名 `.pdf.bat` + `goto` 跳过开头死代码块直连编码 PowerShell 执行原语。
  - **HSDR（高敏行为识别）**：拦截 `cmd.exe` 由下载/邮件目录拉起无文件 `RemcosRAT` 窃取财务凭据。
  - **3B-Agent**：结合 Maybank 银行汇款单语境拦截可执行批处理伪装附件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 纯文本 BAT 可直接静态读取，`goto :skipVerify` 与伪诊断字符串可作静态特征，但 ground_truth 仅覆盖首尾，载荷中段未纳入本批次验证。
- **落盘二进制精确校验**：`SHA-256 = ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ea691f48de38a7b3/ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat)

**实证复核摘要**：样本为 30,914 字节纯文本 BAT，首尾实测均为伪装 System Diagnostics / Maintenance 控制台演示代码，开头以 `goto :skipVerify` 跳过良性诊断段，呈现典型的诱饵填充与执行流分离结构。但 ground_truth 仅覆盖首尾节选，未出现 PowerShell、Remcos 或外联 URL，原报告的家族归属与载荷行为无法在本批次字节中验证，静态边界止于表层脚本编排。样本不含任何密码输入 UI，不符密码框诱导口径，应改列后台静默投递子轨。

**本地磁盘实测证据锚点**：
- 实样真实落盘，30,914 字节，SHA-256 与文件名一致，首 8 字节 `40 65 63 68 6f 20 6f 66`（`@echo of`）确认纯文本 BAT。
- text_head 实测含 `goto :skipVerify` 与 `:: System Diagnostics - DEMO ONLY` 伪装诊断段；text_tail 以 `:skipCheck`、`END OF MAINTENANCE CONSOLE BLOCK` 收尾。
- ground_truth 中 urls 为空、has_pwd_input 为 false，未见密码输入框、网页登录框或任何外联地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 `goto :skipVerify` 后执行 PowerShell 内存 Remcos 载荷，但 ground_truth 抽取的首尾字节均只见 System Diagnostics / Maintenance 演示块，无 PowerShell、iex、Remcos 或任何 URL 可核验。
- MD 原始文件名 `Maybank_PaymentAdviceCopy.pdf.bat` 与 2026-12-01 捕获时间在 ground_truth 中无对应字段，落盘名仅为哈希 .bat，银行主题与双扩展名说法无法由实测字节证实。
- 家族 RemcosRAT 与 attack_surface 中 windows_powershell_memory_rat 缺乏本批次可验证字符串支撑；text_tail 反而以 `:skipCheck` 与 `END OF MAINTENANCE CONSOLE BLOCK` 等不可达演示代码收尾。
<!-- CLAUDE_AUDIT_END -->
