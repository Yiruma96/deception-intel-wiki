---
title: "[sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32（2026-12-05 RemcosRAT 492KB大小写随机混淆隐身HTA实样：<Hta:APplicaTiON ShOWinTaSkbaR="NO">绕过大小写敏感规则）"
category: 高危权限诱导
platform: Windows/HTA
family: RemcosRAT
sha256: 0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170
archive_sha256: 7aa2d04e9fbd959709b21b02e6db2cd4ca14ac9ae00e86e76dc873df5eef1225
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0770df32caaebb9d\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_mshta_application_execution
  - windows_rat_deployment
coercion_mechanisms:
  - b2b_invoice_or_doc_hta_attachment_lure
evasion_techniques:
  - case_randomized_hta_application_tag_shOwiNTaSkbAr
  - 492kb_obfuscated_jscript_hta_payload
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32（2026-12-05 RemcosRAT 492KB大小写随机混淆隐身HTA实样：<Hta:APplicaTiON ShOWinTaSkbaR="NO">绕过大小写敏感规则）

> **一句话画像**：**2026-12-05** 捕获的 **492.0 KB 大小写随机混淆 `RemcosRAT` HTA 实样**（`0770df32caae`，同期姐妹变体 `givingmebest.hta` `b58a364b` 475 KB 高度同源）：利用 HTML/HTA 解析器不区分大小写的特性将隐身标签彻底随机化为 **`<Hta:APplicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />`**，专用于绕过区分大小写的低级 YARA/网关规则并在无任务栏隐身窗内展开 492 KB 混淆脚本释放远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/HTA` / `RemcosRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `0770df32caaebb9d.hta` / `2026-12-05` / `491,968` 字节 |
| 文件形态 / 静态特征命中 | `hta` / `hta_hidden_window, script_obfuscation, doc_or_finance_lure` |
| 本地解包实体路径 | [0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0770df32caaebb9d/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0770df32caaebb9d\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta`) |
| 本地加密归档包（密码 `infected`） | [0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip`) |
| 挂载主事件档案 | [[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **同日双变体（`0770df32` vs `Cleanest.hta` `738c0c31`）精准对照**：证明 2026-12 `RemcosRAT` 同时活跃着“7.6 KB 规范大写 `System Uptime` 隐身 HTA”与“492 KB 大小写随机化混淆 HTA”两套生成器。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_mshta_application_execution, windows_rat_deployment`
  - 诱导/胁迫机制：`b2b_invoice_or_doc_hta_attachment_lure`
  - 规避与对抗特征：`case_randomized_hta_application_tag_shOwiNTaSkbAr, 492kb_obfuscated_jscript_hta_payload`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对 HTA 标签强制执行大小写无关正则匹配，直接命中 `border=none + caption=no + showintaskbar=no` 隐身三联属性 + 492 KB 强混淆脚本。
  - **HSDR（高敏行为识别）**：拦截 `mshta.exe` 无窗运行并落地/注入 `RemcosRAT`。
