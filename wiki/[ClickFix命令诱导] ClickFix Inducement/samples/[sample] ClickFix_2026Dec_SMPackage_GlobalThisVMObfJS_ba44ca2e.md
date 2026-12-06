---
title: "[sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e（2026-12-05 最新ClickFix混淆JScript实样smpackage.js：165KB globalThis虚拟化混淆+XMLHTTP二阶段投递）"
category: ClickFix
platform: Windows/JS
family: ClickFix-JScript
sha256: ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067
archive_sha256: 91c62fa8b910343b54cec4dbcf8de73adae38bc29fdca3fe58d0d76a5dc7127b
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ba44ca2e7aaacbda\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - clickfix_stage2_obfuscated_jscript
  - windows_wscript_xmlhttp_stager
coercion_mechanisms:
  - clickfix_clipboard_or_fake_update_js_trigger
evasion_techniques:
  - 165kb_globalthis_vm_prefix_js_obfuscation
  - xmlhttp_stage2_download
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e（2026-12-05 最新ClickFix混淆JScript实样smpackage.js：165KB globalThis虚拟化混淆+XMLHTTP二阶段投递）

> **一句话画像**：**2026-12-05** 捕获的 **`ClickFix` 二阶段混淆脚本实样 `smpackage.js`**（165.4 KB）：采用跨运行时 `globalThis/self/window/global` 探针与 `vmU`/`vmG_516a69`/`vmy_9894c3` 类虚拟机商业混淆器包裹 `XMLHTTP` 拉取逻辑，代表 2026 年末 ClickFix 体系除 PowerShell 之外并行的 JScript/WSH 投递分支。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Windows/JS` / `ClickFix-JScript` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `smpackage.js` / `2026-12-05` / `165,407` 字节 |
| 文件形态 / 静态特征命中 | `js` / `xmlhttp` |
| 本地解包实体路径 | [ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ba44ca2e7aaacbda/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ba44ca2e7aaacbda\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.js`) |
| 本地加密归档包（密码 `infected`） | [ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ba44ca2e7aaacbda5ed0f0e916fc3010cc0815b152ecd5d8a0bdccc7124af067.zip`) |
| 挂载主事件档案 | [[[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **商业 VM 级 JS 混淆器落地 ClickFix 二阶段**：有效阻滞常规静态字符串抽取，凸显在剪贴板触发与 WSH `XMLHTTP` 外联节点实施 `HSDR` 阻断的关键价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_stage2_obfuscated_jscript, windows_wscript_xmlhttp_stager`
  - 诱导/胁迫机制：`clickfix_clipboard_or_fake_update_js_trigger`
  - 规避与对抗特征：`165kb_globalthis_vm_prefix_js_obfuscation, xmlhttp_stage2_download`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别 150 KB+ `vmG_*`/`globalThis` 商业混淆结构结合 WSH `XMLHTTP` 调用特征。
  - **HSDR（高敏行为识别）**：拦截由 ClickFix 终端/运行框触发 `wscript.exe` 执行强混淆 `.js` 并发起外联下载。
  - **3B-Agent**：在前台假人机校验页面阻断剪贴板注入源头。
