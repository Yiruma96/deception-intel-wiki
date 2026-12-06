---
title: "[sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d（2026-12-04 NeedleHDRAT 8.59MB超级膨胀VBS实样ss_vbs.vbs：巨量文本填充规避网关+curl与提权释放远控窃密）"
category: 密码框诱导
platform: Windows/VBS
family: NeedleHDRAT
sha256: d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285
archive_sha256: 03f5735aab9ba407f047faa929486b61fe72f26d5f47f90ea2950046a3b1de41
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d174c91d9c22488e\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_bloated_vbs_script_dropper
  - windows_uac_privilege_escalation
coercion_mechanisms:
  - script_stage_silent_rat_and_credential_stealer
evasion_techniques:
  - 8_59mb_bloated_vbscript_file_pumping
  - wscript_curl_createobject_stage2
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d（2026-12-04 NeedleHDRAT 8.59MB超级膨胀VBS实样ss_vbs.vbs：巨量文本填充规避网关+curl与提权释放远控窃密）

> **一句话画像**：**2026-12-04** 最新捕获的 **8.59 MB 巨型膨胀 `NeedleHDRAT` VBScript 实样 `ss_vbs.vbs`**：常规脚本仅数 KB，该样本通过注入超过 8 MB 的冗余填充文本突破多数网关与沙箱对脚本文件的体积扫描阈值，内部隐藏 `CreateObject`、`curl` 与 UAC 提权执行链落地远控与凭据窃取主体。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/VBS` / `NeedleHDRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `ss_vbs.vbs` / `2026-12-04` / `8,588,713` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `script_obfuscation, uac_elevation, doc_or_finance_lure` |
| 本地解包实体路径 | [d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d174c91d9c22488e/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d174c91d9c22488e\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs`) |
| 本地加密归档包（密码 `infected`） | [d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip`) |
| 挂载主事件档案 | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 实际攻击手法与静态逆向实证

- **8.59 MB 纯文本 `.vbs` 膨胀极限实证**：与本库 `Kimsuky` 8.91 MB LNK、`MetaStealer` 5.92 MB JS 及 750 MB ZIP 共同完整量化 2026 年跨格式文件膨胀（File Pumping）的对抗比例。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_bloated_vbs_script_dropper, windows_uac_privilege_escalation`
  - 诱导/胁迫机制：`script_stage_silent_rat_and_credential_stealer`
  - 规避与对抗特征：`8_59mb_bloated_vbscript_file_pumping, wscript_curl_createobject_stage2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接对超过 1 MB 的非正常超长 `.vbs` 脚本附件触发高危截断与抽样去冗余解析。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 运行超大 `.vbs` 并调用 `curl` 拉取 `.exe` 或尝试 UAC 提权。
