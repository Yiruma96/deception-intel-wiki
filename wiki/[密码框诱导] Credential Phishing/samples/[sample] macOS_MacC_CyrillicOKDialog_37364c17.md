---
title: "[sample] macOS_MacC_CyrillicOKDialog_37364c17（Mac.c窃密加载器：假系统不兼容+西里尔字母ОК停止图标密码窗与云端AppleScript）"
category: 密码框诱导
platform: macOS
family: Mac.c-Stealer
sha256: 37364c17e1bedbcf2d6fa4cde5195f00fc5b328383173a931d568ab74b3893ed
archive_sha256: 327dc7e90ce3570f30915c9943b33aadd96ef4994a4a669d533b0e8daec04de4
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\37364c17e1bedbcf\e9a3ed810c5f4411a3978a160391aaf1"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Mac.c.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_osascript_fake_pwd_dialog
  - macos_remote_applescript_loader
coercion_mechanisms:
  - fake_incompatible_app_error_decoy
  - fake_system_preferences_stop_icon_pwd_prompt
evasion_techniques:
  - cyrillic_ok_button_homoglyph_artifact
  - cloud_fetched_applescript_payload
  - mdls_file_size_filtering
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_MacC_CyrillicOKDialog_37364c17（Mac.c窃密加载器：假系统不兼容+西里尔字母ОК停止图标密码窗与云端AppleScript）

> **一句话画像**：2025 年定位对标 AMOS 的 `Mac.c` 实样（Universal Fat 临时签名 `loader_arm64.out`，50 KB）：先以 `osascript` 弹出“本 Mac 不支持此应用”掩护报错并借 `System Preferences` 停止图标诱导输密（按钮竟泄露西里尔字母 **`ОК`**），同时从 `kgogowfwef[.]live/api/download/applescript?tag=release` 拉取云端窃密脚本配合 `mdls` 筛选并打包钥匙串与钱包数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `37364c17e1bedbcf2d6fa4cde5195f00fc5b328383173a931d568ab74b3893ed` |
| 归档包 SHA-256 | `327dc7e90ce3570f30915c9943b33aadd96ef4994a4a669d533b0e8daec04de4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `Mac.c-Stealer` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Mac.c/e9a3ed810c5f4411a3978a160391aaf1` / `50,096` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=loader_arm64.out`) |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地解包实体路径 | [e9a3ed810c5f4411a3978a160391aaf1](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/37364c17e1bedbcf/e9a3ed810c5f4411a3978a160391aaf1) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\37364c17e1bedbcf\e9a3ed810c5f4411a3978a160391aaf1`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Mac.c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Mac.c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Mac.c.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **云端脚本载荷 + 俄语区构建残留实证**：二进制明文暴露下载与上报端点（`/api/download/applescript?tag=release`、`/api/report/applescript?tag=release`）及 `buttons {"ОК"}` 西里尔字符按钮；随附 `stealer.scpt` 通过 `/usr/bin/mdls -name kMDItemFSSize -raw` 精确过滤大文件防止超时。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_osascript_fake_pwd_dialog, macos_remote_applescript_loader`
  - 诱导/胁迫机制：`fake_incompatible_app_error_decoy, fake_system_preferences_stop_icon_pwd_prompt`
  - 规避与对抗特征：`cyrillic_ok_button_homoglyph_artifact, cloud_fetched_applescript_payload, mdls_file_size_filtering`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
