---
title: "[sample] WinVBS_GuLoader_2026Dec_TurkishWireReceipt_1eb7e8a3（2026-12-05 GuLoader土耳其语汇款回单Havale dekontu.vbs：混淆VBS+curl离地拉取窃密加载器）"
category: 密码框诱导
platform: Windows
family: GuLoader
sha256: 1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af
archive_sha256: 1ff82cde59832c9ccf1c4da0024bba7bedd96d04f4a431d8c6cfc0dade2cba2e
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1eb7e8a3c77443dc\\1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["vbs_wscript_obfuscated_dropper", "embedded_powershell_stager"]
coercion_mechanisms: ["double_click_vbs_lure"]
evasion_techniques: ["string_concatenation_obfuscation", "danish_word_decoy_padding", "fake_signature_block_tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinVBS_GuLoader_2026Dec_TurkishWireReceipt_1eb7e8a3（2026-12-05 GuLoader土耳其语汇款回单Havale dekontu.vbs：混淆VBS+curl离地拉取窃密加载器）

> **一句话画像**：**2026-12-05** 捕获的 `GuLoader` 土耳其语银行电汇回单脚本实样 `Havale dekontu.vbs`（57.7 KB）：与同日意大利语变体 `nuovo-ordine-000192884.vbs`（`8628f125`，56.9 KB）呈跨国多语种并行投放，借 57 KB 混淆 VBScript 调起 `WScript.Shell` 与系统自带 `curl` 静默下载并注入 `GuLoader` 壳加载器（常用于投递 `AgentTesla`/`FormBook`/`Remcos` 窃取企业邮箱与浏览器明文凭据）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/VBS` / `GuLoader` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Havale dekontu.vbs` / `2026-12-05` / `57,669` 字节 |
| 文件形态 / 静态特征标记 | `vbs` / `script_obfuscation, uac_elevation, doc_or_finance_lure` |
| 本地解包实体路径 | [1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1eb7e8a3c77443dc/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1eb7e8a3c77443dc\1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs`) |
| 本地加密归档包（密码 `infected`） | [1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.zip`) |
| 挂载主事件档案 | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 跨语种财务诱饵同日批量生成实证**：对比同日捕获的土耳其语 `Havale dekontu.vbs`（57,669 B）与意大利语 `nuovo-ordine-000192884.vbs`（56,944 B），二者共享同一套 `wscript + curl + WScript.Shell + CreateObject` 混淆生成器，仅按目标区域定制财务文件名。
- **面向中小外贸企业财务人员精准诱导**：电汇回单（Havale dekontu）与新订单（nuovo ordine）直击外贸结算高频工作流，触发双击后即进入离地工具下载链。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_vbs_dropper, windows_lolbin_curl_stager`
  - 诱导/胁迫机制：`turkish_wire_transfer_receipt_havale_dekontu_lure`
  - 规避与对抗特征：`multi_country_localized_finance_vbs_campaign, wscript_shell_curl_stage2_fetch, uac_elevation_attempt`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：结合“财务单据语义文件名 + `.vbs` 扩展名 + 50KB 级混淆结构 + `WScript.Shell`/`curl` 调用”静态拦截。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 派生 `curl.exe` 下载并向内存注入 `GuLoader` 载荷。
  - **3B-Agent**：识别非 PDF/图片的脚本型“汇款回单”附件，联动邮件来源与执行行为给出明确阻断建议。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文（混淆）VBS 拼串骨架与内嵌 PowerShell 片段可与同批样本字节级比对命中同源混淆器；下载 URL 与终载荷未在本地字节以明文出现，SG 覆盖范围止于脚本骨架层。
- **落盘二进制精确校验**：`SHA-256 = 1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1eb7e8a3c77443dc/1eb7e8a3c77443dc084db21dc48aecee1812b117f2219be1eecf4aed4d4007af.vbs)

**实证复核摘要**：该样本为 57,669 字节的混淆 VBScript，与同批 idx=1 共享完全一致的填充句（`Underlegenheden moggan burettes…`）与 `[Math]::Abs(-26391)` 常量，可字节级证实两者出自同一混淆器/同源生成器。文件头以 `Underafklingens` 拼串嵌入 PowerShell 片段，尾部同为 `'' SIG ''` 分块 Base64 与 `End signature block` 伪签名文本。ground_truth 实测 `urls: []`、`has_pwd_input: false`，土耳其语汇款回单诱饵与 curl→GuLoader 拉取链均无法由本地字节证实，静态度仅为混淆 VBS 加载器骨架，终载荷处于远端/混淆不透明层。

**本地磁盘实测证据锚点**：
- 文件头同样式拼串：`Underafklingens = Underafklingens & "$fCapsrkvaklinger = [Math]::Abs(-26391); functiCapsn ICapsdatiCapsns…"`（57,669 字节，magic `556e64657261666b`）。
- 与同批 idx=1 共享完全相同的填充句 `Underlegenheden moggan burettes merinould…` 及 `[Math]::Abs(-26391)` 常量，字节级佐证同源混淆器/生成器。
- 尾部同为 `'' SIG ''` 分块 Base64 与 `End signature block` 伪签名文本；ground_truth 实测 `urls: []`、`has_pwd_input: false`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 `wscript_shell_curl_stage2_fetch` 与 `uac_elevation_attempt`，但 ground_truth 头尾未见 curl/UAC 明文代码，且 `urls: []` 为空。
- 土耳其语 `Havale dekontu.vbs` 诱饵文件名不在 ground_truth 中（仅有哈希文件名），无法字节验证；正文填充词为丹麦语/挪威语风格而非土耳其语，文件名与内容语言不一致（生成器模板复用迹象）。
- `has_pwd_input: false` 与 `[密码框诱导]` 目录归类不符（自动化初筛 E6 标记同判）。
<!-- CLAUDE_AUDIT_END -->
