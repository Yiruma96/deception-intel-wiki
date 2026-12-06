---
title: "[sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake水坑跨平台分流AMOS实样Update.dmg：1.91MB假浏览器更新磁盘映像诱导Mac访客挂载窃密）"
category: 高危权限诱导
platform: macOS/DMG
family: AMOS-ClearFake
sha256: a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3
archive_sha256: a99fa8daa520d1bfba729653a99b2fcf0d83ad0f7e8b2474448e13d88ed487e0
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a40d65307e67af3f\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_clearfake_waterhole_update_dmg
  - macos_credential_stealer
coercion_mechanisms:
  - compromised_website_fake_browser_update_overlay_lure
evasion_techniques:
  - os_fingerprinted_clearfake_mac_branch
  - 1_91mb_unsigned_update_dmg
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake水坑跨平台分流AMOS实样Update.dmg：1.91MB假浏览器更新磁盘映像诱导Mac访客挂载窃密）

> **一句话画像**：大规模网站劫持框架 **`ClearFake`** 面向 macOS 访客精准分流投递的 `AmosStealer` 实样 **`Update.dmg`**（1.91 MB 无公证 DMG）：当用户访问被注入恶意脚本的正常网站时，`ClearFake` 根据 User-Agent 识别 macOS 系统并弹出逼真的“浏览器/根证书紧急更新”浮层诱导下载 `Update.dmg`，绕过拦截运行后即刻弹出系统密码框收割凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS-ClearFake` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Update.dmg` / `2023-11-17` / `1,911,309` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `amos, AmosStealer, ClearFake, dmg, macos` |
| 本地解包实体路径 | [a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a40d65307e67af3f/a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a40d65307e67af3f\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.dmg`) |
| 本地加密归档包（密码 `infected`） | [a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a40d65307e67af3f18246669957114fa5f5e8de3bd7e2178b86e6a78f644dcf3.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **`ClearFake` 跨平台自适应投毒实证**：同一被黑网站对 Windows 访客推送 ClickFix 剪贴板命令，对 macOS 访客则推送本实样 `Update.dmg`（`AmosStealer`），凸显“网页打标（`page-tagger`）+ 端侧下载文件图谱（`SG`）+ 行为监控（`HSDR`）”全链路联防的必要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_clearfake_waterhole_update_dmg, macos_credential_stealer`
  - 诱导/胁迫机制：`compromised_website_fake_browser_update_overlay_lure`
  - 规避与对抗特征：`os_fingerprinted_clearfake_mac_branch, 1_91mb_unsigned_update_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证且命名为泛化 `Update.dmg` 的外部网页下载磁盘映像。
  - **HSDR（高敏行为识别）**：阻断挂载后调用 `osascript` 假密码框与批量打包浏览器/钱包文件。
  - **page-tagger / 3B-Agent**：在被黑网页弹出非官方域名的“浏览器紧急更新”遮罩时前置阻断下载。
