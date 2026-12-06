---
title: "[sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b（AMCleaner有效签名隐藏下载器UnPackNw.app：LSUIElement静默拉取捆绑流氓软件）"
category: 高危权限诱导
platform: macOS
family: AMCleaner
sha256: 98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593
archive_sha256: 71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\98d64c6b98364f8c\UnPackNw"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AMCleaner.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_pup_dropper
  - macos_stealth_background_installer
coercion_mechanisms:
  - fake_mac_cleaner_and_bundle_offer_lure
evasion_techniques:
  - valid_apple_developer_id_techyutils
  - lsuielement_true_hidden_unpacker
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_AMCleaner_SignedUnPackDropper_98d64c6b（AMCleaner有效签名隐藏下载器UnPackNw.app：LSUIElement静默拉取捆绑流氓软件）

> **一句话画像**：持有有效企业开发者签名 **`Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)`** 的流氓安装器 `AMCleaner / UnPackNw.app`（102 KB）：以 `LSUIElement=True` 后台隐身静默上报 `trk[.]entiretrack[.]com` 推广像素并解包植入清理类流氓软件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `98d64c6b98364f8cd408510a2217e920b5c10417d513db561b91f55f71591593` |
| 归档包 SHA-256 | `71b4ffe3e14818cd78c83f8262c8f18a23bd2c95a5dcf3d26388a33309da402d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `AMCleaner` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `AMCleaner/UnPackNw.app/Contents/MacOS/UnPackNw` / `102,464` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)` (`id=com.techyutils.UnPack`) |
| Bundle ID / 名称 / 隐身标记 | `com.techyutils.UnPack` / `UnPackNw` / `LSUIElement=True` |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, installer_or_dmg_wrapper` |
| 本地解包实体路径 | [UnPackNw](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/98d64c6b98364f8c/UnPackNw) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\98d64c6b98364f8c\UnPackNw`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [AMCleaner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/AMCleaner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AMCleaner.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **灰产签名投放链实证**：`Info.plist` 为 `com.techyutils.UnPack` 且 `LSUIElement=True`，二进制内含多个 `trackOffersAccepted` 广告联盟计费 URL，印证灰产签名 PUP 与恶意窃密件共享相同的隐身投放模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_pup_dropper, macos_stealth_background_installer`
  - 诱导/胁迫机制：`fake_mac_cleaner_and_bundle_offer_lure`
  - 规避与对抗特征：`valid_apple_developer_id_techyutils, lsuielement_true_hidden_unpacker`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
