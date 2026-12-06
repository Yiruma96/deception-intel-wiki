---
title: "[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）"
category: 密码框诱导
platform: Windows/LNK
family: DarkGate
sha256: 50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711
archive_sha256: 448a02fb291905ccb5365fefdfbfe73e53679e8c60639b48b451e234e691a65a
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\50ab6b830ae08cd9\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_lnk_im_chat_thread_hijack
  - windows_lolbin_cmd_powershell
coercion_mechanisms:
  - enterprise_integration_spec_pdf_skype_lure
evasion_techniques:
  - sw_showminnoactive_7_minimized_window
  - 15kb_padded_lnk_cmd_powershell
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）

> **一句话画像**：瞄准匈牙利（`HUN`）企业研发与 IT 集成团队的 **`DarkGate`** 定向 LNK 实样 **`Integration.pdf www.skype.com.lnk`**（14.9 KB）：与 `API.pdf` 变体（`d72062ec`）同属 `154[.]216[.]16[.]83` 行动集群，借助“系统集成技术文档”主题消除研发人员对 PDF 附件的警惕，以 `ShowCommand=7` 最小化触发 `cmd.exe` + `PowerShell` 完成企业终端凭据窃密与横向渗透植入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `DarkGate` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Integration.pdf www.skype.com.lnk` / `2024-11-19` / `14,931` 字节 |
| 文件形态 / 静态特征命中 | `lnk` / `powershell, cmd.exe` |
| 本地解包实体路径 | [50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/50ab6b830ae08cd9/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\50ab6b830ae08cd9\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk`) |
| 本地加密归档包（密码 `infected`） | [50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **跨月持续活跃的模板化企业 IM 鱼叉**：从 2024-11（`50ab6b83`）持续至 2024-12（`d72062ec` / `b8a1bbd6`），单一基础设施与模板持续收割不同区域企业协作账号凭据。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_im_chat_thread_hijack, windows_lolbin_cmd_powershell`
  - 诱导/胁迫机制：`enterprise_integration_spec_pdf_skype_lure`
  - 规避与对抗特征：`sw_showminnoactive_7_minimized_window, 15kb_padded_lnk_cmd_powershell`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准识别 14–15 KB 膨胀 `.lnk` + `PDF Viewer` 伪装图标 + `ShowCommand=7` + `cmd.exe/powershell`。
  - **HSDR（高敏行为识别）**：阻断即时通讯下载目录内快捷方式触发系统脚本链与外联下载。
  - **3B-Agent**：结合研发集成文档语境提示 `.lnk` 双扩展名风险。
