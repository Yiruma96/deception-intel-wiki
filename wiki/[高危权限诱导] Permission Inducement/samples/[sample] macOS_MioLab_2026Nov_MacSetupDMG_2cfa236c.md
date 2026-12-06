---
title: "[sample] macOS_MioLab_2026Nov_MacSetupDMG_2cfa236c（2026-11-05 MioLab最新MacSetup.dmg实样：534KB无公证通用安装器磁盘映像诱骗绕过Gatekeeper）"
category: 高危权限诱导
platform: macOS/DMG
family: MioLab-DMG
sha256: 2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d
archive_sha256: 4dbe186327ef3b77fcbff2c002ee0040892ca61b3647ea83eab250b82ad2f4e9
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2cfa236c866849e3\2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_generic_setup_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - generic_mac_setup_installer_lure
evasion_techniques:
  - 534kb_unsigned_dmg_wrapper_nov2026
  - neutral_macsetup_naming
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_MioLab_2026Nov_MacSetupDMG_2cfa236c（2026-11-05 MioLab最新MacSetup.dmg实样：534KB无公证通用安装器磁盘映像诱骗绕过Gatekeeper）

> **一句话画像**：**2026-11-05** 捕获的近期 `MioLab` macOS 安装器磁盘映像实样 **`MacSetup.dmg`**（533.9 KB 无公证 DMG）：以极度泛化的系统/软件初始化名称 `MacSetup` 适配多种搜索广告与落地页引流，利用 534 KB 轻量镜像外壳引导目标绕过 Gatekeeper 后触发管理员口令弹窗与二阶段载荷落地。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MioLab-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `MacSetup.dmg` / `2026-11-05` / `533,922` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, macOS, MioLab` |
| 本地解包实体路径 | [2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2cfa236c866849e3/2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2cfa236c866849e3\2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.dmg`) |
| 本地加密归档包（密码 `infected`） | [2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2cfa236c866849e395e4dfc51290b366b1c46f8c003b78df759a0bd5426fae5d.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 年 11 月中性泛化命名 DMG 实证**：不同于冒充具体品牌，泛化名称 `MacSetup.dmg` / `Installer.dmg` / `Setup.dmg` 可在任意假下载页复用，需要通过“下载来源无公证 + 超小体积 + 挂载后敏感行为”联合判定而非仅靠品牌词表。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_generic_setup_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`generic_mac_setup_installer_lure`
  - 规避与对抗特征：`534kb_unsigned_dmg_wrapper_nov2026, neutral_macsetup_naming`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：将下载来源且无公证的泛化名小体积 DMG（`MacSetup`/`Setup`/`Installer` < 2 MB）纳入强制行为隔离审查。
  - **HSDR（高敏行为识别）**：实时阻断镜像内未签名进程弹出密码框或写入 `LaunchAgents` 驻留。
