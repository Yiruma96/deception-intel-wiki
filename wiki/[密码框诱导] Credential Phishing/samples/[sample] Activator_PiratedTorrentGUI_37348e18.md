---
title: "[sample] Activator_PiratedTorrentGUI_37348e18（BT盗版激活器Universal Fat假GUI诱骗提权与加密钱包窃密）"
category: 密码框诱导
platform: macOS
family: Activator
sha256: 37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f
archive_sha256: 46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\37348e1864b8aaab\\inner_extracted\\37348e18_GUI"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Activator.zip"
attack_surface: ["pirated_macos_activator_gui", "launchagent_persistence_helper", "swiftui_alert_credential_lure"]
coercion_mechanisms: ["free_pirated_software_activation_lure"]
evasion_techniques: ["universal_fat_binary", "swiftui_native_gui_cover", "helper_writes_launchagent_plist"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Activator]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Activator_PiratedTorrentGUI_37348e18（BT盗版激活器Universal Fat假GUI诱骗提权与加密钱包窃密）

> **一句话核心结论**：真实 Objective-See `Activator.zip` 实测载荷 `GUI`（`37348e1864b8`，Universal Fat，Ad-Hoc 极简标识 `-.GUI`），伪装成 BT 种子盗版 Mac 软件激活器界面，借 `AuthorizationExecuteWithPrivileges` 诱骗管理员密码后窃取加密钱包并植入持久化后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f` |
| 归档包 SHA-256 / 体积 | `46af4d4d875cc16ff56a0925be668c08da2294c0c5e73525755d868f25a80207` / `109,951` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **Activator** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `Activator/GUI` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=-.GUI`) |
| 静态命中行为特征 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Activator.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/37348e1864b8aaab/inner_extracted/37348e18_GUI) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\37348e1864b8aaab\inner_extracted\37348e18_GUI`) |

## 2. 实测逆向证据与攻击手法剖析

- **盗版激活器社工面**：链接 `AppKit` 与 `Security.framework`，静态命中 `auth_exec_privs`、`browser_or_wallet_theft` 与 `launchd_persist`，以“一键免费激活昂贵商业软件”诱导开发者与设计师主动越过 Gatekeeper 并输密提权。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pirated_installer`, `macos_crypto_wallet_theft`, `macos_admin_elevation`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_macos_app_crack_activator_gui`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_dash_gui`, `auth_exec_privs_elevation`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 主载荷为明文可解析的 SwiftUI Mach-O，内层 tool 暴露 /bin/bash 与 LaunchAgent plist 模板等明文串，具备 SG 静态提取条件；但主 GUI 内未出现密码提示文案，假弹窗口径仅由 SwiftUI Alert 符号与 Security.framework 链接间接支撑，钱包/浏览器窃密字符串缺位。
- **落盘二进制精确校验**：`SHA-256 = 37348e1864b8aaab9fb284023ef2a6e3a775c94c0e72d875de4be8593c010a5f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/37348e1864b8aaab/inner_extracted/37348e18_GUI)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地落盘主体与报告声明哈希完全一致，magic cafebabe00000002 证实为双架构 Universal Mach-O；归档解出 GUI、readme.txt、tool 三成员，其中 GUI 只暴露 SwiftUI 界面符号与 Security.framework 链接，tool 则携带 /bin/bash 与 /Library/LaunchAgents/launched[.]%@[.]plist 持久化写入模板。静态证据仅支持“SwiftUI 假激活器界面 + helper 安装 LaunchAgent”这一行为边界，报告所宣称的 auth_exec_privs、browser_or_wallet_theft 及 Ad-Hoc 签名在 ground_truth 中均无可核验字段，属需按实测字节重写的越界结论。

**本地磁盘实测证据锚点**：
- 落盘主体 SHA-256 为 37348e18…0a5f、体积 416,864 字节、magic cafebabe00000002，与报告哈希一致，确定为双架构 Universal Mach-O。
- 归档共解出 3 个成员：Activator/GUI、Activator/readme.txt、Activator/tool；其中 Activator/tool（sha256 b0edade6…0f5，174,192 字节）含 /bin/bash 与 /Library/LaunchAgents/launched[.]%@[.]plist，是唯一可直接静态佐证的持久化写入逻辑。
- 主 GUI 的 bin_beh 仅见 /System/Library/Frameworks/Security[.]framework/Versions/A/Security、/System/Library/Frameworks/SwiftUI[.]framework/Versions/A/SwiftUI 及 _$s7SwiftUI5AlertV6ButtonVMn 等 Alert 组件符号，未见提权调用、钱包路径或密码提示明文。

**自查纠偏记录（较旧版报告修正项）**：
- 报告表格宣称静态命中 auth_exec_privs、browser_or_wallet_theft、launchd_persist 三项，但 ground_truth 中主载荷 Activator/GUI 的 bin_beh 仅有 SwiftUI 与 Security.framework 符号，三项行为标签在字节层面均不存在。
- 持久化证据实际来自归档第三成员 Activator/tool（sha256 b0edade6…0f5）的 /Library/LaunchAgents/launched[.]%@[.]plist 与 /bin/bash 字符串，报告却将 launchd 持久化归因于主 GUI，归因错位；且报告正文完全未提及该 tool 成员。
- 报告称签名链为 Ad-Hoc（id=-.GUI），但 ground_truth 的 bin_certs 为空数组，无任何签名/证书字段，该结论不可核验。
- 报告 archive_sha256 46af4d4d…0207 与归档体积 109,951 字节在 ground_truth 中无对应字段，无法核对；且 E1 修正后的落盘主体为解包内层 37348e18_GUI（416,864 字节），报告仍以 Activator.zip 作为 local_sample_path。
<!-- CLAUDE_AUDIT_END -->
