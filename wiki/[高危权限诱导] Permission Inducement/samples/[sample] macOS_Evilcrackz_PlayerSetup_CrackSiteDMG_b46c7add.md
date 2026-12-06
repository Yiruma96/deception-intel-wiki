---
title: "[sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）"
category: 高危权限诱导
platform: macOS/DMG
family: Evilcrackz-DMG
sha256: b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed
archive_sha256: d5a01be3a363465eba1329edc7bf87fe290625980e52bb1ad15b3df57fee01e5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b46c7add864f9bc8\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_pirated_crack_site_dmg
  - macos_fake_media_player_installer
coercion_mechanisms:
  - pirated_software_player_setup_lure
evasion_techniques:
  - 418kb_unsigned_player_setup_dmg
  - crack_portal_seo_distribution_wazusoft
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）

> **一句话画像**：通过盗版破解软件站（`Evilcrackz` / `wazusoft`）大面积分发的假播放器实样 **`PlayerSetup.dmg`**（417.9 KB 无公证 DMG）：与同期同渠道 `ViaCrackSite` 实样 `application_v1.1.dmg`（`08ff8a65`，661 KB）共同代表“盗版软件搜索下载站 → 假通用安装器 DMG → 诱骗输入管理员密码植入广告木马/窃密器”的高频长尾感染面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `Evilcrackz-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `PlayerSetup.dmg` / `2022-10-30` / `417,884` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, Evilcrackz, wazusoft` |
| 本地解包实体路径 | [b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b46c7add864f9bc8/b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b46c7add864f9bc8\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg`) |
| 本地加密归档包（密码 `infected`） | [b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **418 KB 假播放器安装镜像特征**：真实视频播放器体积远超 418 KB，此轻壳镜像专用于诱导用户跨越 Gatekeeper 后按远端策略下发二次载荷。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_crack_site_dmg, macos_fake_media_player_installer`
  - 诱导/胁迫机制：`pirated_software_player_setup_lure`
  - 规避与对抗特征：`418kb_unsigned_player_setup_dmg, crack_portal_seo_distribution_wazusoft`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截下载自盗版破解站、体积 < 1 MB 且无 Apple 公证的 `PlayerSetup.dmg`。
  - **HSDR（高敏行为识别）**：阻断未签名安装向导请求管理员权限后静默拉取并安装第三方载荷。
  - **3B-Agent**：在破解站跳转下载通用安装器时提示高危投毒风险。
