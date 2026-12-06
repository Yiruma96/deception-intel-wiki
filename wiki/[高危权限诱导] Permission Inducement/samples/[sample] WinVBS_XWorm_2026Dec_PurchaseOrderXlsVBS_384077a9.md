---
title: "[sample] WinVBS_XWorm_2026Dec_PurchaseOrderXlsVBS_384077a9（2026-12-05 XWorm外贸采购单双扩展名Purchase order and company details_0303_xls.vbs：混淆VBScript与提权加载远控）"
category: 高危权限诱导
platform: Windows/VBS
family: XWorm
sha256: 384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d
archive_sha256: 3f8c85ffec232ed6331e934c6af07003150c160fc0af0089c9212c179a639a8a
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\384077a90363065c\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\384077a90363065c4d9a228528e1606689c60010e4c46e58bbb4736c1d61d28d.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_vbs_dropper
  - windows_uac_privilege_escalation
coercion_mechanisms:
  - b2b_purchase_order_company_details_xls_lure
evasion_techniques:
  - fake_xls_suffix_in_vbs_filename
  - 218kb_obfuscated_vbscript_padding
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] XWorm伪装字体Lua加载器与TA584多语种商务钓鱼远控链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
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
