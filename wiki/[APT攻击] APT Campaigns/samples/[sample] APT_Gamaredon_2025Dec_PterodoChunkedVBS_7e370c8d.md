---
title: "[sample] APT_Gamaredon_2025Dec_PterodoChunkedVBS_7e370c8d（2025-12-20 俄FSB Gamaredon APT Pterodo VBS实样：26.7KB碎片化字符串拼接与垃圾代码插花混淆持久化间谍脚本）"
category: APT攻击
platform: Windows/VBS
family: Gamaredon-Pterodo
sha256: 7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc
archive_sha256: 0219157a0d1907fc0ac9f2c4b7138fb958899b202ab5820a219cd19ae02886f3
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e370c8d16a92098\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7e370c8d16a920984f55456dad8b8dc94ab441fcc0de9e8534d33842876b8cdc.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_apt_vbs_implant
  - windows_spear_phish_html_smuggling_stage2
coercion_mechanisms:
  - ukrainian_gov_military_notice_lure_chain
evasion_techniques:
  - 26_7kb_tiny_chunk_string_concatenation_vbs
  - random_dead_variable_interleaving_on_error_resume_next
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Gamaredon 2025军政通知XHTML页面HTML走私释放压缩包诱点HTA.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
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
