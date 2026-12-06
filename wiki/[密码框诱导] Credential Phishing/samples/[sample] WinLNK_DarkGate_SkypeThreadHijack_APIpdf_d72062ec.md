---
title: "[sample] WinLNK_DarkGate_SkypeThreadHijack_APIpdf_d72062ec（DarkGate劫持Skype协作对话投递LNK实样API.pdf www.skype.com.lnk：伪造PDF Viewer与Document.pdf图标+最小化窗口cmd调用PowerShell）"
category: 密码框诱导
platform: Windows/LNK
family: DarkGate
sha256: d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf
archive_sha256: 143f978e7292d6116707a8c604e854338e53c54c44c2d636a7a43f771bf4daa9
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d72062ecb4c77ae0\d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_lnk_im_chat_thread_hijack
  - windows_lolbin_cmd_powershell
coercion_mechanisms:
  - hijacked_skype_partner_api_pdf_lure
  - pdf_viewer_icon_visual_spoofing
evasion_techniques:
  - sw_showminnoactive_7_minimized_window
  - skype_domain_embedded_in_lnk_filename
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] WinLNK_DarkGate_SkypeThreadHijack_APIpdf_d72062ec（DarkGate劫持Skype协作对话投递LNK实样API.pdf www.skype.com.lnk：伪造PDF Viewer与Document.pdf图标+最小化窗口cmd调用PowerShell）

> **一句话画像**：企业即时通讯线程劫持旗舰家族 **`DarkGate`** 实样 **`API.pdf www.skype.com.lnk`**（15.2 KB，与同波匈牙利定向变体 `Integration.pdf www.skype.com.lnk` `50ab6b83` 共享基础设施 `154[.]216[.]16[.]83`）：攻击者先窃取合作方失陷 Skype 账号，在既有工作群/私聊上下文中投递内嵌 `www.skype.com` 与 `PDF Viewer / .\Document.pdf` 图标伪装的 `.lnk`，利用 `ShowCommand=7` 静默经 `cmd.exe` 拉起编码加载器投放 `DarkGate` 窃取企业邮箱、浏览器凭据与剪贴板。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `DarkGate` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `API.pdf www.skype.com.lnk.d` / `2024-12-15` / `15,163` 字节 |
| 文件形态 / 静态特征命中 | `lnk` / `powershell, cmd.exe` |
| 本地解包实体路径 | [d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d72062ecb4c77ae0/d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d72062ecb4c77ae0\d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.lnk`) |
| 本地加密归档包（密码 `infected`） | [d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d72062ecb4c77ae06a07013825542922045114e79c170948e6e71a2f9b8a4ecf.zip`) |
| 挂载主事件档案 | [[[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **同一基础设施跨国技术文档主题并行投递实证**：对比 `API.pdf www.skype.com.lnk`（15.2 KB）与匈牙利定向 `Integration.pdf www.skype.com.lnk`（`50ab6b83`，14.9 KB）及 `3333.png.lnk`（`b8a1bbd6`，127.6 KB），全部共享 `ShowCommand=7` + `PDF Viewer / Document.pdf` 图标模板与 `154[.]216[.]16[.]83` C2。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_im_chat_thread_hijack, windows_lolbin_cmd_powershell`
  - 诱导/胁迫机制：`hijacked_skype_partner_api_pdf_lure, pdf_viewer_icon_visual_spoofing`
  - 规避与对抗特征：`sw_showminnoactive_7_minimized_window, skype_domain_embedded_in_lnk_filename`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出文件名同时含 `.pdf` 与 `www.skype.com` 的 `.lnk` 快捷方式 + `ShowCommand=7` + `cmd.exe`/`powershell` 目标链。
  - **HSDR（高敏行为识别）**：拦截由即时通讯下载目录打开的 `.lnk` 派生脚本解释器并拉取 AutoIt/DarkGate 二阶段。
  - **3B-Agent**：在企业协作聊天收到伪装 `API.pdf` 实为快捷方式文件时提示社交账号可能已被劫持。
