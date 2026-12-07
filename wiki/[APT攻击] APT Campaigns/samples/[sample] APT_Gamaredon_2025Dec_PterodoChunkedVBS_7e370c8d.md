---
title: "[sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d（2025-12-20 俄FSB Gamaredon APT Pterodo VBS实样：26.7KB碎片化字符串拼接与垃圾代码插花混淆持久化间谍脚本）"
category: APT攻击
platform: Windows
family: Gamaredon-Pterodo
sha256: 7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc
archive_sha256: 0219157a0d1907fc0ac9f2c4b7138fb958899b202ab5820a219cd19ae02886f3
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7e370c8d16a92098\\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_wscript_vbs_implant", "com_object_usage"]
coercion_mechanisms: ["inherited_spearphish_lure_unverified"]
evasion_techniques: ["tiny_chunk_string_concatenation", "random_dead_code_interleaving", "on_error_resume_next"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d（2025-12-20 俄FSB Gamaredon APT Pterodo VBS实样：26.7KB碎片化字符串拼接与垃圾代码插花混淆持久化间谍脚本）

> **一句话画像**：**2025-12-20** 捕获的俄罗斯 FSB 下属高产 APT 组织 **Gamaredon（Aqua Blizzard / Primitive Bear）** 核心后门脚本 **`pterodo.vbs`**（26.7 KB）：常由假乌克兰军政通知 HTML 走私或伪公文 LNK 释放，全文首行设置 `on error resume next` 屏蔽报错，并通过海量 2–4 字符极短片段拼接（`grantZMa = grantZMa + "nI"`）与随机无意义 `dim`/`Close` 死代码穿插，以每次投递均重新随机化的多态 VBS 持续规避静态哈希查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/VBS` / `Gamaredon-Pterodo` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `pterodo.vbs` / `2025-12-20` / `26,684` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `createobject` |
| 本地解包实体路径 | [7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e370c8d16a92098/7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e370c8d16a92098\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs`) |
| 本地加密归档包（密码 `infected`） | [7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip`) |
| 挂载主事件档案 | [[[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA]] |

## 2. 实际攻击手法与静态逆向实证

- **Gamaredon 标志性 26 KB 高频多态 VBS 生成器实证**：对比次日同批捕获的 `gamawiper-loader` `loader.vbs`（`695943de`，26.2 KB），两者体量误差不到 2%、均采用完全一致的 `on error resume next` + 2–4 字符碎片拼接 + 随机死语句插花骨架，但变量名与死代码 100% 重随。
- **无文件脚本驻留规避 PE 检测**：纯 WSH 脚本即可完成宿主机指纹采集、C2 轮询与后续载荷拉取。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_apt_vbs_implant, windows_spear_phish_html_smuggling_stage2`
  - 诱导/胁迫机制：`ukrainian_gov_military_notice_lure_chain`
  - 规避与对抗特征：`26_7kb_tiny_chunk_string_concatenation_vbs, random_dead_variable_interleaving_on_error_resume_next`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 VBScript 静态分析中识别「`on error resume next` + 超高密度 2–4 字符同变量递增拼接 + 穿插未初始化对象调用死代码」的 Gamaredon 生成器结构指纹。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 执行混淆 VBS 后写入计划任务/启动项或周期外联动态轮换 C2。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 样本为明文 VBS 文本（非加密/加壳二进制），SG 可直接提取 `on error resume next`、极短碎片字符串拼接、`CreateObject`/`RegRead`/`Rnd` 等脚本级静态特征，故 SG 成立；但拼接混淆使载荷语义无法全量静态解析，需注明边界。
- **落盘二进制精确校验**：`SHA-256 = 7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e370c8d16a92098/7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs)

**实证复核摘要**：本地实样为一枚 26,684 字节、SHA-256 与文件名一致的明文 VBS 脚本，文件头魔数 `6f6e206572726f72` 即 ASCII `on error`，与首行 `on error resume next` 相符；正文以 2–4 字符碎片拼接叠加 `dim`/`Do While`/`Rnd` 随机死代码插花，并出现 `CreateObject(...)[.]RegRead(...)` 调用，属典型多态脚本混淆骨架。但 ground_truth 中 `urls` 为空，全文未见明文 URL/域名、C2 指令、诱饵文案或假密码输入框，投递链、C2 轮询与 Gamaredon-Pterodo 家族归属均无法由本篇字节证实，只能作为外部情报推断。静态可解层限于脚本级通用特征（SG/HSDR），载荷语义受拼接混淆限制而不可全解。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与文件名 `7e370c8d…b8cdc` 一致，体积 26,684 字节；文件头魔数 hex `6f6e206572726f72` 即 ASCII `on error`，证实全文以 `on error resume next` 开头抑制运行时报错。
- 正文头部实测含 `grantZMa = grantZMa + "nI"` 等 2–4 字符碎片逐段拼接，并穿插 `dim layingQ86`、`Do While`、`Rnd` 随机数与 `CreateObject(...)[.]RegRead(...)` 调用，尾部出现 `Randomize`/`Loop`，符合碎片化多态混淆与随机死代码插花特征。
- ground_truth 的 `urls` 为空数组、`has_pwd_input` 为 false，全文未见任何明文 hxxp(s) URL、域名、假密码输入框或伪装登录页文案，网络回连与密码框诱导在字节层不可证。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称样本由『假乌克兰军政通知 HTML 走私/伪公文 LNK』释放并执行『宿主机指纹采集、C2 轮询、后续载荷拉取』，但 ground_truth 的 urls 为空，正文仅见 `on error resume next`、碎片拼接、`CreateObject`/`RegRead`/`Rnd` 混淆骨架，无任何明文 URL、域名、C2 指令或诱饵文案，投递链与网络行为均无法由本篇字节证实。
- MD 的家族归属『Gamaredon-Pterodo』、原始文件名『pterodo.vbs』与捕获时间『2025-12-20』未出现在 ground_truth 元数据中（仅有哈希、体积、扩展名与文本头尾），属外部情报/命名推断，应降级为待证。
- MD 引用『次日同批 gamawiper-loader loader.vbs（695943de，26.2 KB）』及『变量名与死代码 100% 重随』的跨样本对比不在本篇 ground_truth 范围内，无法核验。
- MD 的 platform 字段 `Windows/VBS` 非规范平台值（应为 Windows），与初筛 E8-PLATFORM-NONSTANDARD 一致；`solvable_layers` 只列 SG/HSDR 而未说明碎片拼接造成的静态语义边界。
<!-- CLAUDE_AUDIT_END -->
