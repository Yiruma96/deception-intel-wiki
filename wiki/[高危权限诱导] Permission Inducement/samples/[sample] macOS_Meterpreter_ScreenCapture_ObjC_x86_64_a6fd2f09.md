---
title: "[sample] macOS_Meterpreter_ScreenCapture_ObjC_x86_64_a6fd2f09（macOS Meterpreter截屏与远控后门实样：811KB无签名x86_64 ObjC Mach-O内置screen_capture与HTTP会话模块）"
category: 高危权限诱导
platform: macOS/Mach-O
family: Meterpreter-macOS
sha256: a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba
archive_sha256: ab115ccd490228f8dc11a0ef781f6d82fdbc5b441438babc2586f70acee1740e
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a6fd2f09eb81bf3a\a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_post_exploitation_meterpreter
  - macos_screen_capture_tcc_abuse
coercion_mechanisms:
  - social_engineered_stage2_interactive_rat
evasion_techniques:
  - unsigned_811kb_objc_meterpreter_macho
  - libcurl_http_cookie_encrypted_c2
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 逾百项macOS敏感kTCCService单次点击放行风险与Endpoint Security新增TCC变更事件监控机制实证.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_Meterpreter_ScreenCapture_ObjC_x86_64_a6fd2f09（macOS Meterpreter截屏与远控后门实样：811KB无签名x86_64 ObjC Mach-O内置screen_capture与HTTP会话模块）

> **一句话画像**：知名渗透测试/后渗透框架 **`Meterpreter`** 的 macOS 原生实样（810.7 KB 无签名 `x86_64` ObjC Mach-O）：静态直接命中 **`screen_capture`** 屏幕抓取原语与 `libcurl` HTTP 会话模块，常作为红队模拟或勒索/窃密团伙通过社工 DMG/ClickFix 突破初始入口后的标准交互式远控二阶段，用于窃取屏幕内容、剪贴板与敏感文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Meterpreter-macOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `135fc266af08a28fc7b2d3e0c2ca92e9611e626cec13fb70b9eaad1278b72793.macho` / `2023-11-20` / `810,654` 字节 |
| 形态 / 签名链 / CodeSign ID | `x86_64` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `mac, mach-o, macho, macos, Meterpreter, osx` |
| 本地解包实体路径 | [a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a6fd2f09eb81bf3a/a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a6fd2f09eb81bf3a\a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.macho`) |
| 本地加密归档包（密码 `infected`） | [a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a6fd2f09eb81bf3afc83c4b019f21c63aa89a73239e67d0acdf6c8f4e714f2ba.zip`) |
| 挂载主事件档案 | [[[事件] 逾百项macOS敏感kTCCService单次点击放行风险与Endpoint Security新增TCC变更事件监控机制实证]] |

## 2. 实际攻击手法与静态逆向实证

- **标准开源后渗透载荷落盘基准**：为评估我方 `SG` + `HSDR` 对通用 macOS 截屏/远控二阶段（非定制窃密器）的基线覆盖能力提供真实落盘对照样本。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_post_exploitation_meterpreter, macos_screen_capture_tcc_abuse`
  - 诱导/胁迫机制：`social_engineered_stage2_interactive_rat`
  - 规避与对抗特征：`unsigned_811kb_objc_meterpreter_macho, libcurl_http_cookie_encrypted_c2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中无签名 macOS Meterpreter 二进制静态节区与截屏 API 导入特征。
  - **HSDR（高敏行为识别）**：实时阻断无公证后台进程发起截屏（`CGDisplayCreateImage`）、反连控制端及横向探测。
