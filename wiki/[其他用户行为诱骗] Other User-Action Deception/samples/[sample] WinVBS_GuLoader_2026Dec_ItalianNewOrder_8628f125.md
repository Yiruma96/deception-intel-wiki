---
title: "[sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader意大利外贸新订单nuovo-ordine-000192884.vbs：与同日土耳其电汇回单同源混淆VBS+curl投放窃密器）"
category: 密码框诱导
platform: Windows
family: GuLoader
sha256: 8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24
archive_sha256: ee3f759fcf0ca967c4a496ebd926ba28ef3dcd46e268736e9334e5a54d7e197c
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8628f12552107ee2\\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["vbs_wscript_obfuscated_dropper", "embedded_powershell_stager"]
coercion_mechanisms: ["double_click_vbs_lure"]
evasion_techniques: ["string_concatenation_obfuscation", "danish_word_decoy_padding", "fake_signature_block_tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader意大利外贸新订单nuovo-ordine-000192884.vbs：与同日土耳其电汇回单同源混淆VBS+curl投放窃密器）

> **一句话画像**：**2026-12-05** 与 Wave 30 土耳其电汇回单 `Havale dekontu.vbs`（`1eb7e8a3`）**同日并行投放**的意大利语外贸新订单实样 **`nuovo-ordine-000192884.vbs`**（56.9 KB）：复现完全相同的 `WScript.Shell + curl + CreateObject` 与提权混淆骨架，诱骗欧洲中小企业外贸接单人员双击后在内存注入 `GuLoader` 并展开 `AgentTesla`/`FormBook` 窃取企业邮箱与网银凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/VBS` / `GuLoader` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `nuovo-ordine-000192884.vbs` / `2026-12-05` / `56,944` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `script_obfuscation, uac_elevation, doc_or_finance_lure` |
| 本地解包实体路径 | [8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8628f12552107ee2/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8628f12552107ee2\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs`) |
| 本地加密归档包（密码 `infected`） | [8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip`) |
| 挂载主事件档案 | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **跨国多语种自动化商贸钓鱼实证**：同一天针对土耳其（电汇回单）与意大利（新采购订单）同步切换语种与单号投递同源 57 KB `GuLoader` VBS。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_vbs_dropper, windows_lolbin_curl_stager`
  - 诱导/胁迫机制：`italian_b2b_new_order_000192884_lure`
  - 规避与对抗特征：`same_day_multilingual_it_tr_campaign_generator, 56_9kb_obfuscated_wscript_curl_vbs`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中外贸订单主题 `.vbs` + 55–60 KB 混淆骨架 + `WScript.Shell`/`curl` 组合。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 调用 `curl` 下载加密载荷并反射注入 `GuLoader`。
  - **3B-Agent**：针对意大利语采购单据以 `.vbs` 脚本形态出现立即预警拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 混淆但明文的 VBS 拼串与内嵌 PowerShell 片段（`[Math]::Abs(-26391)`、`functiCapsn`）可被脚本静态规则命中；下载 URL 与终载荷处于混淆/远端不透明层，本地无明文 URL。
- **落盘二进制精确校验**：`SHA-256 = 8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8628f12552107ee2/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs)

**实证复核摘要**：该样本为 56,944 字节的混淆 VBScript：头部以变量拼串方式嵌入 `[Math]::Abs(-26391)`、`functiCapsn …` 等 PowerShell 代码片段，正文混入大量丹麦语/挪威语风格填充词，尾部为 `'' SIG ''` 分块 Base64 与 `End signature block` 伪签名文本。ground_truth 实测 `urls: []`、`has_pwd_input: false`，无密码框、无明文下载 URL，故 MD 所称 curl 二次拉取、UAC 提权与 GuLoader/AgentTesla 家族归属均无法由本地字节验证。可确证的仅为「VBS 混淆脚本加载器」骨架，终载荷与投递链处于混淆/远端不透明层。

**本地磁盘实测证据锚点**：
- 文件头为字符串拼接混淆：`Reprokopisters = Reprokopisters & "$miauler = [Math]::Abs(-26391); functiCapsn …"`，VBS 内嵌 PowerShell 代码片段。
- 正文混入大量丹麦语/挪威语风格填充词（`Underlegenheden moggan burettes merinould…`），属抗扫描文本填充。
- 尾部为以 `'' SIG ''` 分块的 Base64 文本与 `End signature block` 伪签名块；ground_truth 实测 `urls: []`、`has_pwd_input: false`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称静态命中 `uac_elevation, doc_or_finance_lure`，但 ground_truth 头尾未见 UAC 提权代码，正文填充词为丹麦语/挪威语风格（`Underlegenheden moggan burettes…`），非意大利语外贸诱饵文本。
- ground_truth `urls: []` 且头尾无 curl 明文，MD 所称 `WScript.Shell + curl` 二次拉取链与 GuLoader/AgentTesla 家族归属均不可由本地字节验证。
- `has_pwd_input: false` 与 `[密码框诱导]` 目录归类不符（自动化初筛 E6 标记同判）。
<!-- CLAUDE_AUDIT_END -->
