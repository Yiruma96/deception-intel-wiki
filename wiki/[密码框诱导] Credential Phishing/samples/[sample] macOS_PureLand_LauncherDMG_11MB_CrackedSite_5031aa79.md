---
title: "[sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand假链游/破解启动器Pure Land Launcher.dmg：11.39MB经mac-cracked23[.]site投毒+pureland-55554944临时签名）"
category: 密码框诱导
platform: macOS/DMG
family: PureLand
sha256: 5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc
archive_sha256: 00d7173ce5ab043d6e89d62b3f05331cfdaa9aac6fec32db65882223921d3041
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5031aa79912fb23b\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_web3_game_launcher_dmg
  - macos_keychain_and_chrome_password_theft
coercion_mechanisms:
  - pure_land_game_launcher_and_crack_site_lure
evasion_techniques:
  - 11_39mb_unsigned_game_launcher_dmg
  - linker_signed_pureland_55554944_adhoc
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand假链游/破解启动器Pure Land Launcher.dmg：11.39MB经mac-cracked23[.]site投毒+pureland-55554944临时签名）

> **一句话画像**：与 Wave 24 Objective-See `PureLand` 窃密器（直接调用 `find-generic-password -ga 'Chrome'`）精准呼应的完整外层交付实样 **`Pure Land Launcher.dmg`**（11.39 MB DMG，内部 Ad-Hoc 签名 **`pureland-555549447663842f217036ba9db25cdc26f810c4`**，经盗版/破解域 `mac-cracked23[.]site` 分发）：以 11.4 MB 逼真游戏启动器镜像诱骗玩家与加密爱好者挂载执行，随即调起系统钥匙串提取 Chrome 主密码并外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `PureLand` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Pure Land Launcher.dmg` / `2023-03-20` / `11,391,539` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `Ad-Hoc 临时签名` / `pureland-555549447663842f217036ba9db25cdc26f810c4` |
| MalwareBazaar 情报标签 | `dmg, mac-cracked23-site, macOS, PureLand` |
| 本地解包实体路径 | [5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5031aa79912fb23b/5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5031aa79912fb23b\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.dmg`) |
| 本地加密归档包（密码 `infected`） | [5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc.zip`) |
| 挂载主事件档案 | [[[事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **外层 11.4 MB DMG 与内层 `find-generic-password` 窃密载荷跨库关联闭环**：补全了 `PureLand` 从破解/游戏启动器下载诱骗到钥匙串提取的完整实证链路。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_web3_game_launcher_dmg, macos_keychain_and_chrome_password_theft`
  - 诱导/胁迫机制：`pure_land_game_launcher_and_crack_site_lure`
  - 规避与对抗特征：`11_39mb_unsigned_game_launcher_dmg, linker_signed_pureland_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中 `pureland-55554944*` 链接器临时签名 + 无官方游戏工作室公证的外部下载 DMG。
  - **HSDR（高敏行为识别）**：实时阻断游戏启动器进程调用 `security find-generic-password -ga 'Chrome'` 或批量打包浏览器配置。
  - **3B-Agent**：针对假链游/破解启动器引导绕过 Gatekeeper 发出强提醒。
