---
title: "[sample] CrashStealer_FakeCrashReporter_a1966a6d（15.4MB ARM64窃密器Ad-Hoc伪造com.apple.crashreporter冒充系统崩溃报告进程）"
category: 密码框诱导
platform: macOS
family: CrashStealer
sha256: a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007
archive_sha256: 7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a1966a6d6f54a025\\inner_extracted\\a1966a6d_CrashReporter"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CrashStealer.zip"
attack_surface: ["macos_macho_stealer_payload", "fake_crash_reporter_lure", "dmg_delivery_container"]
coercion_mechanisms: ["crash_reporter_naming_lure"]
evasion_techniques: ["unsigned_macho_no_cert_chain", "dmg_inside_zip_container"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, CrashStealer]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] CrashStealer_FakeCrashReporter_a1966a6d（15.4MB ARM64窃密器Ad-Hoc伪造com.apple.crashreporter冒充系统崩溃报告进程）

> **一句话核心结论**：真实 Objective-See `CrashStealer.zip` 实测 ARM64 窃密二进制（`CrashReporter`，`a1966a6d6f54`，15.4 MB），在 Ad-Hoc 临时签名中冒用苹果核心系统服务名 `com.apple.crashreporter` 却无任何 Apple 证书链，链接 `AppKit`/`CoreGraphics` 窃取浏览器与钱包凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007` |
| 归档包 SHA-256 / 体积 | `7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6` / `15,430,091` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **CrashStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |
| 归档内核心路径 | `CrashStealer/CrashReporter` |
| Mach-O 架构 / 签名链 | `arm64` / `Ad-Hoc 临时签名` (`id=com.apple.crashreporter`) |
| 静态命中行为特征 | `browser_or_wallet_theft` |
| 本地实体归档路径（密码 `infect3d`） | [CrashStealer.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a1966a6d6f54a025/inner_extracted/a1966a6d_CrashReporter) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a1966a6d6f54a025\inner_extracted\a1966a6d_CrashReporter`) |

## 2. 实测逆向证据与攻击手法剖析

- **苹果核心诊断进程强冒名**：CodeDirectory 直接声明 `com.apple.crashreporter`（`adhoc=True, certs=[]`），文件体积膨胀至 15.4 MB，静态命中 `browser_or_wallet_theft`，再次验证对 `com.apple.*` 前缀执行签名链硬绑定校验的高 ROI 价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_crashreporter_process_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_crashreporter_adhoc_id`, `15mb_arm64_bloated_binary`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可执行 Mach-O 未提取到可验证的行为字符串，且证书链为空、无真实 C2，SG 静态层缺乏可靠依据，故剔除。
- **落盘二进制精确校验**：`SHA-256 = a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a1966a6d6f54a025/inner_extracted/a1966a6d_CrashReporter)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测确认该样本为 ZIP 容器内的 macOS Mach-O 可执行文件（3,190,128 B，magic cffaedfe），另含 94 B readme 与未分析的 Werkbit.dmg；readme 指向 JAMF 的 CrashStealer 公开分析，可作为家族归属的唯一旁证。除 Security.framework 路径与通用 URL 前缀外，二进制未暴露可验证的 C2、签名标识或窃密行为串，原 MD 关于 15.4 MB、com.apple.crashreporter Ad-Hoc 标识及 browser_or_wallet_theft 的表述均超出 ground_truth 证据边界。该样本只能做行为边界级判定，不能据现有字节确认其具体窃密实现，应重写证据并补做 Werkbit.dmg 解包核验。

**本地磁盘实测证据锚点**：
- 归档解包共 3 个成员：CrashStealer/CrashReporter（Mach-O，magic cffaedfe）、CrashStealer/readme.txt（94 B）、CrashStealer/Werkbit.dmg；CrashReporter 实测 3,190,128 字节，SHA-256 为 a1966a6d…cd7007。
- CrashReporter 明文串仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security、hxxp:// 与 hxxps:// 前缀及 www[.]apple[.]com DTD，certs 为空，未提取到任何实际 C2 域名。
- readme.txt 全文仅含一条指向 hxxps://www[.]jamf[.]com/blog/crashstealer-macos-infostealer-analysis/ 的公开分析链接。

**自查纠偏记录（较旧版报告修正项）**：
- 标题与正文称核心二进制 15.4 MB / ARM64；实测 CrashReporter 仅 3,190,128 字节（约 3.19 MB），ground_truth 未给出 CPU 架构，15.4 MB 疑为归档体积口径混用。
- MD 称 Ad-Hoc 签名 id=com.apple.crashreporter、链接 AppKit/CoreGraphics 且静态命中 browser_or_wallet_theft；ground_truth 仅显示 certs=[] 与 Security.framework，无签名标识符、无 AppKit/CoreGraphics、无该行为标签，均不可验证。
- 归档第三成员 Werkbit.dmg 未被分析，可能是真正的投递载体；E1 修正将落盘路径改为重命名后的 a1966a6d_CrashReporter，与 MD 表格的归档内路径口径不一致。
- MD 将 solvable_layers 标为 SG，但现有二进制字节无任何可验证的窃密行为串，静态层依据不足。
<!-- CLAUDE_AUDIT_END -->
