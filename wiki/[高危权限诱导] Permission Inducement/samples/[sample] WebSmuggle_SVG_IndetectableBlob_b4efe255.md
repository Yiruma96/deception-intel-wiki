---
title: "[sample] WebSmuggle_SVG_IndetectableBlob_b4efe255（2026-04 634KB直白命名_indetectable.svg的十六进制噪音填充+Blob走私）"
category: 高危权限诱导
platform: Web/SVG
family: LATAM-EncryptedSVGSmuggle
sha256: b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91
first_seen: 2026-04-20
parent_event: "[[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b4efe255c4271f4d\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip"
attack_surface: ["browser_svg_html_smuggling"]
coercion_mechanisms: ["debt_portfolio_registry_legal_lure"]
evasion_techniques: ["random_hex_token_noise_padding", "cdata_base64_array_blob_smuggling", "zero_external_network_urls"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 高危权限诱导, LATAM-EncryptedSVGSmuggle]
created: 2026-12-06
updated: 2026-12-06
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
