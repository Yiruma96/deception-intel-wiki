---
title: "[sample] macOS_MacDownloader_FakeBitdefenderFlash_7a9cdb9d（伊朗APT关联MacDownloader：伪装Flash与Bitdefender专杀工具+dscl验密+窃取钥匙串）"
category: 密码框诱导
platform: macOS
family: MacDownloader
sha256: 7a9cdb9d608b88bd7afce001cb285c2bb2ae76f5027977e8635aa04bd064ffb7
archive_sha256: 6393529ad98ca455cbefae984b2f085a1057256e1b769aae5f8c104df9c14217
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a9cdb9d608b88bd\Bitdefender_Adware_Removal_Tool"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacDownloader.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_antivirus_and_flash_installer
  - macos_osascript_pwd_and_keychain_theft
coercion_mechanisms:
  - fake_bitdefender_adware_removal_tool_lure
  - dscl_verified_admin_password_prompt
evasion_techniques:
  - dual_brand_disguise_flashplayer_and_bitdefender
  - local_keychains_file_exfil
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[APT] MacDownloader伪装Flash更新与防病毒向导诱导窃取钥匙串凭证.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_MacDownloader_FakeBitdefenderFlash_7a9cdb9d（伊朗APT关联MacDownloader：伪装Flash与Bitdefender专杀工具+dscl验密+窃取钥匙串）

> **一句话画像**：伊朗定向攻击工具 `MacDownloader` 实样（`addone flashplayer.app` 内 `Info.plist` 冒充 **`Bitdefender Adware Removal Tool`**，`zenderod.Bitdefender-Adware-Removal-Tool`，290 KB）：集齐 `auth_privesc`、`dscl_pwd`、`osascript`、`remote_fetch` 与 `wallet_browser` 五大特征，借假专杀向导索要管理员口令后打包 `KeychainsFilePath` 钥匙串回传 `46[.]17[.]97[.]37/Servermac.php`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7a9cdb9d608b88bd7afce001cb285c2bb2ae76f5027977e8635aa04bd064ffb7` |
| 归档包 SHA-256 | `6393529ad98ca455cbefae984b2f085a1057256e1b769aae5f8c104df9c14217` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `MacDownloader` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `MacDownloader/addone flashplayer.app/Contents/MacOS/Bitdefender Adware Removal Tool` / `290,416` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `zenderod.Bitdefender-Adware-Removal-Tool` / `Bitdefender Adware Removal Tool` / `LSUIElement=None` |
| 静态高敏行为命中 | `auth_privesc, dscl_pwd, osascript, remote_fetch, wallet_browser` |
| 本地解包实体路径 | [Bitdefender_Adware_Removal_Tool](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a9cdb9d608b88bd/Bitdefender_Adware_Removal_Tool) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a9cdb9d608b88bd\Bitdefender_Adware_Removal_Tool`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacDownloader.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacDownloader.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacDownloader.zip`) |
| 挂载主事件档案 | [[[APT] MacDownloader伪装Flash更新与防病毒向导诱导窃取钥匙串凭证]] |

## 2. 实际攻击手法与静态逆向实证

- **五项高敏行为全命中实证**：外层应用名冒充 Flash、内部 Bundle 冒充 Bitdefender 专杀，二进制直出 `KeychainsFilePath`、`administrator privileges` 与 `Servermac.php`，是 macOS 假安全工具窃密链的教科书原型。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_antivirus_and_flash_installer, macos_osascript_pwd_and_keychain_theft`
  - 诱导/胁迫机制：`fake_bitdefender_adware_removal_tool_lure, dscl_verified_admin_password_prompt`
  - 规避与对抗特征：`dual_brand_disguise_flashplayer_and_bitdefender, local_keychains_file_exfil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
