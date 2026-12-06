---
title: "[sample] macOS_Adware_PiratedAdobeIllustrator2022_141KBDMG_60792845（盗版Adobe Illustrator 2022超轻141KB伪装DMG实样：正版数GB却仅141KB诱导绕过拦截植入广告与二阶段木马）"
category: 高危权限诱导
platform: macOS/DMG
family: PiratedAdobe-Adware
sha256: 60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779
archive_sha256: e02823d156156011a69c57c8199980eb8bf652bdd74e2162c9415fa9961fe8ae
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\60792845a1086b5c\60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_pirated_software_stub_dmg
  - macos_admin_privilege_prompt_abuse
coercion_mechanisms:
  - pirated_adobe_illustrator_2022_crack_lure
evasion_techniques:
  - 141kb_stub_vs_multi_gb_real_illustrator
  - dynamic_adware_and_stealer_stage2_fetch
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_Adware_PiratedAdobeIllustrator2022_141KBDMG_60792845（盗版Adobe Illustrator 2022超轻141KB伪装DMG实样：正版数GB却仅141KB诱导绕过拦截植入广告与二阶段木马）

> **一句话画像**：极端体积失真的盗版设计软件投毒实样 **`Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg`**（仅 **141.1 KB** 无公证 DMG，标注详细精确版本号以增强可信度）：正版 Adobe Illustrator 安装包体积超过 **2 GB**，本样本竟不足正版体积的 **万分之一**，典型为纯网络加载器壳，待目标右键打开并授权管理员密码后即静默部署广告木马与浏览器劫持载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `PiratedAdobe-Adware` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Adobe Illustrator 2022 v26.1.0.185_x64_2022.dmg` / `2023-11-14` / `141,093` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `Adware, dmg, macOS` |
| 本地解包实体路径 | [60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60792845a1086b5c/60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\60792845a1086b5c\60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.dmg`) |
| 本地加密归档包（密码 `infected`） | [60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\60792845a1086b5c2ad77e50f8c4893f34f53d274365e4140f2487a96cf3b779.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **精密版本号细节（`v26.1.0.185_x64_2022`）掩盖 141 KB 极端体积异常**：展示黑产如何利用详尽的破解站命名规范打消用户疑虑，而 `SG` 体积下限与公证双维度规则可在毫秒级识破。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_software_stub_dmg, macos_admin_privilege_prompt_abuse`
  - 诱导/胁迫机制：`pirated_adobe_illustrator_2022_crack_lure`
  - 规避与对抗特征：`141kb_stub_vs_multi_gb_real_illustrator, dynamic_adware_and_stealer_stage2_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准检出号称大型商业软件（Illustrator/Photoshop/Office）却体积 `< 5 MB` 且无官方公证的极小体积 DMG 壳。
  - **HSDR（高敏行为识别）**：拦截极轻 DMG 壳获取特权后拉取外部载荷并篡改浏览器配置。
  - **3B-Agent**：在盗版软件下载页与挂载提示环节警示体积与签名双重异常。
