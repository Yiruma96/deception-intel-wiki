---
title: "[sample] macOS_Phexia_DualDDRCheckPwd_7a8fc48c（2025年末Phexia窃密木马：dscl本地验密脚本+Steam与Telegram双死信箱解析C2）"
category: 密码框诱导
platform: macOS
family: PhexiaStealer
sha256: 7a8fc48ce4df4448b91a1e6b66410cca6993ac072cb12860b9cfa6438b25ed8e
archive_sha256: 8b36482ca4457ce393e43c9954f27bce8d0bab800497900be526559a1b48be51
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a8fc48ce4df4448\apps.bin"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Phexia.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_osascript_fake_pwd_dialog
  - macos_launchagent_persistence
coercion_mechanisms:
  - osascript_hidden_answer_pwd_loop
  - dscl_authonly_local_password_verification
evasion_techniques:
  - steam_and_telegram_dual_dead_drop_resolver
  - universal_fat_adhoc_loader
  - randomized_launchagent_plist
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Phexia_DualDDRCheckPwd_7a8fc48c（2025年末Phexia窃密木马：dscl本地验密脚本+Steam与Telegram双死信箱解析C2）

> **一句话画像**：2025 年末 Moonlock Lab 披露的 macOS 窃密件 `Phexia` 实样：临时签名 Universal Fat 加载器 `apps.bin`（101 KB）内置 **Steam 资料页（`steamcommunity[.]com/id/phefuckxia`）+ Telegram 机器人（`t[.]me/phefuckxiabot`）双死信箱（Dual-DDR）**解析活动 C2，伴随 `phexia_stealer.scpt`（`BuildTXD: ad9bc13f...`）经 `dscl . authonly` 循环校验诱导弹窗所套取的本机密码并写入随机名 LaunchAgent 持久化。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7a8fc48ce4df4448b91a1e6b66410cca6993ac072cb12860b9cfa6438b25ed8e` |
| 归档包 SHA-256 | `8b36482ca4457ce393e43c9954f27bce8d0bab800497900be526559a1b48be51` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `PhexiaStealer` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Phexia/apps.bin` / `101,536` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=9e410d7320e53cfa145597824b9f6060UBF-55554944d1782379f5233c60914e582ab6e79e25`) |
| 静态高敏行为命中 | `launchd_persist, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地解包实体路径 | [apps.bin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a8fc48ce4df4448/apps.bin) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a8fc48ce4df4448\apps.bin`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Phexia.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Phexia.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Phexia.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **实测脚本级验密与双 DDR 证据**：归档内置 `phexia_stealer.scpt` 明确定义 `on checkPassword(username, pwd)` 调用 `dscl . authonly` 校验用户输入口令正确性；主程序 `apps.bin` 硬编码双死信箱 URL 并创建 `LaunchAgents/com.%s.gfskjsnghdjsvuxj.plist` 调用 `osascript` 驻留。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_osascript_fake_pwd_dialog, macos_launchagent_persistence`
  - 诱导/胁迫机制：`osascript_hidden_answer_pwd_loop, dscl_authonly_local_password_verification`
  - 规避与对抗特征：`steam_and_telegram_dual_dead_drop_resolver, universal_fat_adhoc_loader, randomized_launchagent_plist`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
