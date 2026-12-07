---
title: "[sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d（2026-12-04 NeedleHDRAT 8.59MB超级膨胀VBS实样ss_vbs.vbs：巨量文本填充规避网关+curl与提权释放远控窃密）"
category: 密码框诱导
platform: Windows
family: NeedleHDRAT
sha256: d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285
archive_sha256: 03f5735aab9ba407f047faa929486b61fe72f26d5f47f90ea2950046a3b1de41
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d174c91d9c22488e\\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_bloated_vbs_dropper", "wscript_shell_stager"]
coercion_mechanisms: ["no_in_sample_social_engineering_ui"]
evasion_techniques: ["8_59mb_file_bloat", "base64_array_obfuscation", "delayed_self_deletion"]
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本主体为明文 VBScript 文本（魔数 27204d6963726f73 即 "' Microso…"），落地副本、执行与自删除等行为字符串在字节层可见，静态规则层可持续识别，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d174c91d9c22488e/d174c91d9c22488e796677a5192a59602f67f200b4bda3684385d630af690285.vbs)

**实证复核摘要**：该样本是高度混淆的 8.59MB 膨胀 VBScript，字节层证据仅支持其具备落地副本、执行与延时自删除的暂存器行为，全程无假密码弹窗、网页登录框或银行覆盖层等任何 UI 诱骗面。阶段二载荷以 Base64 数组嵌入且未解密，静态分析边界止于暂存器外壳；原 MD 的 curl 下载与 UAC 提权链在本轮取证中缺乏支撑。依据口径应自"密码框诱导"改判为静默窃密投放子轨道。

**本地磁盘实测证据锚点**：
- 魔数 `27204d6963726f73`（`' Microso…`）与 8,588,713 字节体积证实为超大型明文 VBScript，与 MD 记录的体积一致。
- text_head 可见大量垃圾变量（`acyaiwfarr`）与 Base64 数组（`==QfiMjMxgne2…`）填充混淆，ground_truth 中 `urls` 为空、`has_pwd_input` 为 false。
- text_tail 显示脚本经 `WScript.Shell.Run` 执行落地副本，并调用 `cmd /c ping -n 8 127[.]0[.]0[.]1 >nul & del /f /q` 延时删除暂存外壳；注释自述落地副本仅为 staging shell。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称存在 curl 下载与 UAC 提权执行链，但 ground_truth 的 urls 为空，尾部仅见 WScript.Shell 执行落地副本及 ping 延时自删除，无 curl 或 runas/提权相关字节证据。
- 家族标签 NeedleHDRAT 与"凭据窃取主体"属对阶段二 Base64 载荷的外部推断，ground_truth 中该载荷未解密，无法验证。
- MD 静态命中 doc_or_finance_lure，但 ground_truth 头部/尾部片段仅见混淆代码与自删除逻辑，未见任何诱饵文档文案或主题字符串。
<!-- CLAUDE_AUDIT_END -->
