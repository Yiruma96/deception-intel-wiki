---
title: "[sample] WebPhish_SVG_PowerApps365_a7184bef（2025-10 SVG滥用微软官方powerappsportals.com托管仿冒M365登录+双端UA分流）"
category: 密码框诱导
platform: Web/SVG
family: SVG-PowerAppsM365Phish
sha256: a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892
first_seen: 2025-10-21
parent_event: "[[[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7184bef39523bef\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip"
attack_surface: ["browser_svg_phish_redirector", "legitimate_microsoft_cloud_hosting_phish"]
coercion_mechanisms: ["hr_payment_and_benefits_chart_lure", "device_adaptive_mobile_desktop_viewer"]
evasion_techniques: ["microsoft_powerappsportals_subdomain_abuse", "typosquat_loginmicrosft365", "junk_padding_hash_evasion", "svg_mobile_ua_branching"]
solvable_layers: ["page-tagger", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-PowerAppsM365Phish]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] WebPhish_SVG_PowerApps365_a7184bef（2025-10 SVG滥用微软官方powerappsportals.com托管仿冒M365登录+双端UA分流）

> **一句话核心结论**：32 KB 薪酬福利主题 SVG 附件 `Revised _payment_and_Benefitschart.pdf______-.svg`，用大量重复 `Padding padding padding` 稀释哈希，按移动/桌面端 UA 分流并导向托管于微软官方云域名下的仿冒登录站 `loginmicrosft365[.]powerappsportals[.]com`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892` |
| 威胁家族 / 平台 | **SVG-PowerAppsM365Phish** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2025-10-21` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼]] |
| 原始样本名 / 体积 | `Revised _payment_and_Benefitschart.pdf______-.svg` / `32,409` 字节 |
| 本地样本实体路径 | [a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7184bef39523bef/a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7184bef39523bef\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg`) |
| 本地加密归档包（密码 `infected`） | [a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云主域 + 仿冒子域绕过信誉库**：跳转目标 `hxxps://loginmicrosft365[.]powerappsportals[.]com` 刻意漏写字母 `o`（`microsft365`）并寄生于微软合法主域 `powerappsportals.com` 之上，直接击穿传统主域白名单策略。
- **双端自适应展示与垃圾文本填充**：脚本用正则 `isMobile()` 区分手机与电脑端分别呈现 `"Click here to view document (Mobile device detected)"` 与 `"Loading secure content... (Desktop device detected)"`，尾部堆积数千字节 `Padding` 文本制造每封邮件唯一哈希。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别“薪酬福利假 `.pdf____-.svg` 伪文档 + 跳转 `powerappsportals.com` 拼写仿冒子域” | **直接命中** |
| `3B-Agent` | 校验真实企业 M365 SSO 登录绝不会托管于 `*.powerappsportals.com` 租户子域 | **直接命中** |
| `SG` | 检出 SVG 双扩展名伪装 + 子域编辑距离仿冒 `microsoft365` + 垃圾填充特征 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_phish_redirector`, `legitimate_microsoft_cloud_hosting_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`hr_payment_and_benefits_chart_lure`, `device_adaptive_mobile_desktop_viewer`
- **对抗规避手法（`evasion_techniques`）**：`microsoft_powerappsportals_subdomain_abuse`, `typosquat_loginmicrosft365`, `junk_padding_hash_evasion`, `svg_mobile_ua_branching`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `SG`
