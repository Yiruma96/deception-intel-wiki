---
title: "[sample] ClickFix_SVG_ChromeAwSnap_2775c1d2（2025-11 2.1KB法院传票Court-Order.svg内嵌假Chrome Aw, Snap!崩溃页诱导Win+R）"
category: ClickFix
platform: Web/SVG
family: ClickFix-SVGAwSnap
sha256: 2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089
first_seen: 2025-11-13
parent_event: "[[[事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2775c1d2171875e4\2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip"
attack_surface: ["browser_svg_foreignobject_clickfix", "windows_run_dialog_social_engineering"]
coercion_mechanisms: ["court_order_attachment_lure", "fake_chrome_aw_snap_crash_page", "missing_graphics_driver_win_r_cmd_coaching"]
evasion_techniques: ["compact_2kb_svg_attachment", "svg_foreignobject_browser_ui_spoof"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, ClickFix, ClickFix-SVGAwSnap]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] ClickFix_SVG_ChromeAwSnap_2775c1d2（2025-11 2.1KB法院传票Court-Order.svg内嵌假Chrome Aw, Snap!崩溃页诱导Win+R）

> **一句话核心结论**：2025-11-13 捕获的 2,153 字节精巧 ClickFix SVG 附件 `Court-Order.svg`，利用 `<svg><foreignObject>` 在浏览器内精准伪造 Google Chrome 经典崩溃页 `Aw, Snap!`，谎称“缺少图形驱动导致法院文件崩溃”，分步教学诱导受害者按 `Windows key + R` 并键入 `cmd` 执行远控载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089` |
| 威胁家族 / 平台 | **ClickFix-SVGAwSnap** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2025-11-13` |
| 归属主线 / 挂接母页 | ClickFix / [[[事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate]] |
| 原始样本名 / 体积 | `Court-Order.svg` / `2,153` 字节 |
| 静态脚本与结构特征 | `svg_foreignObject, win_script_exec` |
| 本地样本实体路径 | [2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2775c1d2171875e4/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2775c1d2171875e4\2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.svg`) |
| 本地加密归档包（密码 `infected`） | [2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **SVG 载体承载浏览器崩溃 ClickFix**：附件以 `Court-Order.svg` 制造司法紧迫感，打开后呈现高仿 Chrome 故障页 `"Google Chrome — Aw, Snap! This webpage uses advanced graphics. To view this content, install the missing graphics driver. To fix this issue: 1. Press Windows key + R 2. Type 'cmd' and press..."`。
- **对评审委员会的代表性价值**：将“SVG 附件绕过邮件过滤 + 假 Chrome 崩溃 UI + ClickFix 运行框社工”三类高频技术融合于仅 2.1 KB 文件中，验证 `page-tagger + 3B-Agent` 跨形态语义识别的必要性。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别 SVG 渲染页高仿 Chrome `Aw, Snap!` 崩溃界面并含 `Windows key + R` + `cmd` 修复步骤 | **直接命中** |
| `HSDR` | 监测刚打开浏览器 SVG 后短时间内 `Win+R` 运行框拉起 `cmd`/恶意命令 | **直接命中** |
| `3B-Agent` | 识破“浏览器崩溃需手动按 Win+R 输 cmd 装显卡驱动”这一反常识社工诱导 | **直接命中** |
| `SG` | 静态检出 2 KB SVG 内含 `<foreignObject>` + `Windows key + R` + 脚本命令特征 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_foreignobject_clickfix`, `windows_run_dialog_social_engineering`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`court_order_attachment_lure`, `fake_chrome_aw_snap_crash_page`, `missing_graphics_driver_win_r_cmd_coaching`
- **对抗规避手法（`evasion_techniques`）**：`compact_2kb_svg_attachment`, `svg_foreignobject_browser_ui_spoof`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`
