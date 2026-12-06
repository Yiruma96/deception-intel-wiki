---
title: "[sample] APT_SideCopy_PolyglotEmbeddedPDF_MshtaTarLNK_324ab6f3（南亚SideCopy APT 1.43MB多态内嵌真PDF快捷方式Homosexuality - Reforms pdf.lnk：内嵌PDF-1.7真诱饵+远端word.ico图标+mshta与tar联合加载）"
category: APT攻击
platform: Windows/LNK
family: SideCopy-APT
sha256: 324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23
archive_sha256: d818f3138a1cf43789e8a60215a3ac2dfd200d9dec468d2a03a84888c1d46fb1
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\324ab6f36d61a5a8\324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_bloated_polyglot_lnk_dropper
  - windows_lolbin_mshta_tar_chain
coercion_mechanisms:
  - social_policy_reforms_pdf_decoy_distraction
  - remote_hosted_word_ico_icon_spoof
evasion_techniques:
  - 1_43mb_embedded_pdf_1_7_polyglot_lnk
  - remote_https_icon_location_fingerprint
  - mshta_plus_tar_exe_chain
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] SideCopy利用虚构社交账号与防务公文快捷方式诱导双击植入ActionRAT远控案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] APT_SideCopy_PolyglotEmbeddedPDF_MshtaTarLNK_324ab6f3（南亚SideCopy APT 1.43MB多态内嵌真PDF快捷方式Homosexuality - Reforms pdf.lnk：内嵌PDF-1.7真诱饵+远端word.ico图标+mshta与tar联合加载）

> **一句话画像**：南亚 **SideCopy APT** 典型 **1.43 MB 多态复合体 LNK 实样** `Homosexuality - Reforms pdf.lnk`：文件尾部直接拼接由 `Microsoft: Print To PDF` 生成的完整 **`%PDF-1.7`** 真诱饵文档（使体积膨胀至常规快捷方式的 700 倍），不仅在图标字段罕见引用远端服务器图标 `hxxps://masterrealtors[.]in/.../word[.]ico`（可用于被动统计目标预览回连），还通过 `mshta.exe` 串联 `tar.exe` 实现远端载荷拉取解压与真 PDF 展示同步执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `SideCopy-APT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Homosexuality - Reforms pdf.lnk` / `2023-11-30` / `1,434,394` 字节 |
| 文件形态 / 静态特征标记 | `lnk` / `doc_or_finance_lure` |
| 本地解包实体路径 | [324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/324ab6f36d61a5a8/324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\324ab6f36d61a5a8\324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.lnk`) |
| 本地加密归档包（密码 `infected`） | [324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\324ab6f36d61a5a89992a267271f2b433e1cd595a54e262e04f91c0230c4be23.zip`) |
| 挂载主事件档案 | [[[APT] SideCopy利用虚构社交账号与防务公文快捷方式诱导双击植入ActionRAT远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **远端 HTTPS 图标回连 + 内嵌真 `%PDF-1.7` 双重战术**：静态提取 `IconLocation` 指向 `hxxps://masterrealtors[.]in/assets/css/files/db/acrcrn/word[.]ico`，即使目标尚未双击、仅在资源管理器浏览文件夹即可能触发图标请求暴露活跃主机；同时二进制内部直接携带完整 `%PDF-1.7` 降低双击后的怀疑度。
- **与同期 Kimsuky 8.91 MB 多态 LNK 跨区域呼应**：两起不同地域 APT 组织均采用“巨型膨胀 LNK 夹带真诱饵文档”战术，凸显 `SG` 对大体积快捷方式结构审计的跨组织通用价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_bloated_polyglot_lnk_dropper, windows_lolbin_mshta_tar_chain`
  - 诱导/胁迫机制：`social_policy_reforms_pdf_decoy_distraction, remote_hosted_word_ico_icon_spoof`
  - 规避与对抗特征：`1_43mb_embedded_pdf_1_7_polyglot_lnk, remote_https_icon_location_fingerprint, mshta_plus_tar_exe_chain`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「`.lnk` 体积超限（1.43 MB）且尾部包含 `%PDF-` 多态结构」+「图标位置指向外部 HTTP/HTTPS URL」+「目标直指 `mshta.exe` 并串联 `tar.exe`」三重强特征。
  - **HSDR（高敏行为识别）**：拦截 `mshta.exe` 从外部 URL 拉起脚本并派生 `tar.exe` 解压未知归档。
