---
title: "[sample] APT_HiddenLotus_UnicodePDF_49cef22b（APT32越南定向鱼叉：Unicode同形字.pℾf假PDF扩展名+有效苹果开发者签名）"
category: APT攻击
platform: macOS
family: HiddenLotus
sha256: 49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24
archive_sha256: 7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4
first_seen: Historical/LocalPool
parent_event: "[[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenLotus.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenLotus.zip"
attack_surface: ["macos_unicode_extension_spoofing", "macos_signed_trojanized_pdf_app", "macos_apt_implant"]
coercion_mechanisms: ["vietnamese_personnel_pdf_document_lure", "unicode_homoglyph_extension_deception"]
evasion_techniques: ["unicode_p_u213e_f_fake_pdf_extension", "valid_apple_developer_id_cert", "spoofed_com_apple_files_bundle_id", "lsui_element_dock_hiding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, HiddenLotus]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_HiddenLotus_UnicodePDF_49cef22b（APT32越南定向鱼叉：Unicode同形字.pℾf假PDF扩展名+有效苹果开发者签名）

> **一句话核心结论**：真实 Objective-See `HiddenLotus.zip` 实测样本（`49cef22b042a`），APT32 针对越南目标将恶意 `.app` 目录命名为 `Lê Thu Hà (HAEDC).pℾf`（以 Unicode 字符 `ℾ` U+213E 伪造 `.pdf` 视觉扩展名），且携有效苹果开发者证书 `Daniele Wong (J6DX2J9UCA)` 与伪造 `com.apple.files` 标识，堪称 macOS 跨字符集文件扩展名欺诈教科书样本。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24` |
| 归档包 SHA-256 / 体积 | `7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4` / `605,863` 字节（含 `8` 项） |
| 威胁家族 / 平台 / 来源池 | **HiddenLotus** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]] |
| 归档内核心路径 | `HiddenLotus/Le╠é Thu Ha╠Ç (HAEDC)` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Daniele  Wong (J6DX2J9UCA)` (`id=com.apple.files`) |
| Info.plist 关键属性 | `CFBundleIdentifier=com.apple.files` / `LSUIElement=True` |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d / infected`） | [HiddenLotus.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/HiddenLotus.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenLotus.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Unicode 字符欺诈伪造 `.pdf` 扩展名**：样本目录名实际为 `Lê Thu Hà (HAEDC).pℾf`（其中 `ℾ` 为 Unicode 符号 U+213E，视觉酷似字母 `d`，使受害者将整个 macOS 应用程序包误认作普通人事 PDF 文档双击打开）。
- **有效开发者签名 + 伪冒苹果系统 ID**：内部可执行体携真实苹果签名 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`，同时在 `Info.plist` 将 `CFBundleIdentifier` 伪造成 `com.apple.files` 并设 `LSUIElement=True` 彻底隐藏启动痕迹，内嵌真实 PDF 元数据头实现打开即展示掩护文档。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 应用包目录名含非 ASCII 同形扩展名 `.pℾf` + 个人开发者签名却冒用 `com.apple.files` BundleID | **直接命中** |
| `HSDR` | 监测 Finder 双击伪 PDF 名称应用包后后台静默隐藏启动并展示掩护文档 | **直接命中** |
| `3B-Agent` | 阻断含同形字欺骗扩展名的伪文档型可执行包直接放行 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_unicode_extension_spoofing`, `macos_signed_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`vietnamese_personnel_pdf_document_lure`, `unicode_homoglyph_extension_deception`
- **对抗规避手法（`evasion_techniques`）**：`unicode_p_u213e_f_fake_pdf_extension`, `valid_apple_developer_id_cert`, `spoofed_com_apple_files_bundle_id`, `lsui_element_dock_hiding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
