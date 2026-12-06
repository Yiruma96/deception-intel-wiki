---
title: "[sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT有效签名WindTape/lsd.app：Developer ID Caren Van+自定义URL协议绕过交互驻留）"
category: APT攻击
platform: macOS
family: WindTape-Windshift
sha256: 7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3
archive_sha256: 19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7677fa6c8c0739ae\lsd"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WindTape.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_custom_url_scheme_trigger
  - macos_signed_apt_spyware
coercion_mechanisms:
  - spear_phish_link_safari_auto_unzip_lure
evasion_techniques:
  - valid_apple_developer_id_caren_van
  - system_daemon_lsd_name_spoofing
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT有效签名WindTape/lsd.app：Developer ID Caren Van+自定义URL协议绕过交互驻留）

> **一句话画像**：中东定向间谍组织 `Windshift` 的代表性实样 `WindTape / lsd.app`（78.7 KB，`CFBundleIdentifier=lock.com.lsd`，图标名 `ACR_App`）：持有有效苹果开发者证书 **`Developer ID Application: Caren Van (4F9G49SUXB)`** 并借用系统 LaunchServices 守护进程名 `lsd` 伪装，通过钓鱼页结合 Safari 自动解压与自定义 URL Scheme 触发静默落地窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3` |
| 归档包 SHA-256 | `19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `WindTape-Windshift` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `WindTape/lsd.app/Contents/MacOS/lsd` / `78,704` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Caren Van (4F9G49SUXB)` (`id=lock.com.lsd`) |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, installer_or_dmg_wrapper` |
| 本地解包实体路径 | [lsd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7677fa6c8c0739ae/lsd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7677fa6c8c0739ae\lsd`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WindTape.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WindTape.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WindTape.zip`) |
| 挂载主事件档案 | [[[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **APT 冒用系统进程名 + 合法开发者签名实证**：`Info.plist` 与签名头同时锁定 `lock.com.lsd`、`Developer ID Application: Caren Van (4F9G49SUXB)` 及 `Main.storyboardc` 隐蔽入口，证明国家级 macOS APT 长期通过购买/盗用有效开发者证书规避 Gatekeeper。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_custom_url_scheme_trigger, macos_signed_apt_spyware`
  - 诱导/胁迫机制：`spear_phish_link_safari_auto_unzip_lure`
  - 规避与对抗特征：`valid_apple_developer_id_caren_van, system_daemon_lsd_name_spoofing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
