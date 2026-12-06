---
title: "[sample] macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164（有效Apple开发者证书签发恶意PKG实样：Developer ID Installer: Ally Davidson 4DU8QDZ7J7零警告绕过Gatekeeper）"
category: 高危权限诱导
platform: macOS/PKG
family: Signed-PKG-Dropper
sha256: 302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567
archive_sha256: 1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\302ad1644228fadb\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_signed_xar_pkg_installer
  - macos_postinstall_script_execution
coercion_mechanisms:
  - legitimate_macos_installer_admin_prompt_abuse
evasion_techniques:
  - valid_apple_developer_id_installer_4DU8QDZ7J7
  - compact_25_8kb_script_only_xar_pkg
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164（有效Apple开发者证书签发恶意PKG实样：Developer ID Installer: Ally Davidson 4DU8QDZ7J7零警告绕过Gatekeeper）

> **一句话画像**：持有有效 Apple 安装包开发者证书 **`Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`** 的极简恶意 `.pkg`（XAR）实样（仅 25.9 KB）：凭借合法开发者签名直接零警告通过 macOS Gatekeeper 校验，诱骗目标在原生系统安装器内输入管理员密码，随即借 `preinstall`/`postinstall` 钩子以 `root` 权限执行隐蔽脚本或拉取二阶段载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/PKG` / `Signed-PKG-Dropper` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown` / `PKG/XAR` / `25,860` 字节 |
| 代码签名链 / CodeSign ID | `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/302ad1644228fadb/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\302ad1644228fadb\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip`) |
| 挂载主事件档案 | [[[事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案]] |

## 2. 实际攻击手法与静态逆向实证

- **“超轻量 25 KB + 合法 Developer ID Installer”典型恶意 PKG 画像**：正常桌面软件 `.pkg` 通常携带数兆至数十兆应用主体，而仅 25.9 KB 的 XAR 包几乎不含正常应用负载，典型为纯 `preinstall`/`postinstall` 脚本触发器，却借真实个人开发者签名（`4DU8QDZ7J7`）绕过系统拦截。
- **强化白签名对抗实证**：与本库 `RustyAttr`（`4JD8PRGDX9`）、`Yort`（`9272GLLGN6`）等 15+ 枚有效 Apple 证书实样共同向评审委员会证明：绝不可把“Apple 开发者签名有效”等同于安全放行。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_xar_pkg_installer, macos_postinstall_script_execution`
  - 诱导/胁迫机制：`legitimate_macos_installer_admin_prompt_abuse`
  - 规避与对抗特征：`valid_apple_developer_id_installer_4DU8QDZ7J7, compact_25_8kb_script_only_xar_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对体积异常精简（`< 100 KB`）却含可执行 `preinstall`/`postinstall` 脚本、且由低信誉个人 `Developer ID Installer` 签发的 `.pkg` 实施深度脚本解包审计。
  - **HSDR（高敏行为识别）**：实时监控 `installer` 进程在安装脚本中调用 `curl`/`osascript`/`profiles` 或拉起外部下载链接。
  - **3B-Agent**：结合来源网页/邮件与安装包体积异常在管理员密码框前发出提示。
