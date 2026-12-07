---
title: "[sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4（OSX.FairyTale有效签名隐藏拼写检查器SpellingChecker.app：LSUIElement隐身+AppleScript提权）"
category: 高危权限诱导
platform: macOS
family: OSX.FairyTale
sha256: a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66
archive_sha256: cfb21f1da54a47698f6d2ff8f4fac37371d930b106d98c44f2aaca60cfcf6a87
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a9a7a1c48cd12322\\SpellingChecker"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\FairyTale.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_signed_macho_masquerade", "developer_id_signed_payload"]
coercion_mechanisms: ["fake_spelling_checker_utility_lure", "admin_privilege_prompt_lure"]
evasion_techniques: ["valid_developer_id_signature", "gatekeeper_trust_abuse"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4（OSX.FairyTale有效签名隐藏拼写检查器SpellingChecker.app：LSUIElement隐身+AppleScript提权）

> **一句话画像**：SentinelOne 深度剖析的 `OSX.FairyTale` 实样（`SpellingChecker.app`，154 KB）：持有有效 Apple 证书 **`Developer ID Application: Feliks Fedorovich (GH6658GP2D)`** 穿透 Gatekeeper，并在 `Info.plist` 将 **`LSUIElement=True`** 彻底从 Dock 与菜单栏隐身，随后调用 AppleScript `with administrator privileges` 诱骗提权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66` |
| 归档包 SHA-256 | `cfb21f1da54a47698f6d2ff8f4fac37371d930b106d98c44f2aaca60cfcf6a87` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.FairyTale` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `FairyTale/SpellingChecker.app/Contents/MacOS/SpellingChecker` / `154,224` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Feliks Fedorovich (GH6658GP2D)` (`id=com.spelling.checker.Agent`) |
| Bundle ID / 名称 / 隐身标记 | `com.spelling.checker.Agent` / `SpellingChecker` / `LSUIElement=True` |
| 静态高敏行为命中 | `app_data_harvest, auth_exec_privs, installer_or_dmg_wrapper, osascript` |
| 本地解包实体路径 | [SpellingChecker](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a9a7a1c48cd12322/SpellingChecker) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a9a7a1c48cd12322\SpellingChecker`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [FairyTale.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FairyTale.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FairyTale.zip`) |
| 挂载主事件档案 | [[[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案]] |

## 2. 实际攻击手法与静态逆向实证

- **有效签名 + Dock 隐身 + 提权三重特征**：`Info.plist` 实测 `CFBundleIdentifier=com.spelling.checker.Agent`、`LSUIElement=True`，二进制含完整 Apple 签名链与明文 `with administrator privileges` 提权字符串。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_stealth_app_privesc, macos_osascript_admin_privesc`
  - 诱导/胁迫机制：`fake_spelling_checker_utility_lure, osascript_with_administrator_privileges_prompt`
  - 规避与对抗特征：`valid_apple_developer_id_feliks_fedorovich, lsuielement_true_dock_hidden_agent`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅含 Apple 签名链与 plist DTD 标准 URL，无 osascript/LSUIElement/窃密等行为明文字符串；Mach-O 字节层无法支撑 SG 静态判定，故诚实剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a9a7a1c48cd12322/SpellingChecker)

**实证复核摘要**：该样本为 154,224 字节的 Mach-O x86_64 可执行体，哈希与报告一致，并持有 Apple Developer ID（Feliks Fedorovich, GH6658GP2D）有效签名；文件名 SpellingChecker 具备伪装实用工具的外形条件。但其 bin_beh 仅现 Apple 签名与 plist 标准 URL，未见 osascript 提权、LSUIElement 隐身、xattr 隔离剥离或数据窃取等任何行为明文字符串，报告所述核心机制无法在现有字节层复核。受编译期不透明与字符串缺失限制，静态分析仅能确认样本身份与签名元数据，SG 静态层不成立，仅保留 HSDR/3B-Agent 的行为边界观察；建议辅以动态沙箱或深度反混淆，以补证其权限诱导实质。

**本地磁盘实测证据锚点**：
- 磁盘实存 154,224 字节 Mach-O x86_64 可执行体（magic cffaedfe07000001），SHA-256 为 a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66，与报告主载荷哈希一致。
- 签名链含 Apple Certification Authority、Developer ID Certification Authority 与 'Developer ID Application: Feliks Fedorovich (GH6658GP2D)'，属有效 Developer ID 签名，具备通过 Gatekeeper 的签名条件。
- bin_beh 仅见 hxxp://www[.]apple[.]com、hxxp://crl[.]apple[.]com、hxxp://ocsp[.]apple[.]com 等 Apple 签名/plist 标准 URL，未见提权、隐身或窃密行为明文字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 报告称 Info.plist 设 LSUIElement=True 并调用 AppleScript 'with administrator privileges' 提权，但 ground_truth 的 bin_beh 中不存在 osascript、LSUIElement 等任何对应明文字符串，无法复核。
- 报告罗列 app_data_harvest、auth_exec_privs、installer_or_dmg_wrapper、osascript 等静态命中及 XOR 解码剥离 xattr 隔离标记等行为，ground_truth 中均无对应字节或字符串证据，属不可验证的延续性断言。
- 报告将 SG 列入 solvable_layers，但实测字符串仅见 Apple 签名基础设施 URL，静态 SG 判定不成立，分析深度口径需下调。
<!-- CLAUDE_AUDIT_END -->
