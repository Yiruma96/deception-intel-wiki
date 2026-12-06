---
title: "[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）"
category: 密码框诱导
platform: macOS
family: MacSweeper
sha256: 8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2
archive_sha256: 6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8886e98ba9d80f4f\MacSweeper"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacSweeper.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_scareware_cleaner_ui
  - macos_auth_exec_privs
coercion_mechanisms:
  - fake_system_cache_cleanup_password_coercion
  - scareware_fake_threat_billing_lure
evasion_techniques:
  - universal_fat_unsigned_scareware
  - launchd_persistence
solvable_layers:
  - page-tagger
  - 3B-Agent
  - HSDR
  - SG
parent_event: "[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）

> **一句话画像**：macOS 早期标志性恐吓清理木马 `MacSweeper`（Universal Fat，451 KB）：夸大系统缓存与隐私风险，以 **`password to continue System Caches removal.`** 话术配合 `AuthorizationExecuteWithPrivileges` 诱导受害者交出管理员密码，并引导至 `mac-imunizator[.]net/buy.php` 付费勒索。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2` |
| 归档包 SHA-256 | `6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `MacSweeper` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `MacSweeper/MacSweeper` / `451,960` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `auth_exec_privs, browser_or_wallet_theft, launchd_persist` |
| 本地解包实体路径 | [MacSweeper](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8886e98ba9d80f4f/MacSweeper) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8886e98ba9d80f4f\MacSweeper`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacSweeper.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacSweeper.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacSweeper.zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **清理恐吓话术与提权耦合实证**：Mach-O 内直出 `password to continue System Caches removal.`、`AuthorizationExecuteWithPrivileges` 及 `mac-imunizator[.]net/buy.php?user=`，是“假优化工具借口索密”跨十年演进谱系的源头实证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_scareware_cleaner_ui, macos_auth_exec_privs`
  - 诱导/胁迫机制：`fake_system_cache_cleanup_password_coercion, scareware_fake_threat_billing_lure`
  - 规避与对抗特征：`universal_fat_unsigned_scareware, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR` + `SG`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
