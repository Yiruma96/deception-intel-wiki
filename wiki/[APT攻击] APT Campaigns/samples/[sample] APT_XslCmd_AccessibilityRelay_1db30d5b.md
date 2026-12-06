---
title: "[sample] APT_XslCmd_AccessibilityRelay_1db30d5b（FireEye披露APT macOS后门XslCmd：探测AccessibilityAPIEnabled+截屏键录+翻译引擎隐蔽C2中继）"
category: APT攻击
platform: macOS
family: OSX.XslCmd
sha256: 1db30d5b2bb24bcc4b68d647c6a2e96d984a13a28cc5f17596b3bfe316cca342
archive_sha256: 8460655b098012322ac623c454b10554696032a2ee329d17dd4ceafe8a58bea1
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1db30d5b2bb24bcc\XslCmd"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XslCmd.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_accessibility_api_abuse
  - macos_apt_backdoor_keylogger
coercion_mechanisms:
  - targeted_apt_macos_trojan_delivery
evasion_techniques:
  - accessibility_api_enabled_probe
  - google_translate_babelfish_covert_relay
  - universal_fat_apt_implant
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] APT_XslCmd_AccessibilityRelay_1db30d5b（FireEye披露APT macOS后门XslCmd：探测AccessibilityAPIEnabled+截屏键录+翻译引擎隐蔽C2中继）

> **一句话画像**：FireEye 披露的高级定向 macOS 后门 `OSX.XslCmd` 实样（Universal Fat，345 KB）：显式检测系统 **`AccessibilityAPIEnabled` (`accessibility.api`)** 辅助功能开关状态以驱动隐蔽击键监听与屏幕截取，并利用 Google Translate / Yahoo Babelfish 翻译代理 URL 掩饰 C2 流量。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `1db30d5b2bb24bcc4b68d647c6a2e96d984a13a28cc5f17596b3bfe316cca342` |
| 归档包 SHA-256 | `8460655b098012322ac623c454b10554696032a2ee329d17dd4ceafe8a58bea1` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `OSX.XslCmd` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `XslCmd/XslCmd` / `345,360` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `app_data_harvest, auth_exec_privs, launchd_persist, screen_or_key_capture` |
| 本地解包实体路径 | [XslCmd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1db30d5b2bb24bcc/XslCmd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1db30d5b2bb24bcc\XslCmd`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [XslCmd.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/XslCmd.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XslCmd.zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **无障碍 API 探测 + 翻译代理隧道实证**：二进制明文检出 `AccessibilityAPIEnabled`、`accessibility.api`、`auth_exec_privs`、`screen_or_key_capture` 及 `translate.google.com/translate?...` / `babelfish.yahoo.com/translate_url?...` 隐蔽中继模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_accessibility_api_abuse, macos_apt_backdoor_keylogger`
  - 诱导/胁迫机制：`targeted_apt_macos_trojan_delivery`
  - 规避与对抗特征：`accessibility_api_enabled_probe, google_translate_babelfish_covert_relay, universal_fat_apt_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
