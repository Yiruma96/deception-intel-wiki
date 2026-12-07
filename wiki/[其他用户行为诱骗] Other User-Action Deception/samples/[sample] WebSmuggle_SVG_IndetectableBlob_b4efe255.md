---
title: "[sample] WebSmuggle_SVG_IndetectableBlob_b4efe255（2026-04 634KB直白命名_indetectable.svg的十六进制噪音填充+Blob走私）"
category: 高危权限诱导
platform: Web
family: LATAM-EncryptedSVGSmuggle
sha256: b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91
first_seen: 2026-04-20
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b4efe255c4271f4d\\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip"
attack_surface: ["svg_embedded_js_smuggling", "cursor_triggered_client_download"]
coercion_mechanisms: ["runtime_rendered_lure_text"]
evasion_techniques: ["base64_obfuscated_js_array", "zero_opacity_hex_noise_nodes", "no_external_network_iocs"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-EncryptedSVGSmuggle]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebSmuggle_SVG_IndetectableBlob_b4efe255（2026-04 634KB直白命名_indetectable.svg的十六进制噪音填充+Blob走私）

> **一句话核心结论**：2026-04-20 捕获的 634 KB 拉美债务催收主题 SVG，攻击者甚至直接将文件名后缀保留为 `_indetectable.svg`（西语“免杀/不可检测”），在可见节点注入大量随机 6 位十六进制噪音词对抗特征统计，内嵌巨型 Base64 数组客户端 Blob 走私。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91` |
| 威胁家族 / 平台 | **LATAM-EncryptedSVGSmuggle** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2026-04-20` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始样本名 / 体积 | `NEXO OFICIAL DE REGISTRO DE CARTERA_indetectable.svg` / `634,313` 字节 |
| 静态脚本与结构特征 | `atob, blob_smuggle` |
| 本地样本实体路径 | [b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b4efe255c4271f4d/b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b4efe255c4271f4d\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg`) |
| 本地加密归档包（密码 `infected`） | [b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **免杀构建器痕迹与噪音对抗**：文件名 `NEXO OFICIAL DE REGISTRO DE CARTERA_indetectable.svg`（同日同批还捕获 `PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg`）暴露商业化免杀 SVG 生成器；文本区注入大量 `93bcec 27b71f 52260e...` 随机六位十六进制词干扰基于词频的静态模型，主体 `_XZnmLSdXZv` 数组完成本地 `atob` + `Blob` 释放。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 大体积 SVG 含随机 hex 噪音文本 + CDATA 巨型 Base64 数组 + `Blob` 走私 | **直接命中** |
| `HSDR` | 监测本地打开 SVG 后经 `blob:` 自动落盘可执行或加密压缩包 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_html_smuggling`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`debt_portfolio_registry_legal_lure`
- **对抗规避手法（`evasion_techniques`）**：`random_hex_token_noise_padding`, `cdata_base64_array_blob_smuggling`, `zero_external_network_urls`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 urls 为空、has_pwd_input 为 false，可见文本节点全为零透明度十六进制噪音，无明文诱骗文案、无登录框；SG 层缺乏可判定输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b4efe255c4271f4d/b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg)

**实证复核摘要**：该样本为经字节级核验的真实 SVG 文件，内部以 CDATA 脚本承载 Base64 字符串数组形式的混淆载荷，并在可见 DOM 中铺满零透明度十六进制噪音节点，属浏览器端走私/投递型载荷。但 ground_truth 中 urls 为空、无密码输入框，诱骗文案、投递目标与家族归属均无静态证据，只能确认其走私结构与混淆手法。其社会工程内容若存在亦由运行时脚本动态生成，静态侧无法还原，故判定不采信原MD中不可验证的诱骗主题与捕获元数据。

**本地磁盘实测证据锚点**：
- 文件魔数为 3c3f786d6c207665（即 "<?xml ve"），扩展名 .svg，实测体积 634,313 字节，SHA-256 与文件名一致，确为本地真实落盘文件。
- text_head 显示 `<script><![CDATA[` 内声明 `var _XZnmLSdXZv = [...]` 的 Base64 字符串数组，属客户端混淆载荷结构。
- text_tail 可见多个 `opacity='0'`/`fill='transparent'` 的 text/rect/circle/ellipse 节点，内容为 6 位十六进制串，构成特征统计对抗噪音；全文件 urls 为空、无密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD的债务催收/法律诱饵主题、原始文件名 NEXO OFICIAL DE REGISTRO DE CARTERA、2026-04-20 MalwareBazaar 捕获日期及 LATAM-EncryptedSVGSmuggle 家族归属，在 ground_truth 中均无对应字节或元数据支撑（file_name 仅为哈希、urls 为空）。
- 原MD将 SG 列入可解层，但实测无明文 URL、无诱骗 UI 文案、无密码输入框，SG 无可判定输入。
- 原MD称具备 atob/blob_smuggle 静态特征，ground_truth 仅证实存在 Base64 字符串数组，atob/Blob 调用未在实测片段中出现，未获验证。
<!-- CLAUDE_AUDIT_END -->
