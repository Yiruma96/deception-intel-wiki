---
title: "[sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（2025-12-08 商务紧急报告伪装DMG实样Urgent_report_final.dmg：2.83MB借文档命名封装可执行磁盘映像实施办公鱼叉）"
category: 高危权限诱导
platform: macOS/DMG
family: BusinessLure-DMG
sha256: 667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280
archive_sha256: e09d6ca9e18e84d036eaa43100498e5dcf1017d91fdc14ea4704fbd3f9da0694
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\667e278ef52fa525\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_document_masqueraded_dmg
  - macos_enterprise_spear_phish
coercion_mechanisms:
  - urgent_final_report_time_pressure_lure
evasion_techniques:
  - 2_83mb_document_named_unsigned_dmg
  - business_urgency_social_engineering
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] MetaStealer假冒商务甲方发送加密设计需求磁盘映像内藏PDF图标应用诱导企业Mac用户打开窃取钥匙串案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（2025-12-08 商务紧急报告伪装DMG实样Urgent_report_final.dmg：2.83MB借文档命名封装可执行磁盘映像实施办公鱼叉）

> **一句话画像**：**2025-12-08** 捕获的商务紧迫感鱼叉实样 **`Urgent_report_final.dmg`**（2.83 MB 无公证 DMG）：直接用职场高频文档文件名“紧急终版报告”命名 `.dmg` 磁盘映像，利用年底汇报截止压力诱使企业 Mac 员工误将其当作加密文档容器双击挂载并点开内嵌假 PDF 图标应用，触发钥匙串与企业凭据窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `BusinessLure-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Urgent_report_final.dmg` / `2025-12-08` / `2,834,592` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/667e278ef52fa525/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\667e278ef52fa525\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.dmg`) |
| 本地加密归档包（密码 `infected`） | [667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip`) |
| 挂载主事件档案 | [[[事件] MetaStealer假冒商务甲方发送加密设计需求磁盘映像内藏PDF图标应用诱导企业Mac用户打开窃取钥匙串案]] |

## 2. 实际攻击手法与静态逆向实证

- **“纯办公文档名 + `.dmg` 磁盘映像扩展名”极端格式错配**：正常商业报告应以 `.pdf`/`.docx`/`.xlsx` 交付，用 macOS 软件分发专用镜像 `.dmg` 承载“紧急报告”本身即构成极强恶意信号。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_document_masqueraded_dmg, macos_enterprise_spear_phish`
  - 诱导/胁迫机制：`urgent_final_report_time_pressure_lure`
  - 规避与对抗特征：`2_83mb_document_named_unsigned_dmg, business_urgency_social_engineering`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接标记文件名具备典型办公文档语义（`report`/`invoice`/`contract`/`salary`）却为无公证 `.dmg` 可执行磁盘映像的鱼叉样本。
  - **HSDR（高敏行为识别）**：拦截由文档命名 DMG 挂载运行后弹出的系统密码框或敏感数据读取。
  - **3B-Agent**：在双击打开 `Urgent_report_final.dmg` 时明确提示“该文件系应用程序磁盘镜像而非文档”。
