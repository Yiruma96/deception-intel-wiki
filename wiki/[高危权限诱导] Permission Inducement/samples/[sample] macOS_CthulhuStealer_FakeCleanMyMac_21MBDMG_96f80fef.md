---
title: "[sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer仿CleanMyMac 21.7MB DMG实样：伪造清理软件磁盘映像诱导右键绕过Gatekeeper并触发双密码框窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: Cthulhu-Stealer
sha256: 96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288
archive_sha256: 0e966edb1734ca086554f74df678058476b799a0eb3ce98918a2d27c6da3d283
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\96f80fef3323e5bc\CleanMyMac.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Cthulhu.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_cleaner_dmg_installer
  - macos_gatekeeper_rightclick_bypass
coercion_mechanisms:
  - fake_cleanmymac_cracked_installer_lure
  - double_osascript_and_metamask_password_prompt
evasion_techniques:
  - 21_7mb_unsigned_dmg_container
  - compressed_go_binary_with_dscl_validation
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer仿CleanMyMac 21.7MB DMG实样：伪造清理软件磁盘映像诱导右键绕过Gatekeeper并触发双密码框窃密）

> **一句话画像**：2024–2025 年流行 MaaS 窃密家族 **`Cthulhu Stealer`** 的代表实样 `CleanMyMac.dmg`（21.7 MB 磁盘映像，静态镜像内即检出 `dscl` 片段）：仿冒 Mac 装机必备工具 **CleanMyMac** 破解版诱导用户挂载 DMG 并通过右键打开绕过 Gatekeeper，运行后连续弹出高仿系统密码框（借 `dscl` 验密）与加密钱包口令框收割 Keychain、iCloud 凭证、Telegram 会话与 MetaMask 助记词。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `Cthulhu-Stealer` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Cthulhu/CleanMyMac.dmg` / `DMG` / `21,660,330` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [CleanMyMac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/96f80fef3323e5bc/CleanMyMac.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\96f80fef3323e5bc\CleanMyMac.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Cthulhu.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Cthulhu.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Cthulhu.zip`) |
| 挂载主事件档案 | [[[事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案]] |

## 2. 实际攻击手法与静态逆向实证

- **大体积逼真 DMG 外壳 + `dscl` 本地验密实证**：21.7 MB 磁盘映像体积接近真实桌面清理工具以打消用户疑虑，与本库 `JaskaGO`（`Capcut`）、`OverLord`（`ZoomMeetings`）共同印证“热门 Mac 刚需工具假 DMG”是 macOS 高危诱导的第一大载体。
- **双阶段连环密码框战术**：先骗取系统开机密码（用于解密钥匙串），再针对性弹出 MetaMask 密码框形成“系统+应用”双重凭据收割。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_cleaner_dmg_installer, macos_gatekeeper_rightclick_bypass`
  - 诱导/胁迫机制：`fake_cleanmymac_cracked_installer_lure, double_osascript_and_metamask_password_prompt`
  - 规避与对抗特征：`21_7mb_unsigned_dmg_container, compressed_go_binary_with_dscl_validation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验 `CleanMyMac*.dmg` 是否具备 MacPaw 官方 Developer ID 公证链，对无公证且内嵌 Go 窃密特征的 DMG 直接阻断挂载执行。
  - **HSDR（高敏行为识别）**：拦截非正规签名进程调用 `osascript` 隐藏输入窗 + `dscl` 验密及读取钥匙串/钱包目录。
  - **page-tagger / 3B-Agent**：在 DMG 背景图诱导右键打开与连续假密码框弹出环节双重拦截。
