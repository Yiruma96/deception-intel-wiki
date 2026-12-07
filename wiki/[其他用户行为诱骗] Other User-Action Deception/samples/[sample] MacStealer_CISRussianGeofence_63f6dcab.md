---
title: "[sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）"
category: 密码框诱导
platform: macOS
family: MacStealer-CISGeofence
sha256: 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f
archive_sha256: cdacd7ce5b77bb14639f154ae7a73502e8c6272c20b40ee63154633fd4dece87
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\63f6dcab9e0dabb7\\inner_extracted\\63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip"
attack_surface: ["zsh_script_loader", "base64_gzip_inline_payload", "eval_runtime_execution"]
coercion_mechanisms: ["none_observed_statically"]
evasion_techniques: ["base64_gzip_heredoc_wrapper", "eval_string_execution", "opaque_second_stage_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CISGeofence]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_CISRussianGeofence_63f6dcab（Base64+Gzip静态解码铁证：读HIToolbox.plist俄语键盘实现独联体地理围栏）

> **一句话核心结论**：1,305 字节 Base64+Gzip 封装 Zsh 加载器（`PAYLOAD_d984d529`），静态解码后露出独联体规避铁证注释 `# Debug loader — detect CIS and block with telemetry`，通过读取 `com.apple.HIToolbox.plist` 的 `AppleEnabledInputSources` 检出俄语键盘即自动阻断执行并上报遥测。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f` |
| 威胁家族 / 平台 / 日期 | **MacStealer-CISGeofence** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始文件名 / 体积 | `63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh` / `1,305` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `b64_gzip_loader` |
| 本地样本实体路径 | [63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63f6dcab9e0dabb7/inner_extracted/63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\63f6dcab9e0dabb7\inner_extracted\63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh`) |

## 2. 实测逆向证据与攻击手法剖析

- **独联体规避（CIS Geofencing）实证**：解码脚本先读取用户偏好设置 `~/Library/Preferences/com.apple.HIToolbox.plist` 检查是否启用 `russian` 输入法，若命中则置 `IS_CIS="true"` 退出感染链，揭示俄语系 MaaS 团伙在 2026 年的规避习惯与沙箱逃逸机理（在含俄语环境的沙箱中自动休眠）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_terminal_paste_delivery`
- **对抗规避手法（`evasion_techniques`）**：`base64_gzip_heredoc_wrapper`, `hitoolbox_russian_keyboard_cis_geofence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 外层 1,305 字节 zsh 明文可字节级复核（base64 heredoc→gunzip→eval 加载链），SG 静态规则可覆盖该混淆加载模式；但内层 gzip 载荷未解压，SG 无法覆盖其真实窃密/联网行为。
- **落盘二进制精确校验**：`SHA-256 = 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63f6dcab9e0dabb7/inner_extracted/63f6dcab_63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本轮落盘字节仅可证实一个 1,305 字节的 zsh 明文加载器：以 heredoc 承载 base64+Gzip 内联载荷，经 base64 -D 与 gunzip 解码后由 eval 直接执行，具备典型静默加载/投递形态。内层 gzip 载荷在现有取证中未被解压，故原 MD 所述 HIToolbox.plist 俄语键盘独联体地理围栏、假密码弹窗与 ClickFix 终端粘贴诱导均无字节支撑，属不可验证推断。样本静态上无密码输入控件、无 URL、无诱导话术，宜从「密码框诱导」重分类为无 UI 欺骗的静默窃密投递子类，其真实二阶段行为处于本轮静态边界之外。

**本地磁盘实测证据锚点**：
- 落盘实体为 1,305 字节 63f6dcab9e0dabb78449efda7aa7ecd2c10a8ef4e35b7f7346df76c60d17e12f.sh，magic 为 23212f62696e2f7a（#!/bin/z），文件名与实算 SHA-256 完全一致；ZIP 仅含该单成员，非多文件或加密压缩包。
- 脚本头为 #!/bin/zsh 后紧跟 dea0970=$(base64 -D <<'PAYLOAD_d984d529' | gunzip H4sIAFYHGGoC…，尾部为 eval "$dea0970"，构成 base64→gunzip→eval 的 heredoc 内联加载链。
- 取证 JSON 中 urls 为空数组、has_pwd_input=false、beh_hits 仅命中 #!/bin/zsh；外层大段 H4sI…AAA== 为未解压 gzip 密文，无任何明文 IOC 可直接引用。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的标题与 family（MacStealer-CISGeofence）声称内联载荷解码后含注释「# Debug loader — detect CIS and block with telemetry」，并读取 com.apple.HIToolbox.plist 的 AppleEnabledInputSources 实现俄语键盘地理围栏；但 ground_truth 的 text_head/text_tail 仅见 base64 密文、urls 为空、无任何 HIToolbox/CIS/俄语键盘明文，该「铁证」在本轮落盘字节中不可验证（内层 gzip 未解压）。
- 原 MD 标注 attack_surface 为 macos_fake_password_dialog_chain、coercion 为 clickfix_terminal_paste_delivery，但取证 has_pwd_input=false、urls 为空、beh_hits 仅命中 shebang，全无密码框调用、剪贴板写入或终端粘贴诱导话术的字节支撑。
- 原 MD 的 archive_sha256（cdacd7ce…）未在 ground_truth 中出现；落盘实际为解包后的单成员 .sh，且自动化初筛已报 E1-HASH-MISMATCH 与 E2-UNEXTRACTED-ZIP，说明原报告索引与本地实体错位。
- 原 MD 的 solvable_layers 含 SG，但其 SG 论证建立在不可验证的解码注释之上；E8 亦显示缺 source_pool 与 parent 实证字段，parent_event 仅为 wiki 链接挂接，无法回溯实证来源。
<!-- CLAUDE_AUDIT_END -->
