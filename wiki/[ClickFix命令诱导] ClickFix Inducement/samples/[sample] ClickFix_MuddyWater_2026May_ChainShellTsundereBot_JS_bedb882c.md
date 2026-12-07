---
title: "[sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c（2026-05-10 伊朗MuddyWater APT ChainShell/TsundereBot 207KB混淆JS实样sysuu2etiprun.js：国家级鱼叉与脚本投递链）"
category: ClickFix
platform: Windows
family: MuddyWater-ChainShell
sha256: bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f
archive_sha256: c2d3b7a0c59457613dc899cf5d44a442e78ba5c8f1fbb14a372f3a31a1bc2b86
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bedb882c6e2cf896\\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["heavily_obfuscated_jscript_payload", "unresolved_stage2_script_loader"]
coercion_mechanisms: ["none_observable_in_static_bytes"]
evasion_techniques: ["string_array_hex_obfuscation", "function_rotation", "silent_exception_swallowing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 207KB JScript 虽经强混淆但仍是明文文本，SG 可基于字符串数组、偏移函数轮换与 hex 转义等混淆外壳结构做静态风险判定，适用且不越界。
- **落盘二进制精确校验**：`SHA-256 = bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bedb882c6e2cf896/bedb882c6e2cf896e14ecf12c90aaa6638f780017d1b8687a40b4a81956e230f.js)

**实证复核摘要**：该样本为 207,122 字节强混淆 JScript 文本，字节层仅能确认字符串数组、偏移函数轮换、parseInt 自校验与异常静默等混淆外壳结构，未见任何明文 URL、家族标识或 ClickFix 剪贴板诱骗逻辑。MuddyWater/ChainShell 归因及 RMM/交互式 Shell 行为属情报侧叙述，静态字节无法证成。诚实边界应为待解混淆的脚本载荷，其 ClickFix 归类亦需外部证据补强，行为结论应移交沙箱或解混淆流水线验证。

**本地磁盘实测证据锚点**：
- 实样 207,122 字节、UTF-8 BOM 开头，为 obfuscator.io 典型形态的 IIFE 混淆 JScript：字符串以 `\x` 十六进制转义分散存储于偏移函数 `f/g` 表，并以 parseInt 常量算式做自校验。
- 尾部以 `try{...}catch(m){}` 静默吞掉异常，属典型反调试/反分析的混淆外壳结构。
- ground_truth 未提取到任何外联 URL、明文家族标识或点击诱骗文案。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 MuddyWater / Mango Sandstorm / ChainShell / TsundereBot APT 归因、交付名 `sysuu2etiprun.js` 及 901.7KB 变体 `c8589ca9` 均无 ground_truth 字节支撑，属情报侧叙述。
- MD 所称 WSH/JScript 植入、批量部署合法 RMM 与交互式 Shell 行为无法从实测字节静态确证，ground_truth 未提取到任何 URL/域名。
- MD 标称的 `doc_or_finance_lure` 等静态特征命中在实测字节中无对应明文诱饵文本。
- 样本归入 [ClickFix命令诱导] 缺乏字节级剪贴板/验证码诱骗证据，更接近通用混淆脚本载荷。
<!-- CLAUDE_AUDIT_END -->
