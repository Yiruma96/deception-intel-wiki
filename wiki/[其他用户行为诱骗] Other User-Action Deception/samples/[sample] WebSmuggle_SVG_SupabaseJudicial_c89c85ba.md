---
title: "[sample] WebSmuggle_SVG_SupabaseJudicial_c89c85ba（2025-10 哥伦比亚司法强制传票SVG滥用合法Supabase公有云存储投递）"
category: 高危权限诱导
platform: Web
family: LATAM-JudicialSVG
sha256: c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16
first_seen: 2025-10-02
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c89c85ba9ca68f8b\\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip"
attack_surface: ["browser_svg_smuggling", "cloud_storage_payload_hosting"]
coercion_mechanisms: ["judicial_summons_intimidation", "generated_official_uuid_timestamp"]
evasion_techniques: ["legitimate_supabase_hosting", "uuid_timestamp_padding", "large_embedded_image_bloat"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-JudicialSVG]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为纯明文 XML SVG，其中 URL、UUID 注释与 base64 内嵌图像均可直接静态解析，不存在加密或加壳边界，因此 SG 静态层具备可解性。
- **落盘二进制精确校验**：`SHA-256 = c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c89c85ba9ca68f8b/c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg)

**实证复核摘要**：该样本为 780,418 字节的纯文本 SVG（SHA-256 与文件一致），内部以 base64 PNG 呈现拉美司法强制传票图像，并通过超链接指向 Supabase 公有存储上的'司法强制通知'路径，属于滥用合法云存储与图片超链接的浏览器点击走私诱导。字节层未见密码输入框或登录表单（has_pwd_input=false），原'高危权限诱导'归类与实测诱骗形态不符，应改标为 Web 点击跳转诱导子轨。SVG 为明文 XML，URL、UUID 填充与内嵌图像均可静态核验；但 Supabase 目的页面内容未包含在 ground_truth 中，后续载荷行为无法在本样本层面静态证实。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与标题一致，体积为 780,418 字节；该 SVG 以 base64 PNG 承载图像，并在 text_tail 处以 `</a>` 闭合，构成'图片即超链接'的点击走私结构。
- 样本的 urls 数组仅有一条：`hxxps://yyjkskopdckknlrflfkz[.]supabase[.]co/storage/v1/object/public/notificaciones%20juridicas%20coactivas/Notificacion_electronica_convocat`，该地址托管于合法的 Supabase 公有存储，路径中含有西语'司法强制通知'的语义。
- 注释与 metadata 含 `data-unique-id='e17a3279-83da-446d-b45e-f8a46a751a72'`、`Generado automáticamente: 2ff2c4b4-…`、`Generado: 15261006-… - Timestamp: 799473` 等随机 UUID 与时间戳填充；`has_pwd_input=false`，说明样本中没有密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 本地落盘文件仅以 SHA-256 命名（c89c85ba….svg），原报告声称的原始文件名 'Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones_Exp_vliul3o0.svg' 与 MalwareBazaar 捕获日期 2025-10-02 在 ground_truth 中均无字节佐证，属于无法核验的元数据。
- 样本字节层实际是司法传票主题的点击跳转 SVG（has_pwd_input=false），既无密码框，也无权限设置引导，原报告将其归入'高危权限诱导'与实测诱骗形态不符。
- 样本为纯明文 XML，但原报告 solvable_layers 并未列出 SG 静态层，对静态可解能力的判定偏保守。
<!-- CLAUDE_AUDIT_END -->
