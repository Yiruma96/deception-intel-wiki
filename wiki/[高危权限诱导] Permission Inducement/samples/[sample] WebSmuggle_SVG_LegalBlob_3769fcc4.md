---
title: "[sample] WebSmuggle_SVG_LegalBlob_3769fcc4（2026-05 986KB拉美刑事法律文书加密数组SVG离线Blob走私样本）"
category: 高危权限诱导
platform: Web/SVG
family: LATAM-EncryptedSVGSmuggle
sha256: 3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710
first_seen: 2026-05-13
parent_event: "[[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3769fcc4a7117709\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip"
attack_surface: ["browser_svg_html_smuggling"]
coercion_mechanisms: ["criminal_legal_measures_summons_lure"]
evasion_techniques: ["cdata_encrypted_string_array_obfuscation", "client_side_atob_blob_assembly", "zero_external_network_urls", "986kb_embedded_payload"]
solvable_layers: ["SG", "HSDR", "page-tagger"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-EncryptedSVGSmuggle]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] WebSmuggle_SVG_LegalBlob_3769fcc4（2026-05 986KB拉美刑事法律文书加密数组SVG离线Blob走私样本）

> **一句话核心结论**：2026-05-13 捕获的 986 KB 刑事措施通知主题 SVG（`SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg`），全程零可见文本、零外链 URL，以 `<![CDATA[...]]>` 单次防重入锁与加密字符串数组在浏览器内存 `atob` + `Blob` 拼装释放恶意归档。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710` |
| 威胁家族 / 平台 | **LATAM-EncryptedSVGSmuggle** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2026-05-13` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始样本名 / 体积 | `SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg` / `985,965` 字节 |
| 静态脚本与结构特征 | `atob, blob_smuggle` |
| 本地样本实体路径 | [3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3769fcc4a7117709/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3769fcc4a7117709\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg`) |
| 本地加密归档包（密码 `infected`） | [3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **全离线加密数组走私**：SVG 内几乎全部体积为混淆字符串数组 `_0x`，配合 `if (window._AaRdxzES) return; window._AaRdxzES = true;` 防止重复触发，浏览器打开即在客户端本地还原二进制 Blob 触发下载，完全绕过网络代理文件检测。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 近 1 MB 无正常矢量图形却包含超大 CDATA 加密数组与 `atob`/`Blob` 构造的 SVG 文件 | **直接命中** |
| `HSDR` | 拦截浏览器由 `file://` 或 SVG `blob:` 内存合成直接落盘高危压缩包/脚本 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_html_smuggling`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`criminal_legal_measures_summons_lure`
- **对抗规避手法（`evasion_techniques`）**：`cdata_encrypted_string_array_obfuscation`, `client_side_atob_blob_assembly`, `zero_external_network_urls`, `986kb_embedded_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`
