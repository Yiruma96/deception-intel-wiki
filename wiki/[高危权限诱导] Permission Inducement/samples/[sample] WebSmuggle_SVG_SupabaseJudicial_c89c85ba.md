---
title: "[sample] WebSmuggle_SVG_SupabaseJudicial_c89c85ba（2025-10 哥伦比亚司法强制传票SVG滥用合法Supabase公有云存储投递）"
category: 高危权限诱导
platform: Web/SVG
family: LATAM-JudicialSVG
sha256: c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16
first_seen: 2025-10-02
parent_event: "[[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c89c85ba9ca68f8b\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip"
attack_surface: ["browser_svg_smuggling_and_cloud_drop", "judicial_summons_social_engineering"]
coercion_mechanisms: ["mandatory_court_summons_intimidation", "generated_uuid_official_stamp"]
evasion_techniques: ["legitimate_supabase_storage_hosting", "dynamic_uuid_timestamp_padding", "780kb_bloated_svg_attachment"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-JudicialSVG]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] WebSmuggle_SVG_SupabaseJudicial_c89c85ba（2025-10 哥伦比亚司法强制传票SVG滥用合法Supabase公有云存储投递）

> **一句话核心结论**：780 KB 拉美司法强制出庭传票主题 SVG（`Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones...svg`），伪造官方生成 UUID 与时间戳，借合法云后端平台 **Supabase Public Storage** 托管恶意电子通知载荷以绕过域名信誉拦截。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16` |
| 威胁家族 / 平台 | **LATAM-JudicialSVG** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2025-10-02` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始样本名 / 体积 | `Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones_Exp_vliul3o0.svg` / `780,418` 字节 |
| 本地样本实体路径 | [c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c89c85ba9ca68f8b/c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c89c85ba9ca68f8b\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg`) |
| 本地加密归档包（密码 `infected`） | [c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **权威司法恐吓 + 合法云存储滥用**：文件名宣称“强制到庭传票”，正文标注 `Generado: 15261006-9f70-4745-87ad-4c462d899559 - Timestamp: 799473` 制造每封唯一文件指纹，核心下载链接直接指向合法云对象存储 `hxxps://yyjkskopdckknlrflfkz[.]supabase[.]co/storage/v1/object/public/notificaciones%20juridicas%20coactivas/Notificacion_electronica_convocat...`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` / `3B-Agent` | 识别司法传票 SVG 附件引导从第三方开发者云桶 `supabase.co` 下载执行可疑通知文档 | **直接命中** |
| `HSDR` | 拦截自浏览器下载运行来自云对象存储的压缩包/可执行脚本或 LNK/MSI 载荷 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_smuggling_and_cloud_drop`, `judicial_summons_social_engineering`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`mandatory_court_summons_intimidation`, `generated_uuid_official_stamp`
- **对抗规避手法（`evasion_techniques`）**：`legitimate_supabase_storage_hosting`, `dynamic_uuid_timestamp_padding`, `780kb_bloated_svg_attachment`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`
