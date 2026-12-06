---
title: "[sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）"
category: 高危权限诱导
platform: macOS/DMG
family: ViaCrackSite-DMG
sha256: 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4
archive_sha256: e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\08ff8a6500d623b0\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_crack_site_generic_dmg
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - pirated_crack_portal_application_v1_1_lure
evasion_techniques:
  - 662kb_unsigned_generic_dmg
  - generic_versioned_filename_evasion
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）

> **一句话画像**：**2024-02-14** 捕获的盗版破解站分发实样 **`application_v1.1.dmg`**（661.7 KB 无公证 DMG，标签 `ViaCrackSite`）：采用去品牌化的通用版本号名 `application_v1.1` 在批量盗版软件索引站自动替换复用，诱导主动寻找破解软件的用户右键打开绕过 Gatekeeper 并授予高敏权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `ViaCrackSite-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `application_v1.1.dmg` / `2024-02-14` / `661,658` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `DMG, MacOS, ViaCrackSite` |
| 本地解包实体路径 | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\08ff8a6500d623b0\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg`) |
| 本地加密归档包（密码 `infected`） | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **破解站去品牌泛化壳体量化样本**：与 `Evilcrackz PlayerSetup.dmg`、`MacSetup.dmg` 共同验证盗版下载站渠道大量采用 400–700 KB 级无公证通用命名 DMG。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_crack_site_generic_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`pirated_crack_portal_application_v1_1_lure`
  - 规避与对抗特征：`662kb_unsigned_generic_dmg, generic_versioned_filename_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、体积 < 1 MB 且使用泛化占位名 `application_v*.dmg` 的外部下载镜像。
  - **HSDR（高敏行为识别）**：阻断挂载后启动隐藏脚本拉取二阶段载荷或弹窗骗密。
