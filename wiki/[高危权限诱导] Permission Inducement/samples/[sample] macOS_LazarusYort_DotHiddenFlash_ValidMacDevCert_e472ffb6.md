---
title: "[sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜Lazarus OSX.Yort实样：持有有效Apple开发者签名Oleg Krasilnikov+点号隐藏Mach-O .Flash Player+截屏与钥匙串窃密）"
category: 高危权限诱导
platform: macOS/Mach-O
family: Lazarus-Yort
sha256: e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9
archive_sha256: eaceab72b708a5532c70616131f5f60158123fa51168b28fa6a6d56c1ad1e3c3
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e472ffb6fb34a608\Flash_Player"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Yort.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_trojan_app_bundle
  - macos_screen_capture_and_keychain_theft
coercion_mechanisms:
  - album_app_and_flash_player_double_disguise
evasion_techniques:
  - valid_apple_mac_developer_cert_9272GLLGN6
  - dot_prefixed_hidden_executable_dot_flash_player
  - 33_8mb_universal_fat_bundle
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] Lazarus组织OSX.WatchCat与OSX.Yort伪装加密货币看盘与交易应用诱导安装植入WebShell远控案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6（朝鲜Lazarus OSX.Yort实样：持有有效Apple开发者签名Oleg Krasilnikov+点号隐藏Mach-O .Flash Player+截屏与钥匙串窃密）

> **一句话画像**：朝鲜 **Lazarus** 关联 macOS 间谍实样 **`OSX.Yort`**（33.8 MB Universal Fat ObjC）：打包在 `Album.app/Contents/MacOS/.Flash Player`（**利用前导点号 `.` 隐藏可执行文件名**），代码签名标识符冒充 `com.macromedia.Flash Player.app` 且罕见携有真实签发的 Apple 开发者证书 **`Mac Developer: Oleg Krasilnikov (9272GLLGN6)`**，静态同时命中 `KeychainCopyDefault`、加密钱包路径与 `screen_capture` 截屏窃密原语。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e472ffb6fb34a6085ae0d0e16ea82c0da3660738ebc4fec4770521d1e1f7fcc9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Lazarus-Yort` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Yort/B/Album.app/Contents/MacOS/.Flash Player` / `Universal Fat` / `33,770,784` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `com.macromedia.Flash Player.app` |
| Bundle ID / Name | `Mac Developer: Oleg Krasilnikov (9272GLLGN6) com.macromedia.Flash Player` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `objc` / `keychain, wallet, screen_capture` |
| 本地解包实体路径 | [Flash_Player](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e472ffb6fb34a608/Flash_Player) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e472ffb6fb34a608\Flash_Player`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Yort.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Yort.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Yort.zip`) |
| 挂载主事件档案 | [[[APT] Lazarus组织OSX.WatchCat与OSX.Yort伪装加密货币看盘与交易应用诱导安装植入WebShell远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **合法 Apple 个人开发者证书 + 点号隐藏二进制双层绕过**：通过窃用/注册 `Oleg Krasilnikov (9272GLLGN6)` 合法签名降低 Gatekeeper 警觉，同时在 `Album.app` 内部以 `.Flash Player` 隐藏真实入口并夹带 Flash Player 版本 URL 伪装正常组件。
- **全栈监控能力实证**：单一 33.8 MB 二进制同时整合 `KeychainCopyDefault` 钥匙串提取、钱包窃取与屏幕截取，验证了“白签名不等于良性”的核心评审论据。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_trojan_app_bundle, macos_screen_capture_and_keychain_theft`
  - 诱导/胁迫机制：`album_app_and_flash_player_double_disguise`
  - 规避与对抗特征：`valid_apple_mac_developer_cert_9272GLLGN6, dot_prefixed_hidden_executable_dot_flash_player, 33_8mb_universal_fat_bundle`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出「`Album.app` 主二进制为前导点号隐藏文件 `.Flash Player`」+「声明 `com.macromedia.Flash Player` 却由个人开发者 `9272GLLGN6` 签发」的强矛盾特征。
  - **HSDR（高敏行为识别）**：拦截相册/播放器伪装应用静默调用 `KeychainCopyDefault` 与后台持续截屏。
  - **3B-Agent**：在加密交易员安装来源不明的第三方看盘/相册应用并触发隐私授权时联动阻断。
