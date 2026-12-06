---
title: "[sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team商业间谍软件OSX.Crisis/Morcut：CoreAudio麦克风+截屏键录+全量应用监控）"
category: APT攻击
platform: macOS
family: OSX.Crisis-HackingTeam
sha256: 58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273
archive_sha256: 3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58e4e4853c6cfbb4\install"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Crisis (Morcut).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_commercial_apt_spyware
  - macos_av_and_keylog_surveillance
coercion_mechanisms:
  - fake_adobe_flash_java_applet_lure
evasion_techniques:
  - multi_framework_silent_surveillance_implant
  - launchd_persistence
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team商业间谍软件OSX.Crisis/Morcut：CoreAudio麦克风+截屏键录+全量应用监控）

> **一句话画像**：意大利军工级商业间谍软件商 **Hacking Team** 早期 macOS 植入体 `OSX.Crisis (Morcut)` 实样（`install`，791 KB）：诱骗受害者执行伪装 Flash/Java 载体后，调用 `CoreAudio`/`AppKit`/`ApplicationServices` 实施全量屏幕截取、击键记录、麦克风监听与浏览器/IM 数据回传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273` |
| 归档包 SHA-256 | `3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `OSX.Crisis-HackingTeam` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Crisis (Morcut)/install` / `791,264` 字节 |
| 载荷形态 / 签名链 | `Mach-O Mach-O` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, launchd_persist, screen_or_key_capture` |
| 本地解包实体路径 | [install](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/58e4e4853c6cfbb4/install) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58e4e4853c6cfbb4\install`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Crisis (Morcut).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Crisis%20(Morcut).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Crisis (Morcut).zip`) |
| 挂载主事件档案 | [[[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件]] |

## 2. 实际攻击手法与静态逆向实证

- **军工商业间谍跨框架监控特征**：同时链接 `CoreAudio`、`AppKit`、`Cocoa`、`ApplicationServices`，命中 `screen_or_key_capture`、`app_data_harvest`、`browser_or_wallet_theft`、`launchd_persist` 四项高敏能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_commercial_apt_spyware, macos_av_and_keylog_surveillance`
  - 诱导/胁迫机制：`fake_adobe_flash_java_applet_lure`
  - 规避与对抗特征：`multi_framework_silent_surveillance_implant, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
