---
title: "[sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller伪造通用Mac安装器DMG实样：431KB轻量无签名镜像诱导挂载执行与捆绑提权）"
category: 高危权限诱导
platform: macOS/DMG
family: MacInstaller
sha256: 6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8
archive_sha256: 3a3679b5426254839432512bd23d1dfda1cbd66590d46b747b0b0052c34488fc
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e22a1d9f931ac1c\MacInstaller.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacInstaller.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_installer_dmg
  - macos_admin_privilege_prompt_abuse
coercion_mechanisms:
  - generic_mac_installer_wizard_lure
evasion_techniques:
  - compact_431kb_unsigned_dmg_stager
  - dynamic_stage2_bundle_delivery
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller伪造通用Mac安装器DMG实样：431KB轻量无签名镜像诱导挂载执行与捆绑提权）

> **一句话画像**：轻量型 macOS 假安装器家族 **`MacInstaller`** 实样 `MacInstaller.dmg`（430.9 KB 无签名 DMG）：采用超小体积外壳仅承载精简安装向导界面，待目标挂载并授权管理员权限后再从远端动态下发并静默安装广告木马或浏览器劫持载荷，与 `InstallCore`（1.79 MB）共同印证“小壳动态下发”规避传统静态病毒库查杀的工业化套路。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6e22a1d9f931ac1c026f5ac953d88e84f507a9ca51dfd089f4f2539ce4369cb8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MacInstaller` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `MacInstaller/MacInstaller.dmg` / `DMG` / `430,917` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [MacInstaller.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e22a1d9f931ac1c/MacInstaller.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e22a1d9f931ac1c\MacInstaller.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [MacInstaller.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacInstaller.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacInstaller.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **超轻量 431 KB 假安装器指纹**：将真实恶意载荷全部后置至授权后的云端下发阶段，使落盘 DMG 本身保持极低体积与低静态特征密度。
- **通用安装器命名泛化伪装**：以 `MacInstaller` 中性命名适配任意搜索下载跳转落地页。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_installer_dmg, macos_admin_privilege_prompt_abuse`
  - 诱导/胁迫机制：`generic_mac_installer_wizard_lure`
  - 规避与对抗特征：`compact_431kb_unsigned_dmg_stager, dynamic_stage2_bundle_delivery`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对下载来源的极小体积（`< 1 MB`）无公证通用命名 DMG 安装器施加高危预审。
  - **HSDR（高敏行为识别）**：阻断挂载镜像内无签名向导获取管理员密码后从非软件官网域静默拉取并安装额外载荷。
  - **3B-Agent**：结合下载页语境识破伪装下载按钮导流的假通用安装器。
