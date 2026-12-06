---
title: "[sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4（OSX.FairyTale有效签名隐藏拼写检查器SpellingChecker.app：LSUIElement隐身+AppleScript提权）"
category: 高危权限诱导
platform: macOS
family: OSX.FairyTale
sha256: a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66
archive_sha256: cfb21f1da54a47698f6d2ff8f4fac37371d930b106d98c44f2aaca60cfcf6a87
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a9a7a1c48cd12322\SpellingChecker"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FairyTale.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_stealth_app_privesc
  - macos_osascript_admin_privesc
coercion_mechanisms:
  - fake_spelling_checker_utility_lure
  - osascript_with_administrator_privileges_prompt
evasion_techniques:
  - valid_apple_developer_id_feliks_fedorovich
  - lsuielement_true_dock_hidden_agent
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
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
