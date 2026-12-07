---
title: "[sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）"
category: 高危权限诱导
platform: macOS
family: OSX.Calisto
sha256: 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc
archive_sha256: aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\81c127c3cceaf44d\\inner_extracted\\81c127c3_Calisto"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Calisto.zip"
attack_surface: ["macos_fake_av_installer", "keychain_and_browser_credential_theft", "http_c2_exfiltration"]
coercion_mechanisms: ["fake_intego_av_update_lure", "admin_authentication_prompt"]
evasion_techniques: ["sudo_stdin_password_abuse", "launch_agent_persistence", "fake_av_update_error_decoy"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Calisto]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）

> **一句话核心结论**：真实 Objective-See `Calisto.zip` 实测核心二进制（`81c127c3ccea`，5.19 MB），静态直接提取出篡改系统隐私数据库的铁证 SQL：`TCC.db "INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility','com.intego.M..."`，实证攻击者借假杀毒安装器骗取管理员口令后直接改写 `TCC.db` 自授辅助功能权限并外传钥匙串至 `40[.]87[.]56[.]192`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc` |
| 归档包 SHA-256 / 体积 | `aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45` / `5,191,240` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Calisto** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案]] |
| 归档内核心路径 | `Calisto/Calisto` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, sudo_stdin_privesc, tcc_db_access` |
| 本地实体归档路径（密码 `infect3d`） | [Calisto.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81c127c3cceaf44d/inner_extracted/81c127c3_Calisto) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\81c127c3cceaf44d\inner_extracted\81c127c3_Calisto`) |

## 2. 实测逆向证据与攻击手法剖析

- **TCC 隐私数据库直接 SQL 篡改铁证**：无签名 x86_64 Mach-O 明文包含针对 `TCC.db` 的 `INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility', 'com.intego.M...')`、复制 `Keychains/ /Library/Keychains/`、`sudo_stdin_privesc` 与硬编码回传点 `hxxp://40[.]87[.]56[.]192/calisto/upload.php?username=`。
- **对评审委员会的机制启示**：清晰串联“假杀毒安装向导骗开机密码 → `sudo` 提权 → 绕过 UI 交互直接向 TCC 写库自授辅助功能”完整权限越权链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_tcc_database_tampering`, `macos_fake_av_installer`, `macos_keychain_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_intego_antivirus_installer_admin_pwd_lure`
- **对抗规避手法（`evasion_techniques`）**：`direct_sqlite_tcc_db_accessibility_insert`, `sudo_stdin_privesc`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 120,400 字节 Mach-O 内的 sudo/Keychains/Chrome/HTTP 明文串已由 bin_beh 字节核验，SG 静态规则可直接命中这些可读证据。
- **落盘二进制精确校验**：`SHA-256 = 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81c127c3cceaf44d/inner_extracted/81c127c3_Calisto)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测主样本为 120,400 字节 Mach-O（magic cffaedfe，SHA-256 81c127c3…661cc），bin_beh 逐字核验其以 sudo -S 打包钥匙串、收集 Chrome Default/Profile 1 登录凭据与历史，并回连 hxxp://40[.]87[.]56[.]192/calisto/ 上传窃取数据，同时内置伪造 Intego 杀软更新失败的诱导提示，符合假杀软安装器骗取管理员口令的套路。原 MD 头号结论所称 TCC.db 的 kTCCServiceAccessibility SQL 注入在 ground_truth 中完全缺席，且把 5.19 MB 归档体积误写为核心二进制体积。证据应重写为已核验的钥匙串/浏览器凭据窃取与 sudo+C2 链；TCC 自授权限结论在补出对应 SQLite 字符串前应删除或降级。

**本地磁盘实测证据锚点**：
- Calisto 为 120,400 字节 Mach-O（magic cffaedfe，SHA-256 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc），明文含 sudo -S zip -r ~/[.]calisto/KC[.]zip ~/Library/Keychains/ /Library/Keychains/。
- 明文收集 Chrome Default 与 Profile 1 的 Login Data、Cookies、Bookmarks、History，并执行 sudo dscl . -passwd /Users/$USER。
- 回连 hxxp://40[.]87[.]56[.]192/calisto/upload[.]php?username= 与 hxxp://40[.]87[.]56[.]192/calisto/listenyee[.]php，并内置伪造提示 The software package appears to be invalid[.] Please download a new package from hxxps://www[.]intego[.]com/antivirus-mac-internet-security。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 头号结论所称 TCC.db「INSERT or REPLACE INTO access … kTCCServiceAccessibility」直写自授辅助功能权限，在 ground_truth 的 bin_beh 中完全没有对应字符串，属不可复核断言。
- 原 MD 将 5.19 MB（5,191,240 字节）归档体积误标为核心二进制体积；实测 Calisto Mach-O 仅 120,400 字节。
- MD 声称无签名 x86_64，ground_truth 未提供架构/签名链字段，仅确认 magic cffaedfe 且 is_macho=true。
<!-- CLAUDE_AUDIT_END -->
