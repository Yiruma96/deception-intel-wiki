---
title: "[sample] WinBAT_RemcosRAT_2026Dec_MaybankPaymentAdvice_ea691f48（2026-12-01 马来亚银行汇款通知双扩展名Maybank_PaymentAdviceCopy.pdf.bat：goto跳过伪装System Diagnostics演示注释段执行Remcos载荷）"
category: 密码框诱导
platform: Windows/BAT
family: RemcosRAT
sha256: ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe
archive_sha256: 7b1de6de598a31c69d7bdab3340e50849b0721b6d6cf881f0f67569f26a80129
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ea691f48de38a7b3\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ea691f48de38a7b3e07c8a24fb993fe9d48a6b0d1fc3c85f1991b709e525abfe.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_batch_double_ext_finance_lure
  - windows_powershell_memory_rat
coercion_mechanisms:
  - malaysian_maybank_payment_advice_copy_pdf_bat_lure
evasion_techniques:
  - goto_skipverify_benign_diagnostics_decoy_block
  - double_extension_pdf_bat_spoofing
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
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
