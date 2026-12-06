---
title: "[sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c（2026-05-10 伊朗MuddyWater APT ChainShell/TsundereBot 207KB混淆JS实样sysuu2etiprun.js：国家级鱼叉与脚本投递链）"
category: ClickFix
platform: Windows/JS
family: MuddyWater-ChainShell
sha256: bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f
archive_sha256: c2d3b7a0c59457613dc899cf5d44a442e78ba5c8f1fbb14a372f3a31a1bc2b86
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bedb882c6e2cf896\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_apt_jscript_implant
  - muddywater_chainshell_stage_loader
coercion_mechanisms:
  - middle_east_enterprise_spear_phish_script_execution
evasion_techniques:
  - 207kb_heavily_obfuscated_chainshell_jscript
  - parallel_901kb_bloated_variant_c8589ca9
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c（2026-05-10 伊朗MuddyWater APT ChainShell/TsundereBot 207KB混淆JS实样sysuu2etiprun.js：国家级鱼叉与脚本投递链）

> **一句话画像**：**2026-05-10** 捕获的伊朗国家级 APT 组织 **MuddyWater（Mango Sandstorm）** 新型脚本行动 **`ChainShell / TsundereBot`** 实样 **`sysuu2etiprun.js`**（207.1 KB 强混淆 JScript，同日并行捕获 901.7 KB 膨胀变体 `VfZUSQi6oerKau.js` `c8589ca9`）：依托高度混淆的 WSH/JScript 载体规避传统脚本检测，为 MuddyWater 批量部署合法 RMM 与交互式 Shell 控制通道提供隐蔽执行前置。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Windows/JS` / `MuddyWater-ChainShell` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `sysuu2etiprun.js` / `2026-05-10` / `207,122` 字节 |
| 文件形态 / 静态特征命中 | `js` / `script_obfuscation, doc_or_finance_lure` |
| 本地解包实体路径 | [bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bedb882c6e2cf896/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bedb882c6e2cf896\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js`) |
| 本地加密归档包（密码 `infected`） | [bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip`) |
| 挂载主事件档案 | [[[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具]] |

## 2. 实际攻击手法与静态逆向实证

- **同日 207 KB 与 901 KB 双体积多态实证**：印证 MuddyWater 在 2026 年持续用高强度 JS 混淆器批量重编 `ChainShell`/`TsundereBot` 载荷以对抗静态查杀。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_apt_jscript_implant, muddywater_chainshell_stage_loader`
  - 诱导/胁迫机制：`middle_east_enterprise_spear_phish_script_execution`
  - 规避与对抗特征：`207kb_heavily_obfuscated_chainshell_jscript, parallel_901kb_bloated_variant_c8589ca9`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出 200 KB–900 KB 超大强混淆 JScript 附件及 `ChainShell` 混淆器结构特征。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 执行大型混淆 `.js` 并拉起 `PowerShell` / 合法 RMM 安装或反向 Shell。
